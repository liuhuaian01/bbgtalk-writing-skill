# WorkBuddy 兼容说明

本包是 **写作 Skill**（选题策划与撰写），不是完整 BBGTALK 运营 Agent。

| 真源 | 职责 |
|------|------|
| WorkBuddy 工作区 `…/agents/bbgtalk/`（SOP / SOUL / references 等） | 运营执行、选题门禁、发布相关纪律 |
| 本 Skill `bbgtalk-writing` | 初稿级选题策划与文案 / 口播撰写、文风稳定 |

安装本 Skill **不替代** WorkBuddy 工作区；冲突时运营动作以工作区 SOP 为准，**文风与体裁写法**以本 Skill 为准。

## 安装

用户级（常见）：

```text
~/.workbuddy/skills/bbgtalk-writing/
```

将发行 zip 解压到该路径，或从私有远程克隆到同名目录，保证目录内直接可见 `SKILL.md`。

WorkBuddy 对话安装话术示例：

```text
请安装这个私有 Skill（本地路径或私有仓库，勿公开）：
<本地解压路径或 private git URL>
```

## 调用

- 「用 bbgtalk-writing 写一篇公众号产业稿」
- 「按 BBGTALK 口播写抖音选题 + 脚本」
- `/bbgtalk-writing` + 素材与平台
