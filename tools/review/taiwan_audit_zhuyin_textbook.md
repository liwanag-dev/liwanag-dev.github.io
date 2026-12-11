# Taiwan-Mandarin audit: zhuyin_textbook (z1–z7, L1–L12)

Second pass, focused only on Taiwan (MOE / everyday Taiwan 2026) vs mainland usage.
Build re-run after changes: `966 phrases, 70 word overrides, 26 phrase overrides, 793 words in 54 lessons`, no PROBLEM lines.

## (a) Changes made in my files

`tools/reading_overrides/zhuyin_textbook.json`
- Added word `便宜` = `pián yí` (was `pián yi`). Taiwan speech and PAVC say both syllables in full. Zhuyin is now ㄆㄧㄢˊ ㄧˊ.

`tools/lesson_words/zhuyin_textbook.json`
- L4 便宜: `py` changed to `pián yí`; note updated to match.
- L10 方便: note now says "unlike 便宜 pián yí".
- L1 哪國人: the note said "Also heard as něi guó rén", which presents a northern form as normal. It now says Taiwan uses nǎ and that něi is a northern variant heard in mainland media.
- L5 照片: the note said "Taiwan reads 片 as piàn here (mainland piān)". That is wrong: the mainland standard is also zhàopiàn, and piān only occurs in the erhua 照片兒. The note is now a character breakdown: 片 piàn, as in 影片.
- L9 宿舍: the note said "Taiwan reads 宿 as sù", which suggested a contrast that does not exist (the mainland also says sùshè). It is now a character breakdown.
- L5 妹妹: the note now also says that 姐姐 is written 姊姊 in Taiwan dictionaries and many textbooks.
- L11 一刻: the note now says that everyday Taiwan speech prefers 四點十五分.

## (b) Script and app changes needed (most important first)

1. **L7, chunk 1: 法國語 is not natural Taiwan Mandarin.** In Taiwan, people say 法文 (most common), 法語 or 法國話. To my knowledge, PAVC prints 法國話 in this dialogue. Please check this against the printed book. index.html has the same text (L7 dialogue), so change both or neither.
   - Current: `{我也想學一點兒法國語，你可以教我嗎？}` → Replacement: `{我也想學一點兒法國話，你可以教我嗎？}`
   - Current: `{現在我的法國語還說得不好，不能教你。}` → Replacement: `{現在我的法國話還說得不好，不能教你。}`
   - Follow-up: if you apply this, make the same replacement in the 5 `context` fields in `tools/lesson_words/zhuyin_textbook.json` that quote these two sentences (L7 words 可以, 教, 現在, 還, 能). Otherwise the build flags them. No reading override is needed (法國話 = fà guó huà via the existing 法國 word override).
2. **L9, chunk 1 or 3: 這兒 gets no Taiwan note.** L6 and L10 tell learners that Taiwan drops 兒. L9 does not, and 這兒 is the one erhua word that sounds most northern.
   - Current (end of chunk 3): `And to say something exists at a place, start with the place and use {有}. {學校附近有書店。} [repeat]`
   - Replacement: `And to say something exists at a place, start with the place and use {有}. {學校附近有書店。} [repeat] A Taiwan tip: the book says {這兒} for here, but in Taiwan people usually say {這裡} [repeat]`
3. **L8, chunk 3: 歌兒 gets no Taiwan note.** The note appears only in the lesson words.
   - Current: `In Chinese: {她唱的歌兒} [repeat]`
   - Replacement: `In Chinese: {她唱的歌兒} [repeat] In Taiwan people usually drop the er and just say {歌}.`
4. **L11, chunk 3: 一刻 is taught with no note on Taiwan usage.** It is bookish in Taiwan, where people normally say 十五分.
   - Current: `{四點一刻} [repeat] Four fifteen.`
   - Replacement: `{四點一刻} [repeat] Four fifteen. In everyday Taiwan speech you'll more often hear {四點十五分} [repeat]`
5. (Optional, low priority) **L5, chunk 2: older sister.** The narration and index.html use 姐姐. The MOE dictionary's main form, and the form many Taiwan textbooks print, is 姊姊 (same reading, jiě jie). Both are correct in Taiwan, so nothing has to change. If you want to match the MOE: `Older sister. {姐姐} [repeat]` → `Older sister. {姊姊} [repeat]`. If you do, add a `姊姊: "jiě jie"` word override and change the L5 note.

All the new phrases above (這裡, 歌, 四點十五分, 姊姊) read correctly with the default pinyin, except 姊姊 as noted.

## (c) Checked and confirmed Taiwan-correct

- **Readings (all 421 phrases for z1–L12 in readings_review.md):**
  - Taiwan forms are already in place: 誰 shéi, 法國 fà guó, 喜歡 xǐ huān, 學生 xué shēng, 先生 xiān shēng, 時候 shí hòu, 衣服 yī fú, 朋友 péng yǒu, 照片 zhào piàn, 多少 duō shǎo, 因為 yīn wèi, 打扮 dǎ bàn, 漂亮 piào liàng, 地方 dì fāng, 謝謝 xiè xiè.
  - Neutral tones are kept only on the expected words: 嗎/呢/吧/的/了/們, 什麼, kinship reduplications, 太太, 名字, 覺得, 意思, and -子 suffixes.
  - 不 and 一 tone changes are written as spoken.
  - Erhua is written as a separate r.
  - 法文 is left as fǎ wén. That is the common Taiwan pronunciation; the main brief asks only for 法國 to be fà.
- **Characters:** no non-Big5 or simplified characters, and no 裏/着/綫/爲/衆/喫/羣/牀 in the narration or lesson words. 裡, 為, 念 and 枝 (not 支) for pens are used. 臺 and 台 are both explained correctly. 照像機 is the PAVC spelling, and the narration already adds the modern 相機.
- **Vocabulary:** no mainland-only words (出租車, 視頻, 信息, 地鐵 and the like). The lesson words use 坐捷運 and 念書. 小姐 as the way to address a shop assistant, 或是 for "or" in statements, and 鐘頭/小時 as both common in Taiwan are all accurate. The L4 note that 毛/分 are obsolete and the NT$1 coin is the smallest is correct.
- **Erhua:** L6 (一點兒→一點) and L10 (一塊兒→一起, 玩兒→玩) already tell learners that Taiwan drops it, and so do the lesson words for 歌兒, 唱歌兒, 這兒, 玩兒 and 一塊兒.
- **Zhuyin and keyboard (z1–z7):**
  - 16 finals and 21 initials.
  - Tone marks after the symbols, with the neutral-tone dot in front (on top).
  - Zhuyin printed to the right of each character.
  - 大千 key positions: ㄅ1, ㄆQ, ㄇA, ㄈZ, ㄋS, ㄧU, ㄏC, ㄠL, ㄒV, ㄝ comma, ㄊW, ㄞ9, ㄨJ, ㄢ0, ㄛI, ㄕG. Tone keys: 6 for ˊ, 3 for ˇ, 4 for ˋ, 7 for ˙, space for first tone.
  - Windows name: "Microsoft Bopomofo".
  - All of these are correct.
  - Zhuyin is derived from the corrected pinyin by the build. For example, 便宜 now shows ㄆㄧㄢˊ ㄧˊ.

## Summary

There was one reading change (便宜 pián yí) and 7 lesson-word note fixes. Two of those notes made false Taiwan/mainland contrasts (照片, 宿舍) and one presented northern něi as normal. There are 4 script suggestions: 法國語→法國話 (most important; please check against the book), plus Taiwan tips for 這兒, 歌兒 and 一刻. 姊姊 is an optional fifth. Everything else in z1–L12 is already Taiwan standard.
