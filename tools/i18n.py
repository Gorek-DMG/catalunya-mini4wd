"""Regenera el bloque const I18N={...} de src/app.js a partir de tools/translations.py
y avisa de textos T('...') sin traducir."""
import os,re,json,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,os.path.join(R,'tools'))
from translations import TR
p=os.path.join(R,'src','app.js');s=open(p,encoding='utf-8').read()
ca={k:v[0] for k,v in TR.items() if v[0]!=k};it={k:v[1] for k,v in TR.items() if v[1]!=k}
i=s.index("const I18N={");j=s.index("const LOC=")
s=s[:i]+"const I18N={ca:"+json.dumps(ca,ensure_ascii=False)+",\nit:"+json.dumps(it,ensure_ascii=False)+"};\n"+s[j:]
open(p,'w',encoding='utf-8').write(s)
miss=[k for k in set(re.findall(r"T\('((?:[^'\\]|\\.)*)'",s)) if k not in TR]
print('Sin traducir:',miss or 'ninguno')
b=open(os.path.join(R,'src','body.html'),encoding='utf-8').read()
mb=[k for k in set(re.findall(r'data-ta?="([^"]+)"',b)) if k not in TR and re.search('[a-zA-Z]',k)]
print('Sin traducir en body.html:',mb or 'ninguno')
