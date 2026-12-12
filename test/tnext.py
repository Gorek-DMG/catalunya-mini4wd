import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));OUT=os.path.join(ROOT,'test','out');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    ev=lambda c:pg.evaluate("c=>M4dbg(c)",c)
    await pg.goto('file://'+ROOT+'/web/index.html?test');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_timeout(400)
    # tu caso: Gerry, Marc y Jenn empatados por la plaza de la final
    await ev("""(()=>{const P=['Ana','Bea','Gerry','Marc','Jenn','Pau','Quim'];const W=[3,3,2,2,2,1,0];const heats=[],win={};W.forEach((n,p)=>{for(let i=0;i<n;i++){heats.push([p,(p+1)%7,-1]);win['0.'+(heats.length-1)]=p}});
      tour={name:'Carrera club',cat:'BMax',players:P,manches:[heats],win,tb:[],fin:null};saveT();tourTab='r';go('tour');renderTour()})()""")
    print('clasificación →',await pg.inner_text('.nextstep'));await pg.click('.nextstep')
    # marcar 1.º y 2.º del desempate (el 3.º se pone solo)
    await pg.locator('[data-tb="0.0"]').nth(1).click();await pg.locator('[data-tb="0.0"]').nth(0).click();await pg.wait_for_timeout(200)
    await pg.screenshot(path=os.path.join(OUT,'next_tb.png'),full_page=True)
    print('tras desempate →',await pg.inner_text('.nextstep'));await pg.click('.nextstep');print('pestaña',await ev('tourTab'))
    for k in ['final','semi']:
        await pg.locator(f'[data-fin="{k}"]').nth(0).click();await pg.locator(f'[data-fin="{k}"]').nth(1).click()
    print('tras final →',await pg.inner_text('.nextstep'))
    print('errs',errs);await b.close()
asyncio.run(main())
