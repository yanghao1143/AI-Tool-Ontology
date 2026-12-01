import re,html,sys
f='candidates/raw/round191/settings-reference.html'
raw=open(f,encoding='utf-8').read()
raw=re.sub(r'<script.*?</script>|<style.*?</style>',' ',raw,flags=re.S)
tokens=['CLAUDE_CODE_ACCOUNT_UUID','CLAUDE_CODE_AUTO_CONNECT_IDE','CLAUDE_CODE_DISABLE_FAST_MODE','CLAUDE_CODE_DISABLE_FEEDBACK_SURVEY','CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS','CLAUDE_CODE_DISABLE_TERMINAL_TITLE','CLAUDE_CODE_ENABLE_AWAY_SUMMARY','CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION','CLAUDE_CODE_ENABLE_SDK_FILE_CHECKPOINTING','CLAUDE_CODE_IDE_SKIP_AUTO_INSTALL','CLAUDE_CODE_MESSAGING_SOCKET','CLAUDE_AX_SCREEN_READER']
for tok in tokens:
    i=raw.find(tok)
    if i<0: print('\n###',tok,'NOT FOUND'); continue
    seg=html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',raw[max(0,i-300):i+500])))
    print('\n###',tok,'\n',seg[:430])
for name,f in [('mcp','candidates/raw/round191/mcp-quickstart.html'),('routines','candidates/raw/round191/routines.html')]:
    raw=open(f,encoding='utf-8').read(); raw=re.sub(r'<script.*?</script>|<style.*?</style>',' ',raw,flags=re.S)
    for tok in ['MCP_TIMEOUT','CRON_TZ']:
        i=raw.find(tok)
        if i>=0:
            seg=html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',raw[max(0,i-250):i+400])))
            print('\n###',name,tok,'\n',seg[:380])
