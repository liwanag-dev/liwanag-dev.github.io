# Written-test scripts (W1–W14): teacher review

I checked every fact in the scripts against the official 256-question bank (Nov 2025). Every narrated answer matches the official answer. The items below are places where a learner could be confused, or where the Taiwan voice may misread a character. They are listed with the most important first.

## 1. W1 chunk 3: voting age 20 vs. adult age 18 (likely confusion)
W2 teaches that the Civil Code adult age is 18 (Q27). W1 asks the voting age without saying it comes from the Constitution, so a learner may think one of the two answers is wrong. Q19 asks 中華民國憲法規定國民年滿幾歲就具有選舉權, and the answer is 20.
- Current: `At what age can citizens vote? {二十歲} [repeat]`
- Replace: `Under the Constitution, at what age do citizens get the right to vote? {二十歲} [repeat] Don't mix this up with the civil-law adult age of eighteen in Lesson Two.`

## 2. W11 chunk 2: earthquake phrase has no English meaning
This is the only answer phrase in the course that is never translated.
- Current: `Indoors during an earthquake: {趴下、掩護、穩住} [repeat]`
- Replace: `Indoors during an earthquake: drop, cover and hold on. {趴下、掩護、穩住} [repeat]`

## 3. W3 chunk 3: the extension deadline is unclear
Q51 asks how long before the card expires you should extend it. "When should you extend it? Within three months" could be read as three months after arrival.
- Current: `When should you extend it? {三個月內} [repeat]`
- Replace: `When should you extend it? Within three months before it expires. {三個月內} [repeat]`

## 4. W8 chunk 2: "after six months" needs "of continuous residence"
Q153 counts from 在臺連續居留滿 (continuous residence in Taiwan), not from arrival or from losing a job.
- Current: `An unemployed foreign resident joins health insurance after: {六個月起} [repeat]`
- Replace: `An unemployed foreign resident joins health insurance after this much continuous residence: {六個月起} [repeat]`

## 5. Characters the zh-TW voice may misread (listen to the recordings)
These phrases contain characters with more than one reading. The display readings are now correct. Please listen to each recording, and if the voice says the wrong reading, add an SSML phoneme or re-record that phrase. Keep the official wording, because learners must recognise it on the test.
- W4 chunk 3 `{當事人原屬國承認雙重國籍者}`: 重 must be **chóng** (double), not zhòng.
- W8 chunk 2 `{全國各地衛生所或預防接種合約醫院診所}`: 種 in 接種 must be **zhòng**, not zhǒng.
- W6 chunk 2 and O6 `{綜合所得稅}`, W6 chunk 0 `{所得稅}`: 得 must be **dé**, not a neutral de.
- W1 chunk 3 `{紅地，左上角青天白日}`: 地 must be **dì** (field), not the particle de.
- W10 chunk 1 `{微型電動二輪車、機車及汽車}`: Taiwan reads 微 as **wéi**. Either reading is acceptable in the audio, but the display now shows wéi.

## 6. W1 chunk 0: the question-word list leaves out 哪一個, which the workbook names
This is minor. The workbook's W1 focus says 誰 asks WHO and 哪一個 asks WHICH, and the bank uses both 哪一項 and 哪一個 (for example Q12 以下哪一個是地方的立法機關). The script teaches only 哪一項. No change is required, because W12 teaches 哪一個. Optionally, after `Which one. {哪一項} [repeat]`, add `Also written {哪一個} [repeat]`.

## Readings fixed in `reading_overrides/written.json` (no script change needed)
- 誰 shéi (Taiwan), 研究 yán jiù, 延期 yán qí, 期間 qí jiān, 所得 suǒ dé, 雙重 shuāng chóng, 接種 jiē zhòng, 微型 wéi xíng.
- 一 tone changes: 哪一項 / 哪一項不是 / 哪一類 / 哪一個 / 一個月內 / 一次 → yí; 一千兩百元 and 一千元以下 → yì.
- Hotline digit strings (一一三, 一一九, 一六五, 一九九六, 一九九零, 一九五五) keep yī for every 一 and líng for 零, as Taiwan reads phone numbers. I made no change to these.
