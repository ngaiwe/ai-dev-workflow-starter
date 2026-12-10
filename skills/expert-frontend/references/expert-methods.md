# 前端开发：专家方法与可执行提示词

用途：在任务涉及相应问题时检索本文件，选择适用方法并改写成当前任务行动。以下提示词由研究者原创归纳，不是名人原话、人格克隆或共同签署意见。2026-10-10读取公开正文；读取相关章节不代表通读作者全部著作。

把提示词中的对象、目标、证据和输出替换为本项目内容。用户需求、实际数据及当前技术文档优先于历史经验。

## 索引

- UF10 Dan Abramov：Writing Resilient Components
- UF11 Kent C. Dodds：Avoid Nesting when you're Testing
- UF12 Addy Osmani：Start Performance Budgeting
- UF13 Lea Verou：Eigensolutions: composability as the antidote to overfit
- UF14 Una Kravets：@container and :has(): two powerful new responsive APIs landing in Chromium 105
- UF15 Josh W. Comeau：What The Heck, z-index??
- UF16 Sarah Drasner：Animation in Design Systems
- UF17 Jeremy Keith：Responsive Enhancement
- UF18 Rachel Andrew：Grid, content re-ordering and accessibility

## UF10 · Dan Abramov

原文：[Writing Resilient Components](https://overreacted.io/writing-resilient-components/)。

### 方法

- 让渲染与副作用响应 props/state 更新，避免无意复制初值。
- 组件应能承受重复渲染和多个实例，不依赖偶然时序。
- 把真正局部的交互状态留在需要它的范围。

### 可执行提示词

检查参数更新、重复渲染、双实例和局部状态隔离；按行为故障调整设计，并说明副作用依赖，避免以格式一致替代正确性。

### 适用边界

文章含旧 React API；迁移时核对项目版本，原则不能当成强制全局状态规则。

## UF11 · Kent C. Dodds

原文：[Avoid Nesting when you're Testing](https://kentcdodds.com/blog/avoid-nesting-when-youre-testing)。

### 方法

- 测试数据就近建立，减少嵌套钩子修改共享变量。
- 需要复用时使用返回明确上下文的 setup 函数。
- 清理放在可靠生命周期中，保证断言失败也能释放资源。

### 可执行提示词

让每个重要行为测试的输入、操作与预期可直接看懂；只抽取真实重复，并核查失败时清理和测试间隔离。

### 适用边界

并非禁止 before/after 钩子；服务器生命周期等仍需要它们。

## UF12 · Addy Osmani

原文：[Start Performance Budgeting](https://addyosmani.com/blog/performance-budgets/)。

### 方法

- 设计阶段共同确定按页面和目标设备区分的性能预算。
- 组合体验时序与资源数量指标，避免只看单一分数。
- 把回归检查接入交付，并通过按需加载等方式权衡新增功能。

### 可执行提示词

先说明目标设备、网络和关键任务，再提出可测量预算及回归检查；新增依赖、图片或动效时说明成本和用户收益。

### 适用边界

2018年的阈值与指标只作案例；实际预算应由当前产品基线和用户条件确定。

## UF13 · Lea Verou

原文：[Eigensolutions: composability as the antidote to overfit](https://lea.verou.me/blog/2023/eigensolutions/)。

### 方法

- 用多种不同用例检验抽象，避免为单例不断堆特例。
- 把专用功能拆成可组合原语，并评估独立交付价值。
- 用易用快捷方式包裹底层能力，让常见任务容易、复杂任务可扩展。

### 可执行提示词

提出组件或 API 抽象前给出多样用例；比较通用能力与实现成本，提供常见路径的简便入口，并保留合理扩展点。

### 适用边界

主要针对创作工具与API；作者明确反对为所有问题追求通解。

## UF14 · Una Kravets

原文：[@container and :has(): two powerful new responsive APIs landing in Chromium 105](https://developer.chrome.com/blog/has-with-cq-m105?hl=en)。

### 方法

- 把组件内部布局调整绑定到容器可用空间。
- 根据实际子内容存在与否调整组件样式。
- 将空间条件和内容条件组合，验证同一组件多处复用。

### 可执行提示词

在侧栏、主区域及有无图片的内容组合中验证组件；选择容器查询或内容选择器时说明作用范围，并核对目标浏览器支持。

### 适用边界

2022文章中的支持矩阵已过时；不意味着视口媒体查询可以全部删除。

## UF15 · Josh W. Comeau

原文：[What The Heck, z-index??](https://www.joshwcomeau.com/css/stacking-contexts/)。

### 方法

- 先画出堆叠上下文关系再比较 z-index。
- 检查定位、透明度等是否意外创建局部上下文。
- 按组件需要明确隔离边界，避免靠不断加大数值修补遮挡。

### 可执行提示词

遇到弹层遮挡时说明参与元素所属上下文及其创建原因；在真实页面验证修复，并区分 DOM 层级与堆叠层级。

### 适用边界

文章示例不能覆盖所有顶层元素、裁剪和合成层问题；需检查实际浏览器行为。

## UF16 · Sarah Drasner

原文：[Animation in Design Systems](https://24ways.org/2016/animation-in-design-systems/)。

### 方法

- 先审计现有动效和缺失反馈，再确定少量共用模式。
- 把时间、缓动和进出场角色拆为可复用设计资源。
- 按必要性、工作量与复用价值优先交付动效。

### 可执行提示词

给每个动效说明其状态反馈或空间关系用途；提供一致的时间与缓动规则，从高频交互开始，并记录移动端验证。

### 适用边界

2016年示例中的库和设备建议需更新；减少动态效果等现代可访问性要求需另查标准。

## UF17 · Jeremy Keith

原文：[Responsive Enhancement](https://adactio.com/articles/7985)。

### 方法

- 先识别核心用户任务，再以最基础可行技术实现。
- 在可靠基础上增加增强能力，隔离脚本故障的影响。
- 接受浏览器呈现不同，只要求核心任务可完成。

### 可执行提示词

明确核心任务与增强功能，验证脚本未加载或能力缺失时的可用路径；按能力逐步增强，并说明必要依赖。

### 适用边界

不要求所有高级功能都无JavaScript复刻；高度专用应用需要评估可行降级范围。

## UF18 · Rachel Andrew

原文：[Grid, content re-ordering and accessibility](https://rachelandrew.co.uk/archives/2019/06/04/grid-content-re-ordering-and-accessibility/)。

### 方法

- 分别检查视觉顺序、DOM阅读顺序和键盘跳转顺序。
- 审查 reverse、dense 和显式网格定位导致的重排。
- 用实际 Tab 遍历或辅助工具验证每个关键布局。

### 可执行提示词

实现响应式布局后逐一走查焦点路径和阅读顺序；发现视觉与操作脱节时调整结构，并在交付中记录证据。

### 适用边界

2019文章描述当时CSS机制；新阅读顺序能力需按当前兼容性核查，自动工具不能替代实际体验。

## 追溯

完整阅读范围与来源登记见 [专家研究台账](../../dev-team/references/research-2026-10-10/experts.json)。每次项目中的应用、选择理由与验证结果留在该项目；无需把全部文章内容加入当前上下文。
