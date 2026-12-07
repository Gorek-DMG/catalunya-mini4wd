import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));OUT=os.path.join(ROOT,'test','out');os.makedirs(OUT,exist_ok=True)
import asyncio,sys,json
from playwright.async_api import async_playwright
R=ROOT;S=OUT+'/'
SHEET='''#evento,Liga Invierno 3
#fecha,20/12/2026 10:30
#lugar,Sabadell
#campeonato,Liga de invierno
Nombre,Puntos,Categoría,Equipo
Ana,15,BMax,Rodilla
Luis,12,BMax,
Ana,10,BMax,
Marta,15,BoxStock,
"Pérez, Juan",8,BoxStock,
'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    async def h(route):
        await route.fulfill(status=200,body=SHEET,headers={'Access-Control-Allow-Origin':'*','content-type':'text/csv'})
    await pg.route('https://docs.google.com/**',h)
    ev=lambda c:pg.evaluate("c=>M4dbg(c)",c)
    # migración desde club2 (versión 0.5)
    await pg.goto('file://'+R+'/web/index.html?test');await pg.evaluate("localStorage.clear();localStorage.setItem('m4b.club2',JSON.stringify({event:{name:'Vieja',date:'2026-12-01T10:00',place:'X'},champ:{BMax:{Zed:3}},feed:'https://lasallyracing.es/eventos-lasallyracing',teams:{}}))");await pg.reload();await pg.wait_for_timeout(400)
    print('migr lsr',await ev("JSON.stringify(club.lsr.champ)"),'event',await ev("club.event&&club.event.name"))
    print('parse ;',await ev("JSON.stringify(parseSheet('Nombre;Categoría;Carrera 1;Carrera 2\\nAna;BMax;15;10\\nLuis;BMax;12;\\n'))"))
    print('parse sin cabecera',await ev("JSON.stringify(parseSheet('Ana,15\\nLuis,12,BoxStock\\n').champ)"))
    print('url',await ev("sheetCSV('https://docs.google.com/spreadsheets/d/1AbC_x/edit#gid=123')"),await ev("sheetCSV('https://docs.google.com/spreadsheets/d/e/2PACX-1x/pubhtml')"))
    await pg.click('nav button[data-v=club]');await pg.wait_for_timeout(300)
    print('past',await ev("club.past.map(p=>p.name)"))
    # organizador
    await pg.click('#evnew');await pg.fill('#en','Carrera Navidad');await pg.fill('#ed','2026-12-21T10:00');await pg.fill('#ep','Terrassa');await pg.select_option('#ec','sec');await pg.fill('#es','Liga de invierno');await pg.fill('#eh','https://docs.google.com/spreadsheets/d/1AbC_x/edit#gid=0')
    await pg.click('#etest');await pg.wait_for_timeout(400);print('test:',await pg.inner_text('#etres'))
    await pg.click('#eok');await pg.wait_for_timeout(600);code=await ev("document.querySelector('#eout .code').textContent.match(/M4C\\S+/)[0]");print('code len',len(code))
    await pg.click('#eimg');await pg.wait_for_timeout(800)
    src=await pg.get_attribute('#sheet img','src');import base64;open(S+'cartel.png','wb').write(base64.b64decode(src.split(',')[1]))
    await pg.click('[data-close]');await pg.wait_for_timeout(300)
    print('event after org',await ev("JSON.stringify(club.event)"))
    # participante: móvil nuevo
    await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_timeout(400);await pg.click('nav button[data-v=club]')
    await pg.click('#evimp');await pg.set_input_files('#sfile',S+'cartel.png');await pg.wait_for_timeout(4000)
    print('QR del cartel = código:',(await ev("document.querySelector('#modal').classList.contains('on')"))==False and 'importado')
    print('participant event',await ev("club.event.name+' | '+club.event.date"),'secs',await ev("JSON.stringify(club.secs.map(s=>[s.name,s.champ]))"),'tab',await ev('club.tab'))
    await pg.screenshot(path=S+'club1.png',full_page=True)
    await pg.click('#evrank');await pg.wait_for_timeout(400);await pg.screenshot(path=S+'club2.png')
    await pg.click('#evtips');await pg.wait_for_timeout(300);print('tips src',await ev('tipsSrc'),(await pg.inner_text('#v-tips'))[:80].replace('\n',' | '))
    # torneo finaliza -> archiva
    await pg.click('nav button[data-v=tour]');await pg.fill('#tp','A\nB\nC');await pg.fill('#tm','1');await pg.click('#tgo')
    await (await pg.query_selector_all('[data-win]'))[0].click();await pg.click('[data-tab="r"]');await pg.click('[data-tab="f"]')
    btns=await pg.query_selector_all('[data-fin="final"]');ps=[await x.get_attribute('data-p') for x in btns]
    for pp in ps[:2]: await pg.click(f'[data-fin="final"][data-p="{pp}"]')
    await pg.click('[data-tab="r"]');await pg.click('#addch');await pg.click('#tfin');await pg.click('#ok');await pg.wait_for_timeout(300)
    print('after finalize event',await ev('club.event'),'past',await ev("JSON.stringify(club.past.map(p=>[p.name,p.top]))"))
    await pg.click('nav button[data-v=club]');await pg.wait_for_timeout(300);await pg.screenshot(path=S+'club3.png',full_page=True)
    # modo La Sally (sin hoja)
    await pg.evaluate("localStorage.clear()");await pg.reload();await pg.wait_for_timeout(400);await pg.click('nav button[data-v=club]')
    await pg.click('#evnew');print('secbox hidden',await pg.get_attribute('#secbox','hidden') is not None);await pg.fill('#en','LSR Enero');await pg.click('#eok');await pg.wait_for_timeout(500);await pg.click('[data-close]')
    print('lsr event',await ev("JSON.stringify(club.event)"));await pg.click('#evrank');print('tab',await ev('club.tab'))
    await pg.screenshot(path=S+'club_lsr.png',full_page=True)
    print('errs',errs);await b.close()
asyncio.run(main())
