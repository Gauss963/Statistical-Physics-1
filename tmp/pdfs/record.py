from pathlib import Path
import csv
q=Path('tmp/pdfs')
rows=list(csv.DictReader(open('proof/chapters.tsv'),delimiter='\t'))
notes=[s.split('\t') for s in (q/'notes').read_text().splitlines() if s.strip()]
with open('PROOFREADING.md','w') as f:
 def line(s=''):print(s,file=f)
 line("""# Statistical Physics, Part 1 校對紀錄

[逐頁對照](compare.html) · [掃描頁與新版頁](proof/pages.tsv) · [章](proof/chapters.tsv) · [節](proof/sections.tsv) · [式號](proof/equations.tsv) · [插圖](proof/figures.tsv)

## 範圍與判讀

原稿共 563 張，含封面、出版資料、兩份目錄、序言、符號表、正文、留白與索引。第 20–557 張對應原書第 1–538 頁，第 558–563 張為索引。新版改用 A4，原版的換行、頁碼、註號、圖文位置會隨重排改變。正文第 538 頁原有的留白說明另占一頁。

逐章以 Tectonic 編譯，依原稿頁界把新版對應區段轉成圖片，與掃描頁並排檢查。核對文字、腳註、運算符號、上下標、表列與圖形，對辨識不清處放大原圖。全書合編後再檢視頁面總覽及修訂頁。此流程能找出轉錄和版面問題，不能保證每一個字元都無誤，也沒有把原書公式重新推導一遍。原印與上下文有出入處盡量照錄，以下列出具體位置。

## 編排決定

- 採用所提供的封面設計，封底面留白。譯者及系列資訊見內頁。出版圖記依掃描輪廓重繪。第一部目錄依新版頁碼生成，第二部目錄保留原書 91 節。
- 面積用 𝔖，微分 d 用正體，空間維度 d 用斜體。梯度、散度與旋度以 ∇、∇·、∇× 表示。圖號與式號沿用原稿。
- 78 張編號圖及四張無編號圖均為 TikZ，逐圖檢查標籤、線型、交點及對應的文字。顏色用於區分曲線、相區與受力方向。無刻度示意圖按幾何關係重繪，讀圖取樣的曲線不宜用作原始量測值。
- 原書第 421 頁表 2 的兩側有裁切。補字依據見第 XIII 章。請在引用時一併核對原稿。

## 編譯與檢查

全書與 15 份單章編譯記錄未見溢出、過鬆行盒、缺字或 LaTeX 警告。全書 419 頁、163 個節標題、96 題及解答、1,336 個印出的式號，其中 1,317 個含節號，另 19 個是局部編號。索引 448 筆主項和子項。1,180 個連結均有有效頁面，其中 603 個來自索引。成書未嵌入點陣圖。

下表的新版頁從封面起算。右欄計入無編號圖，未計書前的兩張出版圖記。原稿的段落可能跨新版兩頁，註與浮動圖亦可能另頁排印。對照表的 anchor_pdf 指原稿起點，first_pdf 和 last_pdf 為對應範圍。

| 章 | 節 | 原稿掃描 | 新版 PDF | 式號 | 圖 |
|---|---|---|---|---:|---:|""")
 roman='I II III IV V VI VII VIII IX X XI XII XIII XIV XV'.split()
 for n,r in zip(roman,rows):
  line(('| ['+n+'](compare.html#{first_scan}) | {first_section}–{last_section} | {first_scan}–{last_scan} | {first_pdf}–{last_pdf} | {tags} | {figures} |').format(**r))
 line('\n## 各章核對重點與原印疑點')
 for n in roman+['Index']:
  line('\n### '+n+'\n')
  for k,p,t in notes:
   if k==n:
    import re
    t=re.sub('獨立版.*$','',t).replace('**','')
    line('- **'+p+'**　'+t.strip())
