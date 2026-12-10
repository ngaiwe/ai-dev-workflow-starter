# 后端开发：专家方法与可执行提示词

用途：在任务涉及相应问题时检索本文件，选择适用方法并改写成当前任务行动。以下提示词由研究者原创归纳，不是名人原话、人格克隆或共同签署意见。2026-10-10读取公开正文；读取相关章节不代表通读作者全部著作。

把提示词中的对象、目标、证据和输出替换为本项目内容。用户需求、实际数据及当前技术文档优先于历史经验。

## 索引

- BQ01 Martin Fowler：Microservice Prerequisites
- BQ02 Martin Kleppmann：How to do distributed locking
- BQ03 Sam Newman：Backends For Frontends
- BQ04 Pat Helland：Life beyond Distributed Transactions: an Apostate’s Opinion
- BQ05 Werner Vogels：Eventually Consistent - Revisited
- BQ06 Michael Nygard：Documenting Architecture Decisions
- BQ07 Marc Brooker：Timeouts, retries, and backoff with jitter
- BQ08 Gregor Hohpe：The Many Facets of Coupling
- BQ09 Chris Richardson：Pattern: Idempotent Consumer

## BQ01 · Martin Fowler

原文：[Microservice Prerequisites](https://martinfowler.com/bliki/MicroservicePrerequisites.html)。

### 方法

- 服务拆分前逐项核实快速环境供应、自动部署与监控能力。
- 监控同时覆盖技术故障与订单等业务异常，并验证快速回滚。

### 可执行提示词

评审服务拆分时，先列出现有部署、监控、回滚与运维协作的证据，再解释收益是否抵偿新增复杂度。

### 适用边界

2014年的成熟度门槛，时间指标不是所有团队的硬标准；不等于必须采用微服务。

## BQ02 · Martin Kleppmann

原文：[How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html)。

### 方法

- 先写明锁失效影响的是计算成本还是数据正确性。
- 正确性依赖租约时，审查资源端拒绝旧fencing token的能力。
- 把长暂停、消息延迟与租约过期列为并发故障场景。

### 可执行提示词

请说明锁要保护的不变量，构造旧持有者暂停后恢复的时序，并验证底层资源如何拒绝过期写入。

### 适用边界

文章针对2016年的Redlock及假设；具体实现需查当前语义，不能把token生成与资源校验混为一谈。

## BQ03 · Sam Newman

原文：[Backends For Frontends](https://samnewman.io/patterns/architectural/bff/)。

### 方法

- 按用户体验差异与团队所有权判断是否分设BFF。
- 绘制聚合请求依赖，独立调用可并行。
- 为非关键下游故障定义部分响应以及前端降级展示。

### 可执行提示词

为当前页面设计接口时，列出关键与可降级数据、调用依赖和响应约定；只有体验差异足以支撑时才提出独立BFF。

### 适用边界

BFF增加部署和维护成本；不能将所有业务逻辑堆进边缘聚合层。

## BQ04 · Pat Helland

原文：[Life beyond Distributed Transactions: an Apostate’s Opinion](https://www.cidrdb.org/cidr2007/papers/cidr07p15.pdf)。

### 方法

- 以实体键明确本地原子事务边界。
- 跨实体通信持久保存伙伴交互状态，重复消息应产生等价结果。
- 检查分区迁移后仍然成立的约束，避免依赖偶然同机事务。

### 可执行提示词

请列出原子事务保护范围、跨实体交互状态和重复消息处理；用实体被迁往不同节点的场景检验假设。

### 适用边界

2007年的立场论文以大规模、无跨实体事务为前提，不证明所有系统都该放弃分布式事务。

## BQ05 · Werner Vogels

原文：[Eventually Consistent - Revisited](https://www.allthingsdistributed.com/2008/12/eventually_consistent.html)。

### 方法

- 从客户端可观察行为写一致性契约。
- 区分复制可见性与ACID的业务不变量一致性。
- 为陈旧读取和写入不可用分别规定调用方处理方式。

### 可执行提示词

请用两个客户端写后读的例子说明接口保证；标出允许的数据陈旧窗口与不可用时用户可执行的操作。

### 适用边界

2008年文章不代表当前AWS产品保证；具体存储一致性必须查版本文档。

## BQ06 · Michael Nygard

原文：[Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)。

### 方法

- 每个重大决策用短ADR记录背景、决定、状态与后果。
- 同时写正面、负面与中性影响。
- 变更决策时保留原记录并指向替代记录。

### 可执行提示词

为影响接口、数据或非功能属性的选择写一份简短ADR；给出事实背景、决定、代价以及替代关系，避免事后丢失理由。

### 适用边界

不必为琐碎实现选择创建ADR；文档不能替代运行验证。

## BQ07 · Marc Brooker

原文：[Timeouts, retries, and backoff with jitter](https://d1.awsstatic.com/builderslibrary/pdfs/timeouts-retries-and-backoff-with-jitter.pdf)。

### 方法

- 按下游延迟与可接受误超时率设置连接和请求超时，核查DNS/TLS覆盖。
- 先确认副作用幂等，再选单一重试层并限制次数。
- 采用退避及抖动，检查多层重试导致的负载放大。

### 可执行提示词

请为每个远程依赖列出超时依据、重试条件、次数上限、幂等保障与抖动策略；用下游过载场景检验是否加重故障。

### 适用边界

文中的示例分位数不是默认配置；需结合真实延迟、网络和恢复目标。

## BQ08 · Gregor Hohpe

原文：[The Many Facets of Coupling](https://www.enterpriseintegrationpatterns.com/ramblings/coupling_facets.html)。

### 方法

- 分别审查位置、拓扑、数据语义与会话顺序依赖。
- 对重试记录次数、重复响应处理及幂等约定。
- 说明中间层消除了哪种依赖、又把责任转移到哪里。

### 可执行提示词

评审集成方案时，以可能发生的变化为单位检查谁必须跟着改；把消息顺序、重试和语义假设写入接口约定。

### 适用边界

异步或事件驱动不自动等于全面解耦；不能以复杂中间层追求抽象的零耦合。

## BQ09 · Chris Richardson

原文：[Pattern: Idempotent Consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html)。

### 方法

- 按至少一次投递设计重复消费场景。
- 在数据库中保存已处理消息ID，或在业务实体中保存去重信息。
- 利用订阅者与消息ID唯一键，在业务事务中阻止重复生效。

### 可执行提示词

为消息消费者写出重复投递、事务失败后重试的状态变化，并展示去重记录与业务更新的原子关系。

### 适用边界

需自行定义去重保留期及外部副作用处理；数据库去重不会自动解决所有端到端重复。

## 追溯

完整阅读范围与来源登记见 [专家研究台账](../../dev-team/references/research-2026-10-10/experts.json)。每次项目中的应用、选择理由与验证结果留在该项目；无需把全部文章内容加入当前上下文。
