# Statistical Physics, Part 1

Landau 與 Lifshitz《Course of Theoretical Physics》第 5 卷，第三版。按本目錄的原稿 Statistical-Physics-1.pdf 重排。全書 419 頁，正文 15 章、163 節，附前置資料和原書索引。

## 閱讀與對照

- 開啟 main.pdf。第一頁為提供的 TikZ 封面，第二頁留白。正文從 PDF 第 19 頁起算第 1 頁。
- 開啟 compare.html 可在本機並排閱讀。輸入原稿掃描序號、選擇節或圖，或按完整式號搜尋。左右方向鍵翻原稿，右欄 ‹ › 只翻新版。例如 [式（149.12）](compare.html#512/379) 或 [圖 78](compare.html#552/409)。
- 書末索引保留原書頁碼，點數字跳到對應文字。頁碼範圍的兩端分別有連結。目錄採新版頁碼。
- [校對紀錄](PROOFREADING.md) 列出原版疑點、重建依據與表格。proof/ 內的 TSV 以 UTF-8 與定位字元分欄，pdf 欄一律從封面算起。

## 編譯

在含 main.tex 的目錄執行下列命令。測試版本為 Tectonic 0.17.0，首次編譯可能需要下載 TeX 套件與字型。

    tectonic main.tex

若只需第 14 章，以下命令會保留該章的節號與圖號，輸出 build/part-14.pdf。末尾數字可換成 1 到 15。

    python3 tools/chapter.py 14

如需驗證此版的頁碼、式號、插圖與索引連結，先編譯全書，再使用已安裝 PyMuPDF 的 Python 執行下列命令。改動內容或版面後，交付版的對照表可能不再匹配。

    python3 tools/verify.py

## 原始碼

- main.tex 設定字型、版面、章節、記號與檔案順序。cover.tex 以 include 引入。
- publication.tex、parttwo.tex、preface.tex 和 notation.tex 排印原書前置頁。第一部目錄由 LaTeX 產生。
- chapter1.tex 到 chapter15.tex 按章分檔。搜尋「% Source PDF 440」可找到原稿第 440 張掃描頁。index.tex 為雙欄索引。
- diagram-styles.tex 共用線型與色彩。figures/fig001.tex 到 fig078.tex 各自對應一張有圖號的插圖。imprint、bookaid、urns、directions 是另四張無圖號的圖。
- statistical-physics-1-latex.zip 為可獨立編譯的原始碼包，包含校對紀錄和五張 TSV 對照表。原稿、成書與對照網頁及其圖檔留在專案目錄。使用網頁時須保留 proof/old 和 proof/new 的相對位置。

原稿的版權和出版資訊見書前版權頁。
