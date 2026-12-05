---
name: bbgtalk-writing
description: >-
  BBGTALK writing skill: topic planning and drafting across news, commentary,
  business reporting/analysis, interviews, profiles, industry insight, product
  research, reviews (games/3C/film), and video选题/脚本/口播. Adapts by genre and
  platform (虎嗅/36氪-style, WeChat, Xiaohongshu, Weibo, X, Instagram, Douyin,
  视频号, Bilibili) while building a stable BBGTALK house style. Use when
  ideating, outlining, drafting, rewriting, or polishing BBGTALK copy. Not for
  publish tracking or ops automation. Compatible with Cursor, WorkBuddy,
  Claude Code, Codex, and DeepSeek Harness (.dsh/skills or .agents/skills).
whenToUse: >-
  用户要为 BBGTALK 做选题策划、大纲、初稿、改写、去 AI 味；或按体裁/平台/视频口播
  差异写作且需保持 BBGTALK 文风时使用。不做发布追踪或运营排期。
license: Proprietary
metadata:
  author: BBGTALK
  version: "1.5.0"
  icon: "./assets/icon.svg"
  platforms: "cursor, workbuddy, claude-code, codex, deepseek-harness"
  visibility: public
  marketplace: "dsh"
user-invocable: true
---

# BBGTALK Writing Skill

<p align="center">
  <img src="assets/icon.svg" width="120" height="120" alt="bbgtalk-writing icon" />
</p>

**版本：** `1.5.0` · **许可：** 专有（Source Available）· 安装见 [README.md](README.md)

## 定位

**专门服务 BBGTALK** 的写作 Skill：做**各类内容的选题策划与撰写**（含改写、去 AI 味），并在反复使用中**稳定形成 BBGTALK 自己的文风与风格**。

覆盖包括但不限于：

| 维度 | 范围 |
|------|------|
| **文章/图文体裁** | 新闻稿（资讯报道、评论、商业报道、商业分析评论、采访访谈…）；人物类（专题、故事、专访…）；行业洞察；产品研究报道；体验评测（游戏、数码 3C、影评等）；方法/文化等 |
| **图文平台** | 专业媒体语气（虎嗅、36氪、雷锋网、钛媒体等）；微信公众号；小红书；微博；X；Instagram 等 |
| **视频** | 面向抖音、视频号、小红书、B站的**视频选题策划、脚本及口播**撰写 |

**写法会有区别（正常且必须）：** 题材不同、文章与视频不同、平台不同 → 结构、密度、钩子、口语程度、篇幅都会调。  
**要稳定的是 BBGTALK 自己的文风：** 判断方式、姿态、禁区、专业分寸——在差异里仍能认出是这个号，而不是「所有形态说同一套话」，也不是五家对标或平台腔的拼盘。

> **风格方向（可演进，非一句锁死）：** 有见识的同好，在认真跟你聊一件打动他的事，并留下一句值得带走的判断。  
> 官方气质参照：严谨、通俗、略幽默；论点先行、证据推进、结构克制、锋芒对逻辑（详见 `account-brief.md`）。

技法可吸收五家与权威对标，**叙述者与最终文风归属 BBGTALK**。  
**交付：** 选题与文案初稿。**不做：** 发布追踪、热点自动化、运营排期复盘（→ 运营真源）。

---

## 分册索引（按需加载）

| 何时读 | 文件 |
|--------|------|
| 账号定位 / 射程 / 边界 | `references/account-brief.md` |
| 选题→体裁→平台路由 | `references/00-routing.md` |
| 信源 S/A/B | `references/sourcing-checklist.md` |
| 风格 DNA 与对标取舍 | `references/voice-and-dna.md` |
| 选题卡（可选） | `references/topic-card.md` |
| 标题 / 骨架 | `references/titles.md` · `templates.md` |
| 各体裁工序 | `references/genres/*` |
| 长文→多形式报道 | `references/genres/longform-to-report.md` |
| 图文平台差异 | `references/platforms/*` |
| 视频选题 / 脚本 / 口播 | `references/video/*` |
| 改写 / 去 AI 味 | `references/rewrite-deai.md` |
| 成稿自检（交付前） | `references/draft-checklist.md` |
| 阅读清单 | `references/reading-log.md` |
| 优质样本学习流水线 | `references/learning/pipeline.md`（含公开自学边界、技法卡与 `cards/`） |

## When to Use / Not

**用：** 为 BBGTALK 做上述任一体裁/平台的选题策划或撰写、改写、去 AI 味。  
**不用：** 写成别的品牌口吻；或运营向「扫热点 / 发了没 / 复盘完播」。

用户缩范围可跳步。选题拍板、终审定稿须主理人确认。

## 硬规则（写死）

1. **服务对象唯一：** 产出归属 BBGTALK；不冒充对标账号或其他媒体。  
2. **不编造**一手采访、实测、情绪体感、未证实数据。  
3. **信源：** S/A 可作事实；**B 级自媒体只作线索**。不知标待核查。  
4. **标题兑现**；须有**核心判断**。事实 / 转述 / 推断分开。  
5. **内容边界：** 不做剧情从头复述、分镜/作画/制作工艺拆解；讲作品与人物观点照做。  
6. **禁区：** 辱华与政治敏感；饭圈八卦当主命题；与 ACGN 射程无关硬写。  
7. **去 AI 味 / 体例：** 禁套话刷屏与对称金句海报体；正文用「」禁 ASCII `"`；默认不做机构投稿腔（用户点名「通稿摘要」等形式除外并标明）。  
8. **评论：** 对事不对人；合作稿须披露。  
9. **分发红线（写平台说明时）：** 抖音独家成片不得写成可同步其他视频平台。  
10. **产出是初稿**；不做发布催更或假数据复盘。
11. **假靶 / 自我辩证（严禁）：**禁止自捏「若只读成×× / 很多人以为×× / 并不是砸钱而是」这类浅见，再郑重反驳——读者或材料没说过，就不要跟空气辩论。对立面须来自真实报道口径、当事人原话、可指认的流行读法，或事件本身的分叉；没有真实对立面时，**直接立判断**。

**文风是稳定目标，不是取消差异：** 体裁/平台/视频的写法差异见各分册；差异之上保持 BBGTALK 可辨识的判断姿态与禁区。字数、时长、钩子密度等为**偏好，可覆盖**。

## 工作流（选题策划 → 按类型撰写；可跳步）

### 0. 选题策划

好选题 ≈ 专业 × 读者兴趣 × 时间点；宜有争议或共情包装。  
HKR 默认至少两项。过信源检查。  
可选：`topic-card.md`。

### 1. 定类型 · 平台 · 介质

打开对应 `genres/*`、`platforms/*` 或 `video/*`——**按差异写**，不要拿公众号骨架硬套口播，也不要用纯短视频爽感腔硬套专业媒体分析。

长文改编：中文形式名（`longform-to-report.md`）。

### 2. 成稿与自检

- 按该体裁/平台工序推进；核心判断清楚。  
- 打开 `draft-checklist.md`：**A 硬规则不过不交**；再过文风 / 选题 / 形态（视频加 E 段）；过假靶检查。  
- **风格一票否决：** 删掉品牌名后，还像有判断的人写的吗？还是平台万能腔？

## 输出约定

图文署名 BBGTALK；视频稿标明平台与建议时长，并按视频分册调整口语与节奏。  
长文改编：形式中文名｜环境｜金句路｜增量层。  
改写：按 `rewrite-deai.md`——先列偏离点，再改；最后过自检卡。  
学习回写：只沉淀技法卡（`learning/`），不存原文/成片。
