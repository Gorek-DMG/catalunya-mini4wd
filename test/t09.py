import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));OUT=os.path.join(ROOT,'test','out');os.makedirs(OUT,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
S=OUT+'/n_'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    ev=lambda c:pg.evaluate("c=>M4dbg(c)",c)
    # primera vez (sin ?test): bienvenida
    await pg.goto('file://'+ROOT+'/web/index.html');await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_timeout(900)
    await pg.screenshot(path=S+'wel0.png');await pg.click('[data-lg=ca]');await pg.wait_for_timeout(200);await pg.click('#wl-next');await pg.click('#wl-next');await pg.screenshot(path=S+'wel2.png');await pg.click('#wl-next');await pg.wait_for_timeout(200)
    print('welcomed',await pg.evaluate("localStorage.getItem('m4b.welcomed')"),'lang',await pg.evaluate("localStorage.getItem('m4b.lang')"))
    await pg.reload();await pg.wait_for_timeout(900);print('no welcome again',not await pg.evaluate("document.querySelector('#modal').classList.contains('on')"))
    await pg.click('[data-lg]') if False else None
    await pg.click('#lang');await pg.wait_for_timeout(200);await pg.screenshot(path=S+'settings.png');await pg.click('[data-lg=es]');await pg.click('#st-priv');await pg.screenshot(path=S+'priv.png');await pg.click('#pv-back');await pg.click('[data-close]');await pg.click('nav button[data-v=track]');await pg.wait_for_timeout(300)
    await pg.screenshot(path=S+'editor.png')
    await pg.click('#b-more');await pg.wait_for_timeout(200);await pg.screenshot(path=S+'more.png');await pg.click('[data-mo=b-img]');await pg.wait_for_timeout(1200);print('img sheet',await pg.query_selector('#sheet img') is not None);await pg.click('[data-close]')
    # carrera: organizar y cancelar
    await pg.goto('file://'+ROOT+'/web/index.html?test');await pg.wait_for_timeout(500)
    await pg.click('nav button[data-v=club]');await pg.wait_for_timeout(200);await pg.click('#evnew');await pg.fill('#en','Copa Navidad');await pg.click('#eok');await pg.wait_for_timeout(500);await pg.click('[data-close]');await pg.wait_for_timeout(200)
    await pg.screenshot(path=S+'club.png')
    await pg.click('#evnew');await pg.click('#ecan');await pg.wait_for_timeout(500);code=await ev("document.querySelector('#eout .code').textContent.match(/M4C\\S+/)[0]");print('after cancel event',await ev('club.event'));await pg.click('[data-close]')
    # participante con la carrera, aplica cancelación
    await ev("applyClubCode({event:{name:'Copa Navidad',date:'',track:trackCode(track),lsr:true}});renderClub()");print('has',await ev('club.event.name'))
    await pg.click('#evimp');await pg.fill('#ic',code);await pg.click('#ic-ok');await pg.wait_for_timeout(500);print('participant after cancel',await ev('club.event'))
    # quitar local
    await ev("applyClubCode({event:{name:'Otra',date:'',track:trackCode(track),lsr:true}});renderClub()");await pg.click('#evdel');await pg.click('#ed-ok');print('local removed',await ev('club.event'))
    # consejos con coche favorito
    await ev("builds.push({id:'x',name:'Mi MA',chassis:'MA',motor:Object.keys(MOTORS)[2],gear:'3.7:1',tire:'26 mm',fav:true});store.set('builds',builds)")
    await pg.click('nav button[data-v=tips]');await pg.wait_for_timeout(300);print('fav row',await pg.inner_text('tr.mine'))
    await pg.screenshot(path=S+'tips.png',full_page=True)
    print('errs',errs);await b.close()
asyncio.run(main())
