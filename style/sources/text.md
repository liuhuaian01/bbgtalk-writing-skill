# 图文学习源（v1）

自动阶段：用公开 RSS / 列表页拉标题与链接。质量以人工精读为准。  
`fetch`：yes = 脚本默认可试；careful = 易反爬/墙，失败就手工补链接。  
深度列：2026-12-03 Agent 探针结论（可能随站点变更）。

---

## 国内 · 科技商业 / 产业

| 源 | 为何学 | 优先栏目感 | fetch | RSS 深度（探针） |
|----|--------|------------|-------|------------------|
| 虎嗅 | 科技×社会×文娱产业长文 | 深度、文娱科技 | yes | `rss.huxiu.com`：长 `description`，无 encoded |
| 36氪 | 公司动态、融资、产品节点 | 快讯+深度 | yes | **须** `www.36kr.com/feed-article`；长 description |
| 钛媒体 | 科技报道因果 | 深度 | yes | `tmtpost.com/rss.xml`：`content:encoded`；会员稿或截断 |
| 雷锋网 | 技术落地 | 产业/AI | yes | `leiphone.com/feed`：长 description |
| 爱范儿 | 科技消费叙事 | 产品/AI | yes | `ifanr.com/feed`：encoded 近全文 |
| 晚点 LatePost | 多源商业还原（对标） | 长报道 | careful | 无稳定公开全文 feed（手工） |
| GameLook | 游戏产业与数据口径 | 产业 | yes | `gamelook.com.cn/feed`：encoded 近全文 |

## 国内 · 游戏 / ACG 媒体

| 源 | 为何学 | 优先栏目感 | fetch |
|----|--------|------------|-------|
| 机核网 | 玩家向深度、文化与设计 | 文章/广播文稿感 | careful |
| 游研社 | 现场、访谈、战略与田野 | 专题/访谈 | careful |
| 游民星空 | 资讯速度与评测大众口径 | 资讯/评测（学结构，防通稿） | careful |
| Otaku USA | 英漫评/资讯结构 | Reviews / news | yes |
| 动画学术趴（公号） | 已在 DNA；持续补新 | 产业/访谈 | manual |
| 差评 / 卡兹克 / BB姬 | 已在 DNA | — | manual |

## 国际 · 通讯社 / 商业大报（学结构与纪律）

| 源 | 为何学 | 注意 | fetch | RSS 深度 |
|----|--------|------|-------|----------|
| Reuters | 导语核、归因清晰 | 少存全文；学导语与归因 | careful | 视入口 |
| Associated Press | 事实层次、更新纪律 | 同上 | careful | — |
| Bloomberg | 商业利害句、市场语境 | 付费墙多 | careful | — |
| Wall Street Journal | 叙事商业稿、人物切口 | 付费墙 | careful | — |
| Forbes | 人物/公司故事节奏 | 质量参差，严筛 | careful | — |
| The Economist | 标题/dek 节奏 | **仅短 dek**，非全文 | yes | `…/{section}/rss.xml`；首页易 403 |

## 国际 · 游戏 / 文化评论

| 源 | 为何学 | 优先 | fetch | RSS 深度 |
|----|--------|------|-------|----------|
| IGN | 评测与资讯分工、标题信息核 | Reviews / News | yes | 核实当前 URL |
| Polygon | 叙事评测、无清单体 | Reviews / features | yes | 短摘要为主 |
| Rock Paper Shotgun | 玩家语气与文化评论 | Features | yes | feed 可用 |
| GamesIndustry.biz | 产业新闻选题雷达 | News | yes | **仅摘要** + Read more |
| Kotaku | 文化评论选题 | Features | yes | **仅一句 dek** |

---

## 关键词（相关度加权，可改）

`动画|动漫|国创|漫画|游戏|网文|短剧|微短剧|漫剧|AIGC|二次元|IP|版号|bilibili|番剧|Steam|主机|独立游戏|抖音|短视频`

## RSS 清单文件

已核实 URL 写入：`tools/feeds.example.txt`  
运行：`python tools/learn_candidates.py --feeds tools/feeds.example.txt --out /tmp/bbgtalk-learn-queue.csv`

**规则：** 脚本与仓库只留标题/链接/技法；长 description / encoded 仅运行时阅读，**不入库原文**。
