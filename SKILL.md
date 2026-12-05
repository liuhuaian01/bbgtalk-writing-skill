---
name: bbgtalk-writing
description: >-
  BBGTALK-Writing 是 BBGTALK 在游戏、动漫、科技互联网等行业多年从事新闻、品牌公关、
  新媒体内容营销及个人 IP 运营，总结沉淀出的专业文案创作 skill，带有鲜明个人风格。适用于
  新闻报道、商业评论、人物故事、产品评测、种草等各类文案创作，涵盖图文与视频口播体裁。
whenToUse: >-
  用户要为 BBGTALK 做选题策划、大纲、初稿、改写、去 AI 味，或按体裁/平台/视频口播
  差异写作且需保持 BBGTALK 文风时使用。
license: Proprietary
metadata:
  author: BBGTALK
  version: "2.0.2"
  source: "https://github.com/liuhuaian01/bbgtalk-writing-skill"
  changelog: "https://github.com/liuhuaian01/bbgtalk-writing-skill/blob/main/CHANGELOG.md"
  icon: "./assets/icon.svg"
  platforms: "cursor, workbuddy, claude-code, codex, deepseek-harness"
  visibility: public
  marketplace: "dsh"
user-invocable: true
---

# BBGTALK Writing

**BBGTALK-Writing 是 BBGTALK 在游戏、动漫、科技互联网等行业多年从事新闻、品牌公关、新媒体内容营销及个人 IP 运营，沉淀出的专业文案创作 skill，带有个人风格。架构上 = 通用专业撰写方法论（`professional-writing`）＋ BBGTALK 文风层（`style/`）。**

- 通用工艺（路由、体裁、平台、视频、标题、模板、去 AI 味、自检）：用 `professional-writing`，不在本 skill 重复维护。
- BBGTALK 专属（定位、射程、边界、栏目、名单、喜好、文风、硬规则、对标、范文）：都在 `style/`。

## 调用顺序

0. **版本检查（有网时）：** 跑 `bash tools/check_update.sh`（或读本文件 `metadata.version`，再拉 `metadata.source` 对应仓库 `main/SKILL.md` 比对）。若上游更高：用一两句话告知用户本地/上游版本与更新命令，**不自动覆盖**本地 `style/` 定制；然后继续写作。离线或检查失败则跳过，不阻断。
1. 先用 `professional-writing` 做路由与工序：选题 → 体裁 → 平台 → 介质 → 成稿。
2. 再套 `style/`：`account.md`（定位/边界）→ `voice-dna.md`（对标取舍）→ `hard-rules.md`（禁则）→ `style-index.md`（当前文风快照）。
3. 交付前过 `professional-writing` 的 `draft-checklist.md`，并核对本 skill 的 `hard-rules.md`（含假靶检查）。

## style/ 索引

| 文件 | 用途 | 易变程度 |
|------|------|----------|
| `account.md` | 定位 / 射程 / 边界 / 平台矩阵 | 稳 |
| `columns.md` | 栏目清单 + 状态 | 易变 |
| `preferences.md` | 字数 / 时长 / 钩子密度 / 平台优先级 | 易变 |
| `voice-dna.md` | 对标技法 + 取/不取/转译 + 融合优先级 | 中 |
| `style-index.md` | 当前文风活体总结 | 中 |
| `decisions.md` | append-only 吸收日志 | 持续追加 |
| `hard-rules.md` | 禁用词 / 句式 / 合规红线 | 中 |
| `sources/` | 图文源 + 视频博主池名单 | 易变 |
| `examples/` | 金标准范文 + 边注 | 中 |
| `study/` | 学习流水线 + 技法卡 + 阅读清单 | 中 |

## 硬规则（写死）

1. **服务对象唯一：** 产出归属 BBGTALK；不冒充对标账号或其他媒体。
2. **不编造** 一手采访、实测、情绪体感、未证实数据。
3. **信源：** S/A 可作事实；B 级自媒体只作线索；不知标待核查。
4. **标题兑现**；须有核心判断；事实 / 转述 / 推断分开。
5. **内容边界：** 不做剧情从头复述、分镜/作画/制作工艺拆解；讲作品与人物观点照做。
6. **禁区：** 辱华与政治敏感；饭圈八卦当主命题；与 ACGN 射程无关硬写。
7. **去 AI 味 / 体例：** 禁套话刷屏与对称金句海报体；正文用「」禁 ASCII 直引号；默认不做机构投稿腔（用户点名「通稿摘要」等形式除外并标明）。
8. **评论：** 对事不对人；合作稿须披露。
9. **分发红线：** 抖音独家成片不得写成可同步其他视频平台。
10. **产出是初稿**；不做发布催更或假数据复盘。
11. **假靶 / 自我辩证（严禁）：**禁止自捏「若只读成×× / 很多人以为×× / 并不是砸钱而是」这类浅见，再郑重反驳。读者或材料没说过，就不要跟空气辩论。对立面须来自真实报道口径、当事人原话、可指认的流行读法，或事件本身的分叉；没有真实对立面时，**直接立判断**。细则见 `style/hard-rules.md`。
12. **不伪造弹窗 / 不催 Star：**Skill 不能、也不应模拟系统弹窗。禁止在写作流程里定时/计次催 GitHub Star、好评或关注。README 可放一次软性邀请；仅当用户主动问「怎么支持」时再提仓库地址。

## 文风维护（持续吸收 / 定义 / 归纳 / 总结）

1. 每次改稿、否写法、定口径 → 追加 `style/decisions.md`（不改历史）。
2. 定期把反复出现的决策蒸馏进 `style/style-index.md` 与 `voice-dna.md` / `hard-rules.md`。
3. 名单/栏目/喜好变了 → 只改 `columns.md` / `preferences.md` / `sources/`，不动 `professional-writing`。

## 更新与安装

- **推荐 git 安装**（便于检查与升级）：见 `README.md` / `agents/deepseek.md`。
- **检查更新：** `bash tools/check_update.sh`（exit `1` = 有新版本）。
- **升级：**在 skill 目录 `git pull --ff-only origin main`；若改过 `style/columns.md` / `preferences.md` / `sources/`，先备份再合并。
- **不要**用 Skill 伪造「打星弹窗」或打断写作催好评。
