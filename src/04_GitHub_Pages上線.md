# 第 4 章　GitHub Pages 上線

本章目標：把作品發布成公開網址，用手機也打得開。

## 1. GitHub Pages 是什麼

GitHub 提供的免費網站空間。倉庫裡有 `index.html`，開啟 Pages 就會得到：

```text
https://<你的帳號>.github.io/my-portfolio/
```

## 2. 開啟 GitHub Pages

1. 倉庫上方 **Settings** → 左側 **Pages**。
2. **Source** 選 **Deploy from a branch**；**Branch** 選 `main`、資料夾 `/ (root)`，按 **Save**。

    ![Pages 設定：main、/ (root)、Save](assets/shots/04_pages_settings.webp)

3. 到 **Actions** 分頁，等 **pages build and deployment** 出現綠色勾勾。時間長短不一定，以綠勾為準。

    ![綠色勾勾就是發布完成](assets/shots/04_actions_done.webp)

4. 回到 **Settings → Pages**，點 **Visit site**。

    ![上方顯示網址，點 Visit site 打開](assets/shots/04_visit_site.webp)

![你的網站上線了，手機也打得開](assets/shots/04_live_site.webp)

> [!note]
> 看到的還是舊畫面就等一下，再用無痕視窗打開（瀏覽器有快取）。

## 3. 之後怎麼更新網站

每次 `git push` 到 main，GitHub 會自動重新發布。照第 3 章的日常循環就好。

## 4. 作業一：我的個人數位名片

> [!practice] 作業一
> - 把 starter-portfolio 改成你的簡介：姓名、自我介紹、技能、聯絡方式。
> - 至少 **3 次**有意義的 commit，不要一次全部上傳。
> - 推送到 Public 倉庫 `my-portfolio`，開啟 GitHub Pages。
> - 繳交：① 倉庫網址 ② GitHub Pages 網址。

> [!check]
> - [ ] 倉庫的 commits 至少 3 筆，訊息說得出改了什麼
> - [ ] Pages 網址打得開，樣式沒有跑版
> - [ ] 用手機也打得開我的網站
