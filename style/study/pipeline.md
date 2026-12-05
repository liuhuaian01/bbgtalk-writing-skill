# 优质样本学习流水线 v1

**目标：** 从公开图文源与知识类视频博主中，**半自动**筛出候选 → 人工确认 → 只沉淀**技法**进 Skill（不转载全文/成片）。

**本 Skill 职责：** 选题策划与撰写。本流水线是「给写作 Skill 喂养样本」的辅助，不是运营发布系统。

---

## 原则（写死）

1. **不存原文/成片/完整字幕库**；只存链接、元数据、技法摘要。  
2. **B 级自媒体叙事可学结构，不可当事实源**（与 `sourcing-checklist.md` 一致）。  
3. **付费墙/登录墙：** 无合法权限则只记公开标题与链接，或跳过。  
4. **人工闸门：** 自动阶段只出「待审清单」；精读回写须确认。  
5. **服务 BBGTALK：** 优先 ACGN / AI 漫剧 / 影视短剧 / 科技商业外溢；纯无关爆款可学钩子但降权。

---

## 阶段

```
配置源（sources-*.md）
  → 拉取候选（tools/learn_candidates.py 或手工）
  → 粗打分 + 去重
  → 写出待审表（queue/ 或粘贴模板）
  → 主理人/编辑确认「精读」
  → 技法卡回写 voice-dna / genres / video / study/reading-log
```

### A. 图文

见 `sources/text.md`。  
打分维度（0–2 分累加，**默认 ≥4 进待审**；`--min-score` 可调）：

| 维 | 看什么 |
|----|--------|
| 相关 | 是否命中 BBGTALK 射程 |
| 增量 | 是否有机制/多方/非通稿感 |
| 可学 | 开篇、结构、证据、标题是否有可迁移点 |
| 可信 | 是否偏 S/A；若仅 B 级则降权且标注「只学结构」 |

脚本：`python tools/learn_candidates.py --feeds tools/feeds.example.txt --out queue.csv`

### B. 视频（知识类博主）

见 `sources/video-creators.md`。  
候选：博主池内近期公开视频 → 元数据粗筛 → 有字幕/ASR 再拆口播结构。  
拆解输出：**视频技法卡**（钩子、框架、证据类型、节奏、收束、勿学项）→ 进 `study/reading-log` 或 `video/` 附录。

---

## 回写格式（精读后）

```markdown
### [源/博主] 《标题或视频名》
- 链接：
- 体裁标签：
- 可借：…
- 不借：…
- 回写位置：voice-dna / genres/xxx / video/xxx
```

---

## 目录

| 文件 | 用途 |
|------|------|
| `pipeline.md` | 本说明 |
| `sources/text.md` | 图文源名单与抓取提示 |
| `sources/video-creators.md` | 国内外知识类博主池 |
| `queue-template.md` | 待审表模板 |
| `technique-card-video.md` | 单条视频拆解卡模板 |
| `technique-card-text.md` | 单条图文拆解卡模板 |
| `cards/` | 结构范式卡 + 公开学习技法卡（非成片全文） |
| `public-study-limits.md` | Agent 自学边界与证据级别 L1–L4 |
| `../../tools/learn_candidates.py` | v1 候选脚本（RSS → 待审 CSV） |
| `../../tools/feeds.example.txt` | 示例 feed 列表（运行前核实） |

### 已沉淀结构范式（v1.1）

| 卡 | 用途 |
|----|------|
| `cards/structure-xiaolin.md` | 近作双形态：短商业叙事 / 硬核账户课 / 热点六步剖 |
| `cards/structure-gmtk.md` | 双形态：MDA 分析框架 / 起承转结四拍 |
| `cards/structure-asianometry.md` | 「产业链卡点」产业深挖骨架 |
| `cards/structure-muyu.md` | 作品讨论：主题层 vs 剧情层切割 |
| `cards/study-xiaolin-gta-bet.md` | L2：近作 GTA 短商业叙事 TOC（非年度） |
| `cards/study-xiaolin-recent-hot.md` | L2/L1：2026 秋冬近作对照 TOC |
| `cards/study-gmtk-mda.md` | L3：MDA 框架→旋钮实验 |
| `cards/study-gmtk-kishotenketsu.md` | L3：Mario 四拍 / 起承转结 |
| `cards/structure-kurzgesagt.md` | 说明文冷开→机制分层→扭转收束 |
| `cards/study-kurzgesagt-process.md` | L2：官方研究→多稿剧本流程 |
| `cards/study-sew-bleach-revisit.md` | L2–L3：纠错再评开场链 |
| `cards/study-gi-ai-cloning-moat.md` | L3：产业 Opinion 护城河骨架 |
| `cards/study-asianometry-tsmc-copper.md` | L3：卡点类比→约束→超车窗 |
| `cards/study-muyu-theme-cut.md` | L2：简介时间码切开剧情/解析 |

Agent 可按 `public-study-limits.md` **自行访问公开页**继续补卡；升 L4 须主理人确认。
