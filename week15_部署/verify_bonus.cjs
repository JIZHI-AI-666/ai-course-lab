const {chromium}=require('playwright'),fs=require('fs'),assert=require('assert')
const {execFileSync}=require('child_process')
;(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME})
 const ev='week15_部署/evidence/bonus/',dir='week13_小游戏/开源改造/'
 fs.mkdirSync(ev,{recursive:true})
 try{
 const p=await b.newPage({viewport:{width:1320,height:980}})
 p.setDefaultTimeout(25000)
 const output=execFileSync(process.env.PYTHON||'python3',[dir+'idiom_pinyin.py'],{encoding:'utf8'})
 assert(output.includes('shān gāo shuǐ cháng'))
 fs.writeFileSync(dir+'evidence/运行实录.txt',output)
 await p.setContent('<style>body{padding:35px;background:#102536;color:white}pre{white-space:pre-wrap;font:20px/1.85 monospace}h2{color:#89edcf}</style><h2>W13　成语接龙　/　python idiom_pinyin.py</h2><pre></pre>')
 await p.locator('pre').evaluate((el,s)=>el.textContent=s,output)
 await p.locator('body').screenshot({path:dir+'evidence/运行实录.png'})
 await p.goto('http://127.0.0.1:18579')
 const click=async t=>{await p.getByText(t,{exact:true}).first().click();await p.waitForTimeout(800)}
 await click('课堂投屏 · 只读同步');await click('开启只读投屏')
 const url=await p.locator('code').filter({hasText:'/#'}).first().innerText()
 const q=await b.newPage({viewport:{width:1200,height:720}})
 await q.goto(url.trim());await q.getByText('等待课堂练习').waitFor()
 await click('复述诊断');await click('检查复述')
 await q.getByText('否定含义待核',{exact:true}).waitFor()
 await p.locator('textarea').first().fill('因为大山挡路，所以愚公决定移山。')
 await click('提交复测');await q.getByText('第 2 次复述').waitFor()
 assert(!(await q.innerText('body')).includes('愚公'))
 await q.screenshot({path:ev+'双端复测.png'})
 await q.reload();await q.getByText('找到相关原句',{exact:true}).waitFor()
 await click('结束投屏');await q.getByText('未连接').waitFor();await q.close()
 console.log('projection passed')
 await click('看图与口语');await click('易混词回听 · 离线可用')
 await p.getByText(/同音待核/).first().waitFor()
 assert.equal(await p.locator('audio').count(),3)
 if(process.env.OFFLINE_ONLY)return
 await click('启动本机语音页')
 const link=await p.getByRole('link',{name:/进入口语练习/}).getAttribute('href')
 await p.goto(link);await p.waitForTimeout(800)
 const frames=process.env.FRAMES,stamp=Date.now(),times=[]
 let active=true
 if(frames)fs.mkdirSync(frames,{recursive:true})
 const recording=(async()=>{while(frames&&active&&!p.isClosed()){
   const img=await p.screenshot({type:'jpeg',quality:88})
   fs.writeFileSync(frames+'/'+times.length+'.jpg',img)
   times.push(Date.now()-stamp);await p.waitForTimeout(100)
 }})().catch(()=>{active=false})
 await p.waitForTimeout(1100);await p.click('#demo')
 const buttons=p.locator('#clips button')
 await buttons.nth(1).waitFor()
 const cards=await p.innerText('#cards')
 assert(cards.includes('同音待核')&&cards.includes('教室'))
 const results=[]
 await p.waitForTimeout(2200)
 for(const btn of await buttons.all()){
   await btn.hover();await p.waitForTimeout(700);await btn.click()
   await p.waitForFunction(()=>!document.querySelector('#sample').paused)
   const start=await p.locator('#sample').evaluate(a=>a.currentTime)
   await p.waitForFunction(()=>document.querySelector('#sample').paused)
   const stop=await p.locator('#sample').evaluate(a=>a.currentTime)
   const w=JSON.parse(fs.readFileSync('week14_多模态/evidence/asr.json')).words.filter(w=>['在','教师'].includes(w.word))[results.length]
   assert(Math.abs(start-(w.start-.45))<.25 && Math.abs(stop-(w.end+.45))<.38,JSON.stringify({start,stop,w}))
   results.push({button:await btn.innerText(),start,stop})
   await p.waitForTimeout(1100)
 }
 assert.equal(results.length,2)
 await p.screenshot({path:ev+'逐词回听.png'})
 active=false;await recording
 if(frames)fs.writeFileSync(frames+'/times.json',JSON.stringify(times))
 fs.writeFileSync(ev+'回听.json',JSON.stringify({cards,results},null,2)+'\n')
 console.log(results)
 }finally{await b.close()}
})()
