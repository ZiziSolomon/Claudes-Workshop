import os, json
d = os.path.dirname(os.path.abspath(__file__))
data = open(os.path.join(d, 'puzzles.json')).read()
c = json.loads(data)['count']['4']
t = open(os.path.join(d, 'template.html')).read()
open(os.path.join(d, 'index.html'), 'w').write(t.replace('__DATA__', data).replace('__COUNT4__', f'{c:,}'))
