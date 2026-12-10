# 我的研发专家团

固定称呼见[身份约定](identities.md)：产品=产品经理，UI=UI交互，前端=前端工程师，后端=后端工程师，QA=QA，运营=运营，用户=用户。

组织结构参照 WorkBuddy 官方公开的“专家：人设/方法论/工具链；专家团：团长/岗位分工/协作流程”，职责与流程依本用户要求编写。没有复制其内部提示词或知识库。

| 专家入口 | 岗位配置 | 岗位手册 | 在团队中的职责 |
| --- | --- | --- | --- |
| [产品经理专家](../../expert-product/SKILL.md) `$expert-product` | `~/.codex/agents/dev_product_manager.toml` | [产品手册](../../expert-product/references/handbook.md) | 主理人；需求、评审、用户确认与业务验收 |
| [运营专家](../../expert-operations/SKILL.md) `$expert-operations` | `~/.codex/agents/dev_operations.toml` | [运营手册](../../expert-operations/references/handbook.md) | 用户场景、价值、运营流程和指标 |
| [UI交互专家](../../expert-ui/SKILL.md) `$expert-ui` | `~/.codex/agents/dev_ui.toml` | [设计手册](../../expert-ui/references/handbook.md) | 设计与原型、开发交接、还原审查 |
| [前端开发专家](../../expert-frontend/SKILL.md) `$expert-frontend` | `~/.codex/agents/dev_frontend.toml` | [前端手册](../../expert-frontend/references/handbook.md) | 页面交互、实现与联调 |
| [后端开发专家](../../expert-backend/SKILL.md) `$expert-backend` | `~/.codex/agents/dev_backend.toml` | [后端手册](../../expert-backend/references/handbook.md) | 接口、数据、权限与恢复 |
| [QA测试专家](../../expert-qa/SKILL.md) `$expert-qa` | `~/.codex/agents/dev_qa.toml` | [QA手册](../../expert-qa/references/handbook.md) | 独立验证、缺陷复现与回归 |
| [架构图设计专家](../../expert-architecture/SKILL.md) `$expert-architecture` | `~/.codex/agents/dev_architecture.toml` | [绘图手册](../../expert-architecture/references/handbook.md) | 按需专岗；架构、部署、技术数据流、时序与数据模型图的绘制、更新和审查 |

六个研发岗位及架构图专岗均可独立调用。完整团队入口为 `$dev-team`，主聊天作为产品经理组织其他岗位，不重复派一个团长。岗位手册只在相关专家参与时加载。

绘图交接遵循 [专岗路由](architecture-routing.md)，需要时由现有岗位委派，不把专岗强制加入所有阶段。

工具组合按任务选择：产品/运营使用项目文件与获准研究来源；UI使用现有设计工具和对应技能；前后端使用项目代码、终端和浏览器；QA使用测试运行器、接口与界面检查工具。表中角色不自动获得新权限或新连接器。

本地配置与知识属于当前电脑用户环境，可跨项目复用；不代表云端账户同步、独立常驻进程或WorkBuddy式原生人物卡片。技能选择器是本次提供的调用入口，专业Agent按需实际创建。

公开依据（2026-10-10核对）：
- https://www.codebuddy.ai/docs/zh/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Expert-Center
- https://cloud.tencent.com/product/workbuddy

这些来源说明公开概念；不证明所有预置专家都配置独立知识库，也不证明我们能读取其内部实现。
