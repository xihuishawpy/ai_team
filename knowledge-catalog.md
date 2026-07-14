# 知识全景目录

这是团队成员和 AI Agent 的第一检索入口。先按任务选择一个区域，再进入该区域的目录或具体文档；不要从头读取整个仓库。

- 最后复核：2026-07-13
- 维护责任：知识库 Maintainer
- 可信度：条目状态、适用条件和证据共同决定，不以目录位置代替验证

## 按任务查找

| 当前任务 | 首先读取 | 随后按需读取 |
| --- | --- | --- |
| 了解团队目标、职责或协作方式 | [团队章程](00-team/charter.md) | [角色与责任](00-team/roles.md)、[协作方式](00-team/ways-of-working.md) |
| 新成员加入团队 | [入职指南](00-team/onboarding.md) | [项目目录](60-project-profiles/catalog.md)、当前项目 `docs/index.md` |
| 开始编码或代码评审 | [工程原则](10-conventions/engineering-principles.md) | [编码标准](10-conventions/coding-standards.md)、[Git 与评审](10-conventions/git-and-review.md) |
| 处理数据、安全、权限或外部服务 | [安全与隐私](10-conventions/security-and-privacy.md) | [AI 使用政策](10-conventions/ai-usage-policy.md)、项目 ADR 与 Runbook |
| 设计 Agent 或上下文 | [AI 工程目录](20-ai-engineering/catalog.md) | [Agent 开发](20-ai-engineering/agent-development.md)、[上下文工程](20-ai-engineering/context-engineering.md) |
| 选择模型、设计评测或控制成本 | [AI 工程目录](20-ai-engineering/catalog.md) | [评测标准](20-ai-engineering/evaluation-standard.md)、[模型选择](20-ai-engineering/model-selection.md)、[成本与可观测性](20-ai-engineering/cost-and-observability.md) |
| 查跨项目技术方案或已知陷阱 | [技术知识目录](30-tech-wiki/catalog.md) | 对应主题条目及其证据 |
| 理解业务术语、模型、规则或流程 | [业务知识目录](40-biz-wiki/catalog.md) | [业务术语表](40-biz-wiki/glossary.md)、对应领域目录 |
| 规划、开发、评审或完成一次交付 | [交付生命周期](50-delivery/delivery-lifecycle.md) | [准备就绪](50-delivery/definition-of-ready.md)、[完成定义](50-delivery/definition-of-done.md)；高风险时读取对应触发门禁 |
| 做重大技术决策 | [架构评审](50-delivery/architecture-review.md) | 项目架构概览、历史 ADR、技术知识目录 |
| 响应事故或组织复盘 | [事故与复盘](50-delivery/incident-and-postmortem.md) | 项目 Runbook、相关知识条目 |
| 新增、提升、冲突或归档知识 | [贡献指南](CONTRIBUTING.md) | [知识模板](templates/knowledge.md)、待处理区与冲突区 |
| 启动新项目文档 | [项目文档骨架](project-template/README.md) | [项目 Agent 约定](project-template/AGENTS.md) |

## 区域目录

### `00-team`：团队运行

- [团队章程](00-team/charter.md)：使命、范围、原则、决策权和启动基线。
- [角色与责任](00-team/roles.md)：默认 Owner、协作责任和升级路径。
- [协作方式](00-team/ways-of-working.md)：信息源、任务流、沟通、会议、评审和事故协作。
- [入职指南](00-team/onboarding.md)：从获得访问权限到独立交付的两周路径。

### `10-conventions`：必须遵守的通用约定

- [工程原则](10-conventions/engineering-principles.md)
- [编码标准](10-conventions/coding-standards.md)
- [Git 与代码评审](10-conventions/git-and-review.md)
- [安全与隐私](10-conventions/security-and-privacy.md)
- [AI 使用政策](10-conventions/ai-usage-policy.md)

### `20-ai-engineering`：AI 系统方法

- [分类目录](20-ai-engineering/catalog.md)
- [Agent 开发](20-ai-engineering/agent-development.md)
- [上下文工程](20-ai-engineering/context-engineering.md)
- [评测标准](20-ai-engineering/evaluation-standard.md)
- [模型选择](20-ai-engineering/model-selection.md)
- [成本与可观测性](20-ai-engineering/cost-and-observability.md)

### `30-tech-wiki`：跨项目技术知识

- [分类目录](30-tech-wiki/catalog.md)：按主题与知识类型检索决策、指南和陷阱。

### `40-biz-wiki`：跨项目业务知识

- [分类目录](40-biz-wiki/catalog.md)：按业务领域检索模型、规则和流程。
- [业务术语表](40-biz-wiki/glossary.md)：团队统一语言及歧义消除规则。

### `50-delivery`：可执行的交付与治理流程

- [交付生命周期](50-delivery/delivery-lifecycle.md)
- [Definition of Ready](50-delivery/definition-of-ready.md)
- [Definition of Done](50-delivery/definition-of-done.md)
- [架构评审](50-delivery/architecture-review.md)
- [事故与复盘](50-delivery/incident-and-postmortem.md)
- [知识治理](50-delivery/knowledge-governance.md)

### `60-project-profiles`：项目导航

- [项目目录](60-project-profiles/catalog.md)：查找项目目标、Owner、代码仓库、技术栈和项目文档入口。这里只导航，不复制项目正文。

## 写作与贡献入口

- [贡献指南](CONTRIBUTING.md)：存放边界、成熟度、评审和冲突规则。
- [需求模板](templates/requirement.md)
- [知识条目模板](templates/knowledge.md)
- [ADR 模板](templates/adr.md)
- [Runbook 模板](templates/runbook.md)
- [异步审批模板](templates/approval.md)
- [事故复盘模板](templates/postmortem.md)
- [项目画像模板](templates/project-profile.md)
- [待归类知识](contributions/pending/README.md)
- [冲突知识](contributions/conflicts/README.md)
- [项目文档骨架](project-template/README.md)
- [历史归档](archive/README.md)

## 检索与采用规则

1. 先按任务查入口，再用业务词、系统名、错误现象或知识 ID 搜索最近的分类目录。
2. 阅读正文前检查状态和适用条件：`proven` 可作为默认建议，`verified` 可在相同条件下采用，`draft` 只能作为待验证线索，`archived` 不再采用。
3. 检查 `last_reviewed`、来源和当前项目条件；模型版本、外部 API、法规和生产配置等易变化信息必须重新核实。
4. 发现缺失时按模板新增，发现矛盾时进入冲突流程，不用新文档静默覆盖旧结论。
5. 新增、移动或归档条目后更新最近的分类目录；新增知识区域或入口变化时更新本文件。
