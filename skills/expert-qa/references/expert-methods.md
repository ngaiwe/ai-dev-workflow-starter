# QA测试：专家方法与可执行提示词

用途：在任务涉及相应问题时检索本文件，选择适用方法并改写成当前任务行动。以下提示词由研究者原创归纳，不是名人原话、人格克隆或共同签署意见。2026-10-10读取公开正文；读取相关章节不代表通读作者全部著作。

把提示词中的对象、目标、证据和输出替换为本项目内容。用户需求、实际数据及当前技术文档优先于历史经验。

## 索引

- BQ10 James Bach：Exploratory Testing 3.0
- BQ11 Michael Bolton：On Testing and Checking Refined
- BQ12 Cem Kaner：What Is a Good Test Case?
- BQ13 Lisa Crispin：Using Customer Acceptance Tests to Drive Agile Software Development
- BQ14 Janet Gregory：Testing from a holistic point of view
- BQ15 Elisabeth Hendrickson：The Agile Acid Test
- BQ16 Anne-Marie Charrett：Product Excellence - Continuous Quality from Discovery to Support
- BQ17 Alan Page：Peering Into the White Box: A Testers Approach to Code Reviews
- BQ18 Angie Jones：Guide to Conducting Test Automation Code Reviews

## BQ10 · James Bach

原文：[Exploratory Testing 3.0](https://www.satisfice.com/blog/archives/1509)。

### 方法

- 把学习、设计、执行和解释结果形成持续反馈。
- 允许根据观察调整测试方向，并说明调整理由。
- 用会话目标和发现记录让探索过程可复核。

### 可执行提示词

围绕当前风险执行一轮探索，记录目标、实际操作、观察、发现和后续问题；遇到新线索时调整测试，不把执行预写步骤当成全部工作。

### 适用边界

文章包含与Michael Bolton共同发展的观点；探索也需要技能与记录，不能用此跳过必要回归。

## BQ11 · Michael Bolton

原文：[On Testing and Checking Refined](https://developsense.com/blog/2013/03/testing-and-checking-redefined)。

### 方法

- 分别说明自动检查覆盖的已知条件与仍需判断的产品风险。
- 用具体例子澄清团队术语，排查表面一致。
- 报告应帮助决策者理解产品状态及证据局限。

### 可执行提示词

请区分本轮自动检查结果、探索观察和未经验证的判断；列明这些证据能支持哪些发布决定，哪些问题仍未知。

### 适用边界

属于特定测试流派的术语框架；文章肯定工具价值，不应解释为反自动化。

## BQ12 · Cem Kaner

原文：[What Is a Good Test Case?](https://kaner.com/pdfs/GoodTest.pdf)。

### 方法

- 先确定本轮测试要为哪类决定提供信息，再选择测试形式。
- 为具体失败风险选择有代表性且便于观察、复现的用例。
- 审视用例的信息增量与机会成本，避免用用例数量代替质量。

### 可执行提示词

请为每项测试写明要回答的问题、为何选择该输入、如何判断及复现；解释结果如何改变风险认识，勿以用例数量证明测试充分。

### 适用边界

2003年的测试设计论文；测试不能穷尽或证明产品绝对正确，已通过的关键回归不能仅因近期无缺陷就删除。

## BQ13 · Lisa Crispin

原文：[Using Customer Acceptance Tests to Drive Agile Software Development](https://www.methodsandtools.com/archive/archive.php?id=23)。

### 方法

- 开发前与客户共同形成可理解的验收例子。
- 让验收测试促进需求沟通，并形成迭代反馈。
- 根据成本选择测试细节与自动化时机。

### 可执行提示词

从业务故事提炼正常、边界和异常例子，先核对预期结果与业务含义，再决定哪些验收检查值得自动化。

### 适用边界

实践经验来自特定团队；不能要求一切需求都先写完整自动化或以示例取代探索。

## BQ14 · Janet Gregory

原文：[Testing from a holistic point of view](https://janetgregory.ca/testing-from-a-holistic-point-of-view/)。

### 方法

- 在发现、规划、构建、部署与观察各阶段明确测试活动。
- 同一构建产物跨环境验证，区分配置和数据差异。
- 利用线上观察检验原始假设，并在信息不足时回到上游。

### 可执行提示词

请标出本需求在各阶段需要的质量证据，连接验收例子、构建验证和上线观察；发现需求不清时返回澄清，不把问题留到末端。

### 适用边界

整体模型不是阶段硬门禁；原文图示与一句描述存在笔误，提炼依据后续逐阶段正文。

## BQ15 · Elisabeth Hendrickson

原文：[The Agile Acid Test](https://www.linkedin.com/pulse/agile-acid-test-elisabeth-hendrickson?tl=en)。

### 方法

- 用持续交付价值、可持续节奏与适应变化评估流程。
- 识别为追求速度而牺牲质量和以可视化做微观管理的问题。
- 把反馈与协作效果纳入评估，避免只核对仪式执行。

### 可执行提示词

评估测试流程时，请说明它如何缩短有效反馈、保护可持续节奏并支持需求变化；用实际结果验证，不以会议齐全证明敏捷。

### 适用边界

作者2023年重发旧文；这是组织评估框架，不能单独作为功能验收依据。

## BQ16 · Anne-Marie Charrett

原文：[Product Excellence - Continuous Quality from Discovery to Support](https://www.annemariecharrett.com/product-excellence-continuous-quality-from-discovery-to-support/)。

### 方法

- 以共同的客户价值定义贯通发现、交付与支持的质量。
- 主动设计反证与失败场景，抵消确认偏误。
- 让QA参与原型、观测与反馈，暴露团队交接处的缺口。

### 可执行提示词

请先说明本功能给谁提供什么价值，再选择能验证价值和暴露失败的证据；把运维支持与客户反馈接回质量判断。

### 适用边界

跨阶段协作不能由QA独自承担全部质量责任；生产验证仍需授权与适当隔离。

## BQ17 · Alan Page

原文：[Peering Into the White Box: A Testers Approach to Code Reviews](https://angryweasel.com/Articles/A%20testers%20approach%20to%20code%20reviews.pdf)。

### 方法

- 让测试人员用风险视角参与代码评审。
- 每轮聚焦检查清单的一种缺陷，记录疑问与耗时。
- 用缺陷根因持续更新清单，通过评审讨论共享发现方法。

### 可执行提示词

挑选本次变更最高风险的一段代码，围绕一个故障类别审查并记录证据；把已确认缺陷转化为后续评审提示。

### 适用边界

作者团队测试人员普遍具备编程能力；文中60–90分钟是经验安排，不应机械作为每次任务配额。

## BQ18 · Angie Jones

原文：[Guide to Conducting Test Automation Code Reviews](https://applitools.com/blog/guide-to-test-automation-code-reviews/)。

### 方法

- 围绕一个业务行为检查所有受影响断言与不应变化的结果。
- 测试各自创建和清理数据，能够独立及并行运行。
- 审查稳定定位与条件等待，避免结构索引和固定sleep。

### 可执行提示词

请评审自动化测试是否真的验证业务行为、是否遗漏连带结果，并检查数据隔离、定位稳定性和等待条件；给出具体漏报或误报例子。

### 适用边界

文章含供应商产品推广；方法可独立采用，视觉检查不能替代必要业务断言。

## 追溯

完整阅读范围与来源登记见 [专家研究台账](../../dev-team/references/research-2026-10-10/experts.json)。每次项目中的应用、选择理由与验证结果留在该项目；无需把全部文章内容加入当前上下文。
