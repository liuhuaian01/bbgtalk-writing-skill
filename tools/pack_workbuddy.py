#!/usr/bin/env python3
"""Build a WorkBuddy open-platform compliant zip from this skill tree."""
from __future__ import annotations

import argparse
import re
import shutil
import zipfile
from pathlib import Path

try:
    import yaml
except ImportError as e:  # pragma: no cover
    raise SystemExit("PyYAML required: pip install pyyaml") from e

ROOT = Path(__file__).resolve().parents[1]


def build(out: Path, version: str | None = None) -> Path:
    stage_root = out.parent / f".stage-{out.stem}"
    stage = stage_root / "bbgtalk-writing"
    if stage_root.exists():
        shutil.rmtree(stage_root)
    refs = stage / "references"
    scripts = stage / "scripts"
    assets = stage / "assets"
    for d in (refs, scripts, assets):
        d.mkdir(parents=True)

    style = ROOT / "style"
    for p in style.iterdir():
        if p.is_file() and p.suffix == ".md":
            shutil.copy2(p, refs / p.name)
    for p in (style / "sources").glob("*"):
        if p.is_file():
            shutil.copy2(p, refs / f"sources-{p.name}")
    ex = style / "examples"
    if ex.exists():
        for p in ex.glob("*"):
            if p.is_file():
                shutil.copy2(p, refs / f"examples-{p.name}")
    study = style / "study"
    for p in study.iterdir():
        if p.is_file():
            shutil.copy2(p, refs / f"study-{p.name}")
        elif p.is_dir() and p.name == "cards":
            for c in p.glob("*.md"):
                shutil.copy2(c, refs / f"study-card-{c.name}")
    for p in (ROOT / "tools").iterdir():
        if p.is_file() and p.name not in {"pack_release.sh", "pack_workbuddy.py"}:
            shutil.copy2(p, scripts / p.name)
    for p in (ROOT / "assets").iterdir():
        if p.is_file():
            shutil.copy2(p, assets / p.name)
    for p in (ROOT / "agents").iterdir():
        if p.is_file():
            shutil.copy2(p, refs / f"agents-{p.name}")
    for name in ("LICENSE", "CHANGELOG.md", "README.md"):
        shutil.copy2(ROOT / name, stage / name)

    raw = (ROOT / "SKILL.md").read_text()
    meta_v = None
    m = re.search(r'version:\s*"([^"]+)"', raw) or re.search(r"^version:\s*([^\s]+)", raw, re.M)
    if m:
        meta_v = m.group(1).strip().strip('"')
    ver = version or meta_v or "0.0.0"

    body = re.sub(r"^---\n.*?\n---\n", "", raw, count=1, flags=re.S) if raw.startswith("---") else raw
    for a, b in [
        ("`style/account.md`", "`references/account.md`"),
        ("`style/voice-dna.md`", "`references/voice-dna.md`"),
        ("`style/hard-rules.md`", "`references/hard-rules.md`"),
        ("`style/style-index.md`", "`references/style-index.md`"),
        ("`style/decisions.md`", "`references/decisions.md`"),
        ("`style/columns.md`", "`references/columns.md`"),
        ("`style/preferences.md`", "`references/preferences.md`"),
        ("`style/`", "`references/`"),
        ("style/columns.md", "references/columns.md"),
        ("style/preferences.md", "references/preferences.md"),
        ("style/sources/", "references/sources-"),
        ("`bash tools/check_update.sh`", "`bash scripts/check_update.sh`"),
        ("tools/check_update.sh", "scripts/check_update.sh"),
        ("`tools/`", "`scripts/`"),
        ("`README.md` / `agents/deepseek.md`", "`README.md` / `references/agents-deepseek.md`"),
    ]:
        body = body.replace(a, b)

    fm = {
        "name": "bbgtalk-writing",
        "display_name": "BBGTALK 写作",
        "display_name_en": "BBGTALK Writing",
        "description": "为 BBGTALK 做选题策划、大纲、初稿、改写与去 AI 味；覆盖新闻评论、人物故事、产品评测、种草与视频口播。触发词：BBGTALK、公众号文案、产业观察、口播脚本、去AI味、种草文案。",
        "description_zh": "BBGTALK 专用写作技能：选题策划与成稿，稳定账号文风，覆盖图文与短视频口播。",
        "description_en": "BBGTALK writing skill for topic planning and drafting across articles and short-video scripts, with a stable house style.",
        "examples_zh": [
            "用 BBGTALK 风格写一篇日本内容产业政策观察",
            "把这篇素材改成公众号产业稿并去 AI 味",
            "按 BBGTALK 口播写一条抖音选题和脚本",
        ],
        "examples_en": [
            "Draft a BBGTALK industry commentary from these notes",
            "Rewrite this draft to remove AI tone for WeChat",
            "Write a Douyin script in BBGTALK voice",
        ],
        "version": ver,
        "author": "BBGTALK",
    }
    fm_yaml = yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, default_flow_style=False).strip()
    text = f"---\n{fm_yaml}\n---\n\n{body.lstrip()}"
    note = (
        "> 本包为 WorkBuddy 市场发行适配版：文风材料在 `references/`，脚本在 `scripts/`。"
        "通用工艺仍依赖可选的 `professional-writing` skill；未安装时按本包硬规则与 references 直接成稿。\n\n"
    )
    text = text.replace("# BBGTALK Writing\n\n", "# BBGTALK Writing\n\n" + note, 1)
    (stage / "SKILL.md").write_text(text)

    deep = [str(p.relative_to(stage)) for p in stage.rglob("*") if p.is_file() and len(p.relative_to(stage).parts) > 2]
    if deep:
        raise SystemExit(f"WorkBuddy depth>2: {deep[:5]}")
    required = ["name", "display_name", "display_name_en", "description", "description_zh", "description_en", "version", "author"]
    parsed = yaml.safe_load(text.split("---\n", 2)[1])
    missing = [k for k in required if not parsed.get(k)]
    if missing:
        raise SystemExit(f"missing frontmatter: {missing}")

    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(stage.rglob("*")):
            if p.is_file():
                zf.write(p, (Path("bbgtalk-writing") / p.relative_to(stage)).as_posix())
    shutil.rmtree(stage_root)
    print(out)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=ROOT.parents[2] / "dist" / "bbgtalk-writing-workbuddy.zip")
    ap.add_argument("--version", default=None)
    args = ap.parse_args()
    build(args.out, args.version)


if __name__ == "__main__":
    main()
