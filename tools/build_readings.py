#!/usr/bin/env python3
"""Build pinyin + zhuyin readings and word breakdowns for the teacher-narrated lessons.

Inputs
  narrations.js                      the teacher scripts ({中文} = Chinese read by the Taiwan voice)
  tools/reading_overrides/*.json     Taiwan-Mandarin corrections, written by the language-tutor agent:
                                       {"words":   {"垃圾": "lè sè", ...},      applied wherever the word appears
                                        "phrases": {"<exact phrase>": "...", ...}} whole-phrase readings
                                     Readings are pinyin syllables with tone marks, one per Chinese character,
                                     separated by spaces. Neutral tone = no mark.
  tools/lesson_words/*.json          word breakdowns per lesson, written by the agent:
                                       {"L1": [{"zh","py","en","note","context","context_en"}, ...], ...}
Outputs
  narration_readings.js              window.NARRATION_READINGS (phrase -> [[pinyin, zhuyin] per character])
                                     window.LESSON_WORDS (lesson id -> word list with zhuyin added)
  tools/readings_review.md           every narrated phrase with its current reading, for review
Run:  python tools/build_readings.py        (needs: pip install pypinyin)
"""
import json, pathlib, re, sys
from pypinyin import pinyin, Style
from pypinyin.style.bopomofo import BopomofoConverter

ROOT = pathlib.Path(__file__).resolve().parents[1]
HAN = re.compile(r'[㐀-鿿]')
BOPO = BopomofoConverter()


def load_narrations():
    src = (ROOT / 'narrations.js').read_text(encoding='utf-8-sig')
    data = json.loads(src[src.index('{'):src.rindex('}') + 1])
    return {k: v for k, v in data.items() if not k.startswith('_')}


def zhuyin(py):
    if not py:
        return ''
    if py == 'r':  # erhua 兒 written as a separate syllable "r", e.g. 一點兒 = yì diǎn r
        return 'ㄦ'
    z = BOPO.to_bopomofo(py, strict=True)
    if z.endswith('˙'):  # Taiwan convention: neutral-tone dot goes first
        z = '˙' + z[:-1]
    return z


def load_overrides():
    words, phrases = {}, {}
    for f in sorted((ROOT / 'tools/reading_overrides').glob('*.json')):
        d = json.loads(f.read_text(encoding='utf-8'))
        words.update(d.get('words', {}))
        phrases.update(d.get('phrases', {}))
    return words, phrases


def draft(text):
    """Per-character pinyin list ('' for non-Chinese characters)."""
    out = []
    for item in pinyin(text, style=Style.TONE, errors=lambda s: [''] * len(s), neutral_tone_with_five=False):
        out.append(item[0])
    # pypinyin returns one item per Chinese character and one per non-Chinese character with errors=list
    if len(out) != len(text):  # fallback: align character by character
        out = [pinyin(ch, style=Style.TONE)[0][0] if HAN.match(ch) else '' for ch in text]
    return [p if HAN.match(ch) else '' for ch, p in zip(text, out)]


def apply_reading(chars, pys, reading, where):
    sylls = reading.split()
    han_idx = [i for i, ch in enumerate(chars) if HAN.match(ch)]
    if len(sylls) != len(han_idx):
        raise ValueError(f'{where}: {len(sylls)} syllables for {len(han_idx)} characters')
    for i, s in zip(han_idx, sylls):
        pys[i] = s


def read_phrase(text, words, phrases, log):
    chars = list(text)
    pys = draft(text)
    for w in sorted(words, key=len, reverse=True):  # longer words first
        start = 0
        while (pos := text.find(w, start)) != -1:
            seg = pys[pos:pos + len(w)]
            apply_reading(chars[pos:pos + len(w)], seg, words[w], f'word override {w}')
            pys[pos:pos + len(w)] = seg
            start = pos + len(w)
    if text in phrases:
        apply_reading(chars, pys, phrases[text], f'phrase override {text}')
        log.append(text)
    return [[p, zhuyin(p)] if p else ['', ''] for p in pys]


def main():
    lessons = load_narrations()
    words, phrases = load_overrides()
    seen, where = {}, {}
    for lid, lesson in lessons.items():
        for chunk in lesson['chunks']:
            for m in re.finditer(r'\{([^{}]+)\}', chunk):
                t = m.group(1).strip()
                seen.setdefault(t, None)
                where.setdefault(t, [])
                if lid not in where[t]:
                    where[t].append(lid)
        # Daily Life phrase lists (hear / say / sample exchange) are shown with readings too
        extra = [x[0] for x in lesson.get('hear', []) + lesson.get('say', [])] + [x[1] for x in lesson.get('dialogue', [])]
        for t in extra:
            seen.setdefault(t, None)
            where.setdefault(t, [])
            if lid not in where[t]:
                where[t].append(lid)
    used_phrase = []
    readings = {t: read_phrase(t, words, phrases, used_phrase) for t in seen}

    lesson_words, problems = {}, []
    for f in sorted((ROOT / 'tools/lesson_words').glob('*.json')):
        for lid, items in json.loads(f.read_text(encoding='utf-8')).items():
            if lid not in lessons:
                problems.append(f'{f.name}: unknown lesson {lid}'); continue
            out = []
            for w in items:
                hz = [c for c in w['zh'] if HAN.match(c)]
                sylls = w['py'].split()
                if len(sylls) != len(hz):
                    problems.append(f'{lid} {w["zh"]}: {len(sylls)} syllables for {len(hz)} characters'); continue
                ctx = w.get('context', '')
                if ctx and ctx not in readings:
                    problems.append(f'{lid} {w["zh"]}: context is not a narrated phrase: {ctx}')
                out.append({**w, 'zy': ' '.join(zhuyin(s) for s in sylls)})
            lesson_words[lid] = out

    js = ('// Generated by tools/build_readings.py. Edit tools/reading_overrides/ or tools/lesson_words/, then re-run.\n'
          'window.NARRATION_READINGS=' + json.dumps(readings, ensure_ascii=False, separators=(',', ':')) + ';\n'
          'window.LESSON_WORDS=' + json.dumps(lesson_words, ensure_ascii=False, separators=(',', ':')) + ';\n')
    (ROOT / 'narration_readings.js').write_text(js, encoding='utf-8')

    lines = ['# Narrated phrases and their readings', '',
             'Generated by tools/build_readings.py. Each line: lessons | phrase | pinyin | zhuyin', '']
    for t, r in readings.items():
        py = ' '.join(p for p, _ in r if p)
        zy = ' '.join(z for _, z in r if z)
        lines.append(f'{",".join(where[t])} | {t} | {py} | {zy}')
    (ROOT / 'tools/readings_review.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')

    print(f'{len(readings)} phrases, {len(words)} word overrides, {len(used_phrase)} phrase overrides, '
          f'{sum(len(v) for v in lesson_words.values())} words in {len(lesson_words)} lessons')
    for p in problems:
        print('PROBLEM:', p)
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
