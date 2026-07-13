---
owner: AI 开发团队 Maintainer
last_reviewed: 2026-07-13
---

# 通用技术知识目录

本目录收录跨项目可复用、已明确适用边界的技术知识。项目特有的实现细节、配置值和故障记录应先留在项目仓库；被第二个项目复用后，再通过 PR 提升到这里。

## 使用方式

1. 开始设计或实现前，按任务主题查阅下表。
2. 在方案、PR 或评审记录中引用实际使用的知识条目 ID。
3. 如果条目与当前场景冲突，先按当前项目事实推进，同时在 PR 中说明冲突，交由 AI 开发团队裁决；不要静默绕过。
4. 任务结束时，按 [`../50-delivery/knowledge-governance.md`](../50-delivery/knowledge-governance.md) 判断是否新增、修订或归档知识。

## 初始化条目

| ID | 类型 | 主题 | 何时读取 | 状态 | Owner |
| --- | --- | --- | --- | --- | --- |
| TK-OUTPUT-001 | decision | [机器接口统一使用受约束的结构化输出](decisions/tk-output-001-structured-output.md) | 设计模型调用、Agent 工具或服务间接口时 | draft | AI 开发团队 |
| TK-EVAL-001 | guideline | [AI 应用评测必须可复现](guidelines/tk-eval-001-reproducible-evaluation.md) | 建立评测集、比较模型或准备发布时 | draft | AI 开发团队 |
| TK-RAG-001 | pitfall | [RAG 离线评测与线上请求分布偏离](pitfalls/tk-rag-001-distribution-drift.md) | RAG 指标良好但线上反馈变差时 | draft | AI 开发团队 |

## 状态说明

状态语义和提升条件以 [`../50-delivery/knowledge-governance.md`](../50-delivery/knowledge-governance.md#成熟度) 为唯一规范，本目录只登记每条知识的当前状态。

当前三条知识是团队初始化基线，可以在项目中试用，但尚未获得真实任务证据，不作为强制门禁。首次真实使用后，在对应条目的“采用记录”补充项目、日期、结果和 Reviewer；验证成功并完成 Review 后才提升为 `verified`。
