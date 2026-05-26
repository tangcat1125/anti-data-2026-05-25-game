# Anti Data 2026-05-25

這是由 Antigravity 建立的專屬資料夾，未來我們在此進行的程式碼撰寫與探究資料都會存放在這裡。

## 直接佈建到 GitHub Pages
- 這個專案是靜態網頁：把 `index.html`、`music/`、`questions/` 一起推到 GitHub repo 後，用 GitHub Pages 開啟即可。
- 內建題庫會用 `fetch()` 從 `questions/*.json` 載入（在 GitHub Pages 上正常）。
- 如果用檔案直接開啟（`file://` 雙擊 `index.html`），瀏覽器可能會阻擋 `fetch()`，建議改用 GitHub Pages 或本機伺服器。
