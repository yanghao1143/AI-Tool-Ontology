from bs4 import BeautifulSoup
import pathlib, re, json, html
root = pathlib.Path('/home/user/Doubao/chats/38456989767971842/claude-code-resources')
soup = BeautifulSoup((root/'candidates/raw/round141_env-vars.html').read_text(encoding='utf-8', errors='ignore'), 'html.parser')
targets = [
'CLAUDE_CODE_AUTO_BACKGROUND_WORKER_CHECKIN_SECONDS','CLAUDE_CODE_CONNECT_TIMEOUT_MS',
'CLAUDE_CODE_ENABLE_OPUS_4_7_FAST_MODE','CLAUDE_CODE_OPUS_4_6_FAST_MODE_OVERRIDE',
'ANTHROPIC_DEFAULT_SONNET_MODEL_NAME','ANTHROPIC_DEFAULT_SONNET_MODEL_DESCRIPTION',
'ANTHROPIC_DEFAULT_SONNET_MODEL_SUPPORTED_CAPABILITIES','ANTHROPIC_DEFAULT_HAIKU_MODEL_NAME',
'ANTHROPIC_DEFAULT_HAIKU_MODEL_DESCRIPTION','ANTHROPIC_DEFAULT_HAIKU_MODEL_SUPPORTED_CAPABILITIES',
'ANTHROPIC_DEFAULT_OPUS_MODEL_NAME','ANTHROPIC_DEFAULT_OPUS_MODEL_DESCRIPTION',
'ANTHROPIC_DEFAULT_OPUS_MODEL_SUPPORTED_CAPABILITIES','ANTHROPIC_DEFAULT_FABLE_MODEL_NAME',
'ANTHROPIC_DEFAULT_FABLE_MODEL_DESCRIPTION','ANTHROPIC_DEFAULT_FABLE_MODEL_SUPPORTED_CAPABILITIES']
for tr in soup.find_all('tr'):
    tds = tr.find_all('td')
    if len(tds) != 2: continue
    var = tds[0].get_text(' ', strip=True)
    if var in targets:
        purpose = tds[1].get_text(' ', strip=True)
        print('\n' + var)
        print(purpose[:700])
for link in soup.find_all('link', rel='canonical'):
    print('\nCANONICAL', link.get('href'))
