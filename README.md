# 講義製作流程

講義跟影片分開寫，以**網頁版**為主。原稿是 Markdown，用程式輸出成網頁（左側目錄、程式碼複製按鈕、可以打勾的自我檢核、深色模式、手機版），可以放上 GitHub Pages；也可以另外印成 A4 PDF。改完原稿，重跑一次就好。

```
企劃章節 → 撰寫 src/*.md → 截圖放 assets/ → build.py 輸出 → 檢查 → 發布（HTML / PDF）
```

## 資料夾

| 路徑 | 內容 |
|---|---|
| `meta.json` | 封面：系列名、標題、副標、作者、版本、日期（日期留空就用輸出當天） |
| `src/NN_章名.md` | 一個檔一章，依檔名排序；`_` 開頭的檔案不會輸出 |
| `src/_章節範本.md` | 新章節從這裡複製 |
| `src/00_如何使用本講義.md` | 符號說明 |
| `src/90_指令速查表.md`、`src/91_常見錯誤排除.md` | 附錄（編號 90 以後留給附錄） |
| `assets/` | 圖片，原稿裡寫 `assets/檔名.png` |
| `style.css` | 版面，網頁、深色模式和列印共用 |
| `app.js` | 網頁互動：複製按鈕、檢核勾選記憶（存在瀏覽器）、目錄定位 |
| `build.py` | 輸出程式 |
| `out/` | 輸出結果：`index.html`、`style.css`、`app.js`、`assets/`、`講義.pdf` |

## 0. 環境（第一次）

```bash
cd 10_講義
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/playwright install chromium   # 已經裝過影片工具的話可以跳過
```

## 1. 企劃章節

開始寫之前，先決定這幾件事：

- **對象**：讀者目前會什麼。
- **每章目標**：用「看完能做到 ___」一句話寫清楚，一章只解決一件事。
- **章節編號**：`01_` 到 `89_` 放正文，`90_` 以後放附錄。

## 2. 撰寫原稿

複製 `src/_章節範本.md`，改名為 `NN_章名.md`。可以用的寫法：

| 寫法 | 效果 |
|---|---|
| `# 標題` | 章標題，每章從新的一頁開始，會列進目錄 |
| `## 標題` | 節標題，會列進目錄 |
| ` ```bash ` 區塊 | 指令；放在清單項目裡時要**縮排 4 格** |
| `> [!note]`、`[!tip]`、`[!warn]` | 說明、提示、注意區塊 |
| `> [!practice] 練習 2-1` | 練習題區塊，`]` 後面的文字是標題 |
| `> [!check]` 加上 `> - [ ] 項目` | 自我檢核清單，會顯示成可以打勾的方框 |
| `![說明](assets/檔名.png)` | 截圖 |

寫作原則：

- **巢狀清單和清單裡的程式碼區塊都縮排 4 格**。只縮 2 格時，Python-Markdown 不會把它當成巢狀。
- 介面上的用詞和按鈕文字要一字不差，例如「Source Control」「Commit」。
- 指令和錯誤訊息照實際輸出貼上。要換成自己內容的地方寫成 `<尖括號>`。
- 會過期的內容，例如安裝方式、GitHub 介面、價格，要寫上**查證日期**，下次重用前再查一次。
- 能還原的做法和不能還原的做法（例如 `git restore`、`reset --hard`）要分開說，不能還原的放進 `[!warn]`。

## 3. 截圖

- **圖解**：畫成 SVG 放 `assets/`，原稿寫 `![說明](assets/檔名.svg)`。輸出時會內嵌進網頁，顏色跟著深淺色主題變；顏色用 `style.css` 裡的 `.d-box`、`.d-t`、`.d-code` 等 class，不要寫死色碼。現有範例：`ch02_三區.svg` 等 5 張。

- 一般畫面：直接截圖，存成 `assets/chNN_說明.png`。寬度約 1600px 就夠，記得遮掉帳號、email 和 token。
- 也可以沿用影片的 HTML 模擬畫面，這樣畫面一致，而且不會出現個資：在 `05_剪輯/動畫原始碼/sim.html` 做好場景後執行下面的指令，再把輸出的 `chk/x_場號_秒數.png` 複製到 `assets/`。

    ```bash
    cd 05_剪輯/動畫原始碼
    .venv/bin/python chk/shots.py 2-3:4.5,8.0
    ```

## 4. 輸出

```bash
cd 10_講義
.venv/bin/python build.py          # 只出網頁（改稿時用）
.venv/bin/python build.py --pdf    # 網頁 + A4 PDF（頁尾有講義名稱和頁碼）
```

改稿時用瀏覽器開 `out/index.html`，每次重跑後重新整理就看得到結果。

## 5. 檢查

- [ ] 目錄的章節順序正確，沒有出現 `_範本`
- [ ] 指令區塊沒有變成一行字（變成一行字代表縮排不是 4 格）
- [ ] 圖片都顯示得出來，沒有個資
- [ ] PDF 的表格、提示區塊沒有被切到下一頁或被頁緣裁掉
- [ ] 每章都有練習和自我檢核
- [ ] 指令實際在乾淨的環境跑過一次
- [ ] 查證日期已更新

## 6. 發布

- **網頁**：把 `out/` 整個資料夾放上 GitHub Pages 或其他主機，入口是 `index.html`。
- **PDF**：`out/講義.pdf` 可以直接發給學員或印出來。
- 每次發布都在 `meta.json` 把 `version` 加一號。

## 發布到 GitHub Pages

線上版：https://71next.github.io/git-course/（`gh-pages` 分支，內容就是 `out/`）

改完原稿重新 build、commit 到 main 之後，執行下面這行更新網站：

```bash
git push origin "$(git subtree split --prefix out main)":refs/heads/gh-pages --force
```
