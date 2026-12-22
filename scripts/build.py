#!/usr/bin/env python3
"""把 wiki/*.md 整理成網站資料 data/teams.js 與目錄 wiki/index.md。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEYS = ("name", "sector", "cohort", "summary", "website", "consent", "demo_day", "updated")


def read_page(path):
    _, head, body = path.read_text(encoding="utf-8").split("---\n", 2)
    meta = {k: json.loads(v) for k, v in (line.split(": ", 1) for line in head.strip().splitlines())}
    intro, news_text = body.split("## 基本介紹\n", 1)[1].split("## 新聞摘要\n", 1)
    news = []
    for line in news_text.splitlines():
        if line.startswith("- "):
            date, title, url = line[2:].split("｜", 2)
            news.append({"date": date, "title": title, "url": url})
    return {"id": path.stem, **{k: meta[k] for k in KEYS}, "intro": intro.strip(), "news": news}


def pages():
    skip = {"index.md", "log.md", "about.md"}
    return [read_page(p) for p in sorted((ROOT / "wiki").glob("*.md")) if p.name not in skip]


def site():
    text = (ROOT / "wiki/about.md").read_text(encoding="utf-8")
    parts = dict(block.split("\n", 1) for block in text.split("\n## ")[1:])
    parts = {k: v.strip() for k, v in parts.items()}
    lead, intro = parts.pop("標語"), parts.pop("簡介")
    email = parts.pop("聯絡信箱")
    return {"email": email, "lead": lead, "intro": intro, "sections": [{"title": k, "text": v} for k, v in parts.items()]}


def main():
    head = "// 由 scripts/build.py 產生，請改 wiki/\n"
    (ROOT / "data/site.js").write_text(f"{head}window.SITE = {json.dumps(site(), ensure_ascii=False, indent=2)};\n", encoding="utf-8")
    public = [t for t in pages() if t["consent"] is True]  # 未同意公開的不放上網站
    rows = ",\n".join("  " + json.dumps(t, ensure_ascii=False) for t in public)
    (ROOT / "data/teams.js").write_text(f"// 由 scripts/build.py 產生，請改 wiki/\nwindow.TEAMS = [\n{rows}\n];\n", encoding="utf-8")
    lines = "".join(f"- [{t['name']}]({t['id']}.md)｜{t['sector']}｜{t['summary']}\n" for t in public)
    (ROOT / "wiki/index.md").write_text(f"# 團隊目錄\n\n{lines}", encoding="utf-8")
    print(f"已產生 {len(public)} 個團隊")


if __name__ == "__main__":
    main()
