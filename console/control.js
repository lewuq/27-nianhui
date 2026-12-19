'use strict'
const $=id=>document.getElementById(id)
const channel=new BroadcastChannel('nf')
const nodes=[1,2,3].map(()=>({at:-Infinity,p:0,base:0}))
let teams=JSON.parse(localStorage.nfTeams||'["超频小队","声波引擎","极光计划"]')
let results=JSON.parse(localStorage.nfResults||'[[],[]]')
let selected=0,phase='待机',automatic=false,paused=false,calibrated=false
let remaining=0,total=0,elapsed=0,peak=0,score=0,last=performance.now()
const real=()=>$('source').selectedIndex
const busy=()=>['比赛中','换场','校准中'].includes(phase)
const points=p=>20*Math.log10(1+Math.sqrt(p))
const ranking=()=>results[real()].slice().sort((a,b)=>b.score-a.score)
const duration=()=>Math.max(3,Math.min(180,Number($('seconds').value)||10))*1000
function button(title,fn){
 const b=document.createElement('button')
 b.textContent=title;b.onclick=fn;b.disabled=busy();return b
}
function render(){
 localStorage.nfTeams=JSON.stringify(teams)
 localStorage.nfResults=JSON.stringify(results)
 for(const id of ['source','team','seconds','clear'])$(id).disabled=busy()
 $('add').querySelector('button').disabled=busy()
 $('cal').disabled=busy()||!real()
 $('connect').disabled=busy()||!real()
 $('manual').disabled=$('auto').disabled=busy()||!teams.length
 $('pause').disabled=!busy()||phase==='校准中'
 $('pause').textContent=paused?'继续':'暂停'
 $('abort').disabled=!busy()
 $('list').replaceChildren()
 teams.forEach((name,i)=>{
  const row=document.createElement('div');row.className='row'
  function move(j){
   if(j<0||j>=teams.length)return
   const current=teams[selected]
   ;[teams[i],teams[j]]=[teams[j],teams[i]]
   selected=teams.indexOf(current);reset()
  }
  const pick=button(name,()=>{selected=i;reset()})
  if(i===selected)pick.className='primary'
  row.append(String(i+1).padStart(2,'0'),pick,button('↑',()=>move(i-1)),button('↓',()=>move(i+1)),button('×',()=>{teams.splice(i,1);selected=Math.min(selected,Math.max(0,teams.length-1));reset()}))
  $('list').append(row)
 })
 $('kind').textContent=real()?'LIVE':'DEMO'
 $('csv').disabled=$('json').disabled=!ranking().length
 $('rank').replaceChildren()
 ranking().forEach(({name,score},i)=>{
  const row=document.createElement('div');row.className='row'
  const span=document.createElement('span');span.textContent=name
  row.append('#'+(i+1),span,score.toFixed(2));$('rank').append(row)
 })
}
function reset(msg='待机'){
 phase=msg;paused=automatic=false;score=peak=elapsed=total=0;render()
}
$('add').onsubmit=e=>{
 e.preventDefault()
 const name=$('team').value.trim()
 if(!name||teams.includes(name)||busy())return
 teams.push(name);$('team').value='';render()
}
$('source').onchange=()=>reset()
$('clear').onclick=()=>{if(confirm('确定清空当前模式下所有成绩？')){results[real()]=[];reset()}}
$('abort').onclick=()=>reset()
$('pause').onclick=()=>{paused=!paused;last=performance.now();render()}

function receive(line,port){
 const [tag,...fields]=line.trim().split(',')
 if(tag!=='NF1'||fields.length<7||fields.some(x=>!x||!Number.isFinite(+x)))return
 const [id,seq,ms,count,p,pk,clip]=fields.map(Number),n=nodes[id-1]
 if(!n||p<0||p>4095**2||count<=0)return
 const now=performance.now()
 if(n.port&&n.port!==port&&now-n.at<500){
  n.conflict=now+1200;return
 }
 if(n.port!==port||now-n.at>500||seq<=n.seq)calibrated=false
 Object.assign(n,{port,at:now,p,seq,pk,clip})
}
$('connect').onclick=async()=>{
 let port,reader
 try{
  port=await navigator.serial.requestPort()
  await port.open({baudRate:115200})
  reader=port.readable.getReader()
  const decoder=new TextDecoder()
  let tail=''
  while(true){
   const {value,done}=await reader.read()
   if(done)break
   const lines=(tail+decoder.decode(value,{stream:true})).split('\n')
   tail=lines.pop().slice(-200)
   for(const line of lines)receive(line,port)
  }
 }catch(e){$('notice').textContent=e.message}
 finally{
  reader?.releaseLock()
  if(reader)await port.close().catch(()=>{})
 }
}
const online=(n,t)=>t-n.at<300&&!(n.conflict>t)
const healthy=()=>nodes.every(n=>online(n,performance.now()))
$('cal').onclick=()=>{
 if(!healthy())return reset('请连接三个不同编号的设备')
 calibrated=false;phase='校准中';remaining=3000;last=performance.now()
 nodes.forEach(n=>n.sum=0);render()
}
function start(auto){
 if(real()&&(!healthy()||!calibrated))return reset('请先连接并校准三路设备')
 automatic=auto;phase='比赛中';remaining=duration();last=performance.now()
 peak=score=total=elapsed=0;render()
}
$('manual').onclick=()=>start(false)
$('auto').onclick=()=>start(true)
function finish(){
 const name=teams[selected]
 results[real()]=results[real()].filter(x=>x.name!==name).concat({name,score,peak,seconds:elapsed/1000,finished:new Date().toISOString()})
 if(automatic&&selected+1<teams.length){phase='换场';remaining=5000}
 else phase='已结束'
 render()
}
for(const title of ['01　左 −45°','02　中 0°','03　右 +45°']){
 const d=document.createElement('div')
 d.innerHTML=title+'<strong></strong><progress max="1"></progress>'
 $('meters').append(d)
}
function tick(){
 const t=performance.now(),dt=t-last;last=t
 const values=nodes.map((n,i)=>{
  const v=real()?Math.max(0,n.p-n.base):10**(2.7+1.2*Math.sin(t*.003+i*.3)+.65*Math.sin(t*.009+i))
  const d=$('meters').children[i]
  d.children[0].textContent=!real()?'DEMO':!online(n,t)?'OFFLINE':n.clip?'CLIP':Math.sqrt(n.p).toFixed(1)
  d.children[1].value=real()&&!online(n,t)?0:points(v)/60
  return v
 })
 const power=values.reduce((a,b)=>a+b,0)/3
 if(busy()&&real()&&(!healthy()||dt>300||phase!=='校准中'&&!calibrated)){
  calibrated=false;reset('数据中断，本轮无效，请重新校准')
 }
 if(busy()&&!paused){
  const step=Math.min(dt,remaining);remaining-=step
  if(phase==='校准中'){
   nodes.forEach(n=>n.sum+=step*n.p)
   if(!remaining){nodes.forEach(n=>n.base=n.sum/3000);calibrated=true;reset('校准完成')}
  }else if(phase==='换场'){
   if(!remaining){selected++;start(true)}
  }else{
   elapsed+=step;total+=power*step
   score=points(total/Math.max(elapsed,.001));peak=Math.max(peak,points(power))
   if(!remaining)finish()
  }
 }
 const status=paused?'暂停':phase
 $('status').textContent=status
 channel.postMessage({name:teams[selected]||'等待开场',mode:(real()?'LIVE':'DEMO')+'   /   '+status,
  clock:$('clock').selectedIndex,span:phase==='换场'?5000:phase==='校准中'?3000:duration(),theme:$('theme').selectedIndex,left:busy()?remaining:phase==='已结束'?0:duration(),
  level:paused||real()&&!healthy()?0:Math.min(1,points(power)/55),score,peak,top:ranking().slice(0,3)})
}
$('clock').selectedIndex=Number(localStorage.nfClock||0)
$('clock').onchange=()=>localStorage.nfClock=$('clock').selectedIndex
$('seconds').value=localStorage.nfSeconds||10
$('seconds').onchange=()=>{ $('seconds').value=duration()/1000;localStorage.nfSeconds=$('seconds').value }
render();setInterval(tick,40)

// Spreadsheet formula protection for user-provided names.
function csvCell(value){
 let str=String(value??'')
 if(/^[\s]*[=+@-]/.test(str))str="'"+str
 return '"'+str.replaceAll('"','""')+'"'
}
function exportRank(format){
 const mode=real()?'LIVE':'DEMO'
 const rows=ranking().map((r,i)=>({
  rank:i+1,mode,name:r.name,score:+r.score.toFixed(2),peak:+r.peak.toFixed(2),
  seconds:r.seconds==null?null:+r.seconds.toFixed(3),finished_utc:r.finished??null
 }))
 if(!rows.length)return
 const csv=format==='csv'
 const data=csv?'\ufeff名次,模式,队伍或个人,综合积分,峰值,有效秒数,结束时间UTC\r\n'+
 rows.map(r=>Object.values(r).map(csvCell).join(',')).join('\r\n'):
 JSON.stringify({schema:'NF-results-1',results:rows},null,2)
 const url=URL.createObjectURL(new Blob([data],{type:csv?'text/csv;charset=utf-8':'application/json'}))
 const a=document.createElement('a')
 a.download='noise-fest-'+mode.toLowerCase()+'-'+new Date().toISOString().replace(/[:.]/g,'-')+'.'+format
 a.href=url;a.click();setTimeout(()=>URL.revokeObjectURL(url),5000)
}
$('csv').onclick=()=>exportRank('csv')
$('json').onclick=()=>exportRank('json')

