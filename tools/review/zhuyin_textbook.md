# Teacher review: Zhuyin course (z1–z7) and PAVC Book 1 (L1–L12)

Only real problems are listed, most important first. Chunk numbers start at 0, as in `narrations.js`.

## 1. z6 chunk 1: tone keys are wrong (factual error, also in index.html)

On the standard Taiwan Zhuyin keyboard (大千 layout, the Windows "Microsoft Bopomofo" default), the tone keys are **6 = ˊ (2nd), 3 = ˇ (3rd), 4 = ˋ (4th), 7 = ˙ (neutral)**, and the space bar gives the 1st tone. 你好 is typed `su3cl3`. The script swaps them, so a learner who follows it will type the wrong tones.

Current:
> The tones are on the number row. Three is the second tone, four is the third tone, six is the fourth tone, and seven is the neutral tone. For the first tone, just press the space bar. Let's type hello. {你好} The n symbol is the S key, ee is the U key, and the third tone is four. Then h is the C key, ow is the L key, and four again. So: S, U, four, C, L, four.

Replacement:
> The tones are on the number row. Six is the second tone, three is the third tone, four is the fourth tone, and seven is the neutral tone. For the first tone, just press the space bar. Let's type hello. {你好} The n symbol is the S key, ee is the U key, and the third tone is three. Then h is the C key, ow is the L key, and three again. So: S, U, three, C, L, three.

The same error is in `index.html` (z6 lesson, around lines 1127–1145). Exact fixes:
- Note: `Tone keys: 1=1st tone, 3=2nd tone (ˊ), 4=3rd tone (ˇ), 6=4th tone (ˋ), 7=5th/neutral. The 1st tone is often entered with Space.` → `Tone keys: 6 = 2nd tone (ˊ), 3 = 3rd tone (ˇ), 4 = 4th tone (ˋ), 7 = neutral tone (˙). The 1st tone is entered with Space.`
- List (twice): `ˇ (3rd tone) = 4 key → press Enter → 你 appears` → `ˇ (3rd tone) = 3 key → 你 appears`; same for 好.
- Practice words (all but 是 are wrong):
  - 你好 `s u 4 · c l 4` → `s u 3 · c l 3`
  - 謝謝 `v j 6 · v j 6` → `v u , 4 · v u , 4` (ㄒ v, ㄧ u, ㄝ comma, ˋ 4)
  - 台灣 `w u j 3 · j 0 1` → `w 9 6 · j 0 space` (ㄊ w, ㄞ 9, ˊ 6; ㄨ j, ㄢ 0, 1st tone = space)
  - 我 `a e 4` → `j i 3` (ㄨ j, ㄛ i, ˇ 3)
  - 是 `g 4`: correct.

## 2. Single characters the zh-TW voice may read with the wrong sound

Characters with more than one reading are risky on their own because the voice has no context. Listen to these after re-recording. If they come out wrong, use the replacement.

- L7 chunk 2, `To teach. {教} [repeat]`: on its own 教 is often read jiào (teaching, religion). The verb is jiāo. Replacement: `To teach. {教我} [repeat]` (or keep {教} if it is read jiāo).
- L7 chunk 2, `Still. {還} [repeat]`: may be read huán (to return). Replacement: `Still. {還說得不好} [repeat]`.
- L7 chunk 3, `use the verb, then {得}, then the description`: on its own 得 is read dé (to obtain); here it is light de. Replacement: `use the verb, then {說得}, then the description` (說得 already has a reading override: shuō de).
- L4 chunk 3, `Kind, or type. {種} [repeat]`: may be read zhòng (to plant). Replacement: `Kind, or type. {哪種} [repeat]`.
- L6 chunk 0, `use {了} for a change of situation`: may be read liǎo. Replacement: `use {太舊了} for a change of situation` or, simpler, `use the word le for a change of situation`.
- z3 chunk 0, `Open your mouth wide for ah. {啊} [repeat]`: 啊 alone may come out as a light neutral a, which is fine for ㄚ but should sound open and steady. No change needed if it does.

## 3. z7 chunk 2: Zhuyin position in horizontal text

In Taiwan, Zhuyin normally sits to the right of each character in both vertical and horizontal text (school textbooks, children's books). Above-the-character layout exists but is less common.

Current:
> In print, Zhuyin sits to the right of each character in vertical text, or above it in horizontal text.

Replacement:
> In print, Zhuyin usually sits in a narrow column to the right of each character, in both vertical and horizontal text.

## 4. L9 chunk 1: the scene changes with no warning

The dialogue moves from bookstores near school to rooms upstairs and an elementary school nearby, with no sign of a new setting. A learner will think the rooms are in the bookstore.

Current:
> {樓上有幾個房間？} [repeat] How many rooms are upstairs?

Replacement:
> Now someone is looking at a house to rent. {樓上有幾個房間？} [repeat] How many rooms are upstairs?

## 5. L4 chunk 3: four measure words share one [repeat]

Only the last word ({個}) gets a pause, so the learner cannot repeat 枝, 本 and 位.

Current:
> And measure words. For pens, {枝}. For books, {本}. For people, politely, {位}. And the general one, {個}. [repeat]

Replacement:
> And measure words. For pens, {枝} [repeat] For books, {本} [repeat] For people, politely, {位} [repeat] And the general one, {個}. [repeat]

## 6. L4 chunks 1–2: the prices need a word of context

毛 and 分 are textbook money. Taiwan has had no coin smaller than NT$1 for decades, so a 74-cent pen confuses learners preparing to live in Taiwan.

Current (end of chunk 2):
> On price tags you'll also see {元}.

Replacement:
> On price tags you'll also see {元}. Today in Taiwan the smallest coin is one dollar, so you'll mostly hear {塊}, and {毛} and {分} only in older texts like this one.

## 7. L7 chunk 1: 法國語 is unusual Chinese

Everyday Taiwan Mandarin says 法文 or 法語 (or 法國話), not 法國語. The script follows the app's textbook data, so change both together if you change it.

Current:
> {我也想學一點兒法國語，你可以教我嗎？} … {現在我的法國語還說得不好，不能教你。}

Replacement:
> {我也想學一點兒法文，你可以教我嗎？} … {現在我的法文還說得不好，不能教你。}

(The English translations stay the same.)

## 8. L1 chunk 2: name order in the English

The English gives Chinese order for a Western name, which sounds odd. PAVC glosses 王珍妮 as Jenny Wang.

Current:
> {我叫王珍妮。} [repeat] I'm Wang Jenny.

Replacement:
> {我叫王珍妮。} [repeat] I'm Jenny Wang.

## Readings checked

- Names: 李愛美 Lǐ Àiměi, 大衛 Dàwèi, 文生 Wénshēng, 王英英 Wáng Yīngyīng read correctly. 王珍妮 was drafted as zhēn nī and is now corrected to Zhēnní. 淑芳 does not appear in the narration (the L2 dialogue leaves out the line 淑芳，這是趙小姐。), so there is nothing to check.
- Main corrections in `tools/reading_overrides/zhuyin_textbook.json`: 不 and 一 tone changes (不見, 不太, 不要, 不看, 不錯, 不會; 一個, 一枝, 一塊, 一點, 一首, 一刻), 一月 back to yī yuè, erhua as `r` (一點兒, 一塊兒, 玩兒, 歌兒, 這兒), light 得 after verbs, 教 jiāo, 覺得 jué de, 相機 xiàng jī, 照片 zhào piàn, 誰 shéi, 名字 míng zi, kinship terms with a light second syllable, 法國 fà guó.
