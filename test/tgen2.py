import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));OUT=os.path.join(ROOT,'test','out');os.makedirs(OUT,exist_ok=True)
import asyncio,json,base64
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    ev=lambda c:pg.evaluate("c=>M4dbg(c)",c)
    await pg.goto('file://'+ROOT+'/web/index.html?test');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_timeout(400)
    r=await ev("""(()=>{const t0=performance.now();const s='SSLLRRSSL'.split('');const t=bestClose(s,{maxIt:60000,want:40,maxDepth:24})||bestClose(s,{maxIt:250000,want:300,maxDepth:30});return (t?t.join(''):'nada')+' '+Math.round(performance.now()-t0)+'ms'})()""");print('SSLLRRSSL:',r)
    # flujo real: editor con pista abierta -> botón visible -> cerrar
    await pg.click('nav button[data-v=track]');await ev("track={id:null,name:'Prueba',p:'TSSLLSS'.split('')};commit(false);fit()");await pg.wait_for_timeout(200)
    print('botón visible:',not await pg.get_attribute('#b-close2','hidden') is not None)
    await pg.screenshot(path=os.path.join(OUT,'gen_open.png'))
    await pg.click('#b-close2');await pg.wait_for_timeout(1500);print('tras cerrar:',await ev("track.p.join('')+' closed='+A.closed+' rot='+A.rotates"),'| botón oculto:',await pg.get_attribute('#b-close2','hidden') is not None)
    await pg.screenshot(path=os.path.join(OUT,'gen_closed.png'))
    # inventario
    await pg.click('#b-more');await pg.click('[data-mo=b-inv]');await pg.wait_for_timeout(300)
    for k,v in {'S':8,'T':1,'C':12,'X':1,'W':1,'J':1}.items(): await pg.fill('#iv-'+k,str(v))
    await pg.fill('#iv-S','8');await pg.dispatch_event('#iv-S','input');await pg.screenshot(path=os.path.join(OUT,'gen_inv.png'),full_page=True);await pg.click('#iv-ok')
    # generar
    await pg.click('#b-more');await pg.click('[data-mo=b-gen]');await pg.wait_for_timeout(300);await pg.click('#ggo');await pg.wait_for_selector('[data-use]',timeout=20000)
    await pg.screenshot(path=os.path.join(OUT,'gen_res.png'),full_page=True)
    await pg.click('[data-use="0"]');await pg.wait_for_timeout(400);print('cargada:',await ev("track.name+' '+track.p.join('')+' ok='+(A.closed&&A.rotates)+' cabe='+fits(track.p)"))
    await pg.screenshot(path=os.path.join(OUT,'gen_loaded.png'))
    print('errs',errs);await b.close()
asyncio.run(main())
