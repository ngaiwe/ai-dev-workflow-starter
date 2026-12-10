# UI交互：专家方法与可执行提示词

用途：在任务涉及相应问题时检索本文件，选择适用方法并改写成当前任务行动。以下提示词由研究者原创归纳，不是名人原话、人格克隆或共同签署意见。2026-10-10读取公开正文；读取相关章节不代表通读作者全部著作。

把提示词中的对象、目标、证据和输出替换为本项目内容。用户需求、实际数据及当前技术文档优先于历史经验。

## 索引

- UF01 Jakob Nielsen：10 Usability Heuristics for User Interface Design
- UF02 Don Norman：Signifiers, not affordances
- UF03 Jared Spool：The Back Story for the $300 Million Button
- UF04 Luke Wroblewski：Inline Validation in Web Forms
- UF05 Bruce Tognazzini：First Principles of Interaction Design (Revised & Expanded)
- UF06 Aarron Walter：Connected UX
- UF07 Brad Frost：Atomic Design Methodology
- UF08 Vitaly Friedman：Designing Better Error Messages UX
- UF09 Steve Krug：You say “potato,” I say “focus group”

## UF01 · Jakob Nielsen

原文：[10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/)。

### 方法

- 每项操作及时反馈状态，并用用户熟悉的词解释结果。
- 优先消除高代价错误，提供可发现的取消、撤销和恢复入口。
- 让所需信息在当前任务上下文可见，减少跨页记忆。

### 可执行提示词

以真实任务逐步审查状态、术语、退出和错误恢复；为每个发现给出界面位置、用户影响与具体改法。

### 适用边界

启发式是检查框架，不能代替目标用户测试；本文为持续修订版本。

## UF02 · Don Norman

原文：[Signifiers, not affordances](https://jnd.org/signifiers-not-affordances/)。

### 方法

- 明确展示哪里可操作、当前发生什么和有哪些下一步。
- 检查人为线索与偶然线索，避免空白、轨迹等被用户误解。
- 数字界面丢失实物线索时，主动补充位置和剩余量提示。

### 可执行提示词

逐个关键控件描述用户能看到的操作线索和预期结果；找出必须靠猜测的行为，补足可感知提示后再验证理解。

### 适用边界

线索依赖社会习惯且可能不可靠；文章不是视觉样式清单。

## UF03 · Jared Spool

原文：[The Back Story for the $300 Million Button](https://archive.uie.com/brainsparks/2011/10/17/the-back-story-for-the-300-million-button/)。

### 方法

- 先观察真实任务中的卡点，再用生产行为数据检查是否普遍发生。
- 核查整个任务链的埋点，包括认证、恢复与返回步骤，防止漏斗遗漏。
- 把解除阻碍的设计变化与完成行为、业务结果联系起来测量。

### 可执行提示词

从任务观察提出假设，逐步核对漏斗事件是否完整；对关键流失点补足证据，再提出减少阻碍的方案并比较实施前后结果。

### 适用边界

这是匿名历史客户案例，收益不可直接外推；文章展示观察与分析过程，不等同于随机对照因果证明。

## UF04 · Luke Wroblewski

原文：[Inline Validation in Web Forms](https://alistapart.com/article/inline-validation-in-web-forms/)。

### 方法

- 对难猜答案或限制较多的字段优先考虑就地校验。
- 开放输入通常完成后校验；需要即时帮助时设置合理延迟。
- 反馈保持可见，区分格式符合要求与内容真实正确。

### 可执行提示词

为每个字段指定规则提示、触发时机和反馈持久性；用完成时长、错误率与满意度比较，避免用户尚未输入就报错。

### 适用边界

依据22人的注册表单研究；不能外推为所有表单都应实时校验。

## UF05 · Bruce Tognazzini

原文：[First Principles of Interaction Design (Revised & Expanded)](https://asktog.com/atc/principles-of-interaction-design/)。

### 方法

- 每一步在当地提供所需工具与信息，减少离开任务寻找资源。
- 保持状态可见、及时且准确，支持用户掌握进度。
- 视觉改版也要比较学习成本、满意度和生产效率。

### 可执行提示词

按任务步骤检查缺失信息、状态可信度和控制权；视觉调整后列出需要复核的行为指标，避免仅凭审美判断改善。

### 适用边界

长篇原则含历史设备案例；具体尺寸和实现需按当前平台验证。

## UF06 · Aarron Walter

原文：[Connected UX](https://alistapart.com/article/connected-ux/)。

### 方法

- 把访谈、可用性发现、客服反馈和行为数据放入可检索研究库。
- 借助主题与用户类型标签跨来源寻找模式，减少重复研究。
- 定期提炼洞见并允许跨职能贡献，避免研究报告沉没。

### 可执行提示词

先检索已有研究，再列出证据来源、矛盾与缺口；将设计决定回链到观察记录，并把新发现保存为其他岗位可复用的条目。

### 适用边界

集中数据不等于自动可靠；权限、隐私和样本偏差需另行处理，勿照搬旧工具。

## UF07 · Brad Frost

原文：[Atomic Design Methodology](https://atomicdesign.bradfrost.com/chapter-2/)。

### 方法

- 同时考察组件与整页，反复验证局部修改对整体的影响。
- 用真实代表性内容检验模板，再反馈修正底层组件。
- 覆盖长短文案、数据数量和权限差异等页面变体。

### 可执行提示词

交付可复用组件时同步给出真实页面示例和极端内容；发现整页失效时回改组件规则，说明哪些变体共享结构。

### 适用边界

原子设计是思考模型，不要求机械五层目录或先造完组件再做页面。

## UF08 · Vitaly Friedman

原文：[Designing Better Error Messages UX](https://www.smashingmagazine.com/2022/08/error-messages-ux-design/)。

### 方法

- 错误提示说明可执行修正方法并给正确输入示例。
- 采用文字与图标等多种线索，不只依赖红色。
- 根据键盘、自动填充和表格位置安排错误与摘要，确保可同时看见输入。

### 可执行提示词

补全失败路径，注明提示位置、修正方式与回到字段的方法；在移动键盘和表格场景检查遮挡，并观察错误恢复时长。

### 适用边界

字段上方提示有布局移动代价；校验时机、滚动方式需用具体任务验证。

## UF09 · Steve Krug

原文：[You say “potato,” I say “focus group”](https://sensible.com/you-say-potato-i-say-focus-group/)。

### 方法

- 可用性测试让参与者实际使用产品以发现困惑与阻碍。
- 将意见讨论与实际操作观察分清，避免证据错用。
- 邀请利益相关者观看一次测试，让方法差异变得可理解。

### 可执行提示词

把验收问题改写成可执行任务，记录参与者实际动作和卡点；口头喜欢或满意不能单独证明任务能够完成。

### 适用边界

短文只解释方法差异，没有提供样本量、完整招募与主持规则。

## 追溯

完整阅读范围与来源登记见 [专家研究台账](../../dev-team/references/research-2026-10-10/experts.json)。每次项目中的应用、选择理由与验证结果留在该项目；无需把全部文章内容加入当前上下文。
