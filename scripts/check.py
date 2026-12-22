#!/usr/bin/env python3
"""檢查 data/teams.js。加 --publish 代表發布前檢查（要求所有團隊已同意公開）。"""
import json
import re
import sys
from pathlib import Path

import build

ROOT = Path(__file__).resolve().parent.parent
FIELDS = {"id", "name", "sector", "cohort", "summary", "website", "consent", "demo_day", "updated", "intro", "news"}
SECTORS = {"Semiconductor / AI Chip Design", "Physical AI / Robotics", "AI Social", "Industrial AI", "AI Application", "AI Infrastructure", "Undisclosed"}
SENSITIVE = re.compile(r"估值|募資|營收|MRR|US\$|萬美元|@[\w.-]+\.\w+|09\d{8}")


PLACEHOLDER = re.compile(r"待確認|待核實|待補|待團隊|預覽版")


def main():
    text = (ROOT / "data/teams.js").read_text(encoding="utf-8")
    teams = json.loads(text[text.index("["):text.rindex("]") + 1])
    errors, seen = [], set()

    for t in teams:
        who = t.get("id", "?")
        if set(t) != FIELDS:
            errors.append(f"{who}: 欄位缺少或多出 {sorted(set(t) ^ FIELDS)}")
            continue
        if who in seen or not re.fullmatch(r"[a-z0-9-]+", who):
            errors.append(f"{who}: id 重複或格式錯誤")
        seen.add(who)
        if t["cohort"] not in {"2026", "2027"}:
            errors.append(f"{who}: cohort 只能是 2026 或 2027")
        if t["sector"] not in SECTORS:
            errors.append(f"{who}: sector 不在允許清單")
        if not 0 < len(t["summary"]) <= 60:
            errors.append(f"{who}: summary 需為 1–60 字（目前 {len(t['summary'])}）")
        if not (ROOT / "raw" / f"{who}.md").exists():
            errors.append(f"{who}: 缺少 raw/{who}.md 來源檔")
        if SENSITIVE.search(t["intro"]):
            errors.append(f"{who}: intro 疑似含敏感資訊")
        if SENSITIVE.search(t["summary"]):
            errors.append(f"{who}: summary 疑似含敏感資訊")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", t["updated"]):
            errors.append(f"{who}: updated 格式應為 YYYY-MM-DD")

    if "--publish" in sys.argv:
        for p in build.pages():
            if p["consent"] is not True:
                errors.append(f"wiki/{p['id']}.md: 尚未同意公開，發布前要從 wiki 與 raw 移除")

    for name in ("index.html", "data/teams.js", "data/site.js"):
        if PLACEHOLDER.search((ROOT / name).read_text(encoding="utf-8")):
            errors.append(f"{name}: 含有未完成的字樣")

    # 不可公開的名稱清單放在專案資料夾「外面」，有的話才檢查。
    banned_file = ROOT.parent / "private/banned_names.txt"
    if banned_file.exists():
        banned = [w.strip().lower() for w in banned_file.read_text(encoding="utf-8").splitlines() if w.strip()]
        for path in ROOT.rglob("*"):
            if path.is_file() and ".git" not in path.parts:
                content = (path.name + path.read_text(encoding="utf-8", errors="ignore")).lower()
                if any(w in content for w in banned):
                    errors.append(f"{path.relative_to(ROOT)}: 含有不可公開的名稱")

    for e in errors:
        print("✗", e)
    print(f"{len(teams)} 個團隊，{len(errors)} 個問題")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
