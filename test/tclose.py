import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));OUT=os.path.join(ROOT,'test','out');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    ev=lambda c:pg.evaluate("c=>M4dbg(c)",c)
    await pg.goto('file://'+ROOT+'/web/index.html?test');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_timeout(400)
    await pg.click('nav button[data-v=track]')
    # 1) con piezas suficientes: usa ondulada/salto/puente como rectas si se acaban las rectas
    await ev("inv={S:4,T:1,C:28,X:2,W:3,B:2,J:1,P:2,UD:0};saveInv();track={id:null,name:'A',p:'TSSSLLLL'.split('')};commit(false)")
    await pg.click('#b-close2');await pg.wait_for_timeout(2500)
    print('1)',await ev("track.p.join('')+' cerrada='+(A.closed&&A.rotates)+' cabe='+fits(track.p)+' modal='+document.querySelector('#modal').classList.contains('on')"))
    # 2) sin curvas suficientes: avisa y dice qué falta
    await ev("inv={S:13,T:1,C:6,X:1,W:0,B:0,J:0,P:0,UD:0};saveInv();track={id:null,name:'B',p:'TSSLLSS'.split('')};commit(false)")
    await pg.click('#b-close2');await pg.wait_for_timeout(3000)
    print('2) aviso:',(await pg.inner_text('#sheet'))[:300].replace('\n',' | '))
    await pg.screenshot(path=os.path.join(OUT,'close_warn.png'))
    await pg.click('#cl-any');await pg.wait_for_timeout(300);print('   cerrar igualmente:',await ev("track.p.join('')+' cerrada='+(A.closed&&A.rotates)"))
    print('errs',errs);await b.close()
asyncio.run(main())
