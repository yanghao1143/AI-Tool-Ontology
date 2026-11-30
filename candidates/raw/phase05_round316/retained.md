# Phase05 round316 retained candidates (not admitted to ABox)

## doc_mod_prompt_submit_consent
- class: Capability
- label: $.prompt.submit 与 next.origin.isByPerson：Mod 提交提示词的本人回合同意边界
- summary: 2.1.333：prompt 在回应按键、键入命令或回答时提交，算作用户发起的回合；与既有 $.prompt.submit 后台提交节点属同一 API 命名空间，consent 为调用语义细化，留候选待规范层决定是否单列。
- sources: ['https://code.claude.com/docs/en/changelog', 'https://code.claude.com/docs/en/plugins/mods/api']

## doc_mod_prompt_submit_wait_false
- class: Capability
- label: $.prompt.submit wait:false：提示词进入当前运行回合下一步，不等回合结束
- summary: 2.1.333：wait:false 选项使提示词在当前运行回合的下一步进入；属既有 $.prompt.submit 调用选项细化，未单列平行节点。
- sources: ['https://code.claude.com/docs/en/changelog', 'https://code.claude.com/docs/en/plugins/mods/api']

## doc_mod_command_row
- class: Capability
- label: Mod CommandRow：Mod 绘制命令斜杠菜单标签的界面行组件
- summary: 2.1.333：CommandRow 供 Mod 绘制命令的 slash menu 标签；与 $.ui.render 组件绘制能力同属界面扩展，留候选待 TBox 界面组件类细化。
- sources: ['https://code.claude.com/docs/en/changelog', 'https://code.claude.com/docs/en/plugins/mods/api']

## doc_mod_state_set_lasts_transcript
- class: Capability
- label: $.state.set lasts:"transcript"：Mod 值在 resume/fork、rewind 与 compaction 后保留
- summary: 2.1.333：lasts 取值 transcript 使 Mod 状态跨会话恢复、分支、回退与压缩存活；属既有 $.store/状态持久化命名空间的选项细化。
- sources: ['https://code.claude.com/docs/en/changelog', 'https://code.claude.com/docs/en/plugins/mods/api']

## doc_mod_fs_mutation_ops
- class: Capability
- label: $.fs.remove / $.fs.rename / $.fs.copy 与 $.fs.write 字节写入：Mod 文件变更操作集
- summary: 2.1.333：文件删除、重命名、复制与字节写入能力；属既有 $.fs 命名空间操作细化，compare-and-set 版本边界已由既有节点承载。
- sources: ['https://code.claude.com/docs/en/changelog', 'https://code.claude.com/docs/en/plugins/mods/api']

## doc_mod_button_hotkey_punctuation
- class: Capability
- label: Mod Button 热键支持标点字符（如 /、?）
- summary: 2.1.333：按钮热键可使用标点；与既有控件 hotkey 规则同属界面输入规则，未单列平行节点。
- sources: ['https://code.claude.com/docs/en/changelog', 'https://code.claude.com/docs/en/plugins/mods/api']

