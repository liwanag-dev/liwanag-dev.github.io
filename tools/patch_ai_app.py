from pathlib import Path
root=Path(__file__).resolve().parent.parent
p=root/'index.html';s=p.read_text(encoding='utf-8')
s=s.replace('<script>\nconst LESSONS = [','<script src="voice_manifest.js"></script>\n<script>\nconst LESSONS = [',1)
start=s.index('function stopAudio(){speakSequence++')
end=s.index('function speakText(text)',start)
replacement='''let activeMP3=null;
function availableClip(key,text){
  const man=window.TAIWAN_AUDIO_MANIFEST||{};
  return (key&&man.clips&&man.clips[key]) || (man.byText&&man.byText[text]) || null;
}
function audioVoiceState(){
  const man=window.TAIWAN_AUDIO_MANIFEST||{};let total=man.generatedClips||0;
  return total?`🎭 ${total} AI recordings installed`:'🎭 AI cast configured · MP3 recordings not installed yet';
}
function stopAudio(){
  speakSequence++;
  if(activeMP3){try{activeMP3.pause();activeMP3.currentTime=0;}catch(e){}activeMP3=null;}
  if('speechSynthesis' in window)speechSynthesis.cancel();
  activeUtterances=[];
  document.querySelectorAll('.dialogue-line.is-speaking').forEach(e=>e.classList.remove('is-speaking'));
  audioStatus('Playback stopped');
}
function speakSeries(lines){
  stopAudio();const token=speakSequence;
  const valid=(lines||[]).filter(x=>x&&hasMandarin(x.text));
  if(!valid.length){audioStatus('No Chinese characters to pronounce here.');return;}
  const chosen=preferredChineseVoice();
  function mark(line,index,label){
    if(token!==speakSequence)return;
    audioStatus(`Playing ${index+1}/${valid.length} · ${label}`);
    document.querySelectorAll('.dialogue-line.is-speaking').forEach(e=>e.classList.remove('is-speaking'));
    if(line.idx!==undefined){let e=document.querySelector(`[data-dialogue-line="${line.idx}"]`);if(e)e.classList.add('is-speaking');}
  }
  function next(index){
    if(token!==speakSequence)return;
    if(index>=valid.length){activeMP3=null;activeUtterances=[];audioStatus('Finished. Repeat aloud to practice.');document.querySelectorAll('.dialogue-line.is-speaking').forEach(e=>e.classList.remove('is-speaking'));return;}
    const line=valid[index];const url=availableClip(line.clipKey,line.text);
    if(url){
      const mp3=new Audio(url);activeMP3=mp3;
      mp3.playbackRate=voiceRate<=.68?.82:voiceRate>=.99?1.08:1;
      mp3.onplay=()=>mark(line,index,'AI character recording'+(line.role?` · ${line.role}`:''));
      mp3.onended=()=>{activeMP3=null;next(index+1)};
      mp3.onerror=()=>{if(token===speakSequence){activeMP3=null;playBrowser(line,index)}};
      mp3.play().catch(()=>{if(token===speakSequence){activeMP3=null;playBrowser(line,index)}});
    }else playBrowser(line,index);
  }
  function playBrowser(line,index){
    if(token!==speakSequence)return;
    if(!('speechSynthesis' in window)){
      audioStatus('AI recording not installed, and browser voice unavailable. Generate recordings using the included voice tool.');return;
    }
    const utter=new SpeechSynthesisUtterance(line.text);
    utter.lang='zh-TW';utter.voice=chosen;utter.rate=voiceRate;utter.pitch=line.speaker===1?.95:1;
    utter.onstart=()=>mark(line,index,`browser fallback · ${chosen?.name||'Mandarin'}`);
    utter.onend=()=>next(index+1);
    utter.onerror=()=>{audioStatus('This phrase could not play; check the AI recordings or browser Mandarin voice.');next(index+1)};
    activeUtterances.push(utter);speechSynthesis.speak(utter);
  }
  next(0);
}
function showVoiceCast(){
  document.getElementById('aiCastDialog')?.remove();
  const roles=window.TAIWAN_AUDIO_MANIFEST?.roles||{};
  const rows=Object.entries(roles).map(([name,data])=>`<div class="ai-cast-item"><b>${name.replace(/[&<>]/g,'')}</b> <span>🎧 ${data.voice}</span><div>${data.instructions}</div></div>`).join('');
  const el=document.createElement('div');el.id='aiCastDialog';el.className='ai-cast-backdrop';
  el.innerHTML=`<section class="ai-cast-panel" role="dialog" aria-modal="true" aria-label="AI character cast"><button class="btn-ghost" style="float:right" onclick="document.getElementById('aiCastDialog').remove()">Close ×</button><h2>🎭 AI character voice cast</h2><p style="font-size:13px;line-height:1.7;margin:9px 0;color:#72675c">${audioVoiceState()}. These are synthetic, AI-generated voices—not recordings of real people. Choose a dialogue and press ▶ to hear the character voices once you generate the MP3 files. Without MP3s the app continues with its existing browser voices.</p><div class="ai-cast-list">${rows}</div></section>`;
  el.addEventListener('click',e=>{if(e.target===el)el.remove()});document.body.appendChild(el);
}
'''
s=s[:start]+replacement+s[end:]
s=s.replace('speakSeries([{text:dl.lines[i].zh,idx:i,speaker:dl.lines[i].s}])','speakSeries([{text:dl.lines[i].zh,idx:i,speaker:dl.lines[i].s,clipKey:`dialogue:${currentLesson}:${dialoguePart}:${i}`,role:dl.speakers[dl.lines[i].s]}])')
s=s.replace('speakSeries(dl.lines.map((line,i)=>({text:line.zh,idx:i,speaker:line.s})))','speakSeries(dl.lines.map((line,i)=>({text:line.zh,idx:i,speaker:line.s,clipKey:`dialogue:${currentLesson}:${dialoguePart}:${i}`,role:dl.speakers[line.s]})))')
s=s.replace('if(v)speakText(useExample&&v.ex?v.ex:v.zh)','if(v)speakSeries([{text:useExample&&v.ex?v.ex:v.zh,clipKey:`${useExample?\'vocab-example\':\'vocab\'}:${currentLesson}:${i}`}])')
s=s.replace('speakText(t)}\nfunction speakNote', 'speakSeries([{text:t,clipKey:`grammar-example:${currentLesson}:${gi}:${pi}`}])}\nfunction speakNote')
s=s.replace('<button type="button" class="audio-icon" onclick="stopAudio()">■ Stop</button><span id="speechStatus"', '<button type="button" class="audio-icon" onclick="stopAudio()">■ Stop</button><button type="button" class="audio-icon" onclick="showVoiceCast()">🎭 Cast</button><span id="speechStatus"')
s=s.replace('Use the 🔊 buttons to listen and repeat.</span></div>`}', 'Use 🔊 to hear AI recordings when installed; otherwise browser Mandarin plays.</span></div>`}')
s=s.replace("Speech is generated by your browser's Mandarin voice; no MP3 download is required.", "When installed, voices are AI-generated MP3s with a consistent character cast. Missing recordings use your browser Mandarin voice. AI voices are not real people.")
# patch iframe audio to route through same manifest, preserves original browser voices in standalone pages
s=s.replace("frame.addEventListener('load',()=>{frame.contentWindow?.postMessage({from:'integrated-pavc-written',tab:writtenTab,lesson:writtenLesson},'*')},{once:true});", "frame.addEventListener('load',()=>{try{frame.contentWindow.speak=(text)=>speakSeries([{text:String(text)}]);frame.contentWindow.stopSpeech=()=>stopAudio();}catch(e){}frame.contentWindow?.postMessage({from:'integrated-pavc-written',tab:writtenTab,lesson:writtenLesson},'*')},{once:true});")
s=s.replace("frame.addEventListener('load',()=>{frame.contentWindow?.postMessage({from:'integrated-pavc',tab:oralTab,lesson:oralLesson},'*')},{once:true});", "frame.addEventListener('load',()=>{try{frame.contentWindow.audio=(text)=>speakSeries([{text:String(text)}]);}catch(e){}frame.contentWindow?.postMessage({from:'integrated-pavc',tab:oralTab,lesson:oralLesson},'*')},{once:true});")
s=s.replace('Four learning tracks, one app.', 'Four learning tracks, one app — with an optional AI character cast.')
# subtle modal styles before CSS end
css='''
.ai-cast-backdrop{position:fixed;z-index:4000;inset:0;background:rgba(22,20,16,.55);display:flex;align-items:center;justify-content:center;padding:15px}
.ai-cast-panel{background:var(--surface);border-radius:15px;padding:24px;max-width:600px;width:100%;max-height:88vh;overflow-y:auto;box-shadow:0 18px 70px rgba(0,0,0,.2)}
.ai-cast-panel h2{font-size:20px;margin-right:75px}
.ai-cast-list{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:8px;margin-top:12px}
.ai-cast-item{background:var(--bg);border:1px solid var(--border);border-radius:9px;padding:10px;font-size:12px;line-height:1.45}
.ai-cast-item span{color:var(--accent-dark);font-size:11px;margin-left:5px}
.ai-cast-item div{margin-top:4px;color:var(--muted)}
'''
s=s.replace('</style>',css+'</style>',1)
p.write_text(s,encoding='utf-8')
print('Patched HTML:',p.stat().st_size,'bytes')
