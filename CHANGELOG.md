# Changelog

## 2.0.4 — 2026-12-08

### Added

- `hard-rules.md` 新增「××账 / ××表（非必要不用）」：默认改成普通人听得懂的直说；附负例「这个 IP 的账不在国内」
- `SKILL.md` 硬规则第 7 条挂钩该避坑

## 2.0.3 — 2026-12-05

### Removed

- 打星相关：README 软性 Star 邀请、Skill/hard-rules 中「催 Star / 打星弹窗」规则与话术

### Notes

- 版本检查（`check_update.sh` / 调用顺序第 0 步）保留不变

## 2.0.2 — 2026-12-05

### Added

- `metadata.source` / `metadata.changelog`：标明上游仓库，便于版本比对
- `tools/check_update.sh`：本地 vs GitHub `main` 的 `metadata.version` 比对（exit 0/1/2）
- `SKILL.md` 调用顺序第 0 步：有网时提示更新、不自动覆盖 `style/` 定制
- 硬规则与 `hard-rules.md`：禁止伪造弹窗、禁止在写作流程催 GitHub Star

### Changed

- README / `agents/deepseek.md`：强调 git 安装与升级命令；Star 仅作 README 软性邀请

## 2.0.1 — 2026-12-05

### Added

- 按 2.0 文风层结构重写「假靶 / 自我辩证」避坑：`style/hard-rules.md` 专节、`SKILL.md` 硬规则第 11 条、`decisions.md` / `style-index.md` / `voice-dna.md` 同步
- 负例/正例保留产业试写审稿场景（自捏「又砸钱搞动漫」读法）

### Notes

- 1.5.0 曾写入该禁区，2.0.0 架构拆分后遗失；本版按新目录补回

## 2.0.0 — 2026-12-05

### Changed

- 架构拆分：通用撰写方法论（路由 / 体裁 / 平台 / 视频 / 标题 / 模板 / 去 AI 味 / 自检）独立为 `professional-writing` skill；本 skill 只保留 BBGTALK 专属 `style/` 文风层。
- `style/` 新增：`columns.md`、`preferences.md`、`style-index.md`、`decisions.md`、`hard-rules.md`、`examples/`；`sources/`、`study/` 归入文风层。
- 新增去品牌化技法库 `professional-writing/references/techniques/`。
- 文风维护机制：改稿 / 口径 → `decisions.md` → 蒸馏进 `style-index.md` / `voice-dna.md` / `hard-rules.md`。

## 1.4.0 — 2026-12-05

### Added

- GMTK 第二张精读：`study-gmtk-kishotenketsu`（起承转结四拍）；刷新 `structure-gmtk` 双形态  
- Kurzgesagt：`structure-kurzgesagt` + `study-kurzgesagt-process`（公开流程 / 说明文冷开）  
- SEW：`study-sew-bleach-revisit`（纠错再评节奏）  
- 图文：`study-gi-ai-cloning-moat`（GamesIndustry.biz Opinion → 产业评论骨架）  
- `insight` / `reviews` / `video/scripts` 挂钩上述骨架  

## 1.3.2 — 2026-12-03

### Distribution

- 公开 GitHub：`liuhuaian01/bbgtalk-writing-skill`（DSH 市场发现）
- LICENSE 改为允许公开仓 / DSH 安装（仍非 OSI 开源）
- `agents/deepseek.md` / README 补市场安装说明

### Changed

- 写入已实测 RSS 清单 `tools/feeds.example.txt`（虎嗅/雷峰/36氪www/钛媒体/爱范儿/GameLook + 国际雷达源）
- `sources-text.md` 补 RSS 深度列；`public-study-limits` 约定本地成片训练素材暂缓、先公开学习  
- `learn_candidates.py`：短英文关键词按词界匹配；UA 微调

## 1.3.1 — 2026-12-03

### Changed

- 小Lin说学习样本改**近作**：新增 `study-xiaolin-gta-bet`、`study-xiaolin-recent-hot`；退役年度盘点卡  
- 刷新 `structure-xiaolin`：近作双形态（短商业叙事 / 硬核账户课 / 热点六步剖）  

## 1.3.0 — 2026-12-03

### Added

- `learning/public-study-limits.md`：公开自学边界 + 证据级别 L1–L4  
- 公开学习技法卡：小Lin说（后改为近作，见 1.3.1）、GMTK MDA、Asianometry TSMC 卡点叙事、木鱼主题切割  
- 明确：Agent 可访公开站/社媒提炼技法；不存全文/成片；L4 须主理人确认  

## 1.2.0 — 2026-12-03

### Added

- `rewrite-deai.md`：改写/去 AI 味诊断→改写顺序→句级替换→开篇对照  
- `topic-card.md`：选题卡模板  
- 结构范式：`structure-asianometry.md`、`structure-muyu.md`  
- 加厚 `genres/reviews.md`、`genres/people.md`、`platforms/social.md`  

### Changed

- `SKILL.md` 索引挂钩改写工序与选题卡  

## 1.1.0 — 2026-12-03

### Added

- `references/draft-checklist.md`：成稿硬规则/文风/视频交付自检；工作流强制挂钩  
- `learning/technique-card-text.md`：图文技法卡模板  
- `learning/cards/structure-xiaolin.md` · `structure-gmtk.md`：结构范式卡（只借讲法）  
- 视频：`scripts.md` 长文→口播工序、栏目口感、反模式、框架先行骨架；`planning.md` 一判多端  

### Changed

- `SKILL.md` / `00-routing.md` 交付前指向自检卡  

## 1.0.1 — 2026-12-03

### Added

- `assets/icon.png` / `icon-small.png` 技能图标；frontmatter `metadata.icon`；`agents/openai.yaml` 图标字段

## 1.0.0 — 2026-12-02

### Added

- BBGTALK writing skill：选题策划与撰写（图文多体裁、多平台、视频口播）
- `references/`：账号边界、路由、信源 S/A/B、文风 DNA、体裁、平台、视频、长文→多形式报道
- `references/learning/`：半自动学习流水线、图文源、国内外知识类博主池、待审表与视频技法卡
- `tools/learn_candidates.py`：公开 RSS → 待审 CSV（不存正文）
- 多平台安装说明：Cursor / WorkBuddy / DeepSeek Harness / Claude Code / Codex
- 专有许可 `LICENSE`（不开源）
- `tools/pack_release.sh`：私有发行 zip 打包

### Notes

- 运营 SOP / 发布追踪真源仍在本机运营工作区，本 Skill 不做运营闭环
- 学习流水线 v1 为半自动；技法回写须人工确认
