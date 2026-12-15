"""Une src/ en un solo web/index.html (fuentes y logo ya van embebidos)."""
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S=lambda *p:os.path.join(R,'src',*p)
h=open(S('head.html'),encoding='utf-8').read().replace('__PROXY__',os.environ.get('M4_PROXY','')).replace('__LSR__',os.environ.get('M4_LSR',''))  # URL del Worker (solo web)
b=open(S('body.html'),encoding='utf-8').read().replace('__LOGO__','data:image/png;base64,'+open(S('logo.b64')).read().strip())
libs=open(S('lib','qr.min.js'),encoding='utf-8').read()+'\n'+open(S('lib','jsqr.min.js'),encoding='utf-8').read()
import base64
img=lambda f:'data:image/png;base64,'+base64.b64encode(open(S('img',f),'rb').read()).decode()
js=open(S('app.js'),encoding='utf-8').read()
open(os.path.join(R,'web','index.html'),'w',encoding='utf-8').write(h+b+'<script>\n'+libs+'\n</script>\n<script>\n'+js+'</script>\n</body>\n</html>\n')
print('web/index.html generado')
