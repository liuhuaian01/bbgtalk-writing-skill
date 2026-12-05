# bbgtalk-writing

<p align="center">
  <img src="assets/icon.svg" width="120" height="120" alt="bbgtalk-writing icon" />
</p>

**BBGTALK 专用写作 Skill（v2.0.2）** — 选题策划与撰写；在体裁 / 平台 / 视频差异中稳定 BBGTALK 文风。

**架构：** 通用撰写方法论（独立的 `professional-writing` skill）＋ 本目录的 `style/`（BBGTALK 专属喜好与文风层）。改名单/栏目/喜好只动 `style/`，不碰通用 skill。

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


## 检查更新 / 升级

**推荐用 git 安装**（zip 拷贝无法可靠比对上游）。

```bash
# 检查（exit 1 = 有新版本；2 = 网络失败）
bash tools/check_update.sh

# 升级（保留前请备份你改过的 style/columns|preferences|sources）
cd .dsh/skills/bbgtalk-writing   # 或你的安装路径
git fetch origin && git pull --ff-only origin main
```

Agent 在有网时应按 `SKILL.md` 调用顺序第 0 步提示版本差异，**不会自动覆盖**本地文风定制。

### 关于 Star / 好评

Skill **不能**弹出 Cursor 或系统级窗口。也不应在写作流程里按使用时长催 GitHub Star。  
若愿意支持，可自行给仓库点 Star：https://github.com/liuhuaian01/bbgtalk-writing-skill

---
## 目录

```text
bbgtalk-writing/
├── SKILL.md          # BBGTALK 入口：professional-writing + style/
├── LICENSE
├── CHANGELOG.md
├── README.md
├── assets/          # icon
├── agents/          # deepseek / workbuddy / openai 适配说明
├── tools/           # learn_candidates、feeds、pack_release
└── style/           # BBGTALK 专属文风层
    ├── account.md   # 定位 / 射程 / 边界 / 平台矩阵
    ├── columns.md   # 栏目清单 + 状态（易变）
    ├── preferences.md
    ├── voice-dna.md
    ├── style-index.md
    ├── decisions.md
    ├── hard-rules.md
    ├── sources/     # 图文源 + 视频博主池名单（易变）
    ├── examples/    # 金标准范文
    └── study/       # 学习流水线 + 技法卡 + 阅读清单
```

通用工艺（路由、体裁、平台、视频、标题、模板、去 AI 味、自检、技法库）在独立的 `professional-writing` skill 内，不在本目录。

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
