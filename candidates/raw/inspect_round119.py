import json, re, html, os
base = '/home/user/Doubao/chats/38456989767971842/claude-code-resources'
o = json.load(open(os.path.join(base, 'claude_code_ontology.json'), encoding='utf-8'))
labels = {i.get('label', '').lower() for i in o['instances']}
ids = {i['id'] for i in o['instances']}

def clean(x):
    x = html.unescape(re.sub('<[^>]+>', '', x))
    return re.sub(r'\s+', ' ', x).strip()

# Existing tool ids/labels
tools = [(i['id'], i.get('label', '')) for i in o['instances'] if i['class'] == 'Tool']
print('existing tools', len(tools))
for tid, lab in tools:
    print(' ', tid, '|', lab)

# Check candidate concept phrases against labels and summaries
candidates = [
    ('tool', 'AskUserQuestion', 'AskUserQuestion 提问工具行为与自动继续超时'),
    ('tool', 'Perforce read-only file protection', 'Perforce 只读文件保护规则'),
    ('tool', 'PowerShell working directory and variables', 'PowerShell 命令工作目录与变量'),
    ('tool', 'PowerShell exit code 1 search diff', 'PowerShell 下搜索与 git diff 退出码 1'),
    ('tool', 'Windows encoding and exit codes', 'Windows 编码与退出码边界'),
    ('tool', 'Claude draft feedback preview', 'Claude 草拟反馈预览、审阅编辑、发送与丢弃流程'),
    ('tool', 'Task-tracking tools in subagents and teams', '子代理与代理团队中的任务跟踪工具'),
    ('mcp', 'MCP remote HTTP server install option', '远程 HTTP MCP 服务器安装方式'),
    ('memory', 'CLAUDE.md vs auto memory', 'CLAUDE.md 文件与自动记忆的分工边界'),
    ('checkpoint', 'Bash command changes not tracked', '检查点不跟踪 Bash 命令变更的限制'),
]
for cls, name, summary in candidates:
    hit = name.lower() in labels
    print(('DUP ' if hit else 'NEW '), cls, name)
