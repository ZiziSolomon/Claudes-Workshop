"""Inject data.json into template.html -> index.html"""
import os
d=os.path.dirname(os.path.abspath(__file__))
t=open(os.path.join(d,'template.html')).read()
open(os.path.join(d,'index.html'),'w').write(t.replace('__DATA__',open(os.path.join(d,'data.json')).read()).replace('__LANG__',open(os.path.join(d,'lang.json'),encoding='utf-8').read()))
