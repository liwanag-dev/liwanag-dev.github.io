#!/usr/bin/env python3
"""Generate MP3 clips locally with Azure AI Speech (native Taiwan zh-TW neural voices).

Reads the same clip catalog as generate_ai_voices.py and writes the same audio/ paths
and voice_manifest.js, so index.html plays the results with no changes.

Credentials (never stored in HTML, MP3 or manifest files):
  AZURE_SPEECH_KEY and AZURE_SPEECH_REGION environment variables, or a .env file
  next to this script containing those two lines.

Azure free tier (F0): about 0.5 million characters/month and about 20 requests/minute.
The whole catalog is about 24,500 characters, so it fits in one month; the default
--delay keeps under the rate limit. Re-running skips clips that already exist.
"""
import argparse, hashlib, json, os, pathlib, re, shutil, sys, time, urllib.request, urllib.error
from xml.sax.saxutils import escape

ROOT = pathlib.Path(__file__).resolve().parent
CATALOG = ROOT / 'tools/voice_catalog.json'
CAST = ROOT / 'tools/azure_voices.json'
MANIFEST = ROOT / 'voice_manifest.js'
NARRATIONS = ROOT / 'narrations.js'
HASHES = ROOT / 'audio/narration/.script_hashes.json'
MIN_BYTES = 500  # one-syllable tone samples are short
ROLES, SCRIPT_HASHES = {}, {}  # filled in main()

GROUPS = {
    'trial': None,  # handled specially: tone samples + Lesson 1 dialogues
    'dialogues': {'dialogue'},
    'textbook': {'dialogue', 'vocab', 'vocab_example', 'grammar', 'sample'},
    'oral': {'oral_question', 'oral_answer'},
    'written': {'written_question', 'written_option'},
    'exams': {'oral_question', 'oral_answer', 'written_question', 'written_option'},
    'zhuyin': {'zhuyin'},
    'lessons': {'narration', 'daily'},  # teacher-narrated lessons + Daily Life phrases from narrations.js
    'daily': {'daily'},  # Daily Life phrase lists only
    'all': None,
}


def clip_path(key):
    s = key.split(':')
    return 'audio/' + s[0] + '/' + ('_'.join(s[1:]) or 'a') + '.mp3'


def is_done(path):
    return path.is_file() and path.stat().st_size > MIN_BYTES


# ---------- Teacher-narrated lessons (narrations.js) ----------
TOKEN = re.compile(r'\{([^{}]+)\}|\[(repeat|pause)\]')
MAX_VOICE_ELEMENTS = 48  # Azure allows 50 <voice> elements per request


def load_narration_clips():
    if not NARRATIONS.is_file():
        return []
    src = NARRATIONS.read_text(encoding='utf-8-sig')
    data = json.loads(src[src.index('{'):src.rindex('}') + 1])
    clips = []
    for lid, lesson in data.items():
        if lid.startswith('_'):
            continue
        for i, chunk in enumerate(lesson['chunks']):
            clips.append({'key': f'narration:{lid}:{i}', 'text': chunk, 'role': 'narrator',
                          'kind': 'narration', 'lesson_id': lid})
        # Daily Life phrase lists: what staff say (clerk voice) and what you say (speaker A)
        for part, rows in (('hear', lesson.get('hear', [])), ('say', lesson.get('say', []))):
            for i, row in enumerate(rows):
                clips.append({'key': f'daily:{lid}:{part}:{i}', 'text': row[0],
                              'role': '店員' if part == 'hear' else 'A', 'kind': 'daily', 'lesson_id': lid})
        for i, (who, zh, *_rest) in enumerate(lesson.get('dialogue', [])):
            clips.append({'key': f'daily:{lid}:dialogue:{i}', 'text': zh,
                          'role': '店員' if who == 'staff' else 'A', 'kind': 'daily', 'lesson_id': lid})
    return clips


def segments(text):
    """Split a script chunk into ('en', text) / ('zh', text) / ('break', ms) pieces."""
    out, pos, last_zh = [], 0, ''
    for m in TOKEN.finditer(text):
        if text[pos:m.start()].strip():
            out.append(('en', text[pos:m.start()].strip()))
        if m.group(1):
            last_zh = m.group(1).strip(); out.append(('zh', last_zh))
        elif m.group(2) == 'repeat':
            hanzi = len(re.findall(r'[㐀-鿿]', last_zh))
            out.append(('break', min(1500 + 330 * hanzi, 8000)))
        else:
            out.append(('break', 700))
        pos = m.end()
    if text[pos:].strip():
        out.append(('en', text[pos:].strip()))
    return out


def fingerprint(clip):
    if clip['kind'] != 'narration':
        return None
    settings = json.dumps([ROLES.get('narrator'), ROLES.get(ROLES.get('narrator', {}).get('zh_role', 'teacher'))], sort_keys=True)
    return hashlib.sha1((clip['text'] + settings).encode('utf-8')).hexdigest()[:16]


def clip_done(clip):
    if not is_done(ROOT / clip_path(clip['key'])):
        return False
    return clip['kind'] != 'narration' or SCRIPT_HASHES.get(clip['key']) == fingerprint(clip)


def prosody(body, role):
    pros = ''.join(f' {k}="{role[k]}"' for k in ('pitch', 'rate') if role.get(k))
    return f'<prosody{pros}>{body}</prosody>' if pros else body


def mixed_ssml(text):
    narrator = ROLES['narrator']
    zh_role = ROLES[narrator.get('zh_role', 'teacher')]
    groups = []  # [voice_role, [xml pieces]]
    for kind, val in segments(text):
        if kind == 'break':
            if not groups:
                continue
            ms = val
            while ms > 0:  # Azure caps a single break at 5 s
                groups[-1][1].append(f'<break time="{min(ms, 5000)}ms"/>'); ms -= 5000
            continue
        role = narrator if kind == 'en' else zh_role
        piece = prosody(escape(val), role)
        if groups and groups[-1][0] is role:
            groups[-1][1].append(' ' + piece)
        else:
            groups.append([role, [piece]])
    if len(groups) > MAX_VOICE_ELEMENTS:
        raise RuntimeError(f'script chunk switches voice {len(groups)} times (max {MAX_VOICE_ELEMENTS}); split it into two chunks')
    body = ''.join(f'<voice name="{escape(r["voice"])}">{"".join(p)}</voice>' for r, p in groups)
    return f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">{body}</speak>'


def save_hashes():
    HASHES.parent.mkdir(parents=True, exist_ok=True)
    HASHES.write_text(json.dumps(SCRIPT_HASHES, indent=0, sort_keys=True), encoding='utf-8')


def load_env_file():
    env = ROOT / '.env'
    if not env.is_file():
        return
    for line in env.read_text(encoding='utf-8-sig').splitlines():
        line = line.strip()
        if not line or line.startswith('#') or '=' not in line:
            continue
        k, v = line.split('=', 1)
        k, v = k.strip(), v.strip().strip('"').strip("'")
        if k in ('AZURE_SPEECH_KEY', 'AZURE_SPEECH_REGION') and not os.getenv(k):
            os.environ[k] = v


def cast_for_manifest(cast):
    out = {}
    for name, r in cast['roles'].items():
        short = r['voice'].replace('zh-TW-', '').replace('en-US-', '').replace('Neural', '')
        tweaks = ', '.join(f'{k} {r[k]}' for k in ('pitch', 'rate') if r.get(k) not in (None, '', '+0%', '0%'))
        lang = 'zh-TW' if r['voice'].startswith('zh-TW') else r['voice'][:5]
        out[name] = {'voice': short + (f' ({tweaks})' if tweaks else ''),
                     'instructions': r.get('description', '') + f' · Azure {lang} neural voice'}
    return out


def versioned(path):
    """Add a short content hash so phones that saved a clip offline fetch it again when it is re-recorded."""
    return path + '?v=' + hashlib.md5((ROOT / path).read_bytes()).hexdigest()[:8]


def refresh_manifest(catalog, cast):
    available, by_text = {}, {}
    for clip in catalog['clips']:
        path = clip_path(clip['key'])
        if clip_done(clip):
            path = versioned(path)
            available[clip['key']] = path
            if clip['kind'] not in ('dialogue', 'narration') and clip['text'] not in by_text:
                by_text[clip['text']] = path
    data = {'version': 1, 'note': 'AI-generated audio. Azure AI Speech zh-TW neural voices; not a real person speaking.',
            'clips': available, 'byText': by_text, 'roles': cast_for_manifest(cast),
            'generatedClips': len(available), 'totalAvailable': len(catalog['clips'])}
    MANIFEST.write_text('window.TAIWAN_AUDIO_MANIFEST=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n',
                        encoding='utf-8')
    return len(available)


def ssml(text, role):
    pros = ''.join(f' {k}="{role[k]}"' for k in ('pitch', 'rate') if role.get(k))
    body = escape(text)
    if pros:
        body = f'<prosody{pros}>{body}</prosody>'
    return (f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="zh-TW">'
            f'<voice name="{escape(role["voice"])}">{body}</voice></speak>')


def request(url, key, data=None, headers=None):
    h = {'Ocp-Apim-Subscription-Key': key, 'User-Agent': 'pavc-study-app-voice-generator'}
    h.update(headers or {})
    req = urllib.request.Request(url, data=data, headers=h, method='POST' if data else 'GET')
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return resp.read()
        except urllib.error.HTTPError as err:
            detail = err.read().decode('utf-8', errors='replace')[:500]
            if err.code in (429, 500, 502, 503, 504) and attempt < 5:
                wait = int(err.headers.get('Retry-After') or 0) or 10 * (attempt + 1)
                print(f'\n  Azure busy ({err.code}); waiting {wait}s...', end=' ', flush=True)
                time.sleep(wait)
                continue
            hint = {401: ' (check the key, and that the region matches your Speech resource)',
                    400: ' (voice name or SSML rejected; check tools/azure_voices.json)'}.get(err.code, '')
            raise RuntimeError(f'Azure error {err.code}{hint}: {detail}') from None
        except urllib.error.URLError:
            if attempt == 5:
                raise
            time.sleep(5 * (attempt + 1))


def select(catalog, scope, lesson):
    clips = catalog['clips']
    if scope == 'trial':
        return [c for c in clips if c['kind'] == 'sample' or (c['kind'] == 'dialogue' and c.get('lesson') == 1)]
    allowed = GROUPS[scope]
    return [c for c in clips if (allowed is None or c['kind'] in allowed) and (lesson is None or c.get('lesson') == lesson)]


def main():
    p = argparse.ArgumentParser(description='Generate Taiwan Mandarin MP3s with Azure AI Speech zh-TW voices.')
    p.add_argument('--scope', choices=GROUPS, default='trial',
                   help='trial: tone samples + Lesson 1 dialogues (default); textbook; dialogues; zhuyin; oral; written; exams; all')
    p.add_argument('--lesson', type=int, help='Restrict textbook clips to one lesson (1-12).')
    p.add_argument('--limit', type=int, default=0, help='Max new clips this run (0 = all pending).')
    p.add_argument('--delay', type=float, default=3.2, help='Seconds between API calls (free tier allows ~20/min).')
    p.add_argument('--dry-run', action='store_true', help='Show plan and character count only; no API calls.')
    p.add_argument('--list-voices', action='store_true', help='List zh-TW voices available in your region.')
    args = p.parse_args()

    catalog = json.loads(CATALOG.read_text(encoding='utf-8'))
    cast = json.loads(CAST.read_text(encoding='utf-8'))
    roles = cast['roles']
    ROLES.update(roles)
    catalog['clips'] = catalog['clips'] + load_narration_clips()
    if HASHES.is_file():
        SCRIPT_HASHES.update(json.loads(HASHES.read_text(encoding='utf-8')))
    missing = sorted({c['role'] for c in catalog['clips']} - set(roles))
    if missing:
        print('These roles have no voice in tools/azure_voices.json:', ', '.join(missing))
        return 2

    load_env_file()
    key = os.getenv('AZURE_SPEECH_KEY', '').strip()
    region = os.getenv('AZURE_SPEECH_REGION', '').strip().lower().replace(' ', '')

    if args.list_voices:
        if not (key and region):
            print('Set AZURE_SPEECH_KEY and AZURE_SPEECH_REGION first.'); return 2
        voices = json.loads(request(f'https://{region}.tts.speech.microsoft.com/cognitiveservices/voices/list', key))
        for v in voices:
            if v.get('Locale') == 'zh-TW' or 'zh-TW' in (v.get('SecondaryLocaleList') or []):
                print(f"  {v['ShortName']:<36} {v.get('Gender', ''):<7} {v.get('LocalName', '')}")
        return 0

    selected = select(catalog, args.scope, args.lesson)
    pending = [c for c in selected if not clip_done(c)]
    for c in pending:  # catch script problems before spending anything
        if c['kind'] == 'narration':
            mixed_ssml(c['text'])
    target = pending if args.limit <= 0 else pending[:args.limit]

    # Same text + same role already produced (or produced earlier this run) -> copy, no API call.
    unique = {}
    for c in target:
        unique.setdefault((c['role'], c['text']), c)
    chars = sum(len(t) for (_, t) in unique)
    print(f'Scope "{args.scope}": {len(selected)} clips; already done {len(selected) - len(pending)}; '
          f'this run {len(target)} ({len(unique)} API calls, about {chars:,} characters of the ~500,000 free monthly quota).')
    if unique:
        print(f'Estimated time: about {len(unique) * (args.delay + 0.6) / 60:.0f} min at the free-tier pace.')
    for c in target[:10]:
        r = roles[c['role']]
        print(f"  {c['key']:<24} {c['role']:<9} {r['voice'].replace('Neural', ''):<18} {c['text'][:30]}")
    if len(target) > 10:
        print(f'  ...and {len(target) - 10} more')

    if args.dry_run:
        refresh_manifest(catalog, cast); print('Dry run complete. No audio created, nothing sent to Azure.'); return 0
    if not target:
        refresh_manifest(catalog, cast); print('All requested clips already exist.'); return 0
    if not (key and region):
        print('No Azure credentials. Set AZURE_SPEECH_KEY and AZURE_SPEECH_REGION (or put them in HTML\\.env).')
        return 2

    url = f'https://{region}.tts.speech.microsoft.com/cognitiveservices/v1'
    fmt = cast.get('output_format', 'audio-24khz-48kbitrate-mono-mp3')
    made = {}  # (role,text) -> path generated this run or found on disk
    for c in catalog['clips']:
        if clip_done(c):
            made.setdefault((c['role'], c['text']), ROOT / clip_path(c['key']))

    ok = api_calls = 0
    try:
        for i, c in enumerate(target, 1):
            path = ROOT / clip_path(c['key'])
            path.parent.mkdir(parents=True, exist_ok=True)
            ident = (c['role'], c['text'])
            print(f"[{i}/{len(target)}] {c['key']} · {c['role']}...", end=' ', flush=True)
            if ident in made:
                shutil.copyfile(made[ident], path); ok += 1; print('copied (same text)'); continue
            if api_calls:
                time.sleep(args.delay)
            body = mixed_ssml(c['text']) if c['kind'] == 'narration' else ssml(c['text'], roles[c['role']])
            audio = request(url, key, body.encode('utf-8'),
                            {'Content-Type': 'application/ssml+xml', 'X-Microsoft-OutputFormat': fmt})
            api_calls += 1
            if len(audio) <= MIN_BYTES:
                raise RuntimeError('Azure returned unexpectedly short audio')
            path.write_bytes(audio); made[ident] = path; ok += 1
            if c['kind'] == 'narration':
                SCRIPT_HASHES[c['key']] = fingerprint(c); save_hashes()
            print(f'{len(audio) // 1024} KiB')
            if api_calls % 25 == 0:
                refresh_manifest(catalog, cast)
    except KeyboardInterrupt:
        print('\nStopped. Finished clips are kept; re-run to resume.')
    except Exception as e:
        print('FAILED:', str(e)[:600]); print('Finished clips are kept; re-run to resume.')
    total = refresh_manifest(catalog, cast)
    print(f'Done: {ok}/{len(target)} new clips ({api_calls} API calls). {total} recordings now usable by index.html.')
    return 0 if ok == len(target) else 1


if __name__ == '__main__':
    sys.exit(main())
