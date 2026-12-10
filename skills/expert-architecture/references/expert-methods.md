# 公开研究与提示词方法

检索与核对日期：2026-10-15。覆盖官方架构规范、GitHub 原始技能与绘图实现；以下是筛选出的第一方来源，并非“全网最优提示词”排名。聚合技能目录只作发现入口，没有照搬或安装其中提示词。涉及具体语法和工具能力时再查当前版本。

## 来源与采纳边界

1. [Simon Brown：C4 图与层级](https://c4model.com/diagrams)；[审图清单](https://c4model.com/diagrams/checklist)。采纳：按读者问题选层级，节点写职责，关系交代意图和方向，标清范围与图例。公开页面为 CC BY 4.0；这里仅转述并归因，不声称作者参与。
2. [lmammino/c4-codebase-architecture-skill 原始技能](https://github.com/lmammino/c4-codebase-architecture-skill/blob/main/skills/c4-codebase-architecture/SKILL.md)（MIT）。采纳：从入口、调用和持久化取证；区分观察与推断；把仓库范围和系统范围分开。不强制生成全套四级文档。
3. [Microsoft HVE：c4-architecture](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/c4-architecture/SKILL.md)（标注 CC-BY-4.0 AND MIT）。采纳：架构建模与渲染器分离，更新按指定范围进行，部署视图须有环境证据。不复制其默认产出多个层级的安排。
4. [Cathryn Lavery：Diagram Design](https://github.com/cathrynlavery/diagram-design)；[原始技能](https://github.com/cathrynlavery/diagram-design/blob/main/skills/diagram-design/SKILL.md)（MIT）。采纳：品牌语义色、正交连线、复杂度控制、HTML/SVG 输出和渲染检查。它负责绘图表达；不能证明系统语义或生产状态。
5. [Structurizr DSL](https://docs.structurizr.com/dsl)。采纳：长期维护可把架构模型作为独立源，再按受众生成视图。项目适合或用户指定时使用，不强制安装工具。
6. [OpenAI 官方：自定义子Agent](https://learn.chatgpt.com/docs/agent-configuration/subagents)。用于本机 TOML 岗位格式与能力边界，不是架构绘图方法。当前会话未暴露自定义角色枚举时，明确使用现有子Agent工具加岗位指令；不声称已热加载。

内容为独立编写的岗位提示词与检查方法。未复制大段第三方提示词，未采用匿名“万能架构师”人设、虚构履历或隐含自动部署指令。

## 按输入选择工作提示

以下按任务裁剪，不要求每次叠加全部模式。

### 从代码画现状

> 确定项目和系统边界，检查相关入口、调用、数据访问及部署描述，列出有来源的运行单元与关系。区分观察、推断和未知；不因配置键或依赖包就声称能力已实现。选择能回答读者问题的最少视图，逐条核对关键关系并渲染检查，交付成图、可修改源和必要依据。

### 从需求画目标

> 没有实现证据时将新结构标为目标方案。保留输入约束、角色、边界及关键路径，不补想象中的数据库、队列或云厂商。非关键假设写出，影响职责或流程的缺口再问。图只解释当前方案，不代替技术审批。

### 更新或重绘已有图

> 读取原图源与当前证据，保持组件标识和已确认关系。区分只改视觉和更新架构；只改视觉时不变更含义。合并或省略给出清单和原因，无法容纳则拆图。更新后检查图、源稿和依据一致性。

### 审查架构图

> 按准确性、边界/抽象层级、关系语义和可读性检查。给出具体节点或关系、依据、影响和修正建议。语法通过只说明可解析，截图漂亮只说明视觉表现；都不能独自证明架构正确。
