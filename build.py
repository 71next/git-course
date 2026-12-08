"""講義輸出：src/*.md（依檔名排序）→ out/index.html（網頁版），加 --pdf 再輸出 out/講義.pdf（A4）。

用法（在 10_講義/ 底下）：
  .venv/bin/python build.py          # 只出網頁
  .venv/bin/python build.py --pdf    # 網頁 + PDF
"""
import json
import re
import shutil
import sys
import zipfile
from datetime import date
from html import escape
from pathlib import Path

import markdown

HERE = Path(__file__).resolve().parent
SRC, ASSETS, OUT = HERE / "src", HERE / "assets", HERE / "out"
STARTERS = HERE / "starters"  # 每個子資料夾打包成 out/downloads/<名稱>.zip
STATIC = ("style.css", "app.js")

# > [!practice] 標題  →  區塊樣式；type 對應 style.css 的 .callout.<type>
CALLOUT_LABEL = {"note": "說明", "tip": "提示", "warn": "注意", "practice": "練習", "check": "自我檢核"}
CALLOUT_RE = re.compile(r"^> \[!(\w+)\]\s*(.*)$")


def convert_callouts(text: str) -> str:
    out, lines, i = [], text.splitlines(), 0
    while i < len(lines):
        m = CALLOUT_RE.match(lines[i])
        if not m:
            out.append(lines[i]); i += 1; continue
        kind, title = m.group(1).lower(), m.group(2).strip()
        body = []
        i += 1
        while i < len(lines) and lines[i].startswith(">"):
            body.append(lines[i][2:] if lines[i].startswith("> ") else lines[i][1:])
            i += 1
        label = escape(title or CALLOUT_LABEL.get(kind, kind))
        out += ["", f'<div class="callout {kind}" markdown="1">', f'<p class="callout-title">{label}</p>', "",
                *body, "", "</div>", ""]
    return "\n".join(out)


def convert_checkboxes(text: str) -> str:
    text = re.sub(r"^(\s*)- \[ \] ", r'\1- <input type="checkbox" class="cb"> ', text, flags=re.M)
    return re.sub(r"^(\s*)- \[[xX]\] ", r'\1- <input type="checkbox" class="cb" checked> ', text, flags=re.M)


def inline_svgs(html: str) -> str:
    """<img src="assets/x.svg" alt="說明"> → 內嵌 <svg>，圖解才能跟著深淺色主題換色。"""
    def repl(m: re.Match) -> str:
        alt, src = m.group(1), m.group(2)
        svg = re.sub(r"<\?xml[^>]*\?>\s*", "", (HERE / src).read_text(encoding="utf-8"))
        return f'<figure class="diagram" role="img" aria-label="{alt}">{svg}<figcaption>{alt}</figcaption></figure>'
    return re.sub(r'<p>\s*<img alt="([^"]*)" src="(assets/[^"]+\.svg)"\s*/?>\s*</p>', repl, html)


def wrap_shots(html: str) -> str:
    """<img src="assets/shots/x.webp" alt="說明"> → 帶圖說的 <figure>，點圖可放大（app.js）。"""
    def repl(m: re.Match) -> str:
        alt, src = m.group(1), m.group(2)
        return (f'<figure class="shot"><img src="{src}" alt="{alt}" loading="lazy" decoding="async">'
                f'<figcaption>{alt}</figcaption></figure>')
    return re.sub(r'<p>\s*<img alt="([^"]*)" src="(assets/shots/[^"]+)"\s*/?>\s*</p>', repl, html)


def build_starters() -> None:
    """starters/<名稱>/ → out/downloads/<名稱>.zip；zip 內保留頂層資料夾，解壓後就是 <名稱>/。"""
    if not STARTERS.exists():
        return
    dest = OUT / "downloads"
    dest.mkdir(parents=True, exist_ok=True)
    for folder in sorted(d for d in STARTERS.iterdir() if d.is_dir()):
        with zipfile.ZipFile(dest / f"{folder.name}.zip", "w", zipfile.ZIP_DEFLATED) as zf:
            for f in sorted(folder.rglob("*")):
                if f.is_file() and f.name != ".DS_Store":
                    zf.write(f, f.relative_to(STARTERS))


def build_html() -> Path:
    meta = json.loads((HERE / "meta.json").read_text(encoding="utf-8"))
    chapters = sorted(p for p in SRC.glob("*.md") if not p.name.startswith("_"))
    if not chapters:
        sys.exit("src/ 沒有任何 .md")

    # 每個檔案一章；合併後一次轉換，標題 id 才不會跨章重複
    parts = [f'<section class="chapter" markdown="1">\n\n{convert_checkboxes(convert_callouts(p.read_text(encoding="utf-8")))}\n\n</section>'
             for p in chapters]
    # superfences：清單項目內縮排的 ``` 區塊也能正確轉成程式碼區塊
    md = markdown.Markdown(extensions=["extra", "sane_lists", "toc", "pymdownx.superfences"],
                           extension_configs={"toc": {"toc_depth": "1-2"}})
    body = md.convert("\n\n".join(parts))
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    body = wrap_shots(inline_svgs(body))
    toc = "".join(
        f'<li><a href="#{t["id"]}">{t["name"]}</a>'
        + ("<ol>" + "".join(f'<li><a href="#{c["id"]}">{c["name"]}</a></li>' for c in t["children"]) + "</ol>" if t["children"] else "")
        + "</li>"
        for t in md.toc_tokens)

    m = {k: escape(str(v)) for k, v in meta.items()}
    built = meta.get("date") or date.today().isoformat()
    html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{m["title"]}</title>
<meta name="description" content="{m.get("subtitle", "")}">
<link rel="stylesheet" href="style.css">
<script>try{{const t=localStorage.getItem("git-handout:theme");if(t)document.documentElement.dataset.theme=t;}}catch(e){{}}</script>
</head>
<body>
<a class="skip" href="#content">跳到內容</a>
<div class="layout">
<aside class="sidebar">
  <button class="theme" type="button" aria-label="切換深色／淺色模式"></button>
  <details class="toc">
    <summary>目錄</summary>
    <ol>{toc}</ol>
  </details>
</aside>
<div class="page">
<header class="cover">
  <p class="series">{m.get("series", "")}</p>
  <h1 class="cover-title">{m["title"]}</h1>
  <p class="subtitle">{m.get("subtitle", "")}</p>
  <p class="byline">{m.get("author", "")}　｜　版本 {m.get("version", "")}　｜　{escape(built)}</p>
</header>
<nav class="toc-print" aria-hidden="true"><h2>目錄</h2><ol>{toc}</ol></nav>
<main id="content">
{body}
</main>
</div>
</div>
<script src="app.js"></script>
</body>
</html>
"""
    OUT.mkdir(exist_ok=True)
    for f in STATIC:
        shutil.copy2(HERE / f, OUT / f)
    if ASSETS.exists():
        shutil.copytree(ASSETS, OUT / "assets", dirs_exist_ok=True)
    build_starters()
    out = OUT / "index.html"
    out.write_text(html, encoding="utf-8")
    return out


def build_pdf(html_path: Path) -> Path:
    from playwright.sync_api import sync_playwright

    meta = json.loads((HERE / "meta.json").read_text(encoding="utf-8"))
    pdf = OUT / "講義.pdf"
    footer = ('<div style="width:100%;font-size:8px;color:#888;padding:0 14mm;display:flex;justify-content:space-between;'
              'font-family:-apple-system,\'PingFang TC\',\'Noto Sans TC\',\'Microsoft JhengHei\',sans-serif">'
              f'<span>{escape(meta["title"])}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>')
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.emulate_media(color_scheme="light")
        pg.goto(html_path.as_uri(), wait_until="networkidle")
        pg.pdf(path=str(pdf), format="A4", print_background=True, display_header_footer=True,
               header_template="<span></span>", footer_template=footer,
               margin={"top": "16mm", "bottom": "18mm", "left": "16mm", "right": "16mm"})
        b.close()
    return pdf


if __name__ == "__main__":
    h = build_html()
    print("網頁:", h)
    if "--pdf" in sys.argv:
        print("PDF :", build_pdf(h))
