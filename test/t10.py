import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));OUT=os.path.join(ROOT,'test','out');os.makedirs(OUT,exist_ok=True)
import asyncio,json
from playwright.async_api import async_playwright
S=OUT+'/g_'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.5,accept_downloads=True);pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    ev=lambda c:pg.evaluate("c=>M4dbg(c)",c)
    await pg.goto('file://'+ROOT+'/web/index.html?test')
    # migración: coche con formato antiguo
    await pg.evaluate("localStorage.clear();localStorage.setItem('m4b.builds',JSON.stringify([{id:'old1',name:'Viejo MA',chassis:'MA',motor:'Atomic-Tuned 2 PRO',gear:'3.7:1',tire:'26 mm',rollers:'13 mm',weights:'masas',notes:'nota',fav:true}]));localStorage.setItem('m4b.view','garage')")
    await pg.reload();await pg.wait_for_timeout(600)
    print('arranca en',await ev('curView'),'| nav',[await x.inner_text() for x in await pg.query_selector_all('#nav button span')])
    await pg.screenshot(path=S+'inicio.png',full_page=True)
    print('migrado',await ev("JSON.stringify({n:builds[0].notes,f:builds[0].front,sh:builds[0].shared})"))
    await pg.click('nav button[data-v=garage]');await pg.wait_for_timeout(200);await pg.screenshot(path=S+'home.png')
    # deseos -> colección
    await pg.click('[data-gs=wish]');await pg.fill('#gi','Magnum Saber');await pg.press('#gi','Enter');await pg.fill('#gi','Rowdy Bull');await pg.click('#gadd')
    await pg.screenshot(path=S+'wish.png');await pg.click('[data-got]');print('wish',await ev("wish.map(x=>x.name)"),'coll',await ev("coll.map(x=>x.name)"))
    print('wiki',await pg.get_attribute('a[href*="fandom"]','href'))
    await pg.click('.gback');await pg.click('[data-gs=mine]')
    # nuevo coche completo con foto
    await pg.click('#gnew');await pg.fill('#bn','Flecha Blanca');await pg.fill('#bb','Blast Arrow');await pg.select_option('#bc','MS');await pg.fill('#bty','Low Friction');await pg.fill('#bx','Damping ball hex hole')
    await pg.fill('#front-r','13 mm plástico');await pg.fill('#front-rn','2');await pg.fill('#rear-d','Mass damper redondo');await pg.fill('#rear-dn','2');await pg.fill('#bl','Mass damper ovalado')
    await pg.set_input_files('[data-ph=front]',os.path.join(ROOT,'test','foto.jpg'));await pg.wait_for_timeout(600)
    await pg.screenshot(path=S+'form.png',full_page=True)
    await pg.click('#bok');await pg.wait_for_timeout(600)
    nb=await ev("JSON.stringify(builds.find(b=>b.name==='Flecha Blanca'))");print('guardado',nb)
    ph=await ev("PH.get(builds.find(b=>b.name==='Flecha Blanca').id+':front').then(u=>u&&u.length)");print('foto bytes(b64)',ph)
    await pg.wait_for_timeout(300);await pg.screenshot(path=S+'mine.png')
    await pg.click('.build:has-text("Flecha Blanca") [data-vw]');await pg.wait_for_timeout(500);await pg.screenshot(path=S+'view.png',full_page=True)
    await pg.click('#vb-sh');await pg.wait_for_timeout(500);code=await ev("document.querySelector('#sheet .code').textContent.trim()");print('código',code[:12],len(code));await pg.click('[data-close]')
    # compartidos: importar
    await pg.click('.gback');await pg.click('[data-gs=shared]');await pg.click('#gnew');await pg.fill('#ic',code);await pg.click('#ic-ok');await pg.wait_for_timeout(500)
    print('compartidos',await ev("JSON.stringify(sharedB().map(b=>[b.name,b.front.rn,b.shared]))"));await pg.click('[data-cp]');print('mis',await ev("mineB().map(b=>b.name)"))
    await pg.screenshot(path=S+'shared.png')
    # consejos con favorito y guías
    await pg.click('nav button[data-v=tips]');await pg.wait_for_timeout(300);print('fav',await pg.inner_text('tr.mine'));print('guías',len(await pg.query_selector_all('.guides a')))
    await pg.screenshot(path=S+'tips.png',full_page=True)
    # copia con fotos
    await pg.click('#lang');await pg.click('#st-bk')
    async with pg.expect_download() as dl: await pg.click('#bk-save')
    d=await dl.value;await d.save_as(S+'copia.json');bk=json.load(open(S+'copia.json'));print('copia: claves',sorted(bk['data'].keys()),'fotos',list(bk['photos'].keys()))
    # atrás en garaje
    await pg.click('[data-close]') if await pg.query_selector('#modal.on') else None
    await pg.click('nav button[data-v=garage]');await pg.click('[data-gs=mine]');print('back',await ev("appBack()"),await ev('gSub'),await ev("appBack()"),await ev('curView'))
    print('errs',errs);await b.close()
asyncio.run(main())
