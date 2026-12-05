# DeepSeek Harness 兼容说明

本 Skill 为标准 Agent Skills **单层目录包**：`bbgtalk-writing/SKILL.md` + 同级 `style/`、`tools/`、相对路径资源；通用撰写方法论依赖 `professional-writing` skill。

## 发现要求（DeepSeek Harness）

- 技能名 kebab-case：`bbgtalk-writing`（与目录名一致）
- 仅**一层**发现：`…/skills/bbgtalk-writing/SKILL.md`（勿再嵌套一层）
- Frontmatter 含 `name`、`description`；可选 `whenToUse`、`metadata`、`user-invocable`
- 参考文件用相对路径（如 `style/account.md`），由 Agent 按需读取

## 推荐安装位置

| 范围 | 路径 |
|------|------|
| 项目级（优先） | `<repo>/.dsh/skills/bbgtalk-writing/` |
| 项目级（agents） | `<repo>/.agents/skills/bbgtalk-writing/` |
| 用户级 | `~/.dsh/skills/bbgtalk-writing/` 或 Harness `customSkillDirs` |

```bash
# 从公开 GitHub（DSH 市场发现用）
git clone https://github.com/liuhuaian01/bbgtalk-writing-skill.git .dsh/skills/bbgtalk-writing

# 或 zip
unzip bbgtalk-writing-2.0.2.zip -d .dsh/skills/
```

## DSH 插件 / 技能市场

- 公开仓 Topics：`dsh-plugin`、`deepseek-harness`、`agent-skill`
- 收录站示例：[dshmarketplace.dev](https://dshmarketplace.dev/zh/submit)（同步 `dsh-plugin` topic）
- 本包是 **Agent Skill**（写作技能），不是 Cordis/npm 运行时插件；用 skills 目录安装，不要用 `dsh plugin add` 装本仓

Harness 会扫描 `.dsh/skills`（优先）与 `.agents/skills`；两种路径任选其一即可，避免重复同名技能。

## 检查更新

```bash
bash tools/check_update.sh
# 有更新时：
git -C .dsh/skills/bbgtalk-writing pull --ff-only origin main
```

勿在 Agent 流程中伪造弹窗或催 Star；版本提示以 `check_update.sh` / `SKILL.md` 第 0 步为准。
