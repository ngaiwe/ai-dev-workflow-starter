# UI交互与前端：18位专家原文研究

研究日期：2026-10-10。9位UI交互、9位前端，均经搜索定位并打开原文正文；未将搜索摘要计作阅读。方法是简短原创释义，岗位提示词是研究者据此编写的应用建议，不是专家原话或专家背书。历史文章的API、支持矩阵、阈值不直接视为当前标准。

## UF01 Jakob Nielsen · ui

原文：[10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/)

阅读记录：web 搜索→打开正文→HTTP 抽取正文核读；2026-10-10；read_primary_body。

- 每项操作及时反馈状态，并用用户熟悉的词解释结果。
- 优先消除高代价错误，提供可发现的取消、撤销和恢复入口。
- 让所需信息在当前任务上下文可见，减少跨页记忆。

**岗位提示词：** 以真实任务逐步审查状态、术语、退出和错误恢复；为每个发现给出界面位置、用户影响与具体改法。

**适用限制：** 启发式是检查框架，不能代替目标用户测试；本文为持续修订版本。

## UF02 Don Norman · ui

原文：[Signifiers, not affordances](https://jnd.org/signifiers-not-affordances/)

阅读记录：web 搜索→打开本人站正文→定位 Signifiers 段；2026-10-10；read_primary_body。

- 明确展示哪里可操作、当前发生什么和有哪些下一步。
- 检查人为线索与偶然线索，避免空白、轨迹等被用户误解。
- 数字界面丢失实物线索时，主动补充位置和剩余量提示。

**岗位提示词：** 逐个关键控件描述用户能看到的操作线索和预期结果；找出必须靠猜测的行为，补足可感知提示后再验证理解。

**适用限制：** 线索依赖社会习惯且可能不可靠；文章不是视觉样式清单。

## UF03 Jared Spool · ui

原文：[The Back Story for the $300 Million Button](https://archive.uie.com/brainsparks/2011/10/17/the-back-story-for-the-300-million-button/)

阅读记录：web 搜索→打开UIE本人署名文章→核读完整正文；另读UX Strategy Means Business演讲稿作补充；2026-10-10；read_primary_body。

- 先观察真实任务中的卡点，再用生产行为数据检查是否普遍发生。
- 核查整个任务链的埋点，包括认证、恢复与返回步骤，防止漏斗遗漏。
- 把解除阻碍的设计变化与完成行为、业务结果联系起来测量。

**岗位提示词：** 从任务观察提出假设，逐步核对漏斗事件是否完整；对关键流失点补足证据，再提出减少阻碍的方案并比较实施前后结果。

**适用限制：** 这是匿名历史客户案例，收益不可直接外推；文章展示观察与分析过程，不等同于随机对照因果证明。

## UF04 Luke Wroblewski · ui

原文：[Inline Validation in Web Forms](https://alistapart.com/article/inline-validation-in-web-forms/)

阅读记录：web 搜索→打开署名原文→核读研究与 After/While 段；2026-10-10；read_primary_body。

- 对难猜答案或限制较多的字段优先考虑就地校验。
- 开放输入通常完成后校验；需要即时帮助时设置合理延迟。
- 反馈保持可见，区分格式符合要求与内容真实正确。

**岗位提示词：** 为每个字段指定规则提示、触发时机和反馈持久性；用完成时长、错误率与满意度比较，避免用户尚未输入就报错。

**适用限制：** 依据22人的注册表单研究；不能外推为所有表单都应实时校验。

## UF05 Bruce Tognazzini · ui

原文：[First Principles of Interaction Design (Revised & Expanded)](https://asktog.com/atc/principles-of-interaction-design/)

阅读记录：web 搜索→打开本人站→HTTP 核读 Introduction/Aesthetics/Anticipation/Autonomy；2026-10-10；read_primary_body。

- 每一步在当地提供所需工具与信息，减少离开任务寻找资源。
- 保持状态可见、及时且准确，支持用户掌握进度。
- 视觉改版也要比较学习成本、满意度和生产效率。

**岗位提示词：** 按任务步骤检查缺失信息、状态可信度和控制权；视觉调整后列出需要复核的行为指标，避免仅凭审美判断改善。

**适用限制：** 长篇原则含历史设备案例；具体尺寸和实现需按当前平台验证。

## UF06 Aarron Walter · ui

原文：[Connected UX](https://alistapart.com/article/connected-ux/)

阅读记录：web 搜索→打开署名原文→HTTP 核读正文；2026-10-10；read_primary_body。

- 把访谈、可用性发现、客服反馈和行为数据放入可检索研究库。
- 借助主题与用户类型标签跨来源寻找模式，减少重复研究。
- 定期提炼洞见并允许跨职能贡献，避免研究报告沉没。

**岗位提示词：** 先检索已有研究，再列出证据来源、矛盾与缺口；将设计决定回链到观察记录，并把新发现保存为其他岗位可复用的条目。

**适用限制：** 集中数据不等于自动可靠；权限、隐私和样本偏差需另行处理，勿照搬旧工具。

## UF07 Brad Frost · ui

原文：[Atomic Design Methodology](https://atomicdesign.bradfrost.com/chapter-2/)

阅读记录：web 搜索→打开作者在线书章节→核读 Pages 与 part/whole；2026-10-10；read_primary_body。

- 同时考察组件与整页，反复验证局部修改对整体的影响。
- 用真实代表性内容检验模板，再反馈修正底层组件。
- 覆盖长短文案、数据数量和权限差异等页面变体。

**岗位提示词：** 交付可复用组件时同步给出真实页面示例和极端内容；发现整页失效时回改组件规则，说明哪些变体共享结构。

**适用限制：** 原子设计是思考模型，不要求机械五层目录或先造完组件再做页面。

## UF08 Vitaly Friedman · ui

原文：[Designing Better Error Messages UX](https://www.smashingmagazine.com/2022/08/error-messages-ux-design/)

阅读记录：web 搜索→打开署名原文→核读位置、摘要与结尾实践；2026-10-10；read_primary_body。

- 错误提示说明可执行修正方法并给正确输入示例。
- 采用文字与图标等多种线索，不只依赖红色。
- 根据键盘、自动填充和表格位置安排错误与摘要，确保可同时看见输入。

**岗位提示词：** 补全失败路径，注明提示位置、修正方式与回到字段的方法；在移动键盘和表格场景检查遮挡，并观察错误恢复时长。

**适用限制：** 字段上方提示有布局移动代价；校验时机、滚动方式需用具体任务验证。

## UF09 Steve Krug · ui

原文：[You say “potato,” I say “focus group”](https://sensible.com/you-say-potato-i-say-focus-group/)

阅读记录：web 搜索→打开本人站博文→核读全文；2026-10-10；read_primary_body。

- 可用性测试让参与者实际使用产品以发现困惑与阻碍。
- 将意见讨论与实际操作观察分清，避免证据错用。
- 邀请利益相关者观看一次测试，让方法差异变得可理解。

**岗位提示词：** 把验收问题改写成可执行任务，记录参与者实际动作和卡点；口头喜欢或满意不能单独证明任务能够完成。

**适用限制：** 短文只解释方法差异，没有提供样本量、完整招募与主持规则。

## UF10 Dan Abramov · frontend

原文：[Writing Resilient Components](https://overreacted.io/writing-resilient-components/)

阅读记录：web 搜索→打开本人站文章→核读数据流实例及 recap；2026-10-10；read_primary_body。

- 让渲染与副作用响应 props/state 更新，避免无意复制初值。
- 组件应能承受重复渲染和多个实例，不依赖偶然时序。
- 把真正局部的交互状态留在需要它的范围。

**岗位提示词：** 检查参数更新、重复渲染、双实例和局部状态隔离；按行为故障调整设计，并说明副作用依赖，避免以格式一致替代正确性。

**适用限制：** 文章含旧 React API；迁移时核对项目版本，原则不能当成强制全局状态规则。

## UF11 Kent C. Dodds · frontend

原文：[Avoid Nesting when you're Testing](https://kentcdodds.com/blog/avoid-nesting-when-youre-testing)

阅读记录：web 搜索→打开本人署名文章→核读嵌套、setup 与 cleanup；2026-10-10；read_primary_body。

- 测试数据就近建立，减少嵌套钩子修改共享变量。
- 需要复用时使用返回明确上下文的 setup 函数。
- 清理放在可靠生命周期中，保证断言失败也能释放资源。

**岗位提示词：** 让每个重要行为测试的输入、操作与预期可直接看懂；只抽取真实重复，并核查失败时清理和测试间隔离。

**适用限制：** 并非禁止 before/after 钩子；服务器生命周期等仍需要它们。

## UF12 Addy Osmani · frontend

原文：[Start Performance Budgeting](https://addyosmani.com/blog/performance-budgets/)

阅读记录：web 搜索→打开本人站→HTTP 核读全文；2026-10-10；read_primary_body。

- 设计阶段共同确定按页面和目标设备区分的性能预算。
- 组合体验时序与资源数量指标，避免只看单一分数。
- 把回归检查接入交付，并通过按需加载等方式权衡新增功能。

**岗位提示词：** 先说明目标设备、网络和关键任务，再提出可测量预算及回归检查；新增依赖、图片或动效时说明成本和用户收益。

**适用限制：** 2018年的阈值与指标只作案例；实际预算应由当前产品基线和用户条件确定。

## UF13 Lea Verou · frontend

原文：[Eigensolutions: composability as the antidote to overfit](https://lea.verou.me/blog/2023/eigensolutions/)

阅读记录：web 搜索→打开本人站→HTTP 核读 overfitting/composability/layering；2026-10-10；read_primary_body。

- 用多种不同用例检验抽象，避免为单例不断堆特例。
- 把专用功能拆成可组合原语，并评估独立交付价值。
- 用易用快捷方式包裹底层能力，让常见任务容易、复杂任务可扩展。

**岗位提示词：** 提出组件或 API 抽象前给出多样用例；比较通用能力与实现成本，提供常见路径的简便入口，并保留合理扩展点。

**适用限制：** 主要针对创作工具与API；作者明确反对为所有问题追求通解。

## UF14 Una Kravets · frontend

原文：[@container and :has(): two powerful new responsive APIs landing in Chromium 105](https://developer.chrome.com/blog/has-with-cq-m105?hl=en)

阅读记录：web 搜索→打开 Chrome 机构署名文章→核读示例正文；2026-10-10；read_primary_body。

- 把组件内部布局调整绑定到容器可用空间。
- 根据实际子内容存在与否调整组件样式。
- 将空间条件和内容条件组合，验证同一组件多处复用。

**岗位提示词：** 在侧栏、主区域及有无图片的内容组合中验证组件；选择容器查询或内容选择器时说明作用范围，并核对目标浏览器支持。

**适用限制：** 2022文章中的支持矩阵已过时；不意味着视口媒体查询可以全部删除。

## UF15 Josh W. Comeau · frontend

原文：[What The Heck, z-index??](https://www.joshwcomeau.com/css/stacking-contexts/)

阅读记录：web 搜索→打开本人站教程→核读上下文与修复示例；2026-10-10；read_primary_body。

- 先画出堆叠上下文关系再比较 z-index。
- 检查定位、透明度等是否意外创建局部上下文。
- 按组件需要明确隔离边界，避免靠不断加大数值修补遮挡。

**岗位提示词：** 遇到弹层遮挡时说明参与元素所属上下文及其创建原因；在真实页面验证修复，并区分 DOM 层级与堆叠层级。

**适用限制：** 文章示例不能覆盖所有顶层元素、裁剪和合成层问题；需检查实际浏览器行为。

## UF16 Sarah Drasner · frontend

原文：[Animation in Design Systems](https://24ways.org/2016/animation-in-design-systems/)

阅读记录：web 搜索→打开作者作品目录→跟随原文到24ways核读全文；CSS-Tricks原候选正文被阻挡，未计入；2026-10-10；read_primary_body。

- 先审计现有动效和缺失反馈，再确定少量共用模式。
- 把时间、缓动和进出场角色拆为可复用设计资源。
- 按必要性、工作量与复用价值优先交付动效。

**岗位提示词：** 给每个动效说明其状态反馈或空间关系用途；提供一致的时间与缓动规则，从高频交互开始，并记录移动端验证。

**适用限制：** 2016年示例中的库和设备建议需更新；减少动态效果等现代可访问性要求需另查标准。

## UF17 Jeremy Keith · frontend

原文：[Responsive Enhancement](https://adactio.com/articles/7985)

阅读记录：web 搜索→打开本人站转载本人原文→核读正文；2026-10-10；read_primary_body。

- 先识别核心用户任务，再以最基础可行技术实现。
- 在可靠基础上增加增强能力，隔离脚本故障的影响。
- 接受浏览器呈现不同，只要求核心任务可完成。

**岗位提示词：** 明确核心任务与增强功能，验证脚本未加载或能力缺失时的可用路径；按能力逐步增强，并说明必要依赖。

**适用限制：** 不要求所有高级功能都无JavaScript复刻；高度专用应用需要评估可行降级范围。

## UF18 Rachel Andrew · frontend

原文：[Grid, content re-ordering and accessibility](https://rachelandrew.co.uk/archives/2019/06/04/grid-content-re-ordering-and-accessibility/)

阅读记录：web 搜索→打开本人站文章→核读全部正文；2026-10-10；read_primary_body。

- 分别检查视觉顺序、DOM阅读顺序和键盘跳转顺序。
- 审查 reverse、dense 和显式网格定位导致的重排。
- 用实际 Tab 遍历或辅助工具验证每个关键布局。

**岗位提示词：** 实现响应式布局后逐一走查焦点路径和阅读顺序；发现视觉与操作脱节时调整结构，并在交付中记录证据。

**适用限制：** 2019文章描述当时CSS机制；新阅读顺序能力需按当前兼容性核查，自动工具不能替代实际体验。
