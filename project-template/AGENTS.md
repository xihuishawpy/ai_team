# 项目 Agent 工作约定

本文件是 AI Agent 进入项目后的第一入口。本模板中的 [团队 Agent 约定](../AGENTS.md) 和 [团队规范目录](../10-conventions/catalog.md) 是通用规则的唯一正文；复制到业务项目时必须把这两个链接替换为 `ai-team-handbook` 的团队可访问地址。本文件只补充项目上下文，不复制团队规则。

## 开始任务前

1. 阅读 `docs/index.md`。
2. 根据任务读取 `docs/product/overview.md` 或 `docs/architecture/overview.md`。
3. 搜索 `docs/architecture/adr/` 和 `docs/knowledge/catalog.md` 中是否已有相关决策或陷阱。
4. 再按需读取团队知识库的 `knowledge-catalog.md`，不要一次加载全部文档。
5. 确认任务验收条件、构建命令和测试范围后再修改代码。

## 项目补充规则

- 使用项目 README、构建配置和 CI 中声明的真实安装、构建、测试与评测命令，不猜测命令。
- 架构、数据模型、外部契约或重要依赖发生变化时，创建或更新项目 ADR。
- 产品边界、系统结构、运行步骤或项目特有知识变化时，在同一个变更中更新 `docs/`。

## 完成任务前

- 运行与修改范围匹配的测试和静态检查。
- 更新被代码变化影响的产品、架构或 Runbook 文档。
- 将项目特有的新知识写入 `docs/knowledge/` 并更新其目录。
- 判断是否产生跨项目可复用知识；有则按团队贡献流程提交到 `contributions/pending/`。
- 在交付说明中列出验证结果、剩余风险和引用过的知识。
