#!/usr/bin/env python3
"""Generate MP3 clips locally via the OpenAI speech API. API key is never stored in HTML or output files."""
import argparse, json, os, pathlib, sys, time, urllib.request, urllib.error
ROOT=pathlib.Path(__file__).resolve().parent
CATALOG=ROOT/'tools/voice_catalog.json'
MANIFEST=ROOT/'voice_manifest.js'
BASE_INSTRUCTION=('Speak only the supplied Traditional Chinese text in natural, clear Taiwanese Mandarin (Taiwan accent). '
 'Pronounce each Traditional Chinese character correctly, including tones, names, dates, numbers and question intonation. '
 'Do not add translations, explanations, prefaces or any words not present in the text. '
 'Keep the pacing engaging but easy for a Mandarin-language learner to understand. ')
GROUPS={
 'dialogues':{'dialogue'},
 'textbook':{'dialogue','vocab','vocab_example','grammar','sample'},
 'oral':{'oral_question','oral_answer'},
 'written':{'written_question','written_option'},
 'exams':{'oral_question','oral_answer','written_question','written_option'},
 'all':None,
}
def clip_path(key):
 s=key.split(':')
 return 'audio/'+s[0]+'/'+('_'.join(s[1:]) or 'a')+'.mp3'
def refresh_manifest(catalog):
 available={}; by_text={}; voices={}
 for clip in catalog['clips']:
  path=clip_path(clip['key'])
  if (ROOT/path).is_file() and (ROOT/path).stat().st_size>1000:
   available[clip['key']]=path
   if clip['kind'] !='dialogue' and clip['text'] not in by_text: by_text[clip['text']]=path
   voices[clip['role']]=catalog['roles'][clip['role']]['voice']
 data={'version':1,'note':'AI-generated audio. OpenAI TTS; not a real person speaking.','clips':available,'byText':by_text,'roles':catalog['roles'],'generatedClips':len(available),'totalAvailable':len(catalog['clips'])}
 MANIFEST.write_text('window.TAIWAN_AUDIO_MANIFEST='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
 return len(available)
def generate(key,voice,instructions,text,model):
 payload=json.dumps({'model':model,'voice':voice,'input':text,'instructions':instructions,'response_format':'mp3'},ensure_ascii=False).encode('utf-8')
 req=urllib.request.Request('https://api.openai.com/v1/audio/speech',data=payload,
     headers={'Authorization':f'Bearer {key}','Content-Type':'application/json'},method='POST')
 for attempt in range(4):
  try:
   with urllib.request.urlopen(req,timeout=120) as resp:return resp.read()
  except urllib.error.HTTPError as err:
   detail=err.read().decode('utf-8',errors='replace')[:900]
   if err.code in (429,500,502,503,504) and attempt <3:
    print(f'  Transient API error {err.code}; retrying...',flush=True);time.sleep(3*(attempt+1));continue
   raise RuntimeError(f'API error {err.code}: {detail}') from None
  except Exception:
   if attempt==3:raise
   time.sleep(3*(attempt+1))
def main():
 p=argparse.ArgumentParser(description='Generate distinct AI character voices for the integrated Taiwan Mandarin study app.')
 p.add_argument('--scope',choices=GROUPS,default='dialogues',help='dialogues: 123 clips, textbook: additional word examples, oral: 463, written: 952, all: 2082')
 p.add_argument('--limit',type=int,default=12,help='Maximum NEW clips to generate this run, default 12. Use 0 for all pending clips (bulk confirmation required).')
 p.add_argument('--lesson',type=int,help='For textbook clips, restrict to a given lesson number (1–12).')
 p.add_argument('--dry-run',action='store_true',help='Only print planned clips; does not call API or spend money.')
 p.add_argument('--confirm-bulk',action='store_true',help='Acknowledge cost of generating more than 20 new clips in a single run.')
 p.add_argument('--model',default='gpt-4o-mini-tts',help='OpenAI speech model; default gpt-4o-mini-tts')
 args=p.parse_args()
 catalog=json.loads(CATALOG.read_text(encoding='utf-8'))
 allowed=GROUPS[args.scope]
 selected=[c for c in catalog['clips'] if (allowed is None or c['kind'] in allowed) and (args.lesson is None or c.get('lesson')==args.lesson)]
 pending=[c for c in selected if not (ROOT/clip_path(c['key'])).is_file() or (ROOT/clip_path(c['key'])).stat().st_size<=1000]
 target=pending if args.limit<=0 else pending[:args.limit]
 print(f'Selected: {len(selected)} clips; existing recordings: {len(selected)-len(pending)}; remaining: {len(pending)}; this run: {len(target)}')
 print('AI-generated voices, NOT human recordings. API charges may apply; ChatGPT subscriptions do not include API credits.')
 for c in target[:12]:print(f'  {c["key"]:<27} {c["role"]:<10} {c["text"][:36]}')
 if len(target)>12:print(f'  ...and {len(target)-12} more')
 if args.dry_run:
  refresh_manifest(catalog);print('Dry run complete. No audio created.');return 0
 if len(target)>20 and not args.confirm_bulk:
  print('Safety check: For more than 20 clips, rerun with --confirm-bulk once you understand API usage charges.');return 2
 token=os.getenv('OPENAI_API_KEY','').strip()
 if not token:
  refresh_manifest(catalog)
  print('No API key found. Set OPENAI_API_KEY in this terminal; never put it in HTML or send it through chat.');return 2
 if not target:
  print('All requested clips already generated.');refresh_manifest(catalog);return 0
 ok=0
 for index,c in enumerate(target,1):
  name=c['role'];profile=catalog['roles'][name];path=ROOT/clip_path(c['key']);path.parent.mkdir(parents=True,exist_ok=True)
  print(f'[{index}/{len(target)}] {c["key"]} · {name} ({profile["voice"]})...',end=' ',flush=True)
  try:
   sound=generate(token,profile['voice'],BASE_INSTRUCTION+profile['instructions'],c['text'],args.model)
   if len(sound)<1000:raise RuntimeError('Unexpectedly short audio response')
   path.write_bytes(sound);ok+=1;print(f'{len(sound)//1024} KiB')
  except Exception as e:
   print('FAILED:',str(e)[:700]);print('Already-generated clips were retained. You can rerun the command to resume.');break
  finally:refresh_manifest(catalog)
 print(f'Done: {ok}/{len(target)} newly generated; {refresh_manifest(catalog)} recordings now usable by index.html.')
 return 0 if ok==len(target) else 1
if __name__=='__main__':sys.exit(main())
