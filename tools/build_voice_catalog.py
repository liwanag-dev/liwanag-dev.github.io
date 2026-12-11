import json,re,subprocess,pathlib
root=pathlib.Path(__file__).resolve().parent.parent
html=(root/'index.html').read_text(encoding='utf-8')
m=re.search(r'const LESSONS\s*=\s*(\[.*?\]);\s*// =+\s*// ZHUYIN LESSONS',html,re.S)
if not m: raise SystemExit('Could not find the 12 PAVC lessons in index.html')
source='const LESSONS = '+m.group(1)+';\nJSON.stringify(LESSONS)'
result=subprocess.run(['node','-e',f'const vm=require("node:vm");process.stdout.write(vm.runInNewContext({json.dumps(source)},{{}}));'],capture_output=True,text=True,check=True)
lessons=json.loads(result.stdout)
oral=json.loads((root/'tools/oral_questions.json').read_text(encoding='utf-8'))
written=json.loads((root/'tools/written_questions.json').read_text(encoding='utf-8'))
roles={
 '李先生':('cedar','Adult Taiwanese male, warm and courteous, measured and confident.'),
 '王先生':('onyx','Adult Taiwanese male, friendly and conversational, relaxed and warm.'),
 '趙小姐':('coral','Young adult Taiwanese woman, cheerful, courteous and friendly.'),
 '張先生':('ash','Middle-aged Taiwanese male, warm, friendly, and polite.'),
 '張太太':('sage','Taiwanese adult woman, composed, warm, and gentle.'),
 '李愛美':('nova','Young adult Taiwanese woman, playful, expressive, and energetic.'),
 '王珍妮':('shimmer','Young adult Taiwanese woman, curious, friendly, and bright.'),
 '店員':('coral','Taiwanese store clerk, welcoming and helpful; clear customer-service cadence.'),
 '客人':('echo','Taiwanese adult customer, friendly and naturally curious.'),
 'A':('verse','Friendly Taiwanese adult conversational speaker A, expressive with a natural cadence.'),
 'B':('marin','Friendly Taiwanese adult conversational speaker B, natural and relaxed.'),
 'examiner':('cedar','Clear, neutral and professional Taiwan naturalization examiner, measured official cadence.'),
 'teacher':('marin','Calm, patient adult Taiwanese Mandarin pronunciation teacher; enunciate syllables and tones accurately.'),
}
clips=[]
def add(key,text,role='teacher',**meta):
 text=str(text or '').strip()
 if not re.search(r'[\u3400-\u9fff]',text):return
 clips.append(dict(key=key,text=text,role=role,**meta))
for lesson in lessons:
 lid=lesson['id']
 for pi,part in enumerate(lesson['dialogues']):
  for li,line in enumerate(part['lines']):
   rawname=part['speakers'][line['s']]
   name=re.sub(r'\s*\(.*','',rawname).strip()
   if name not in roles:name='A' if line['s']%2==0 else 'B'
   add(f'dialogue:{lid}:{pi}:{li}',line['zh'],name,lesson=lid,part=pi,line=li,speaker=rawname,kind='dialogue')
 for vi,v in enumerate(lesson['vocab']):
  add(f'vocab:{lid}:{vi}',v['zh'],lesson=lid,kind='vocab')
  if v.get('ex'):add(f'vocab-example:{lid}:{vi}',v['ex'],lesson=lid,kind='vocab_example')
 for gi,g in enumerate(lesson['grammar']):
  for pi,p in enumerate(g['patterns']):
   ex=re.sub(r'[A-Za-z][A-Za-z\s\-\d,!.?]*','',p['ex'] or '').strip()
   if re.search(r'[\u3400-\u9fff]',ex):add(f'grammar-example:{lid}:{gi}:{pi}',ex,lesson=lid,kind='grammar')
for q in oral:
 n=q['number']; add(f'oral-question:{n}',q['question'],'examiner',kind='oral_question')
 brief=q.get('brief') or q.get('answer') or ''
 add(f'oral-answer:{n}',brief,'teacher',kind='oral_answer')
for q in written:
 n=q['number'];add(f'written-question:{n}',q['question'],'examiner',kind='written_question')
 for i,option in enumerate(q['options']):add(f'written-option:{n}:{i}',option,'teacher',kind='written_option')
# misc samples used by UI, including when Zhuyin is played
for i,txt in enumerate(['你好，歡迎學習中文。','媽','麻','馬','罵','嗎','包','跑','飯','大','他','你','來','哥','看','好','家','去','謝']): add(f'sample:{i}',txt,'teacher',kind='sample')
(root/'tools/voice_catalog.json').write_text(json.dumps({'model':'gpt-4o-mini-tts','roles':{k:dict(voice=v[0],instructions=v[1]) for k,v in roles.items()},'clips':clips},ensure_ascii=False,indent=2),encoding='utf-8')
from collections import Counter
print('Catalog built: ',len(clips),'clips',dict(Counter(x['kind'] for x in clips)))
