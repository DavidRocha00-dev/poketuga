import json, subprocess, re
import entre, guim
entre.grelha(entre.vila); guim.grelha(guim.vila)
VILAS = {"entre": entre.vila, "guim": guim.vila}
hot = re.search(r'<script type="module">.*?</script>', open('/home/claude/mapa/index.html', encoding='utf-8').read(), re.S).group(0)
js = '"use strict";\nconst VILAS = ' + json.dumps(VILAS, ensure_ascii=False) + ', INICIAL = "guim";\n' + open('motor.js', encoding='utf-8').read()
open('/tmp/planta_chk.js', 'w', encoding='utf-8').write(js)
r = subprocess.run(['node', '--check', '/tmp/planta_chk.js'], capture_output=True, text=True); assert r.returncode == 0, r.stderr
html = open('cima.html', encoding='utf-8').read() + '<script>\n' + js + '</script>\n' + hot + '\n</body>\n</html>\n'
open('index.html', 'w', encoding='utf-8').write(html); print('index.html', len(html))
