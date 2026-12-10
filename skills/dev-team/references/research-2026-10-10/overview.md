# 六岗位专家团：研究与升级总览

研究日期：2026-10-10。安装位置：本机个人全局 `~/.codex/skills/` 与 `~/.codex/agents/`。业务资料仍按项目隔离。

## 已交付

- 筛选 **127 个不同内容的 GitHub Skill**，来自 **13 个仓库**；保留固定提交链接、SHA256、检查时星标、活跃时间与许可。
- 其中 **27 个**进一步阅读相关方法章节并改写到岗位手册；其他作为已检索的能力候选。未声称实测所有上游脚本。
- 研究 **54 位独立专家**，六岗位各 **9 位**，每位至少一个已读取相关正文的第一手来源；产出 **54 段岗位提示词**、具体方法及适用限制。
- 更新六岗位手册、六份方法库、六份Agent指令、七个技能入口和团队阶段产物要求。

## 日常使用

在任一能读取这些本机全局技能的项目聊天中说：“召集研发团队，需求是……”。由PM统筹，你在需求、Kickoff、设计、技术方案四个确认点审批；UI评审无实质变化则汇报后进入技术评审。研发测试完成后PM实际走业务验收。

单独指定岗位可用 `$expert-product`、`$expert-operations`、`$expert-ui`、`$expert-frontend`、`$expert-backend`、`$expert-qa`。整队入口 `$dev-team`。实际工具、账号和环境不足会明确报告，不假装完成。

## 六岗知识入口

| 岗位 | 专业方法手册 | 文章方法与提示词 | 人数 |
| --- | --- | --- | ---: |
| 产品经理 | [岗位手册](../../../expert-product/references/handbook.md) | [专家方法](../../../expert-product/references/expert-methods.md) | 9 |
| 运营 | [岗位手册](../../../expert-operations/references/handbook.md) | [专家方法](../../../expert-operations/references/expert-methods.md) | 9 |
| UI交互 | [岗位手册](../../../expert-ui/references/handbook.md) | [专家方法](../../../expert-ui/references/expert-methods.md) | 9 |
| 前端 | [岗位手册](../../../expert-frontend/references/handbook.md) | [专家方法](../../../expert-frontend/references/expert-methods.md) | 9 |
| 后端 | [岗位手册](../../../expert-backend/references/handbook.md) | [专家方法](../../../expert-backend/references/expert-methods.md) | 9 |
| QA | [岗位手册](../../../expert-qa/references/handbook.md) | [专家方法](../../../expert-qa/references/expert-methods.md) | 9 |

## GitHub 热度和去重口径

公开检索包括 GitHub 仓库搜索 `skills in:name stars:>3000`（按星标排序），以及产品、运营、UI、前后端和测试主题检索。优先官方/原作者与高星相关仓库，并补入不以skills命名的热门工作流。人工核对角色相关性；不把聚合目录链接、安装器、占位模板或同一技能平台副本计作独立技能。

热度是检查时的**仓库星标代理**，不是每个Skill的独立排名，也不证明效果。活跃度用仓库最近推送时间辅助确认维护状态；这是有明确搜索范围的高热度候选集，无法宣称穷尽GitHub全站或精确全球Top127。相同主题的不同实现允许比较；内容哈希相同只计一次。

| 仓库 | 检查时星标 | 最近推送 | 本次Skill数 |
| --- | ---: | --- | ---: |
| [obra/superpowers](https://github.com/obra/superpowers) | 296,938 | 2026-10-10T03:03:30Z | 8 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 282,995 | 2026-10-09T10:57:08Z | 8 |
| [anthropics/skills](https://github.com/anthropics/skills) | 180,198 | 2026-10-09T18:45:52Z | 5 |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 134,277 | 2026-10-09T05:06:45Z | 3 |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 104,108 | 2026-10-03T18:21:11Z | 19 |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 53,950 | 2026-10-08T21:51:51Z | 21 |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | 44,816 | 2026-10-02T10:43:36Z | 7 |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 32,136 | 2026-08-28T13:36:31Z | 5 |
| [openai/skills](https://github.com/openai/skills) | 27,965 | 2026-09-08T20:35:26Z | 5 |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | 27,937 | 2026-08-30T09:46:16Z | 9 |
| [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | 26,862 | 2026-10-09T15:36:16Z | 22 |
| [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | 11,801 | 2026-10-03T15:49:55Z | 10 |
| [ibelick/ui-skills](https://github.com/ibelick/ui-skills) | 9,564 | 2026-10-09T21:16:38Z | 5 |

完整结果：[127 Skill台账](github-skills.md) · [技能元数据](github-skills.json) · [仓库元数据](repositories.json)。

## 54 位专家与原文

| 岗位 | 研究作者 |
| --- | --- |
| 产品经理 | Marty Cagan、Teresa Torres、Melissa Perri、Shreyas Doshi、Lenny Rachitsky、Gibson Biddle、John Cutler、Ken Norton、Julie Zhuo |
| 运营 | April Dunford、Brian Balfour、Andrew Chen、Sean Ellis、Casey Winters、Elena Verna、Wes Bush、Peep Laja、Seth Godin |
| UI交互 | Jakob Nielsen、Don Norman、Jared Spool、Luke Wroblewski、Bruce Tognazzini、Aarron Walter、Brad Frost、Vitaly Friedman、Steve Krug |
| 前端 | Dan Abramov、Kent C. Dodds、Addy Osmani、Lea Verou、Una Kravets、Josh W. Comeau、Sarah Drasner、Jeremy Keith、Rachel Andrew |
| 后端 | Martin Fowler、Martin Kleppmann、Sam Newman、Pat Helland、Werner Vogels、Michael Nygard、Marc Brooker、Gregor Hohpe、Chris Richardson |
| QA | James Bach、Michael Bolton、Cem Kaner、Lisa Crispin、Janet Gregory、Elisabeth Hendrickson、Anne-Marie Charrett、Alan Page、Angie Jones |

逐篇读取范围及限制：[产品与运营](experts-product-ops.md) · [UI与前端](experts-ui-frontend.md) · [后端与QA](experts-backend-qa.md) · [合并JSON](experts.json)。

## 蒸馏与取舍

蒸馏在这里指阅读公开文章后，重新编写为“触发问题 → 判断方法 → 实际行动 → 验证 → 适用边界”的岗位指令；没有训练或微调模型，没有克隆本人，也不声称他们参加过用户项目。历史案例、作者观点与本项目事实分开。

- 保留：问题与证据关联、按风险评审、契约先行、可用性与真实内容、当前版本验证、可复现失败与业务验收。
- 改写：频繁逐项提问改成只问影响决策的缺口；固定冗长模板改成按需产物；默认外部发布改成遵守本次授权。
- 不固化：历史转化提升百分比、PMF阈值、性能数字、框架版本细节、任意优先级评分公式。
- 处理张力：表单反馈时机按字段与用户任务决定；组件抽象用多样真实用例验证；转化改进要检查留存与成本。
- 研究资料按需加载，六个岗位各读自己相关方法；不把127份上游技能安装成同时触发的全局提示。

## 已知边界

文章研究读取相关方法正文，包含公开文章、书籍公开章节与署名论文；不代表全文逐字精读、原作者全部著作或所有外链都已核查。Julie Zhuo仅采用可读公开章节。不可访问的候选已经替换，细节在分组台账。上游源码仅作研究，未执行其脚本或引入其自动发布行为。

这是本机可调用的专家技能与Agent角色，不是常驻后台雇员或已同步到ChatGPT云端的人物卡片。专业质量仍需通过具体项目的运行、测试和实际业务结果判断。

## 流程与验证

[团队流程](../../SKILL.md) · [阶段产物与追踪](../delivery-contracts.md) · [验证报告](validation.md)。

## 实际协作与可见性补充

[本次实际协作往来](communication-recap.md)明确区分研究派发、审计回应、隔离验证和尚未发生的业务会议。后续任务按[沟通记录规则](../communication-log.md)提供可展开入口。该补充在原研究验证后加入，已通过技能格式与链接检查；尚未在真实业务项目验证记录过程。原安装哈希保留为研究交付时的历史快照。

用户进一步明确要求看角色逐条发言；现行[沟通规则](../communication-log.md)已改为实际公开工作消息原文，历史纪要不冒充对话。本次展示改进有一轮[产品经理与运营的实际对话](~/.ai-workflow-brain/dev-team-runs/communication-view-20261010/communication.md)，随真实回复追加。
