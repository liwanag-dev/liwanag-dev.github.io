# Taiwan-specific audit: Daily Life D1–D9 (second pass)

Build checked with `python -X utf8 tools/build_readings.py`: no PROBLEM lines, before or after the changes below.

Overall: the D scripts already use Taiwan vocabulary throughout (計程車, 捷運, 公車 announcements, 月台, 加值, 悠遊卡, 載具, 發票, 取貨, 末三碼, 繳費, 內用/外帶, 塑膠袋 avoided in favour of 袋子, 甜度/冰塊 scale, 帥哥/美女, 慢用, 借過, 博愛座). I found no mainland-only vocabulary. The changes below are a few naturalness and accuracy points.

## (a) What I changed

`tools/reading_overrides/daily.json`: no change needed. I checked every D phrase in `tools/readings_review.md`: 一/不 tone changes (一共 yí, 一杯 yì, 一站 yí, 一直 yì, 不用 bú, 辣不辣 bú), MOE readings (微 wéi, 間隙 jiàn xì, 蘿蔔 luó bo, 感應 gǎn yìng, 載具 zài jù), Taiwan full tones (麻煩 má fán, 多少 duō shǎo, 那邊 nà biān, 這裡 zhè lǐ, 後面 hòu miàn, 謝謝 xiè xiè) and 喔 o. All are correct.

`tools/lesson_words/daily.json`: I changed four notes. Contexts are unchanged.
- D1 載具: I rewrote the note. It no longer says "a barcode in the 統一發票 app". It now says the 手機條碼 mobile barcode (starts with /) from the Ministry of Finance e-invoice system, shown in an app.
- D2 大名: I removed the contradiction "polite, slightly casual". It is the set polite phrase.
- D4 禁止飲食: the note now says the ban applies past the yellow line at the fare gates (the paid area), with the fine as NT$1,500–7,500.
- D6 外帶: the old note said "mainland often says 打包", which clashed with D8, where 打包 is taught for Taiwan. It now says that in Taiwan 外帶 is ordering takeaway and 打包 is boxing up leftovers.
- D8 買單: the note now says 結帳 (麻煩結帳 / 我要結帳) is at least as common in Taiwan.

## (b) Script changes needed (most important first)

1. **D8, asking for the bill: teach 結帳 first.** In Taiwan, 買單 is understood and used, but 結帳 is the more common everyday word. The script already has the staff reply 前面結帳, and a one-word 買單。 sounds abrupt. Suggested changes:
   - D8 chunk 3: `Ready to pay? {買單。} [repeat] The bill, please. Often you'll hear` → `Ready to pay? {不好意思，我要結帳。} [repeat] Excuse me, I'd like to pay. You'll also hear people say {買單。} [repeat] the bill, please. Often you'll hear`
   - D8 chunk 4: `{買單。} [repeat] {前面結帳，謝謝。}` → `{不好意思，我要結帳。} [repeat] {前面結帳，謝謝。}`
   - D8 say[9]: `['買單。', 'The bill, please.']` → `['不好意思，我要結帳。', "Excuse me, I'd like to pay."]`
   - D8 dialogue[8]: `['you', '買單。', 'The bill, please.']` → `['you', '不好意思，我要結帳。', "Excuse me, I'd like to pay."]`
   - Lesson word: the 買單 entry keeps context `買單。`, which is still in chunk 3 under the suggested wording. If 買單 is dropped entirely, change that entry to 結帳 with context `不好意思，我要結帳。`. The reading `bù hǎo yì si wǒ yào jié zhàng` comes out correctly from the existing overrides.

2. **D4, no eating or drinking: the wording claims too much.** `捷運站內禁止飲食` says the whole station. In fact you may eat in the unpaid concourse. The rule starts at the yellow line by the fare gates, and the signs say 付費區 / 黃線內禁止飲食.
   - D4 chunk 3: `{捷運站內禁止飲食} [pause] No eating or drinking, not even water or gum, past the gates.` → `{付費區內禁止飲食} [pause] No eating or drinking, not even water or gum, past the yellow line at the gates.`
   - D4 hear[4]: `['捷運站內禁止飲食', 'No eating or drinking in the MRT system.']` → `['付費區內禁止飲食', 'No eating or drinking in the paid area (past the gates).']`
   - The lesson-word context stays `捷運站內禁止飲食` for now. If the script changes, update the 禁止飲食 entry's context to `付費區內禁止飲食`. The readings are standard (fù fèi qū nèi jìn zhǐ yǐn shí), so no override is needed.

3. **D3 博愛座 (please verify current signage before applying).** In 2024 the Ministry of Transportation announced that 博愛座 would be renamed 優先席 (priority seats) on public transport. Newer signs may show 優先席, but people still say 博愛座. Suggested English-only addition to D3 chunk 3, after `people with small children.`: insert ` Newer signs call them {優先席} [repeat] but everyone still says 博愛座.` The reading is yōu xiān xí, which is standard, so no override is needed.

4. **D7, `好了會叫號碼` is slightly stiff.** Drink-shop staff say 好了會叫號 or 好了叫號喔.
   - D7 chunk 3: `{好了會叫號碼}` → `{好了會叫號}`
   - D7 chunk 4: `{好，一共六十五元。好了會叫號碼。}` → `{好，一共六十五元。好了會叫號。}`
   - D7 hear[5]: `['好了會叫號碼', ...]` → `['好了會叫號', ...]`
   - D7 dialogue[6]: `'好，一共六十五元。好了會叫號碼。'` → `'好，一共六十五元。好了會叫號。'`
   - Lesson word 號碼 (context `好了會叫號碼`): if applied, change the entry to `叫號` (jiào hào, "to call out order numbers") with context `好了會叫號`. Low priority; the current line is understandable and not wrong.

5. **Optional additions, not errors:**
   - D5 chunk 1: Taiwan drivers and passengers usually say 直走 ("go straight"). You could add after `{一直走。} [repeat] Go straight.`: ` Or just {直走。} [repeat]`
   - D1: many clerks also ask `要打統編嗎？` ("Do you need a company tax ID on the receipt?"). Answer `不用。`. This is useful for working residents. Add to chunk 2 or the hear list if wanted.
   - D3 / D4: TPASS (the NT$1,200 monthly pass for Greater Taipei) is not mentioned. It is not wrong to leave it out, but a one-line English tip would help residents.

## (c) Confirmed Taiwan-correct (no change)

- **D1:** 歡迎光臨 / 謝謝光臨; 需要袋子嗎 (bags NT$1–2 is correct); 要加熱嗎; 有載具嗎; 有會員嗎; 一共/這樣 + price; 這邊感應; 可以刷卡嗎; 發票給你. The lottery is every two months, drawn on the 25th of odd months, and receipts saved to a 載具 are entered automatically.
- **D2:** 熱美式 / 冰拿鐵; 大杯/中杯 (7-Eleven also has 特大杯, and there is no 小杯); 取貨, 電話末三碼, 請問大名; 繳費; 加值 (not mainland 充值), cash only in multiples of NT$100 at stores; ibon/FamiPort printing; 借廁所.
- **D3:** 上車刷卡/下車刷卡; 有到…嗎 (a Taiwan 有 + verb pattern); 下一站，台大醫院; 下車請按鈴; 請往後面走; 不好意思，借過; 謝謝司機; 公車 context (no 公交).
- **D4:** 捷運 (not 地鐵); 月台 (not 站台); 往淡水 / 往頂埔方向; colour names and 淡水信義線 / 板南線; the Red line to Taipei Main Station, then the Blue line towards 頂埔 for Ximen, is the correct route; 下一站，中正紀念堂; 轉乘…請在本站換車; 搭乘電扶梯請緊握扶手; 幾號出口. Ximen Exit 6 exists.
- **D5:** 計程車 (not 出租車/打車); 麻煩到 + place; 有指定要走哪條路嗎; 前面右轉/左轉; 在這裡停就好; 收據 for taxis; EasyCard accepted; no tipping.
- **D6:** 內用/外帶; 要點什麼; 燕麥奶; 請問怎麼稱呼; 低消; 用餐限時九十分鐘; 插座; 網路密碼 (網路, not 網絡).
- **D7:** the full sweetness scale (全糖/少糖/半糖/微糖/一分糖/無糖) and ice scale (正常冰/少冰/微冰/去冰/溫/熱) with correct percentages; 微 = wéi; 加料; 椰果; 自己帶杯子 (NT$5 discount); order size → sugar → ice.
- **D8:** 幾位 / 這邊請; 點餐單; 有什麼推薦的; 辣不辣, 小辣; 香菜; 吃素 / 素; 飯可以自己添; 打包 for leftovers (correct Taiwan usage); 前面結帳; 慢用; the 10% service charge and no tipping.
- **D9:** 帥哥/美女 address; 蛋餅, 火腿蛋餅, 蘿蔔糕, 鐵板麵, 大冰奶; 一份/一個/一杯; 要加辣嗎; 等一下喔; 這樣六十五.
- **Characters:** Taiwan Traditional throughout (裡, 線, 麵, 帳, 臺/台 both acceptable). No simplified or mainland forms found.
