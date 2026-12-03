import os, json
d = os.path.dirname(os.path.abspath(__file__))
g = open(os.path.join(d, 'graph.json')).read()
t = open(os.path.join(d, 'template.html')).read()
open(os.path.join(d, 'index.html'), 'w').write(t.replace('__DATA__', g).replace('__NW__', str(len(json.loads(g)['words']))))
