# 记忆、上下文、工具与 Hooks

## 1. 记忆是怎么形成的

记忆分两层：用户显式维护的指令文件，和 Claude 自动写入的 Markdown 记忆；不是模型权重内的长期知识，而是本地文件与会话上下文的组合。

| 类型 | 记录内容 |
| --- | --- |
| user | 用户角色、专长和工作偏好 || feedback | 用户纠正过的方法和确认有效的做法 || project | 进行中的工作、截止日期和无法从代码/git 推导的决策 || reference | 项目外部信息位置，如 Issue Tracker、仪表盘 |

- **CLAUDE.md / AGENTS.md**：用户写入的编码规范、工作流、架构决策；会话启动时按目录层级加载。
- **Auto Memory**：按 user、feedback、project、reference 四类自动记录；可在 `/memory` 浏览、编辑、删除。
- **存储位置**：`~/.claude/projects/<project>/memory/`，含 `MEMORY.md` 索引和主题文件；自动记忆为机器本地，不跨机器/云环境同步。
- **加载限制**：`MEMORY.md` 启动时最多加载前 200 行或 25KB；主题文件按需读取。
- **约束性质**：记忆和指令是上下文引导；强制阻断动作需权限规则或 `PreToolUse` Hook。

## 2. 上下文衔接流程

1. 会话启动：加载 CLAUDE.md/AGENTS.md、用户/组织指令、auto memory 索引 MEMORY.md。2. 工作过程：工具调用结果、消息和文件变更写入本地 transcript。3. 上下文衔接：resume/continue 恢复历史、模型、权限模式和中断工具状态；branch/fork 复制对话。4. 窗口管理：/compact 用摘要替换历史；/clear 清空；/context 查看占用；根目录 CLAUDE.md 压缩后重读。5. 按需检索：主题记忆文件、子目录指令和 MCP 资源在需要时由工具读取。

会话恢复时保留：消息历史、工具调用和结果；压缩会话从摘要、未摘要消息和压缩后消息继续；模型、权限模式、后台工作备注；中断中的工具不会在恢复时自动重跑；`/branch` 或 `--fork-session` 复制对话历史，原会话保持不变。

## 3. 工具清单分组

- CLAUDE.md / AGENTS.md 项目指令记忆
- Auto Memory 自动记忆
- 会话记录与上下文衔接
- 压缩、清理与上下文窗口管理
- 文件读取工具 Read
- 文件编辑工具 Edit / Write / NotebookEdit
- Shell 执行 Bash / PowerShell / Monitor
- 文件搜索 Glob / Grep
- WebFetch / WebSearch
- Agent / SendMessage / ListAgents
- MCP 资源与工具调用
- 计划模式与 Worktree 工具
- Skill / Plugin 检索与执行
- 定时、通知与反馈工具
- Hooks 生命周期钩子

## 4. Hooks 生命周期与权限拦截

| Hook 事件 | 触发点与作用 |
| --- | --- |
| PreToolUse | 工具参数生成后、执行前；可 allow/deny/ask/defer，也可修改工具输入 |
| PostToolUse | 工具成功完成后运行；记录日志、触发格式化或后续检查 |
| PermissionRequest / PermissionDenied | 权限请求与拒绝；PermissionDenied 记录拒绝原因，可配置是否允许重试 |
| FileChanged | 文件变更后触发；不具备阻断写操作的决策控制 |
| PreSkillShellCommand | 技能或命令注入 Shell 命令运行前拦截 |

决策优先级：deny > defer > ask > allow。
