# 問題/q3.py の問題を わくわくクイズ.html に入れて、index.html も作る
# 使い方: python3 make.py
import json, runpy, shutil, os, sys, re
here = os.path.dirname(os.path.abspath(__file__))
q = runpy.run_path(os.path.join(here, '問題', 'q3.py'))
bad = []
lines = ['/*Q-START*/']
seen = set()
for key in ['kokugo', 'sansu', 'rika', 'shakai', 'romaji']:
    lines.append(key + ':[')
    for i, item in enumerate(q[key]):
        if not (len(item[1]) == 4 and len(set(item[1])) == 4):
            bad.append((key, i + 1, '選択肢が4つでない/重複', item[0]))
        t = re.sub(r'\s', '', item[0]) + '|' + item[1][0]
        if t in seen:
            bad.append((key, i + 1, '同じ問題が2回', item[0]))
        seen.add(t)
        for m in re.finditer(r'\{\{筆:(\d+)([+−×])(\d+)\}\}', item[0]):
            a, op, b = int(m.group(1)), m.group(2), int(m.group(3))
            ans = {'+': a + b, '−': a - b, '×': a * b}[op]
            if str(ans) != item[1][0]:
                bad.append((key, i + 1, '筆算の答えがちがう', item[0], ans))
        lines.append(json.dumps(item, ensure_ascii=False, separators=(',', ':')) + ',')
    lines.append('],')
lines.append('/*Q-END*/')
if bad:
    for b in bad: print('問題あり:', b)
    sys.exit(1)
p = os.path.join(here, 'わくわくクイズ.html')
s = open(p, encoding='utf-8').read()
a = s.index('/*Q-START*/'); b = s.index('/*Q-END*/') + len('/*Q-END*/')
s = s[:a] + '\n'.join(lines) + s[b:]
open(p, 'w', encoding='utf-8').write(s)
shutil.copy(p, os.path.join(here, 'index.html'))
print('OK', {k: len(q[k]) for k in ['kokugo', 'sansu', 'rika', 'shakai', 'romaji']})
