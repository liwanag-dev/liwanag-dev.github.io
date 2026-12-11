# Review: oral group (O1–O12)

Checked every narrated phrase of O1–O12 in `readings_review.md` against Taiwan (MOE) readings, and every answer against the official 237-question bank (Nov 2025). All official answers in the scripts match the bank. The hotlines are written correctly as digit strings (一一三, 一九九零, 一九五零…) and read yī / líng. The problems below are listed with the most important first.

## 1. Personal interview questions are never heard in Chinese (O12 chunk 3)

In the oral test the examiner speaks the question. For Q231 and Q233 the script gives only the English, so the learner practises an answer to a question they have never heard. These are the hardest ones to recognise because no keyword gives them away.

- Current: `Where are you from, and why did you come to Taiwan? For example: {我來自菲律賓，因為工作來臺灣。} [repeat]`
- Replace: `Where are you from, and why did you come to Taiwan? {你是從哪個國家來到臺灣的？為什麼會來臺灣呢？} For example: {我來自菲律賓，因為工作來臺灣。} [repeat]`

- Current: `What do you do in your free time? For example: {我平常喜歡散步、爬山和打球。} [repeat]`
- Replace: `What do you do in your free time? {你平常都作哪些休閒活動？} For example: {我平常喜歡散步、爬山和打球。} [repeat]`

## 2. Other short official questions are answered without being heard

The same problem as #1. Long questions can stay in English, but these official questions are short enough for a beginner to hear and recognise. Add the Chinese question before the answer (the text is exactly as in the bank):

- O12 chunk 2. Current: `Taiwan's currency? {新臺幣} [repeat] The anti-fraud hotline? One, six, five. {一六五} [repeat] Can you bring meat products into Taiwan? {不可以} [repeat]`
  Replace: `Taiwan's currency? {在臺灣所使用的貨幣叫什麼？} {新臺幣} [repeat] The anti-fraud hotline? {防詐騙的電話是幾號？} One, six, five. {一六五} [repeat] Can you bring meat products into Taiwan? {入境時，可不可以攜帶肉類產品回國？} {不可以} [repeat]`
- O11 chunk 2. Current: `What's the consumer protection hotline? One, nine, five, zero. {一九五零} [repeat]`
  Replace: `What's the consumer protection hotline? {消費者保護專線電話是幾號？} One, nine, five, zero. {一九五零} [repeat]`
- O8 chunk 2. Current: `Should you bring your health insurance card when you see a doctor? {是} [repeat]`
  Replace: `Should you bring your health insurance card when you see a doctor? {到醫療院所看病的時候，是不是記得要帶健保卡？} {是} [repeat]`
- O7 chunk 1. Current: `If you already have Labor Insurance, can you join the National Pension at the same time? {不可以} [repeat]`
  Replace: `If you already have Labor Insurance, can you join the National Pension at the same time? {如果已參加勞工保險是否可以同時參加國民年金？} {不可以} [repeat]`
- O6 chunk 2. Current: `Do foreigners need one ID or two to open a bank account? {雙證件} [repeat]`
  Replace: `Do foreigners need one ID or two to open a bank account? {外國人到國內銀行開設存款帳戶，須持雙證件或單證件？} {雙證件} [repeat]`
- O10 chunk 3. Current: `Clearing standing water outdoors prevents which disease? {登革熱} [repeat]`
  Replace: `Clearing standing water outdoors prevents which disease? {清除室外的積水容器，可以防治傳染何種疾病？} {登革熱} [repeat]`

(After adding these, re-run the build and check the new lines in `readings_review.md`. The draft should already be right for them; 參加 and 健保卡 are covered.)

## 3. 那個 in O3 chunk 2 will be read nà

- Current: `{遺失外僑居留證或永久居留證，應向那個機關申請補發？}`
- The bank prints 那個, but the meaning is "which" (哪個 nǎ). The zh-TW voice will almost certainly say nà gè ("that agency"), which confuses a learner who has just learnt 哪個 = which. I set the displayed reading to nǎ gè (MOE lists 那 ㄋㄚˇ as a variant of 哪), but the audio needs a script change:
- Replace: `{遺失外僑居留證或永久居留證，應向哪個機關申請補發？}` (and move the reading override to the new phrase).

## 4. O12 chunk 3: 先生 is not explained

The sample family answer starts with 先生, which here means "husband". Beginners know 先生 as "Mr.", and male learners will repeat that they have a husband.

- Current: `Introduce your family. {請介紹你的家人？} For example: {我的家人有先生、爸爸、媽媽和兄弟姊妹。} [repeat]`
- Replace: `Introduce your family. {請介紹你的家人？} For example: {我的家人有先生、爸爸、媽媽和兄弟姊妹。} [repeat] Here {先生} means husband. If you have a wife, say {太太}.`

## 5. O5 chunk 2: "divorces" is too broad

Q84 lists 死亡、判決離婚、調解離婚、認領、收養、監護: only court-ordered and mediated divorces have the 30-day deadline. (A divorce by mutual agreement takes effect only when it is registered.)

- Current: `Deaths, divorces, adoptions and similar changes must also be registered within thirty days.`
- Replace: `Deaths, court-ordered or mediated divorces, adoptions, guardianship and similar changes must also be registered within thirty days.`

## 6. O10: the lesson promises airplanes but teaches no airplane question

The title is "Transport, airplanes & environment", and chunk 0 teaches 飛機 and 安全帶, but no question uses them. The bank has several short airplane questions (Q176–Q181, all 不可以 or 是). Suggest adding at the end of chunk 2:

- Current end of O10 chunk 2: `After drinking, can you drive home slowly? {飲酒後，是否可以慢慢的開車回家？} {不可以} [repeat]`
- Replace: `After drinking, can you drive home slowly? {飲酒後，是否可以慢慢的開車回家？} {不可以} [repeat] On a domestic flight, can you use your mobile phone in the air? {搭乘我國國內線飛機，於飛行途中是否可以使用行動電話？} {不可以} [repeat]`

## 7. Arabic numerals inside the Chinese phrases have no pinyin or zhuyin

`{想在我國境內居留超過180天以上…}` (O3 chunk 1), `{…必須在15天以內…}` (O3 chunk 2), and `{未滿36歲歸化我國國籍的男子…}` (O7 chunk 1) are read correctly by the voice. But the reading display skips digits, so the learner sees no reading for the number, which is the part they must catch. The bank prints digits, so this only affects the display. If you want them shown, replace the digits with characters:
- `180` → `一百八十` (yì bǎi bā shí), `15` → `十五`, `36` → `三十六`.
If you change them, the phrase overrides for the 180 and 15 sentences in `reading_overrides/oral.json` must be updated to match (add `yì bǎi bā shí` and `shí wǔ` in the digits' place).

## 8. O8 chunk 2: English cue for Q138 drops "continuous"

- Current: `A foreigner with a residence permit and no job must join National Health Insurance after how long in Taiwan? {六個月起} [repeat]`
- Replace: `A foreigner with a residence permit and no job must join National Health Insurance after how long of continuous residence in Taiwan? {六個月起} [repeat]`

## Readings fixed in `reading_overrides/oral.json` (no script change needed)

- 一 tone changes: 選一次 yí cì, 哪一種 yì zhǒng, 哪一國 yì guó, 哪一個 yí gè, 一個月內 yí gè, 一千兩百元 yì qiān. Digit strings (一一三, 一九九零…) stay yī.
- 不會 bú huì (才不會受罰, 我不會開車).
- 為 = wéi in 成為, 代為, 幾歲為成年, 規費為; 為何 stays wèi hé.
- Taiwan readings: 期 qí (效期, 延期, 到期, 期間), 所得 suǒ dé, 垃圾 lè sè, 危險 wéi xiǎn, 姊妹 jiě mèi, 和 hàn (in the three "and" phrases), 男子 nán zǐ.
- Draft errors: 銀行 yín háng (was xíng), 划龍舟 huá (was huà), 最長的山脈 cháng (was zhǎng), 那個 nǎ gè (see #3), 爸爸 bà ba / 媽媽 mā ma (neutral second syllable).
