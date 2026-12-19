const brand=new Image();brand.src='seeed.png'
const c=document.querySelector('canvas'),g=c.getContext('2d')
const lime='#c2ff40',white='#f5faf5',muted='#91a49f',mint='#35ffbd',tau=Math.PI*2
const {sin,cos,exp,pow}=Math
function rect(x,y,w,h,color){g.fillStyle=color;g.fillRect(x,y,w,h)}
function label(s,x,y,size,color=white,align='left',weight=700,font='Arial'){
 g.fillStyle=color;g.textAlign=align;g.font='700 '+size+'px Montserrat, Microsoft YaHei, sans-serif';g.fillText(s,x,y)
}
function stroke(color,width=1){g.strokeStyle=color;g.lineWidth=width;g.stroke()}
function line(x,y,X,Y,color,w=1){g.beginPath();g.moveTo(x,y);g.lineTo(X,Y);stroke(color,w)}
function glow(x,y,r,color){
 let f=g.createRadialGradient(x,y,0,x,y,r);f.addColorStop(0,color);f.addColorStop(1,'transparent');rect(x-r,y-r,2*r,2*r,f)
}
function wave(t,v){
 function height(x,z){
  let u=x/1600,b=sin(u*Math.PI)
  return 617+90*z- b*(60+v*330)*(.58+.22*sin(14*u+t*2+z*5)+.15*cos(24*u-t*2.4-z*3)+.07*sin(41*u+t*3+z*9))+22*sin(9*u+z*5+t)
 }
 g.globalCompositeOperation='lighter'
 for(let j=0;j<86;j++){
  let z=j/86
  g.beginPath()
  for(let x=0;x<=1600;x+=5)g.lineTo(x,height(x,z))
  stroke(j<2?'#dbff99':j<22?'#a3ff344d':j<60?'#17efa238':'#5171ff42',j===0?3:1)
 }
 for(let i=0;i<2200;i++){
  let x=i*739%1600,h=(i*.618+t*(.25+i%8*.035))%1
  let y=height(x,0)-h*h*(42+v*(i%213))
  g.globalAlpha=(1-h)*.9
  rect(x,y,i%8?1.6:3,2+h*4,i%4?lime:white)
 }
 g.globalAlpha=1
 for(let x=0;x<=1600;x+=48)glow(x,height(x,0),110,'#8aff1624')
 g.globalCompositeOperation='source-over'
}
function dial(t,v,race){
 g.save();g.translate(800,race?572:450)
 for(let k=0;k<2;k++){
  const x=k?1:-1
  for(let j=0;j<37;j++){
   const h=10+v*(26+110*(.5+.5*sin(j*.43+t*4)))*sin(j/37*Math.PI)
   rect(x*(454+j*7),-h/2,3,h,j/37<v?mint:'#344346')
  }
 }
 if(!race){
  for(let j=0;j<150;j++){
   g.save();g.rotate(j*tau/150-t*.25)
   rect(275,0,j%5?4:13,2,j%5?'#65837c':white);g.restore()
  }
 }
 let n=race?95:180,r=race?288:150
 for(let i=0;i<n;i++){
  const a=race?Math.PI*(1+i/(n-1)):tau*i/n
  g.save();g.rotate(a)
  let h=(race?65:27+110*v*(.64+.3*sin(8*a-t*5)+.25*sin(19*a+t*4)))
  rect(r,0,h,4,race&&i/n>v?'#243439':i/n>.83?'#b290ff':i/n>.45?lime:mint)
  rect(r-18,0,i%5?5:13,2,white)
  if(!race)rect(r+h+12+32*sin(i*21+t)**2,0,3,3,lime)
  g.restore()
 }
 if(race){
  for(let i=0;i<=10;i++)label(i*10,-400*cos(i*Math.PI/10),8-400*sin(i*Math.PI/10),20,white,'center')
  g.save();g.rotate(Math.PI*(1+v));line(110,0,325,0,white,5);g.restore()
 }else{
  g.save();g.rotate(t*2);for(let i=0;i<3;i++){g.beginPath();g.arc(0,0,116,i*tau/3,i*tau/3+1.6);stroke(lime,3)}g.restore()
 }
 label(Math.round(v*100),0,18,80,white,'center',900,'Arial Black')
 label('LEVEL  %',0,47,15,lime,'center')
 g.restore()
}
function draw(s,t){
 let v=s.level
 rect(0,0,1600,900,'#060a0e')
 glow(800,480,710,'#103e36');glow(770,550,440,'#074f4655');glow(1300,640,530,'#20204b')
 for(let x=0;x<1600;x+=50)rect(x,0,1,900,'#b6fafa09')
 for(let y=0;y<900;y+=50)rect(0,y,1600,1,'#b6fafa09')
 if(brand.naturalWidth)g.drawImage(brand,64,31,225,48.75)
 for(let i=0;i<41;i++){
  const h=4+Math.abs(Math.sin(i*2.4+t*3))*v*26
  rect(328+i*4,58-h/2,2,h,i/41<v?lime:'#304047')
 }
 label('噪 声 节   /   NOISE FEST   2027',800,71,24,white,'center')
 label(s.mode,1536,71,20,lime,'right')
 rect(64,108,1472,1,'#40514d');rect(64,107,120,3,lime)
 label('参赛队伍    /    ON STAGE',64,159,17,lime)

 g.fillStyle=white;g.font='900 64px Microsoft YaHei';g.textAlign='left';g.fillText(s.name,64,239,490)
 if(s.clock!==2){
  const progress=Math.max(0,Math.min(1,s.left/(s.span||10000)))
  rect(1216,183,320,4,'#344440')
  rect(1216,183,320*progress,4,mint)
  if(s.clock===1)label((s.left/1000).toFixed(1)+' s',1536,164,32,white,'right')
 }
 label(['01   ／   TIDAL FLUX','02   ／   ORBIT','03   ／   OVERDRIVE'][s.theme],65,285,16,muted)
 if(!s.theme)wave(t,v);else dial(t,v,s.theme===2)
 rect(0,720,1600,180,'#080e12');rect(64,720,1472,1,'#44534e')
 for(let i=0;i<14;i++)rect(64+i*10,719,6,3,lime)
 label('综合积分   /   SCORE',64,766,18,muted)
 label(s.score.toFixed(2),59,859,98,lime,'left',900,'Arial Black')
 label('峰值   /   PEAK',505,766,18,muted)
 label(s.peak.toFixed(2),501,853,68,white,'left',700,'Consolas')
 rect(862,753,1,110,'#344340')
 label('排行',910,792,26);label('TOP 03',910,825,16,lime)
 for(let i=0;i<3;i++){
  let row=s.top[i],y=765+i*44
  label('0'+(i+1),1060,y,21,i?muted:lime)
  g.fillStyle=white;g.font='700 22px Microsoft YaHei';g.textAlign='left';g.fillText(row?.name||'—',1125,y,285)
  label(row?row.score.toFixed(2):'—',1535,y,26,i?white:lime,'right',700,'Consolas')
 }
}
let state={level:0,mode:'STANDBY',name:'等待开场',left:10000,theme:0,score:0,peak:0,top:[]},last=0,level=0
if(!location.search){
 new BroadcastChannel('nf').onmessage=e=>{state=e.data;last=performance.now()}
 function animate(t){
  if(t-last>1500){state.mode='OFFLINE';state.level=0}
  level+=(state.level-level)*.16
  draw({...state,level},t/1000);requestAnimationFrame(animate)
 }
 document.fonts.load('700 24px Montserrat').then(()=>requestAnimationFrame(animate))
}

