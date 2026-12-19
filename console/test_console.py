from playwright.sync_api import sync_playwright
import threading, os
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

os.chdir(Path(__file__).resolve().parent)
server=ThreadingHTTPServer(('127.0.0.1',0),SimpleHTTPRequestHandler)
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge')
    a=b.new_page(viewport={'width':1600,'height':900})
    errors=[]
    a.on('pageerror',lambda e:errors.append(str(e)))
    a.goto('http://127.0.0.1:'+str(server.server_port))
    a.set_default_timeout(5000)
    a.evaluate('''results[0]=['声波引擎','极光计划','边缘玩家'].map((name,i)=>({name,score:[46.83,41.19,38.07][i],peak:[51.2,50.38,42.3][i],seconds:10,finished:new Date(1800000000000+i*15000).toISOString()}));render()''')
    for kind in ('csv','json'):
        with a.expect_download() as event:
            a.click('#'+kind)
        event.value.save_as('../examples/demo.'+kind)
    assert '声波引擎' in Path('../examples/demo.csv').read_text('utf-8-sig')
    assert a.evaluate("csvCell('=A1').includes(String.fromCharCode(39))")
    a.fill('#team','测试')
    a.click('#add button')
    a.locator('#list .row').last.locator('button').nth(1).click()
    assert a.evaluate("teams[2]==='测试'")
    a.select_option('#clock',index=2)
    a.frames[1].wait_for_function('state.clock===2')
    a.select_option('#clock',index=0)
    a.fill('#seconds','3')
    a.click('#auto')
    a.click('#pause')
    left=a.evaluate('remaining')
    a.wait_for_timeout(200)
    assert left==a.evaluate('remaining')
    a.click('#pause')
    a.wait_for_timeout(600)
    bounds=a.evaluate("Array.from(document.querySelectorAll('article'),el=>el.getBoundingClientRect().bottom)")
    print(bounds)
    assert max(bounds)<=900
    a.screenshot(path='../vedio/control.png')
    a.wait_for_function("phase==='换场'")
    a.wait_for_function("selected===1",timeout=7500)
    a.click('#abort')
    a.select_option('#source',index=1)
    assert a.evaluate('ranking().length===0')
    a.click('#manual')
    assert a.evaluate('!busy()')
    a.evaluate("""window.mock=setInterval(()=>{for(let i=1;i<=3;i++)receive('NF1,'+i+','+Math.floor(performance.now())+',0,1024,100,20,0',i)},40)""")
    a.wait_for_timeout(150)
    a.click('#cal')
    a.wait_for_function('calibrated')
    a.click('#manual')
    a.wait_for_timeout(250)
    assert a.evaluate('busy()&&score<0.01')
    a.evaluate('clearInterval(window.mock)')
    a.wait_for_timeout(500)
    assert a.evaluate('!busy()&&!ranking().length')
    assert not errors,errors
    print('PASS')
    b.close()
server.shutdown()

