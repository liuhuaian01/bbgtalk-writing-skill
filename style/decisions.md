# BBGTALK 改稿 / 口径决策日志（append-only）

> 追加，不改历史。每次主理人改稿、否写法、定口径、换对标，都追加一条，再定期蒸馏进 `style-index.md` / `voice-dna.md` / `hard-rules.md`。

## 格式

### YYYY-MM-DD 主题

- 决定：…
- 依据/场景：…
- 沉淀到：style-index / voice-dna / hard-rules / columns / preferences / sources

## 历史基线（从 study/reading-log 各轮提炼）

### 2026-12-03 小Lin说改学近作

- 决定：不拆年度盘点；改学近作 GTA 短商业叙事与秋冬热点对照。
- 沉淀到：study/reading-log.md、study/cards/

### 2026-12-03 公开学习边界

- 决定：Agent 可访公开页提炼 ≤L3 技法；不存原文/成片；L4 须主理人确认。
- 沉淀到：study/public-study-limits.md

### 2026-12-05 视频精读补齐

- 决定：补 GMTK 起承转结、Kurzgesagt 说明文冷开、SEW 纠错再评、GI 护城河。
- 沉淀到：study/cards/、voice-dna.md

### 2026-12-05 架构拆分

- 决定：通用撰写方法论与 BBGTALK 文风分层；名单/栏目/喜好易变项单独维护。
- 沉淀到：SKILL.md、style/

### 2026-12-05 禁假靶 / 自我辩证

- 决定：禁止自设无人持有的「错误读法」再自我反驳；对立面须来自真实口径或事件分叉，否则直接立判断。
- 依据/场景：产业观察试写开篇「若只读成日本又砸钱搞动漫」被主理人否掉——读者没人这么说。
- 沉淀到：hard-rules.md、SKILL.md 硬规则第 11 条、style-index.md、voice-dna.md

### 2026-12-05 版本检查 + 不催 Star

- 决定：用 `metadata.source` + `tools/check_update.sh` 做上游比对；有新版本只告知、不自动覆盖 `style/` 定制。不做系统弹窗、不在写作流程催 GitHub Star。
- 依据/场景：安装方需要知道是否过期；Skill 无 UI 弹窗能力，催星会打断写作且像运营骚扰。
- 沉淀到：SKILL.md、hard-rules.md、tools/check_update.sh、README

### 2026-12-05 取消打星相关

- 决定：不做 GitHub Star 邀请（含 README 软性邀请与 Agent 话术）；相关规则与文案全部撤下。版本检查机制保留。
- 沉淀到：SKILL.md、hard-rules.md、README、CHANGELOG

### 2026-12-08 非必要不用「××账 / ××表」

- 决定：默认不用「××账」「××表」这类半截黑话；非必要就改成普通读者、正常编辑能懂的直说。不是绝对禁用，但 AI 高频甩这类词时优先改掉。
- 依据/场景：主理人指出「这个 IP 的账不在国内」说了等于没说，正常人不会这么写。
- 沉淀到：hard-rules.md、SKILL.md 硬规则第 7 条、style-index.md
