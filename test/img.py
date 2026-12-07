import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));OUT=os.path.join(ROOT,'test','out');os.makedirs(OUT,exist_ok=True)
import asyncio,sys,os,base64
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('file://'+os.path.join(ROOT,'web/index.html')+'?test')
    await pg.evaluate("localStorage.setItem('m4b.cur',JSON.stringify({id:null,name:'Club Sabadell Dic',p:'TSPBWLLLLXSSWBLLLLS'.split('')}))");await pg.reload();await pg.wait_for_timeout(500);await pg.click('nav button[data-v=track]');await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('#b-img').click()");await pg.wait_for_timeout(600)
    await pg.screenshot(path=OUT+'/sheet.png')
    src=await pg.get_attribute('#sheet img','src');open(OUT+'/track.png','wb').write(base64.b64decode(src.split(',')[1]))
    # comprobar que el QR se lee
    ok=await pg.evaluate("""async()=>{const im=new Image();im.src=document.querySelector('#sheet img').src;await im.decode();const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const x=c.getContext('2d');x.drawImage(im,0,0);const d=x.getImageData(0,0,c.width,c.height);const r=jsQR(d.data,c.width,c.height);return r&&r.data}""")
    print('QR:',ok);print(errs);await b.close()
asyncio.run(main())
