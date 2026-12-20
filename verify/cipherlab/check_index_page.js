// Usage: npm install jsdom; node verify/cipherlab/check_index_page.js cipherlab/index.html
// Checks the three findings of Codex's review of pull request #110 in jsdom (a DOM in Node, not a full browser):
// 1. a message changed during an experiment stops the run; 2. an empty message then a key still gives an envelope that opens;
// 3. Open it here, then another message in the receiver, then Open it here again shows this message.
const {JSDOM,VirtualConsole}=require('jsdom');
const fs=require('fs');const html=fs.readFileSync(process.argv[2],'utf8');
const errs=[];const vc=new VirtualConsole();vc.on('jsdomError',e=>{if(!/Not implemented/.test(e.message))errs.push(e.message);});vc.on('error',e=>errs.push(String(e)));
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'https://example.test/cipherlab/',virtualConsole:vc,
 beforeParse(w){const noop=()=>{};const ctx=new Proxy({},{get:(t,k)=>k in t?t[k]:(k==='measureText'?()=>({width:0}):k==='getImageData'?()=>({data:new Uint8ClampedArray(4)}):k==='createImageData'?(a,b)=>({data:new Uint8ClampedArray(4*a*b),width:a,height:b}):noop),set:(t,k,v)=>{t[k]=v;return true;}});
  w.HTMLCanvasElement.prototype.getContext=()=>ctx;w.ResizeObserver=class{observe(){}unobserve(){}disconnect(){}};w.Element.prototype.scrollIntoView=noop;w.scrollTo=noop;w.MessageChannel=MessageChannel;}});
const w=dom.window,d=w.document,$=id=>d.getElementById(id),S=()=>w.CipherLab5.state;
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const setMsg=t=>{$('msg').value=t;$('msg').dispatchEvent(new w.Event('input',{bubbles:true}));};
const res=[];const check=(name,ok,info)=>{res.push(ok);console.log((ok?'PASS ':'FAIL ')+name+(info?'  ('+info+')':''));};
(async()=>{await sleep(50);
 check('page loads, envelope opens',w.CipherLab5.openDigits(S().env.digits).ok===1,errs.join('; '));
 // 1. message changed during an experiment
 d.querySelector('#exChips button[data-k="300"]').click();$('exRun').click();await sleep(1);
 const wasBusy=S().busy;setMsg('A NEW NOTE');for(let i=0;i<600&&S().busy;i++)await sleep(50);
 const X=S().ex,obs=X?X.snN.reduce((a,b)=>a+b,0)+X.brk.length:0;
 check('1. run stops when the message changes',wasBusy&&!S().busy&&obs===0&&/^Stopped/.test($('exRead').textContent),'busy at change '+wasBusy+', observations on page '+obs+', said "'+$('exRead').textContent+'"');
 $('exRun').click();for(let i=0;i<600&&S().busy;i++)await sleep(50);const X2=S().ex;
 check('1b. a new run on the new code then works',X2&&X2.snN[0]>0&&/^Done/.test($('exRead').textContent),$('exRead').textContent);
 // 2. empty message, then a key button
 setMsg('');d.querySelector('#keyChips button[data-k="0"]').click();
 const o=w.CipherLab5.openDigits(S().env.digits);
 check('2. empty box then a key gives an envelope that opens',o.ok===1&&S().msg.length>0,'opens '+o.ok+(o.why?' ('+o.why+')':'')+', msg "'+S().msg+'", note "'+$('msgErr').textContent+'"');
 // 3. Open it here, open something else in the receiver, Open it here again
 setMsg('MEET AT THE LIBRARY');await sleep(10);$('phOpen').click();await sleep(100);
 const first=S().rcv&&S().rcv.digs===S().env.digits;
 $('rcvTry').click();await sleep(10);const other=S().rcv.digs!==S().env.digits;
 $('phOpen').click();await sleep(100);
 check('3. Open it here again shows this message',first&&other&&S().rcv.digs===S().env.digits&&S().rcv.o.text==='MEET AT THE LIBRARY','first '+first+', receiver changed '+other+', receiver text "'+(S().rcv.o.text||S().rcv.o.why)+'"');
 check('no script errors',errs.length===0,errs.join('; '));
 console.log(res.every(x=>x)?'ALL PASS':'SOME FAIL');process.exit(0);})();
