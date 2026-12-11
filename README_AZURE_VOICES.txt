AZURE zh-TW VOICES -- FREE NATIVE TAIWAN MANDARIN AUDIO
=======================================================

This replaces the OpenAI route in README_START_HERE.txt (that still works, but costs money).
Same catalog, same audio/ folder, same voice_manifest.js: index.html needs no changes.

HOW MUCH IT USES
- Whole catalog: 2,105 clips (including 23 Zhuyin lesson sounds), about 19,000 characters after identical lines are reused.
- Azure free tier (F0): about 500,000 characters/month, so everything fits in one month.
- Free tier allows about 20 requests/minute, so the full set takes about 1.5 hours.
  Textbook only (option 2) takes about 40 minutes. Ctrl+C stops safely; re-run to resume.

ONE-TIME SETUP (about 10 minutes)
1. Install Python 3 from python.org (tick "Add Python to PATH").
2. Create a free Azure account at https://azure.microsoft.com/free
   (it asks for a card for identity checks; the F0 tier does not charge).
3. In the Azure portal: Create a resource -> "Speech" (Azure AI Speech).
   - Pricing tier: Free F0
   - Region: e.g. East Asia or Southeast Asia
4. Open the resource -> "Keys and Endpoint". Copy KEY 1 and the Location/Region
   (written like "eastasia").

GENERATE
1. Double-click START_AZURE_VOICES_WINDOWS.bat
2. Choose 1 (trial, 32 clips) first. Enter the region, then paste the key
   (the key prompt is hidden; nothing is shown as you paste).
3. Open index.html, Lesson 1, press Play full dialogue, and try the tone samples.
4. Happy with the voices? Run again and choose 2 (textbook) or 5 (everything).

Optional: to skip the prompts, create a file named .env in this HTML folder with:
   AZURE_SPEECH_KEY=your-key-here
   AZURE_SPEECH_REGION=eastasia
Keep that file private and never put it inside index.html.

CHANGING VOICES
- Edit tools/azure_voices.json: each role has a voice, plus pitch/rate tweaks.
- Option 6 lists every zh-TW voice in your region (newer ones may appear).
- To redo a role, delete its MP3s under audio/ and run again.
- Built-in cast: HsiaoChen (female), HsiaoYu (younger female), YunJhe (male).
  李先生 and 王先生 share YunJhe, so 王先生 is pitched lower to tell them apart.

COMMAND LINE
  python generate_azure_voices.py --scope trial --dry-run   (free preview, no API calls)
  python generate_azure_voices.py --scope textbook --lesson 3
  Scopes: trial, dialogues, textbook, zhuyin, oral, written, exams, all
  Already generated everything before? Menu option 7 records just the Zhuyin sounds.

TEACHER LESSONS (menu option 8, or --scope lessons)
- narrations.js holds a narrated walkthrough for 54 lessons: Zhuyin (z1-z7), textbook (L1-L12),
  oral test (O1-O12), written test (W1-W14) and Daily Life (D1-D9: convenience stores, bus, MRT,
  taxi, cafe, bubble tea, restaurant, breakfast shop). The exam lessons follow the two Word workbooks.
- An English voice (en-US-Ava) explains; the Taiwan teacher voice (HsiaoChen) says every {Chinese} part;
  [repeat] leaves a pause for you to say it back. About 2.5 hours of audio.
- Daily Life lessons also have "hear", "say" and "dialogue" phrase lists. Staff lines use the clerk
  voice and "you" lines use speaker A. Option 8 records them too (or --scope daily for just these).
- In the app: in a Zhuyin, textbook or Daily Life lesson, press "Teacher lesson" in the audio toolbar.
  In the Oral or Written test section, pick a lesson in the "Teacher lesson" bar at the top and press Open.
- Edit any script in narrations.js and run option 8 again: only the changed parts are re-recorded.
- Change the narrator voice in tools/azure_voices.json ("narrator"); that re-records all teacher lessons.

PINYIN, ZHUYIN AND WORD LISTS (narration_readings.js)
- The teacher panel and Daily Life pages show pinyin above and zhuyin below every Chinese phrase,
  plus a "Words" list per lesson (each word shown in the sentence where the teacher uses it).
- Built by:  python tools/build_readings.py   (needs: pip install pypinyin)
  Re-run it after editing narrations.js. It prints PROBLEM lines if a word list no longer matches.
- Taiwan reading corrections live in tools/reading_overrides/*.json; word lists in tools/lesson_words/*.json.
  These were written and reviewed by the language-tutor agent (.claude/agents/language-tutor.md);
  its teacher reviews are in tools/review/*.md.
