const {chromium}=require('playwright'), fs=require('fs'), assert=require('assert');
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME||undefined,args:['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--use-file-for-fake-audio-capture='+process.cwd()+'/data/student_speech.wav%noloop']})
 try{
 const p=await b.newPage({viewport:{width:1240,height:930}})
 p.setDefaultTimeout(12000)
 p.on('pageerror',console.error)
 await p.goto('http://127.0.0.1:8714')
 const shot=name=>p.screenshot({path:'evidence/'+name+'.png',fullPage:true})
 const playing=()=>p.waitForFunction(()=>!player.paused&&player.currentTime>.12)
 await p.click('#demo');await playing();await shot('ASR')
 await p.click('#mic');await p.waitForFunction(()=>active&&player.paused)
 await shot('VAD');console.log(await p.innerText('#log'))
 await p.waitForFunction(()=>!active&&history.some(s=>s.startsWith('#2  Vosk')),{},{timeout:23000})
 await playing();await shot('TTS');console.log(await p.innerText('#log'));await p.click('#mic')
 await p.click('#demo');await playing();await p.locator('#clips button').first().click()
 await p.waitForFunction(()=>!$('sample').paused&&$('sample').currentTime>2.8&&player.paused)
 await shot('clip')
 const results=[]
 for(let i=0;i<30;i++){
 await p.click('#demo');await playing()
 results.push(await p.evaluate(async()=>{
 const audio=await (await fetch('/sample')).arrayBuffer()
 const ac=new OfflineAudioContext(1,16000,16000), samples=(await ac.decodeAudioData(audio)).getChannelData(0)
 const before=turn
 for(let j=0;j<samples.length&&!active;j+=1024)frame(samples.slice(j,j+1024))
 const result={round:before,log:history.slice(0,3),stopped:active&&turn===before+1&&player.paused&&!player.hasAttribute('src')}
 reset();return result
 }))
 assert(results[i].stopped);console.log(i+1)
 }
 fs.writeFileSync('evidence/30.json',JSON.stringify(results,null,2)+'\n')
 }finally{await b.close()}
})()
