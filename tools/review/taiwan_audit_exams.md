# Taiwan-Mandarin audit: exam lessons O1–O12, W1–W14 (second pass)

Scope: every `{中文}` phrase of O1–O12 and W1–W14 in `tools/readings_review.md`, every entry in `tools/lesson_words/oral.json` and `written.json`, and the English narration of all exam chunks. Wording from the official question bank was left as it is. Build: `python -X utf8 tools/build_readings.py` gives 0 PROBLEM lines.

## (a) What I changed

### Reading overrides (`tools/reading_overrides/oral.json`, `written.json`, under `words`)
| word | was (pypinyin, mainland) | now (MOE / Taiwan) | affects |
|---|---|---|---|
| 綜合 | zōng hé | **zòng hé** (ㄗㄨㄥˋ) | O6 chunks 2–3 (綜合所得稅 and both long questions), W6 chunk 2 |
| 攜帶 | xié dài | **xī dài** (ㄒㄧ) | O12 chunk 2 (入境時，可不可以攜帶肉類產品回國？) |

### Lesson words
- O6 and W6 綜合所得稅: py changed from `zōng hé suǒ dé shuì` to `zòng hé suǒ dé shuì`. Each note now says that Taiwan reads 綜 as zòng.
- W10 會不會: py changed from `huì bù huì` to `huì bú huì`, because 不 is read bú before fourth-tone 會. This now matches the phrase reading.
- W9 契約: the note said "in Taiwan 約 is yuē", which is true everywhere and so tells the learner nothing. It now gives a real Taiwan point: daily speech says 合約, and 合同 sounds mainland.
- W14 十八歲: the note said under-18s cannot buy cigarettes. Since the 2023 amendment of the Tobacco Hazards Prevention Act (菸害防制法), Taiwan's smoking age is 20. The note now says the bank's answer is 18 but the real-life smoking age is 20. The test answer stays 18.
- W10 微型電動二輪車: the note now says this is the low-speed e-bike class, not an electric scooter such as Gogoro (which counts legally as a 機車).
- O7 婦幼: the note now says the bank calls 113 the 婦幼保護專線, but its current official name is 113保護專線 and it also covers elder abuse.

## (b) Script changes needed (narrations.js), most important first

1. **W10, chunk 1.** In Taiwan, "electric scooter" means an e-scooter such as Gogoro, which is a 機車, not a 微型電動二輪車. A Gogoro rider would misunderstand this line.
   - Current: `Which vehicles need compulsory liability insurance? Small electric scooters, motorcycles and cars.`
   - Replace: `Which vehicles need compulsory liability insurance? Micro e-bikes, motorcycles and scooters, and cars.`
2. **W10, chunk 2.** This is the same problem. Bank Q197 asks about 微型電動二輪車.
   - Current: `Can you ride an electric scooter after drinking?`
   - Replace: `Can you ride a micro e-bike after drinking?`
3. **W8, chunk 2.** Bank Q164's answer 不可以 is still correct, but the English suggests 18 is the age for cigarettes. In 2026 the legal smoking age is 20.
   - Current: `Can people under eighteen buy cigarettes or alcohol? {不可以} [repeat]`
   - Replace: `Can people under eighteen buy cigarettes or alcohol? {不可以} [repeat] The test says eighteen, but in real life Taiwan now sets the smoking age at twenty.`
4. **O7, chunk 3** (low priority, factual update; the Chinese stays as the bank's wording).
   - Current: `Which hotline helps abused children and victims of domestic violence? One, one, three: the women and children protection line.`
   - Replace: `Which hotline helps abused children and victims of domestic violence? One, one, three: the protection hotline, called the women and children protection line in the test.`

Listening checks, with no text change needed: after re-recording, check that the zh-TW voice says 綜合 as zòng in O6 chunks 2–3 and W6 chunk 2, and 攜帶 as xī in O12 chunk 2. If the voice says zōng or xié, the audio is still acceptable, because many Taiwan speakers use those readings. The displayed reading follows the MOE dictionary. Similarly, 和 is shown as hàn (project convention) in O2 chunk 2 and O12 chunk 3, but the voice will probably say hé. Both are heard in Taiwan, so this needs no change.

## (c) Confirmed Taiwan-correct

- **期 qí everywhere:** 期間, 效期, 到期, 延期, 居留期間, 颱風期間.
- **Other MOE readings:** 危險 wéi xiǎn, 微型 wéi xíng, 研究 yán jiù, 垃圾 lè sè (including 垃圾類), 誰 shéi, 所得 suǒ dé, 雙重 shuāng chóng, 接種 jiē zhòng, 銀行 yín háng, 行政 xíng zhèng, 駐外館處 guǎn chù, 移民署/健康保險署 shǔ, 國籍/戶籍 jí, 帳戶 zhàng hù, 罰鍰 fá huán, 駕駛 jià shǐ, 號誌 hào zhì, 身分證 shēn fèn zhèng, 謄本 téng běn, 雇主/僱用 gù, 契約 qì yuē, 檢疫 jiǎn yì, 疫苗 yì miáo, 傢俱 jiā jù, 寵物 chǒng wù, 划龍舟 huá, 遺失/遺產 yí, 代為/成為/為成年 wéi, 為何/為了/為什麼 wèi.
- **Neutral tones:** neutral only where Taiwan has them (太太, 媽媽, 爸爸, 粽子, 柚子, 兒子, 什麼, 嗎/呢/的, 記得 jì de). Full tones are kept in 先生 xiān shēng, 時候 shí hòu, 喜歡 xǐ huān, 姊妹 jiě mèi.
- **一/不 tone changes:** 一次, 一個, 一定, 哪一項, 哪一類 yí; 一千 yì; 不是, 不會, 會不會 bú; 不可以, 不需要 bù. Ordinal/date 一 stays yī (五月一日, 三十一日, 統一).
- **Hotlines:** 一一零, 一一九, 一一二, 一一三, 一六五, 一九五五, 一九五零, 一九九零 and 一九九六 are all written in characters and read digit by digit, with 一 = yī (never yāo) and 零 = líng. The English says "one, one, zero" and so on.
- **Characters:** Taiwan forms throughout (臺 in 新臺幣/來臺/在臺, 為, 著, 線, 裡, 颱, 姊, 身分). No simplified or non-Taiwan variants are in the exam chunks or lesson words. The only 台 and 身份 strings are in notes that explain the contrast. 作哪些 (O12) and 讓他自生自滅 (W14) are the bank's own wording, so they are left as they are.
- **Agency and term English:** these all match the official Taiwan English names: National Immigration Agency, household registration office (戶政事務所, not 戶口), land office, Ministry of the Interior, Bureau of Labor Insurance, National Health Insurance Administration, Council of Indigenous Peoples, consumer protection officer, district/township office (公所), ARC/residence card, settlement certificate, uniform invoice. 機車 is correctly glossed as scooter/motorcycle, and 健保卡 is the NHI card.
- **Facts checked against the bank:** NT$1,200 certificate fee, 30/60-day registration deadlines, 1996 MOI hotline, ID at 14, licence at 18, NT$500 helmet fine, filing tax May 1–31, pension contribution 6%, and the age bands 25–65 and 6–15.
