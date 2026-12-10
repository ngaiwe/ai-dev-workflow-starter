# 研究交付独立复核

审计日期：2026-10-10。仅写此报告，未修改正式技能、Agent或岗位手册。

结论：数量、元数据内部一致性、六岗提示词追溯及本次原文抽样通过。审计中的两项记录发现：一项已修复并复核，一项属于主流程正在生成的汇总报告，待最终结构检查，不作为最终失败。这个结论不等同于重新精读全部127份技能或54篇文章，也不证明上游脚本执行效果。审计者曾参与产品运营18位研究；本轮重新发起网络读取并与落地材料交叉比较，但不能称为人员完全独立的双盲审计。

## 核对范围与方法

- 读取 overview.md、github-skills.json、repositories.json、experts.json，并检查 search-log.json 的检索口径。
- 读取六岗 handbook.md；程序逐项检查六岗 expert-methods.md 的作者、URL、提示词与专家台账是否一致，检查本地链接和GH编号是否有效。
- 独立通过 web open 重新打开六位专家原文（六岗各一位），读取下表所列相关正文。重新打开两个固定提交GitHub Skill正文，没有执行其中的指令或脚本。
- 另经HTTPS下载同两份固定来源，重新计算字节数及SHA256；调用GitHub公开API重查两仓库的星标及最近推送时间。

## 数量与去重

| 项目 | 本次复核结果 | 可证明的范围 |
| --- | --- | --- |
| GitHub Skill | 127条，13个仓库 | 仓库+路径无重复，记录的SHA256无重复 |
| 深读状态 | 27条 selected_sections_read；100条 scope_screened | 仅27条声明进一步阅读相关方法章节；不能把127条全称为深入研究 |
| 作者 | 54个不同姓名，六岗各9位 | 没有重复姓名凑数；联合署名文章没有额外重复计人 |
| 方法 | 52人各3项，2人各2项 | 共160项台账方法，均有对应岗位提示词和边界 |
| 来源字段 | 必填字段均存在 | 54条有标题、URL、日期、读取方式；GitHub固定提交格式和哈希格式均有效 |
| 仓库映射 | 全部一致 | 127条仓库、提交、星标与13仓库台账匹配 |
| 提示词落地 | 54条全部一致 | 各岗方法库保留作者、源URL和对应提示词，没有仅在总览列人名 |
| 引用 | GH编号全部可解析 | 十二份岗位材料的本地链接均存在 |

无相同内容哈希只能证明字节级不相同，不能证明127个主题或方法完全独立。台账含多个来源的代码审查、测试驱动等相近主题；总览明确允许不同实现比较，因此该口径合理，不应改称127种互不重叠的能力。此轮没有对全部127个固定链接重新下载，原始读取程度仍以台账记录为限。

## 六岗原文抽查

| 岗位/条目 | 独立重开的第一手原文 | 本次核验段落与结论 |
| --- | --- | --- |
| 产品 PO01 Marty Cagan | [The Four Big Risks](https://www.svpg.com/four-big-risks/) | 正文四类风险、角色责任及早期协作验证段落支持台账；未把风险清单说成已完成验证。 |
| 运营 PO14 Casey Winters | [With Growth, Don't Forget About the Long Term](https://www.caseyaccidental.com/p/long-term-growth) | 游客/账号分组、优惠券延迟兑换及短长期复查案例支持方法；本地未照搬贬低游客的文案，观察窗口注明须适配业务。 |
| UI UF09 Steve Krug | [You say “potato,” I say “focus group”](https://sensible.com/you-say-potato-i-say-focus-group/) | 正文区别意见讨论与实际操作观察，支持邀请相关方观察测试；台账没有虚构此短文不存在的样本量方法。 |
| 前端 UF18 Rachel Andrew | [Grid, content re-ordering and accessibility](https://rachelandrew.co.uk/archives/2019/06/04/grid-content-re-ordering-and-accessibility/) | 源顺序、视觉顺序、Tab与屏幕阅读顺序风险，以及Tab检查建议支持方法；本地承认2019年的机制描述需查当前兼容性。 |
| 后端 BQ09 Chris Richardson | [Pattern: Idempotent Consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html) | 至少一次投递、已处理消息ID、事务内唯一键支持方法；本地额外明确外部副作用并不自动幂等，边界正确。 |
| QA BQ11 Michael Bolton | [On Testing and Checking Refined](https://developsense.com/blog/2013/03/testing-and-checking-redefined) | 正文讨论术语表面一致、工具与人的判断及知情决策；本地未解读为反自动化。 |

本表仅证明所列六篇相关方法段落得到本轮独立复核。没有把导航、评论、链接到的文章或作者其他著作算作已读。54条总量是台账核对结果，不是本轮54篇全部二次读取。

## GitHub固定来源与热度抽查

1. [GH007 verification-before-completion](https://github.com/obra/superpowers/blob/bb92a77741419a4ab5f06e711a283343f1ada0c3/skills/verification-before-completion/SKILL.md)：原文证据先于完成声明、查看实际结果及不可只相信Agent报告，支持QA手册的版本与执行证据要求。重新下载3646字节，SHA256为 `2befe7fc55bcadaa3d97dd9e8efeb633d2561c0ebe74c5a8b17c4d9e7e4520b3`，与台账一致。本地未继承“每次发言都重跑所有命令”等过强字面规则。
2. [GH044 ab-testing](https://github.com/coreyhaines31/marketingskills/blob/1efedbc5148b54b2f0f6c6c9fe0be62e151c7fff/skills/ab-testing/SKILL.md)：假设、主指标/护栏、样本量、停止规则和固定周期/序贯方法区别支持运营手册。重新下载12540字节，SHA256为 `bde64a0c54013a9003b9967f5be61758a3302cbcde2145c6a13a6d8a49d9f342`，与台账一致。本地没有照搬通用实验频次、胜率或ICE分数为硬门槛。

本轮GitHub API实查：obra/superpowers为296938星，最近推送2026-10-10T03:03:30Z；coreyhaines31/marketingskills为53950星，最近推送2026-10-08T21:51:51Z，均与台账吻合。仅抽查两个仓库，没有重新核查其他十一仓库。

总览将热度限定为检查时仓库星标代理，明确非单Skill排名、非全站Top127、非效果证据，未发现这部分夸大。许可字段有15条为null，应理解为未知或未确定，不能在后续安装/分发时声称127条许可均已确认。

## 发现与修订建议

### R1：总览汇总验证报告尚在生成（进行中，非最终失败）

审计时 overview.md 的 `[验证报告](validation.md)` 指向的文件不存在。其他被检查的本地链接有效。主流程已说明该文件等待三路审计结果后汇总生成，最后会进行结构检查；因此保留为交接检查项，不将暂时不存在视为最终交付失败。本报告不声称它已经生成。

### R2：两条“方法已吸收”曾缺直接手册编号引用（已修复并复核）

初次检查发现GH029 constraint-driven-development、GH075 web-design-guidelines均标为方法已吸收，但六岗handbook没有直接编号。主流程已修复；本审计重新读取并确认：GH029位于QA手册第18行的覆盖率与质量门槛段，GH075位于UI手册第26行的Web当前规范来源段。对应内容存在，来源映射问题关闭。

### 记录一致性改进（非缺陷）

read_status使用original_body_read、read_primary_body、read_body、read_public_sections四种命名；总览已经澄清读取相关正文并非通读全文，但机器汇总容易把前三种误读为全篇精读。后续可统一为sections_read并单列读取范围，保留公开章节的付费限制。

## 方法与执行约束的冲突检查

在所读六岗手册及抽查方法中未见必须修复的执行冲突。对比发现以下必要限制已落实：

- 用户/项目事实优先于专家经验；缺访谈或数据时不能虚构。
- 热门UI风格、历史React/CSS机制和旧性能数字没有变成默认项目规范。
- 提高转化与长期留存的张力通过群组、长期指标和保护指标处理，没有要求一律缩短引导。
- 测试/启发式/截图各自有证据范围；QA报告不代替PM实际业务验收。
- 外部访谈、发信、投放、发布按用户授权进行；研究文章没有取得执行权限。
- 研究与方法库按需读取，没有把所有上游指令同时安装成全局强制规则。

本次没有做真实项目演练、执行上游脚本或测量改造后的业务效果。可以据此接受“研究资料和六岗方法已形成”的有限结论；不能据此声明六岗在真实项目中全部验收通过。
