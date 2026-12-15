# UI review: Taiwan Mandarin study app on a phone

Reviewed on 2026-12-15 at 390×844 (iPhone 15, installed as a Home Screen app). Regressions were then checked at 360×780, 768×1024 and 1280×800.
Backup of the original: `tools/ui/index.before_ui.html`.
Screenshots: `tools/ui/shots/before/` and `tools/ui/shots/after/` (390), `before_360|768|1280/` and `after_360|390|768|1280/`. Interaction shots are `after/i_*.png`.
Specs: `tools/ui/spec_survey.json` (all screens), `spec_interact.json` (open settings, continue, playing, quiz feedback), `spec_<width>.json`.

Status: **Done** means implemented in this pass. **Later** needs a bigger redesign or a decision from the owner.

---

## 1. Learning flow

### 1.1 Home opened on the textbook, with no "continue" (Done)
- Screen: `before/home.png` → `after/home.png`, `after/i_continue.png`
- Problem: the app opened on "新版實用視聽華語 · Book 1" with a block of marketing text and five buttons. Someone coming back on the MRT had to remember where they stopped and find it through the drawer.
- Why it matters: picking up where you stopped is the habit loop that keeps adults studying. Any friction at this point costs study sessions.
- Fix: the home screen now opens with a **Continue where you left off** card (lesson, track and tab, with one tap to resume). Each render saves the place under a new key, `ui_last_place`; existing keys are unchanged. A first-time user sees **New to Mandarin? Start here** instead (Zhuyin first, then Textbook Lesson 1). Next come **Your learning tracks**: Zhuyin, Textbook, Daily life, Oral test and Written test, with progress bars and "next: L3" where progress is tracked. The textbook lesson grid follows, and the page ends with buttons for Install app and the AI voice cast. The home header now says "華語 Study" (the app's Home Screen name) instead of the textbook's title.

### 1.2 No "next step" inside a textbook lesson (Done)
- Screen: `after/i_dlg_bottom.png`, `after/l1_notes.png`, `after/i_quizdone.png`
- Problem: after the dialogue, nothing pointed the learner to the words, grammar or quiz, and after the quiz nothing pointed to the next lesson.
- Fix: a **Next step** button now ends each tab in the order hear → words → grammar → notes → "Check yourself: Quiz". The quiz result screen adds **Next lesson: …**.

### 1.3 Sidebar order did not match how a beginner learns (Done)
- Screen: `before/sidebar.png` → `after/sidebar.png`
- Fix: the order is now Home (with "Continue · all tracks"), Install, **Zhuyin**, **Textbook** (with its own heading), Daily life, then the oral and written tests. The drawer header reads "華語 Study". Tapping the dimmed backdrop now closes the drawer; before, you could only close it by picking an item. `aria-expanded` is kept in sync.

### 1.4 Quiz and drill feedback disappeared too fast (Done)
- Screen: `after/i_quiz_wrong.png`
- Problem: wrong answers moved on after 0.9 s, which is too short to read the correct answer, and reading it is where the learning happens.
- Fix: correct answers still move on after 0.9 s; wrong answers now stay on screen for 2 s. This applies to the textbook quiz and the Zhuyin drill.

### 1.5 Progress across tracks (Later)
- Daily life lessons and the teacher lessons do not record progress, and the exam apps keep their own progress inside the iframe. A "today" goal or streak and a "teacher lesson finished" mark would need new progress fields. Owner's decision.

## 2. Lesson header and audio ergonomics

### 2.1 Header stacked about 8 controls before the first Chinese line (Done)
- Screen: `before/l1_dialogue.png` → `after/l1_dialogue.png`, `after/i_audio_open.png`
- Problem: Test voice, Speed, Voice, Stop, Cast, Teacher lesson and the status line wrapped onto four rows. The first dialogue line started about 490 px down the screen.
- Fix: `audioToolbar()` now shows a single row with **🧑‍🏫 Teacher lesson**, **■ Stop** (desktop only, because phones have Stop in the bottom bar) and **⚙ Audio · Practice**. The last one is a disclosure that holds Speed, Voice, Test voice, Cast and the recordings note. It shows the current speed, and stays open across re-renders while you change things. The status line is now empty until something plays, then shows "Playing 2/6 · …" on one line. On phones the first line now starts at about 350 px with the title, tabs and part buttons still visible.

### 2.2 "Play full dialogue" and Stop scrolled away (Done)
- Screen: `after/l1_dialogue.png`, `after/i_playing.png`
- Fix: Play full dialogue and Stop moved into a play bar that sticks to the bottom of the lesson area, where a thumb can reach it, at every screen size. The line being read is now scrolled into view (`scroll-margin` keeps it clear of the play bar). This also applies to Daily life role-play lines. `prefers-reduced-motion` turns off the smooth scrolling.

### 2.3 No global navigation within thumb reach (Done)
- Screen: every `after/*.png` at 390 and 360
- Fix: a phone-only bottom bar with **Home · Lessons · Teacher · Stop**. Teacher opens the current lesson's teacher lesson; on the exam screens it opens the lesson picked in the header, and it is greyed out on Home. Stop turns red and pulses while audio plays, so "how do I stop this?" always has an answer. The top bar is now "☰ Lessons" plus the name of the current screen, for example "Lesson 1 · 您貴姓？".

### 2.4 Teacher lesson player (Done)
- Screen: `before/teacher_lesson.png` → `after/teacher_lesson.png`, `after/i_teacher_scrolled.png`, `after/teacher_words.png`
- Problem: it was a centred modal, and Play, Stop, the Pinyin/Zhuyin toggles and the Lesson/Words tabs all scrolled away within a long script.
- Fix: on phones it is a full-screen sheet. A sticky top area holds the lesson title, Close, a wide Play whole lesson button, Stop, the Pinyin/Zhuyin toggles, the status and the **Lesson / Words** tabs. The intro text moved under the tabs. The part being spoken scrolls into view below the sticky area (`scroll-margin-top`).

### 2.5 Tap targets (Done)
- Audio buttons are now at least 44×44 on phones (34 before), tabs 44 high, show and part toggles 40, quiz options 52, buttons 44. The `i_measure` check found no visible control under 40 px on the dialogue screen.

### 2.6 iOS zoom on the selects (Done)
- The Speed, Voice and exam teacher-lesson selects were 12 px, so iOS Safari zoomed in when you tapped them. They are now 16 px on phones.

## 3. Reading Chinese on a phone

### 3.1 Dialogue text was small and squeezed by the speaker column (Done)
- Screen: `before/l1_dialogue.png` → `after/l1_dialogue.png`
- Fix: on phones the speaker name now sits above the line, so the Chinese gets the full width. Chinese went from 17 to 22 px, pinyin from 13 to 14 px and English from 13 to 14 px. English used to be `#888` on white (3.5:1, below AA) and now uses `--muted` (4.6:1). Dialogue Chinese now has `lang="zh-TW"` and English `lang="en"`. The show/hide toggles (Characters / Pinyin / English) now have `aria-pressed` and say they are for testing yourself.

### 3.2 Ruby readings in teacher lessons and Daily life (Done)
- Characters went from 17 to 19 px and pinyin from 11 to 12 px on phones; Daily life characters are 21 px. The Pinyin and Zhuyin checkboxes are bigger and easier to tap.

### 3.3 Zhuyin header (Done)
- The "注音符號 · Zhuyin" eyebrow was 18 px and competed with the title. It now matches the other tracks.

### 3.4 Textbook dialogue has pinyin only, no zhuyin per character (Later)
- The teacher and Daily life screens show per-character pinyin and zhuyin, but the textbook dialogue shows a pinyin line only. Bringing the readings in line would need reading data for the textbook dialogue lines. That is content, so this is left to the owner or the language tutor.

## 4. Mobile layout

### 4.1 Exam iframes were cut off at the bottom (Done, real bug)
- Screen: `before/oral.png`, `before/written.png` → `after/oral.png`, `after/written.png`
- Problem: the frame height was `100vh - 153px`, but on a phone the header is about 245 px and `.main` hides overflow. About 150 px at the bottom of the oral and written apps, including their last buttons, could not be reached.
- Fix: the exam body is now a flex column and the iframe fills exactly the space that is left, at every size. On phones the exam title block is hidden, because the top bar already names the test. The teacher-lesson picker fits on one row.

### 4.2 Safe areas and dynamic viewport (Done)
- Added `viewport-fit=cover`. The top bar, bottom bar, drawer and dialogs pad for `env(safe-area-inset-*)`. The app height uses `100dvh` where available, minus the top and bottom bars, falling back to `100vh`.

### 4.3 Horizontal scrolling (Checked)
- `scrollWidth` equals the viewport at 390 and 360 on the lesson screen. The tab row still scrolls sideways at 360 ("Quiz" sits at the edge), which is expected.

### 4.4 Oral exam app: "Study lesson" select overflows to the right (Later)
- Screen: `after/oral.png`
- This is inside the embedded oral-exam bundle (base64 `oralExamBundle`). Fixing it means editing that bundled app, so it is left for a separate pass on the exam bundles. The same goes for the written app's tab row, which scrolls but does not show that it can.

## 5. Clarity and calm

### 5.1 Duplicate teacher buttons on Daily life (Done)
- Screen: `before/daily_d1.png` → `after/daily_d1.png`
- The Daily life header no longer repeats "Teacher lesson" next to the page's own **Start the teacher lesson** button, which is now full width on phones. The Pinyin and Zhuyin checkboxes sit on one row under it.

### 5.2 Emoji density (Later)
- Section titles and buttons use many emoji (👂 💬 🎭 📚 🧑‍🏫 🎤 📖 📲). They help scanning, but together they get noisy. A pass to cut them to one per section is the owner's taste call.

### 5.3 Install panel (Kept, small fixes)
- Screen: `after/install.png`. The content is clear. It now respects the safe areas, and Install is also on the home screen. Getting iOS to show its install hint automatically is not possible; the steps stay manual.

## 6. Accessibility
- Done: focus rings on the new controls (continue card, track cards, home lesson cards, bottom bar, tabs, quiz options, settings summary); home lesson cards can be reached by keyboard (`role=button`, Enter/Space); `aria-pressed` on the show toggles; `aria-label` on the bottom-bar Stop; `prefers-reduced-motion` respected for the drawer backdrop, the pulsing Stop and the scroll-to-line.
- Later: the page's `lang` is `zh-TW`, but most UI text is English. Ideally the UI chrome would be marked `lang="en"` everywhere, which is a broad markup pass.

---

## Not checked
- Real iOS Safari in standalone mode: how `safe-area-inset-top` behaves with `apple-mobile-web-app-status-bar-style=default` (headless Chrome reports 0). If a gap shows above the top bar on a notched iPhone, drop `env(safe-area-inset-top)` from `--topbar-h`.
- Audio playback itself. The playing state, the line highlight and the red Stop were captured from MP3 playback in headless Chrome, not on a phone.
- The exam apps inside the iframes were only looked at, not changed.
