# bbgtalk-writing

<p align="center">
  <img src="assets/icon.svg" width="120" height="120" alt="bbgtalk-writing icon" />
</p>

**BBGTALK 专用写作 Skill（v1.4.0）** — 选题策划与撰写；在体裁 / 平台 / 视频差异中稳定 BBGTALK 文风。

**兼容：** Cursor · WorkBuddy · DeepSeek Harness · Claude Code · Codex  
**许可：** 专有（Source Available，见 `LICENSE`） · **版权：** BBGTALK  
**DSH：** Topics 请标 `dsh-plugin` · `deepseek-harness` · `agent-skill`

**不做：** 发布追踪、热点运营闭环（→ 运营真源）。

---

## DeepSeek Harness / DSH 安装

```bash
# 项目级（推荐）
git clone https://github.com/liuhuaian01/bbgtalk-writing-skill.git .dsh/skills/bbgtalk-writing

# 或用户级
git clone https://github.com/liuhuaian01/bbgtalk-writing-skill.git ~/.dsh/skills/bbgtalk-writing
```

目录内须直接有 `SKILL.md`（单层包，勿再嵌套）。详见 `agents/deepseek.md`。

也可从 [Releases](https://github.com/liuhuaian01/bbgtalk-writing-skill/releases) 下载 zip：

```bash
unzip bbgtalk-writing-*.zip -d .dsh/skills/
```

---

## 目录

```text
bbgtalk-writing/
├── SKILL.md
├── LICENSE
├── CHANGELOG.md
├── README.md
├── assets/          # icon.svg / icon.png
├── agents/          # deepseek / workbuddy / openai 适配说明
├── tools/           # learn_candidates、feeds、pack_release
└── references/      # 边界、路由、体裁、平台、视频、学习池
```

---

## 其他平台

| 平台 | 安装路径 |
|------|----------|
| **DeepSeek Harness** | `.dsh/skills/bbgtalk-writing/` 或 `.agents/skills/…` |
| **WorkBuddy** | `~/.workbuddy/skills/bbgtalk-writing/` |
| **Claude Code** | `~/.claude/skills/bbgtalk-writing/` |
| **Cursor** | 项目 `.agents/skills/bbgtalk-writing/` |
| **Codex** | 见 `agents/openai.yaml` |

本地打包：`bash tools/pack_release.sh` → `dist/bbgtalk-writing-<ver>.zip`

---

## 许可

见 `LICENSE`。允许公开 GitHub / DSH 市场发现与安装；禁止伪开源再授权与转售。
