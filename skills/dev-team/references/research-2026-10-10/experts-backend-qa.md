# Backend and QA primary-source research

Accessed: 2026-10-10. 18 unique experts; 9 backend + 9 QA. Relevant original body sections were read; this does not claim every page of every long document was read. Prompts are original adaptations, not author endorsements.

Marc Brooker replaces Kelsey Hightower in the counted sources. Kelsey tutorial was read but not counted. Failed personal-site links for Nygard and Jones were replaced by their signed publisher originals. Kaner uses a paper as the main source, with lecture notes as supplementary reading.

## BQ01 - Martin Fowler (backend)

[Microservice Prerequisites](https://martinfowler.com/bliki/MicroservicePrerequisites.html)

web search → open原作者博客正文，正文75–79行

Status: original_body_read

- 服务拆分前逐项核实快速环境供应、自动部署与监控能力。
- 监控同时覆盖技术故障与订单等业务异常，并验证快速回滚。

**Prompt:** 评审服务拆分时，先列出现有部署、监控、回滚与运维协作的证据，再解释收益是否抵偿新增复杂度。

**Limits:** 2014年的成熟度门槛，时间指标不是所有团队的硬标准；不等于必须采用微服务。

## BQ02 - Martin Kleppmann (backend)

[How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html)

web search → open原作者博客正文，18–50行及搜索返回的fencing正文

Status: original_body_read

- 先写明锁失效影响的是计算成本还是数据正确性。
- 正确性依赖租约时，审查资源端拒绝旧fencing token的能力。
- 把长暂停、消息延迟与租约过期列为并发故障场景。

**Prompt:** 请说明锁要保护的不变量，构造旧持有者暂停后恢复的时序，并验证底层资源如何拒绝过期写入。

**Limits:** 文章针对2016年的Redlock及假设；具体实现需查当前语义，不能把token生成与资源校验混为一谈。

## BQ03 - Sam Newman (backend)

[Backends For Frontends](https://samnewman.io/patterns/architectural/bff/)

web search → open原作者模式文章正文，45–89行

Status: original_body_read

- 按用户体验差异与团队所有权判断是否分设BFF。
- 绘制聚合请求依赖，独立调用可并行。
- 为非关键下游故障定义部分响应以及前端降级展示。

**Prompt:** 为当前页面设计接口时，列出关键与可降级数据、调用依赖和响应约定；只有体验差异足以支撑时才提出独立BFF。

**Limits:** BFF增加部署和维护成本；不能将所有业务逻辑堆进边缘聚合层。

## BQ04 - Pat Helland (backend)

[Life beyond Distributed Transactions: an Apostate’s Opinion](https://www.cidrdb.org/cidr2007/papers/cidr07p15.pdf)

web search → open CIDR署名论文；读实体、活动与事务范围正文（第3–4页）

Status: original_body_read

- 以实体键明确本地原子事务边界。
- 跨实体通信持久保存伙伴交互状态，重复消息应产生等价结果。
- 检查分区迁移后仍然成立的约束，避免依赖偶然同机事务。

**Prompt:** 请列出原子事务保护范围、跨实体交互状态和重复消息处理；用实体被迁往不同节点的场景检验假设。

**Limits:** 2007年的立场论文以大规模、无跨实体事务为前提，不证明所有系统都该放弃分布式事务。

## BQ05 - Werner Vogels (backend)

[Eventually Consistent - Revisited](https://www.allthingsdistributed.com/2008/12/eventually_consistent.html)

web search定位 → open原作者博客正文22–40行

Status: original_body_read

- 从客户端可观察行为写一致性契约。
- 区分复制可见性与ACID的业务不变量一致性。
- 为陈旧读取和写入不可用分别规定调用方处理方式。

**Prompt:** 请用两个客户端写后读的例子说明接口保证；标出允许的数据陈旧窗口与不可用时用户可执行的操作。

**Limits:** 2008年文章不代表当前AWS产品保证；具体存储一致性必须查版本文档。

## BQ06 - Michael Nygard (backend)

[Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)

web search → open Cognitect本人署名文章；个人站候选地址失败后采用机构原文

Status: original_body_read

- 每个重大决策用短ADR记录背景、决定、状态与后果。
- 同时写正面、负面与中性影响。
- 变更决策时保留原记录并指向替代记录。

**Prompt:** 为影响接口、数据或非功能属性的选择写一份简短ADR；给出事实背景、决定、代价以及替代关系，避免事后丢失理由。

**Limits:** 不必为琐碎实现选择创建ADR；文档不能替代运行验证。

## BQ07 - Marc Brooker (backend)

[Timeouts, retries, and backoff with jitter](https://d1.awsstatic.com/builderslibrary/pdfs/timeouts-retries-and-backoff-with-jitter.pdf)

web search → open AWS官方署名PDF全文5页；HTML重定向无正文，采用官方PDF

Status: original_body_read

- 按下游延迟与可接受误超时率设置连接和请求超时，核查DNS/TLS覆盖。
- 先确认副作用幂等，再选单一重试层并限制次数。
- 采用退避及抖动，检查多层重试导致的负载放大。

**Prompt:** 请为每个远程依赖列出超时依据、重试条件、次数上限、幂等保障与抖动策略；用下游过载场景检验是否加重故障。

**Limits:** 文中的示例分位数不是默认配置；需结合真实延迟、网络和恢复目标。

## BQ08 - Gregor Hohpe (backend)

[The Many Facets of Coupling](https://www.enterpriseintegrationpatterns.com/ramblings/coupling_facets.html)

web search → open作者网站文章正文88–131行

Status: original_body_read

- 分别审查位置、拓扑、数据语义与会话顺序依赖。
- 对重试记录次数、重复响应处理及幂等约定。
- 说明中间层消除了哪种依赖、又把责任转移到哪里。

**Prompt:** 评审集成方案时，以可能发生的变化为单位检查谁必须跟着改；把消息顺序、重试和语义假设写入接口约定。

**Limits:** 异步或事件驱动不自动等于全面解耦；不能以复杂中间层追求抽象的零耦合。

## BQ09 - Chris Richardson (backend)

[Pattern: Idempotent Consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html)

web search → open作者维护的microservices.io正文，页面署名版权Chris Richardson

Status: original_body_read

- 按至少一次投递设计重复消费场景。
- 在数据库中保存已处理消息ID，或在业务实体中保存去重信息。
- 利用订阅者与消息ID唯一键，在业务事务中阻止重复生效。

**Prompt:** 为消息消费者写出重复投递、事务失败后重试的状态变化，并展示去重记录与业务更新的原子关系。

**Limits:** 需自行定义去重保留期及外部副作用处理；数据库去重不会自动解决所有端到端重复。

## BQ10 - James Bach (qa)

[Exploratory Testing 3.0](https://www.satisfice.com/blog/archives/1509)

web search → open James Bach署名文章正文；读历史、SBTM及自主性讨论，不把评论计为作者观点

Status: original_body_read

- 把学习、设计、执行和解释结果形成持续反馈。
- 允许根据观察调整测试方向，并说明调整理由。
- 用会话目标和发现记录让探索过程可复核。

**Prompt:** 围绕当前风险执行一轮探索，记录目标、实际操作、观察、发现和后续问题；遇到新线索时调整测试，不把执行预写步骤当成全部工作。

**Limits:** 文章包含与Michael Bolton共同发展的观点；探索也需要技能与记录，不能用此跳过必要回归。

## BQ11 - Michael Bolton (qa)

[On Testing and Checking Refined](https://developsense.com/blog/2013/03/testing-and-checking-redefined)

web search → open作者DevelopSense文章正文91–102行

Status: original_body_read

- 分别说明自动检查覆盖的已知条件与仍需判断的产品风险。
- 用具体例子澄清团队术语，排查表面一致。
- 报告应帮助决策者理解产品状态及证据局限。

**Prompt:** 请区分本轮自动检查结果、探索观察和未经验证的判断；列明这些证据能支持哪些发布决定，哪些问题仍未知。

**Limits:** 属于特定测试流派的术语框架；文章肯定工具价值，不应解释为反自动化。

## BQ12 - Cem Kaner (qa)

[What Is a Good Test Case?](https://kaner.com/pdfs/GoodTest.pdf)

web search → open作者署名16页论文，读第2–9页信息目标、质量属性、风险与回归正文；另读2008年风险测试讲义相关页。

Status: original_body_read

- 先确定本轮测试要为哪类决定提供信息，再选择测试形式。
- 为具体失败风险选择有代表性且便于观察、复现的用例。
- 审视用例的信息增量与机会成本，避免用用例数量代替质量。

**Prompt:** 请为每项测试写明要回答的问题、为何选择该输入、如何判断及复现；解释结果如何改变风险认识，勿以用例数量证明测试充分。

**Limits:** 2003年的测试设计论文；测试不能穷尽或证明产品绝对正确，已通过的关键回归不能仅因近期无缺陷就删除。

## BQ13 - Lisa Crispin (qa)

[Using Customer Acceptance Tests to Drive Agile Software Development](https://www.methodsandtools.com/archive/archive.php?id=23)

web search → open Methods & Tools本人署名文章正文

Status: original_body_read

- 开发前与客户共同形成可理解的验收例子。
- 让验收测试促进需求沟通，并形成迭代反馈。
- 根据成本选择测试细节与自动化时机。

**Prompt:** 从业务故事提炼正常、边界和异常例子，先核对预期结果与业务含义，再决定哪些验收检查值得自动化。

**Limits:** 实践经验来自特定团队；不能要求一切需求都先写完整自动化或以示例取代探索。

## BQ14 - Janet Gregory (qa)

[Testing from a holistic point of view](https://janetgregory.ca/testing-from-a-holistic-point-of-view/)

web search定位作者文章 → open原站正文95–140行；另一候选文章429/超时未计入

Status: original_body_read

- 在发现、规划、构建、部署与观察各阶段明确测试活动。
- 同一构建产物跨环境验证，区分配置和数据差异。
- 利用线上观察检验原始假设，并在信息不足时回到上游。

**Prompt:** 请标出本需求在各阶段需要的质量证据，连接验收例子、构建验证和上线观察；发现需求不清时返回澄清，不把问题留到末端。

**Limits:** 整体模型不是阶段硬门禁；原文图示与一句描述存在笔误，提炼依据后续逐阶段正文。

## BQ15 - Elisabeth Hendrickson (qa)

[The Agile Acid Test](https://www.linkedin.com/pulse/agile-acid-test-elisabeth-hendrickson?tl=en)

web search → open LinkedIn本人署名公开文章正文33–43行；作者说明原博客已退役

Status: original_body_read

- 用持续交付价值、可持续节奏与适应变化评估流程。
- 识别为追求速度而牺牲质量和以可视化做微观管理的问题。
- 把反馈与协作效果纳入评估，避免只核对仪式执行。

**Prompt:** 评估测试流程时，请说明它如何缩短有效反馈、保护可持续节奏并支持需求变化；用实际结果验证，不以会议齐全证明敏捷。

**Limits:** 作者2023年重发旧文；这是组织评估框架，不能单独作为功能验收依据。

## BQ16 - Anne-Marie Charrett (qa)

[Product Excellence - Continuous Quality from Discovery to Support](https://www.annemariecharrett.com/product-excellence-continuous-quality-from-discovery-to-support/)

web search → open作者署名原文23–115行；另读作者There are no bad testers only bad systems全文

Status: original_body_read

- 以共同的客户价值定义贯通发现、交付与支持的质量。
- 主动设计反证与失败场景，抵消确认偏误。
- 让QA参与原型、观测与反馈，暴露团队交接处的缺口。

**Prompt:** 请先说明本功能给谁提供什么价值，再选择能验证价值和暴露失败的证据；把运维支持与客户反馈接回质量判断。

**Limits:** 跨阶段协作不能由QA独自承担全部质量责任；生产验证仍需授权与适当隔离。

## BQ17 - Alan Page (qa)

[Peering Into the White Box: A Testers Approach to Code Reviews](https://angryweasel.com/Articles/A%20testers%20approach%20to%20code%20reviews.pdf)

web search → open作者站署名7页论文；读第2–3页评审步骤与摘要的根因/清单方法

Status: original_body_read

- 让测试人员用风险视角参与代码评审。
- 每轮聚焦检查清单的一种缺陷，记录疑问与耗时。
- 用缺陷根因持续更新清单，通过评审讨论共享发现方法。

**Prompt:** 挑选本次变更最高风险的一段代码，围绕一个故障类别审查并记录证据；把已确认缺陷转化为后续评审提示。

**Limits:** 作者团队测试人员普遍具备编程能力；文中60–90分钟是经验安排，不应机械作为每次任务配额。

## BQ18 - Angie Jones (qa)

[Guide to Conducting Test Automation Code Reviews](https://applitools.com/blog/guide-to-test-automation-code-reviews/)

web search → open Applitools本人署名正文77–155行；个人博客链接失败后采用发布机构原文

Status: original_body_read

- 围绕一个业务行为检查所有受影响断言与不应变化的结果。
- 测试各自创建和清理数据，能够独立及并行运行。
- 审查稳定定位与条件等待，避免结构索引和固定sleep。

**Prompt:** 请评审自动化测试是否真的验证业务行为、是否遗漏连带结果，并检查数据隔离、定位稳定性和等待条件；给出具体漏报或误报例子。

**Limits:** 文章含供应商产品推广；方法可独立采用，视觉检查不能替代必要业务断言。
