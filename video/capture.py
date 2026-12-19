from playwright.sync_api import sync_playwright
from pathlib import Path
import base64
root=Path(__file__).resolve().parent
frames=root/'frames'
frames.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge')
    page=browser.new_page()
    page.goto((root.parent/'console/stage.html').as_uri()+'?render')
    page.evaluate('url=>{brand.src=url;return brand.decode()}', 'data:image/png;base64,'+base64.b64encode((root.parent/'console/seeed-logo.png').read_bytes()).decode())
    page.evaluate("url=>{const f=new FontFace('Montserrat','url('+url+')',{weight:'700'});document.fonts.add(f);return f.load().then(()=>true)}", 'data:font/ttf;base64,'+base64.b64encode((root.parent/'console/montserrat-variable.ttf').read_bytes()).decode())
    for i in range(480):
        data=page.evaluate("""i=>{
          let t=i/24,v=.62+.19*Math.sin(t*3)+.12*Math.cos(t*7)+.06*Math.sin(t*14)
          window.sum=(window.sum||0)+(10**(v*55/20)-1)**2;window.pk=Math.max(window.pk||0,v*55);draw({mode:'DEMO    /    模拟演示',level:v,span:20000,left:20000-i*1000/24,theme:t<7?0:t<13?1:t<18?2:0,
          name:'XIAO 超频队',score:20*Math.log10(1+Math.sqrt(window.sum/(i+1))),peak:window.pk,
          top:[{name:'Sonic 声波引擎',score:46.83},{name:'极光计划',score:41.19},{name:'边缘玩家',score:38.07}]},t)
          return c.toDataURL('image/jpeg',.96).split(',')[1]
        }""",i)
        (frames/f'{i:04}.jpg').write_bytes(base64.b64decode(data))
    for idx,name in [(44,'wave'),(220,'orbit'),(370,'gauge')]:
        (root.parent/'docs/images'/('stage-'+name+'.jpg')).write_bytes((frames/f'{idx:04}.jpg').read_bytes())
    browser.close()


