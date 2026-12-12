import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));OUT=os.path.join(ROOT,'test','out');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
S=os.path.join(OUT,'t11_')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    ev=lambda c:pg.evaluate("c=>M4dbg(c)",c)
    await pg.goto('file://'+ROOT+'/web/index.html?test');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_timeout(400)
    await pg.click('nav button[data-v=tour]');await pg.fill('#tp','Ana\nBea\nCarla\nDani\nEva\nFran\nGus');await pg.fill('#tm','2');await pg.fill('#tt','Copa 1');await pg.click('#tgo')
    # primera carrera: se salieron todos
    await pg.click('[data-win="0.0"][data-p="-1"]');print('sin ganador:',await ev("tour.win['0.0']"),'| faltan',await ev('heatsLeft()'))
    await pg.screenshot(path=S+'heat.png')
    # resto: gana el primero de cada carrera
    await ev("tour.manches.forEach((m,mi)=>m.forEach((h,hi)=>{const k=mi+'.'+hi;if(tour.win[k]==null&&members(h).length>1)tour.win[k]=members(h)[0]}));saveT();renderTour()")
    # resolver desempates automáticamente en el orden dado
    for _ in range(6):
        ph=await ev('phase()')
        if ph!='tb':break
        await ev("tour.tb.forEach(r=>r.heats.forEach((h,hi)=>{if(!(r.res[hi]&&r.res[hi].length===members(h).length))r.res[hi]=members(h)}));saveT()")
    print('fase:',await ev('phase()'),'| desempates:',await ev('tour.tb.length'))
    await ev("tour.fin.final.res=tour.fin.final.ids.slice();if(tour.fin.semi)tour.fin.semi.res=tour.fin.semi.ids.slice();saveT();tourTab='r';renderTour()")
    await pg.click('#tfin');await pg.click('#ok');await pg.wait_for_timeout(300)
    H=await ev("JSON.stringify(store.get('history',[]).map(h=>[h.name,h.done,h.top.length,!!h.tour]))");print('guardado:',H)
    # segundo torneo sin terminar -> Nuevo torneo lo guarda
    await pg.fill('#tp','Ana\nBea\nCarla');await pg.fill('#tm','1');await pg.fill('#tt','Copa 2');await pg.click('#tgo');await pg.click('[data-win="0.0"][data-p="0"]') if await pg.query_selector('[data-win="0.0"][data-p="0"]') else await ev("tour.win['0.0']=members(tour.manches[0][0])[0];saveT();renderTour()")
    await pg.click('#treset');await pg.click('#ok');await pg.wait_for_timeout(300)
    print('historial:',await ev("JSON.stringify(store.get('history',[]).map(h=>[h.name,h.done]))"))
    print('puntos:',await ev("JSON.stringify(localPoints())"))
    await pg.screenshot(path=S+'home.png',full_page=True)
    await pg.click('[data-hv]');await pg.wait_for_timeout(300);await pg.screenshot(path=S+'view.png',full_page=True);await pg.click('[data-close]')
    # reabrir el sin terminar
    await pg.click('.rec:has-text("Copa 2") [data-ho]');print('reabierto:',await ev('tour.name'),await ev("Object.keys(tour.win).length"))
    # importar encima guarda el actual
    await ev("archiveTour(tour,false)");print('sigue 2 entradas:',await ev("store.get('history',[]).length"))
    # borrar
    await ev("tour=null;saveT();renderTour()");await pg.click('.rec:has-text("Copa 1") [data-hd]');await pg.click('#ok');print('tras borrar:',await ev("JSON.stringify(store.get('history',[]).map(h=>h.name))"),'puntos',await ev("JSON.stringify(localPoints())"))
    print('errs',errs);await b.close()
asyncio.run(main())
