---
owner: AI/评测 Owner
last_reviewed: 2026-07-13
---

# AI 工程目录

本目录定义从需求、上下文设计、Agent 实现、模型选择、评测到生产观测的最低工程标准。适用于直接面向用户的 AI 功能，也适用于内部自动化和嵌入业务流程的 Agent。

## 按阶段阅读

| 阶段 | 必读文档 | 必须产出 |
|---|---|---|
| 需求与风险识别 | [agent-development.md](agent-development.md)、[evaluation-standard.md](evaluation-standard.md) | 能力边界、风险等级、验收指标、评测计划 |
| 上下文与知识设计 | [context-engineering.md](context-engineering.md) | 上下文来源、优先级、数据边界、失败行为 |
| 模型选择 | [model-selection.md](model-selection.md) | 候选对比、硬门禁、选择记录 |
| 开发与联调 | [agent-development.md](agent-development.md) | 工具契约、权限、人工确认、可恢复状态 |
| 发布评审 | [evaluation-standard.md](evaluation-standard.md) | 与基线同口径的评测报告、失败样本审查 |
| 生产运行 | [cost-and-observability.md](cost-and-observability.md) | 指标、预算、告警、回滚条件 |

## 共同规则

- **MUST（必须）**、**SHOULD（应该）**、**MAY（可以）** 的含义遵循 [../10-conventions/catalog.md](../10-conventions/catalog.md)。
- AI 输出 MUST 视为不可信候选结果，必须由确定性代码、权限系统或有职责的人完成最终约束。
- 影响用户的 AI 行为变化 MUST 提供变更前后、同数据同口径的评测证据。
- 评测计划 MUST 在查看候选结果前定义代表性样本、基线、成功指标和失败门禁，禁止根据结果临时降低标准。
- 模型或提示词不是权限边界。高影响操作和高风险结果 MUST 由有权人员确认。
- 模型选择 MUST 同时考虑质量、安全、时延、成本和可运维性，选择通过门禁的最小充分方案。
- 生产运行 MUST 能定位到应用版本、模型配置、提示/工作流版本和工具结果，但不得记录不必要的敏感原文。

## 最小发布门禁

以下条件全部满足才能发布：

- [ ] 目标、非目标、用户群和风险等级已记录。
- [ ] 代表性评测集、当前基线、指标和失败门禁已冻结。
- [ ] 候选方案通过质量、安全、权限、时延和成本门禁。
- [ ] 提示注入、越权工具调用、敏感信息泄露和依赖失败已测试。
- [ ] 生产指标、预算、告警、人工接管和回滚条件已配置。
- [ ] 高风险失败样本已由对应领域责任人审查。
