const {JSDOM}=require(process.env.JSDOM||'/home/claude/jt/node_modules/jsdom');
const fs=require('fs');
const html=fs.readFileSync(process.argv[2],'utf8');
const errs=[];
const dom=new JSDOM(html,{runScripts:'dangerously',url:'https://example.org/ai-infra-monitor/',pretendToBeVisual:true,
 beforeParse(w){w.fetch=()=>Promise.reject('nofetch');w.Element.prototype.scrollIntoView=function(){};w.scrollTo=function(){};w.document.elementFromPoint=()=>null;w.onerror=(m)=>errs.push(m)}});
const w=dom.window,d=w.document;
w.addEventListener('error',e=>errs.push(e.message));
const tabs=['today','chain','sectors','boom','map','history'];
for(const L of ['en','zh']){
 for(const t of tabs){d.querySelector(`nav button[data-tab=${t}]`).click();const s=d.getElementById('t-'+t);if(!s.innerHTML.length)errs.push('empty '+t+L);
  if(s.innerHTML.includes('undefined'))errs.push('undefined in '+t+' '+L);}
 // interactions
 d.querySelector('nav button[data-tab=sectors]').click();
 for(const b of d.querySelectorAll('[data-pick]')){b.click();}
 const co=d.querySelector('#t-sectors [data-co]');co.click();if(!d.getElementById('modal').classList.contains('on'))errs.push('modal');
 if(d.getElementById('mbody').innerHTML.includes('undefined'))errs.push('undef modal');
 d.querySelector('#modal .x').click();
 const nw=d.querySelector('#t-sectors [data-news]');if(nw){nw.click();d.querySelector('#modal .x').click();}
 d.querySelector('nav button[data-tab=map]').click();d.querySelector('[data-mm=world]').click();d.querySelector('[data-pt]').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));if(!d.getElementById('mbody').innerHTML.includes('MW'))errs.push('pt modal');d.querySelector('#modal .x').click();
 d.querySelector('nav button[data-tab=boom]').click();d.querySelector('[data-bf="Potential boom"]').click();
 d.querySelector('nav button[data-tab=chain]').click();d.querySelector('#t-chain [data-sec]').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
 if(!d.getElementById('t-sectors').classList.contains('on'))errs.push('flow node click');
 d.getElementById('lang').click();
}
console.log(errs.length?errs.join('\n'):'OK no errors');
