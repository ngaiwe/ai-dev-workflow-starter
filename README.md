# ai-dev-workflow-starter｜防 AI 写崩的全套 AI 研发工作流与 Skill 协作模板

> **整理与开源**：**燃川**（10 年大厂研发与业务中台，全栈背景，专注 AI 应用落地与企业技术咨询；微信公众号/视频号：**燃川921**｜抖音/知乎/小红书：**燃川**）

个人和小团队用 AI 写代码，最难的早就不是“把东西做出来”，而是**上线后改一个 Bug 崩三个功能、对话一长烧掉一半 Token、没有独立验收根本不敢上线收钱**。

本仓库完整开源一套经过真实项目验证的 **「SSOT 唯一真源 + 8 岗位 Skill 分工 + S1~S6 研发门禁 + 文件契约交接 + 独立 QA 隔离验收」** AI 研发工作流模板，可直接 `git clone` 复用在 Codex、Claude Code、Cursor、Antigravity 等各类 AI 编程工具中。

![全套 AI 研发工作流与 Skill 协作架构](assets/workflow-overview.png)

---

## 一、目录结构

```text
ai-dev-workflow-starter/
├── AGENTS.md                       # 全局研发协作总纲（上下文治理、门禁、契约交接、验收红线）
├── routing.example.json            # 多引擎分流与推理档位自动路由参考配置
├── sync-links.example.sh           # 一键软链挂载示例脚本（跨工具零拷贝复用）
├── agents/                         # 7 大研发岗位人设与权限边界定义（TOML）
│   ├── dev_product_manager.toml    # 产品经理：需求拆解、PRD 与 BDD 验收断言
│   ├── dev_operations.toml         # 运营：用户场景、业务价值与效果指标
│   ├── dev_ui.toml                 # UI 交互：四态/三态设计与单文件 HTML 交互原型
│   ├── dev_frontend.toml           # 前端：组件还原、页面状态与前端自测
│   ├── dev_backend.toml            # 后端：数据模型、接口契约、并发安全与单测
│   ├── dev_qa.toml                 # 独立 QA：隔离上下文回归与缺陷复测
│   └── dev_architecture.toml       # 架构图专岗：系统架构、时序与数据流图
├── skills/                         # 按需加载的专家 Skill 技能库
│   ├── dev-team/                   # 整队协作总调度（S1~S6 阶段流转与放行规则）
│   ├── expert-product/             # 单岗专家：产品经理
│   ├── expert-operations/          # 单岗专家：运营
│   ├── expert-ui/                  # 单岗专家：UI 交互
│   ├── expert-frontend/            # 单岗专家：前端开发
│   ├── expert-backend/             # 单岗专家：后端开发
│   ├── expert-qa/                  # 单岗专家：独立 QA
│   └── expert-architecture/        # 单岗专家：架构图设计
└── assets/
    └── workflow-overview.png       # 全套工作流架构总览图
```

---

## 二、S1 → S6 六阶段研发门禁（核心防崩机制）

| 阶段 | 参与岗位与工作 | 交付物 | 放行条件 |
| :--- | :--- | :--- | :--- |
| **S1 需求拆解** | 产品经理 + 运营独立分析场景、范围与 BDD 断言后再互审 | `docs/PRD.md` 初稿、验收条件、分歧清单 | **人工确认**进入 S2 |
| **S2 Kickoff** | 前后端 + UI + QA 隔离上下文独立盲审风险与依赖 | 可行性结论、问题清单、技术取舍建议 | **人工确认**进入 S3 |
| **S3 UI 设计** | 输出交互四态/网络三态规范 + 单文件可交互 HTML 原型 | `prototypes/index.html` 与状态规范 | **浏览器验收确认**进入 S4 |
| **S4 UI 评审** | UI + 前后端核对视觉还原度、数据字段与接口限制 | 评审结论与差异处理清单 | 无阻塞直通 S5 |
| **S5 技术评审** | 输出 `ARCH_SPEC.md` 与架构图；高风险强制**只读红队审阅** | `docs/ARCH_SPEC.md`、`docs/PRD_REVIEW.md`（P0/P1） | **人工批准**才允许编码 |
| **S6 研发验收** | 前后端分域实现自测；**独立 QA 全新会话执行真实回归** | 可运行成果、独立测试报告与运行证据 | 无 P0 阻塞且证据齐全 |

> **轻量小改用法**：改文案、调样式、修小 Bug 无需启动 S1~S6 整队，直接点名对应单岗 Skill（如 `$expert-backend`、`$expert-qa`）即可。

---

## 三、10 分钟快速上手

1. **克隆仓库到本机固定目录**：
   ```bash
   git clone https://github.com/ngaiwe/ai-dev-workflow-starter.git ~/.ai-workflow-brain
   ```
2. **按你的工具挂载规范与 Skill**（参考 `sync-links.example.sh`，将 `AGENTS.md`、`agents/`、`skills/` 软链到你常用的 AI 工具配置目录，例如 `~/.codex/` 或项目根目录）。
3. **项目业务严格隔离**：
   - 公共岗位与方法论留在本仓库；
   - 每个具体业务项目的 `docs/PRD.md`、`docs/ARCH_SPEC.md`、`prototypes/index.html` 与测试证据全部留在各自项目仓库内，禁止把具体业务事实写进全局规则。

---

## 四、交流与反馈

- 微信视频号 / 公众号：**燃川921**
- 抖音 / 知乎 / 小红书：**燃川**
- 如果你在搭建个人或团队 AI 研发工作流、或项目上线遇到架构/稳定性卡点，欢迎提 Issue 或在视频评论区留言交流。
