import base64,hashlib,json,pathlib,re
base=pathlib.Path(__file__).resolve().parents[1]
html=(base/'Sanchez_v3_RC.html').read_text(); start=html.index('const source=')+len('const source=')
worker,_=json.JSONDecoder().raw_decode(html[start:]);m=re.match(r'const WASM="([A-Za-z0-9+/=]+)";\n',worker);assert m
wasm=base64.b64decode(m.group(1),validate=True);assert wasm==(base/'portable.wasm').read_bytes()
core=(base/'browser_core.js').read_text();assert worker[m.end():].startswith(core+'\nlet wasm; onmessage=')
print('PASS embedded WASM bytes',len(wasm),'SHA-256',hashlib.sha256(wasm).hexdigest(),'and exact JS core')
