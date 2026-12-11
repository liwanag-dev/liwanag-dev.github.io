# Daily Life lessons D1–D9: teacher review

Chunk indices start at 0, as in `narrations.js`. Field names `hear`, `say` and `dialogue` refer to the lesson's phrase lists, using 0-based item indices. Most important first.

## 1. D5 chunk 3 and dialogue 4: the instruction contradicts itself
"Turn right ahead" and "stop here" in one breath doesn't make sense: the driver can't turn right up ahead and also stop where you are now. A driver would be confused.
- Chunk 3, current: `{前面右轉，在這裡停就好。}`
  Replacement: `{前面右轉，轉過去停就好。}`
- Dialogue 4, current: `['you', '前面右轉，在這裡停就好。', 'Turn right ahead, you can stop here.']`
  Replacement: `['you', '前面右轉，轉過去停就好。', 'Turn right up ahead and stop just after the turn.']`

## 2. D4 say 2 and chunk 0: 這班車往淡水嗎 is ungrammatical
Here 往 is a preposition, so it can't be the main verb of a yes/no question. A local would say 是往淡水嗎 or 有到淡水嗎.
- Chunk 0, current: `{請問這班車往淡水嗎？}`
  Replacement: `{請問這班車是往淡水嗎？}`
- Say 2, current: `['請問這班車往淡水嗎？', 'Is this train going towards Tamsui?']`
  Replacement: `['請問這班車是往淡水嗎？', 'Is this train going towards Tamsui?']`

## 3. D3 chunk 0: tapping rules are out of date for Taipei
On Taipei and New Taipei city buses, passengers now tap the card **both** when they get on and when they get off (this is needed for transfer discounts and the TPASS monthly pass). The 上車刷卡/下車刷卡 sign only tells you when the fare is charged. A newcomer who taps once will be charged incorrectly.
- Current: `Longer routes often want both.`
  Replacement: `In Taipei and New Taipei, tap both when you get on and when you get off; the sign only shows when you pay.`

## 4. D3 chunk 3: description of priority seats is inaccurate and incomplete
Seat colour differs between vehicles (on the MRT the seats are dark blue, but on buses the colour varies). The list also leaves out people with disabilities, who are among the official users.
- Current: `The dark seats near the front are {博愛座} [repeat] priority seats for older people, pregnant passengers and people with small children.`
  Replacement: `The specially marked seats near the front are {博愛座} [repeat] priority seats for older people, pregnant passengers, people with disabilities and people with small children.`

## 5. D4 chunk 2 and hear 1: arrival announcement wording
The Taipei MRT platform announcement as a train comes in is 列車即將進站 ("the train is about to arrive"). 請小心月台間隙 is the separate mind-the-gap reminder. 列車進站 on its own sounds clipped. (The reading of 間隙 is now overridden to jiàn xì, per the MOE.)
- Chunk 2, current: `{列車進站，請小心月台間隙}`
  Replacement: `{列車即將進站，請小心月台間隙}`
- Hear 1, current: `['列車進站，請小心月台間隙', 'Train arriving. Please mind the gap.']`
  Replacement: `['列車即將進站，請小心月台間隙', 'The train is arriving. Please mind the gap.']`
(If you change this, update the D4 lesson word contexts for 列車 and 月台 in `tools/lesson_words/daily.json` to the new phrase.)

## 6. D6 hear 5 and chunk 2: 低消 sign missing "per person"
The English says "per person", but the Chinese doesn't. Cafés write 每人低消一杯飲料, and this is exactly the point a newcomer misunderstands: one drink per table isn't enough.
- Chunk 2, current: `{低消一杯飲料}`
  Replacement: `{每人低消一杯飲料}`
- Hear 5, current: `['低消一杯飲料', 'Minimum order: one drink per person.']`
  Replacement: `['每人低消一杯飲料', 'Minimum order: one drink per person.']`
(If you change this, update the D6 lesson word context for 低消 to `每人低消一杯飲料`.)

## 7. D2 chunk 3 and say 6: top-up sentence is stiff; facts missing
悠遊卡要加值五百元 is understandable, but clerks hear `我要加值五百。` (said while handing over the card) far more often. Also tell learners that convenience-store top-ups are cash only, in multiples of NT$100. Many foreigners try to pay by credit card.
- Chunk 3, current: `To top up your transit card: {悠遊卡要加值五百元。} [repeat]`
  Replacement: `To top up your transit card, hand it over and say: {悠遊卡要加值五百元。} [repeat] Top-ups are cash only, in hundreds.`
  (Keeping the sentence avoids re-recording the phrase lists; the optional, more colloquial alternative is `{我要加值五百。}`.)

## 8. D1 chunk 2: say that 載具 receipts still enter the lottery
Learners often decline 載具 because they think they'll lose the receipt lottery. Cloud receipts are entered automatically, and prizes can be paid straight into a bank account.
- Current: `It's a barcode on your phone that saves your receipt electronically.`
  Replacement: `It's a barcode on your phone that saves your receipt electronically, and those receipts still enter the receipt lottery.`

## 9. D1 chunk 1: bag price
Bag prices differ by size and chain (NT$1–2, more for large bags), so "one dollar" is too exact.
- Current: `Since plastic bags cost one dollar, the clerk asks:`
  Replacement: `Since plastic bags cost a dollar or two, the clerk asks:`

## 10. D7 chunk 2: 去冰 does not mean an ice-free warm drink
去冰 means no ice cubes, but the drink is still served cold. A learner who wants it neither cold nor iced needs 溫 or 常溫. Clarify the English so nobody is surprised.
- Current: `{去冰} [repeat] no ice.`
  Replacement: `{去冰} [repeat] no ice, but still cold.`

## 11. D8 dialogue 4 and chunk 4: answer sounds abrupt
A server answering 有什麼推薦的 would say "our beef noodles are famous", not a bare statement about beef noodles in general.
- Chunk 4, current: `{牛肉麵很有名。}`
  Replacement: `{我們的牛肉麵很有名。}`
- Dialogue 4, current: `['staff', '牛肉麵很有名。', 'The beef noodle soup is famous.']`
  Replacement: `['staff', '我們的牛肉麵很有名。', 'Our beef noodle soup is famous.']`
(Update the D8 lesson word context for 牛肉麵 if you change this.)

## 12. D5 hear 4 / chunk 2 / dialogue 7: 要收據嗎 is the standard order
收據要嗎 (topic first) is heard, but 要收據嗎 is the form drivers use most and is easier for beginners to parse (it matches 要袋子嗎 and 要加熱嗎).
- Chunk 2, current: `{收據要嗎？}` and chunk 3, current: `{可以。收據要嗎？}`
  Replacements: `{要收據嗎？}` and `{可以。要收據嗎？}`
- Hear 4, current: `['收據要嗎？', 'Do you want a receipt?']` → `['要收據嗎？', 'Do you want a receipt?']`
- Dialogue 7, current: `['staff', '可以。收據要嗎？', 'Sure. Do you want a receipt?']` → `['staff', '可以。要收據嗎？', 'Sure. Do you want a receipt?']`
(Update the D5 lesson word context for 收據 to `要收據嗎？` if you change this.)

## 13. D7 chunk 3 and hear 5: 好了叫號碼 is telegraphic
Staff say 好了會叫號 or 好了會叫你的號碼. The current phrase drops 會 and sounds like a note on a sign. Suggested beginner-friendly form:
- Chunk 3, current: `{好了叫號碼}`; chunk 4, current: `{好，一共六十五元。好了叫號碼。}`
  Replacements: `{好了會叫號碼}` and `{好，一共六十五元。好了會叫號碼。}`
- Hear 5 and dialogue 6: replace `好了叫號碼` with `好了會叫號碼` in the same way.
(Update the D7 lesson word context for 號碼 if you change this.)

## 14. D4 chunk 0: how lines are named
Taipei MRT lines aren't "named by their end stations". Each line has a colour, a code (R, BL, G, O, BR, Y) and a name such as 淡水信義線 or 板南線. Locals mostly use the colours.
- Current: `Lines are named by colour and by their end stations.`
  Replacement: `Each line has a colour and a name; locals mostly say the colour, like the Red line or the Blue line.`

## 15. D4 chunk 4: route in the dialogue needs a starting point
"Take Blue, change at Taipei Main Station" only works if the learner starts on the Red line. Without that, the exchange is confusing (from Taipei Main Station, Ximen is one stop on the Blue line with no change).
- Current: `Let's practise with a station attendant. You speak in the pauses.`
  Replacement: `Let's practise with a station attendant. You're on the Red line, going to Ximen. You speak in the pauses.`

## 16. D2 chunk 2: 大名 usually means the full name
For parcel pickup, the clerk checks the recipient's full name on the label. A surname alone often gets the follow-up 全名?
- Current: `Answer with your surname: {我姓王。} [repeat] My surname is Wang. Use your own name, of course.`
  Replacement: `Answer with your surname, or the full name on the parcel: {我姓王。} [repeat] My surname is Wang. Use your own name, of course.`

## Readings (handled in `tools/reading_overrides/daily.json`, no script change needed)
- 不用 was read bù yòng and is now bú yòng. 一共/一杯/一位/一份/一站/一條/一分糖 now carry the spoken tone of 一.
- 感應 gǎn yìng (was gǎn yīng), 間隙 jiàn xì (was jiān xì), 蘿蔔 luó bo (MOE), 微 wéi, 不好意思 bù hǎo yì si, 辣不辣 là bú là, sentence-final 喔 neutral o (phrase overrides only, because z3 teaches 喔 as ō).
- 這個 is left as zhè gè, matching the L4/L6 readings already used in the app.

## TTS watch-list (listen when re-recording)
- D4 `{往}` and D7 `{溫}` are single characters. zh-TW voices sometimes read lone characters oddly; if so, use `{往淡水}` / `{溫的}`.
- D3 `{有}` as a standalone answer: check that it isn't swallowed. `{有到}` is fine.
