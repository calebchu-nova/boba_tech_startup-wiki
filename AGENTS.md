# AGENTS.md｜Boba Tech 新創動態

給接手本專案的 AI：動手前先讀完本檔。

## 1. 專案脈絡

### Boba Tech 是什麼
Boba Tech 是亞洲最大的 Z 世代新創論壇（Asia's largest Gen Z founder summit），由 Stanford ASES 與 Stanford ASES Taiwan 共同舉辦。下一屆是 2027 年（在台灣），網站以 2027 為主。第一屆於 2026 年 9 月 9–10 日在台北舉行，連同 side events 累計 1,200+ 參與人次、22 位講者；錄取者約 30% 來自海外，遍及約 15 個國家。

### 願景
讓亞洲的年輕創辦人被世界看見，改變亞洲看待年輕人創業的文化。

### 使命
- 幫助亞洲 Z 世代人才對接國際網絡、資金與資源。
- 把矽谷 dream big、樂於交流、不怕失敗的文化帶回台灣。
- 在 AI 浪潮下，培育具國際視野的創新人才。

### 這個網站的目的
整理主辦單位目前熟悉的 Gen Z 新創，包含 Boba Tech 2026 Demo Day 團隊與 2027 預計邀請的團隊，讓想合作的人找到主辦單位牽線。
- 收錄條件：以 Gen Z founder 團隊為主，是否收錄由使用者決定。
- 不標示投資、輔導等關係。

讀者不一定懂創投，寫給第一次接觸的人看。

## 2. 架構：LLM Wiki
參考 Karpathy 的 LLM Wiki 做法，分三層：原始來源 → AI 整理的 wiki → 網站。

| 路徑 | 用途 | 誰能改 |
|---|---|---|
| `raw/<id>.md` | 公開來源清單。只新增，不改寫舊來源 | AI 新增 |
| `wiki/<id>.md` | 團隊頁 | AI 維護 |
| `wiki/about.md` | 網站共用文字（簡介、願景、團隊說明） | AI 依使用者指示修改 |
| `wiki/index.md` | 目錄 | `build.py` 產生 |
| `wiki/log.md` | 每次新增或修改加一行：日期、改了什麼、依據 | AI 只在最後追加 |
| `data/teams.js`、`data/site.js` | 網站資料 | `build.py` 產生，不手改 |
| `scripts/build.py`、`scripts/check.py` | 產生與檢查 | 不改 |
| `index.html`、`assets/` | 只負責呈現，不寫內容文字 | 新增團隊時不改 |

`raw/` 只放公開網址或使用者提供、可公開的描述。簡報、會議紀錄、Notion 原文一律不放；可以參考它們來理解團隊，但只寫可公開的一般性介紹。

### 唯一資料來源
網站上的內容一律來自 `wiki/`。查到新資料時，先把來源網址加進 `raw/`，把可公開的內容整理進 `wiki/`，在 `wiki/log.md` 記一筆，再執行 `build.py`。不直接改 `index.html` 或 `data/`。新資料和 wiki 既有內容衝突時，先告訴使用者，不自行覆蓋。

## 3. 團隊頁格式
檔名 `wiki/<id>.md`，`id` 用小寫英數與連字號。照現有頁面的格式：

```
---
name: "對外名稱"
sector: "AI Application"
cohort: "2027"
summary: "一句話，60 字以內，做什麼、給誰用"
website: ""
consent: false
demo_day: null
updated: "YYYY-MM-DD"
---
## 基本介紹
2–3 句。

## 新聞摘要
- YYYY-MM｜用自己的話寫的一句摘要｜https://公開報導網址
```

- 檔頭每一行的值都用 JSON 寫法（字串加雙引號）。
- `cohort`：`2026`（2026 團隊）或 `2027`（2027 邀請團隊），由使用者決定。
- `sector`：`Semiconductor / AI Chip Design`、`Physical AI / Robotics`、`AI Social`、`Industrial AI`、`AI Application`、`AI Infrastructure`、`Undisclosed`。網頁顯示為 hashtag，用 ` / ` 分隔的會拆成兩個。
- 新聞只收查得到的公開報導，摘要不照抄原文；沒有就寫「目前沒有公開新聞。」。Stealth 團隊不放新聞與連結。
- `demo_day` 只有官方公布名單後才填。
- `consent: false` 的團隊不會出現在網站上；公開發布前，它的 `wiki/` 與 `raw/` 檔案也要移除。

## 4. 內容規則
- 使用繁體中文與台灣用語。專有名詞可直接用英文（AI、Demo Day、Gen Z、founder、Physical AI），難懂的詞附一句白話說明。
- 網站上只放寫完、可直接閱讀的文字，不得出現「待確認」「待核實」「待補」「待團隊提供」「預覽版」等字樣。
- 只寫能查到公開來源或團隊提供的內容。資料不足就先不上架，回頭問使用者，不要猜。
- 不寫：投資金額、估值、募資進度、營收、用戶數、現金狀況、聯絡人、聯絡方式、內部評價、會議內容。
- 尚在隱身期（stealth）的團隊：`name` 用 `Stealth`。`summary` 只寫使用者同意的一般性業務描述（沒有就寫「細節尚未公開」，`sector` 用 `Undisclosed`），不寫客戶、合作對象、數字、網址或其他可辨認身分的線索。真實名稱不得出現在本專案任何檔案、檔名、圖片或 commit 訊息。
- `consent` 只有在使用者明確說該團隊已同意時，才能改為 `true`。
- 本專案是公開的。內部資料、原始筆記不得放進這個資料夾。

網站上唯一的聯絡方式是主辦單位信箱（寫在 `wiki/about.md`），不放任何團隊或個人的其他聯絡方式。

## 5. 風格
- 跟隨 Boba Tech 主視覺（bobatech.tw 與官方簡報），不自創新風格。
- 色彩：深藍黑底 `#050810`、白字 `#F0F4FF`、青藍漸層 `#7DFFFC → #0283C0`（按鈕與連結）、橘 `#F5A54A`（重點與短橫線）。
- 字型：主標 Russo One、段落標題 Bebas Neue、內文 Inter；中文用系統黑體。
- 元素：流動藍光、黑色亮面珍珠球、大標下方橘色短線。頁首圖用 `assets/img/hero.jpg`。
- 簡報與圖像沿用同一套色彩與元素。
- 手機與電腦都要能讀。
- 不放沒有授權的 Logo 或照片。

## 6. 新增或更新一個團隊（ingest）
1. 向使用者確認：名稱、領域、年份分組、是否同意公開、是否在隱身期。
2. 找公開來源，寫進 `raw/<id>.md`。
3. 依來源建立或更新 `wiki/<id>.md`。
4. 在 `wiki/log.md` 追加一行。
5. 執行 `python3 scripts/build.py`，再執行 `python3 scripts/check.py`。
6. 打開 `index.html` 確認顯示正常。
7. 回報改了什麼、來源是什麼、哪些需要使用者決定。

## 7. 回答問題與健檢
- 回答團隊相關問題：先讀 `wiki/index.md`，再讀對應頁面，回答時附上頁面中的來源連結。wiki 沒有的就直說沒有。
- 使用者說「健檢」時：檢查失效連結、超過三個月沒更新的頁面、頁面與來源不一致之處，只列清單，不直接改。

## 8. 完成標準與停止條件
- 完成：`build.py` 與 `check.py` 通過，畫面正常，已回報。
- 發布前：`python3 scripts/check.py --publish` 必須通過。
- 停止並詢問使用者：找不到公開來源、不確定是否可公開、檢查修了 3 次仍失敗。
- 不要自行上傳或發布，發布由使用者決定。
