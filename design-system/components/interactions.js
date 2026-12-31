/* Reusable progressive enhancement. Pass an export-backed data object + real route builder. */
(function(global){
  'use strict';
  const element=(tag,text,cls)=>{const el=document.createElement(tag);if(text!==undefined)el.textContent=String(text);if(cls)el.className=cls;return el;};
  const normalize=s=>String(s||'').toLocaleLowerCase().trim();
  function buildRuleIndex(data,resolve=(id)=>id){
    const aliasesByRecord=new Map();
    for(const entry of data.glossary||[]){
      for(const target of entry.targets||[entry.primary_target]){
        const rid=resolve(target).split('#')[0];const prior=aliasesByRecord.get(rid)||[];
        aliasesByRecord.set(rid,prior.concat([entry.term,...(entry.aliases||[])]));
      }
    }
    return Object.entries(data.records||{}).map(([rid,r])=>({rid,title:r.title,summary:r.summary||'',name:normalize(r.title),alias:(aliasesByRecord.get(rid)||[]).map(normalize),body:normalize([r.summary,r.search_text].filter(Boolean).join(' '))}));
  }
    function searchRank(record,q){
      if(record.name===q)return 0;
      if(record.alias.includes(q))return 1;
      if(record.name.startsWith(q))return 2;
      if(record.name.includes(q)||record.alias.some(a=>a.includes(q)))return 3;
      if(normalize(record.summary).includes(q))return 4;
      if(record.body.includes(q))return 5;
      if(q.split(/\s+/).every(w=>(record.name+' '+record.body).includes(w)))return 6;
      return 99;
    }
  function findRuleMatches(index,query){
    const q=normalize(query);
    if(!q)return [];
    return index.map(r=>[searchRank(r,q),r]).filter(([rank])=>rank<99).sort((a,b)=>a[0]-b[0]||a[1].title.localeCompare(b[1].title)).map(([,r])=>r);
  }
  function initDesignSystem(options){
    const data=options.data,route=options.route,resolve=options.resolve||((id)=>id);
    const header=document.querySelector('.st-header'),menuButton=document.querySelector('[data-st-menu]'),menu=document.getElementById('st-menu');
    const searchButton=document.querySelector('[data-st-search-toggle]'),rulePanel=document.getElementById('st-rule-search-panel'),ruleInput=document.getElementById('st-rule-search'),ruleResults=document.getElementById('st-rule-search-results');
    const topButton=document.querySelector('.st-top'),dialog=document.getElementById('st-overlay'),title=document.getElementById('st-overlay-title'),search=document.getElementById('st-glossary-search'),results=document.getElementById('st-results');
    let lastTrigger=null;
    const setMenu=(open)=>{if(!menu||!menuButton)return;menu.hidden=!open;menuButton.setAttribute('aria-expanded',String(open));};
    const setRuleSearch=(open,focus=true)=>{if(!rulePanel||!searchButton)return;rulePanel.hidden=!open;searchButton.setAttribute('aria-expanded',String(open));if(open){setMenu(false);if(focus)ruleInput?.focus();}else if(focus)searchButton.focus();};
    menuButton?.addEventListener('click',()=>{const open=menu.hidden;if(open)setRuleSearch(false,false);setMenu(open);});
    searchButton?.addEventListener('click',()=>setRuleSearch(rulePanel.hidden));
    menu?.addEventListener('click',e=>{if(e.target.closest('a')){setMenu(false);}});
    document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!dialog?.open){if(rulePanel&&!rulePanel.hidden){setRuleSearch(false);return;}if(menu&&!menu.hidden){setMenu(false);menuButton.focus();}}});
    if(header&&typeof ResizeObserver!=='undefined')new ResizeObserver(()=>document.documentElement.style.setProperty('--st-header-height',header.offsetHeight+'px')).observe(header);
    function ranking(e,q){
      const term=normalize(e.term),aliases=(e.aliases||[]).map(normalize);
      const tier=!q?0:term===q?0:aliases.includes(q)?1:term.startsWith(q)?2:aliases.some(a=>a.startsWith(q))?3:term.includes(q)?4:aliases.some(a=>a.includes(q))?5:normalize(e.summary).includes(q)?6:99;
      return tier*2+(e.kind==='definition'?0:1);
    }
    function refLink(label,target){
      const a=element('a',label);a.href=route(resolve(target));a.dataset.recordRef=target;return a;
    }
    const index=buildRuleIndex(data,resolve);
    function showRuleSearch(query){
      if(!ruleResults)return;ruleResults.replaceChildren();
      const q=normalize(query);
      if(!q)return;
      const hits=findRuleMatches(index,q);
      const status=element('p',hits.length?((hits.length>24?'Showing 24 of ':'')+hits.length+' matching records'):'No matching records.','st-subtle');status.setAttribute('role','status');ruleResults.append(status);
      for(const r of hits.slice(0,24)){
        const item=element('article');item.append(refLink(r.title,r.rid));
        if(r.summary)item.append(element('p',r.summary));ruleResults.append(item);
      }
    }
    ruleInput?.addEventListener('input',()=>showRuleSearch(ruleInput.value));
    function showGlossary(query=''){
      const q=normalize(query);
      const entries=data.glossary.map(e=>[ranking(e,q),e]).filter(([rank])=>rank<198).sort((a,b)=>a[0]-b[0]||a[1].term.localeCompare(b[1].term));
      results.replaceChildren();
      const count=element('p',entries.length+' matching entr'+(entries.length===1?'y':'ies'),'st-subtle');count.setAttribute('role','status');results.append(count);
      for(const [,e] of entries){
        const item=element('article',undefined,'st-glossary-entry');
        item.append(element('h3',e.term),element('p',e.summary),refLink('Full rule',e.primary_target));
        const related=(e.targets||[]).filter(t=>t!==e.primary_target);
        if(related.length){const details=element('p',undefined,'st-subtle');details.append('Related: ');related.forEach((t,i)=>{if(i)details.append(' · ');details.append(refLink(data.records[resolve(t).split('#')[0]]?.title||'Related rule',t))});item.append(details);}
        results.append(item);
      }
      if(!entries.length)results.append(element('p','No matching terms. Try another search.'));
    }
    function openGlossary(trigger,query=''){
      if(!dialog)return;
      if(!dialog.open)lastTrigger=trigger||document.activeElement;
      title.textContent='Glossary';search.hidden=false;search.value=query;showGlossary(query);
      if(!dialog.open)dialog.showModal();search.focus();
    }
    function showInspector(target,trigger){
      if(!dialog)return;const resolved=resolve(target),[rid,anchor]=resolved.split('#'),r=data.records[rid];
      if(!dialog.open)lastTrigger=trigger||document.activeElement;
      title.textContent=r?.title||'Canonical record';search.hidden=true;results.replaceChildren();
      if(r)results.append(element('p',r.summary||''));
      results.append(element('p','Preview only. The full record is available in the canonical archive and will open at its own route in the finished site.','st-inline-note'),element('p',resolved,'st-subtle'));
      if(!dialog.open)dialog.showModal();
      dialog.querySelector('[data-st-close]')?.focus();
    }
    document.querySelectorAll('[data-st-glossary]').forEach(b=>b.addEventListener('click',()=>openGlossary(b)));
    document.addEventListener('click',e=>{
      const term=e.target.closest('[data-st-term]');if(term){openGlossary(term,term.dataset.stTerm);return;}
      const link=e.target.closest('a[data-record-ref]');
      if(!link)return;
      if(options.preview&&link.getAttribute('href')==='#reference-inspector'){
        e.preventDefault();showInspector(link.dataset.recordRef,link);return;
      }
      if(dialog?.open)dialog.close();
      if(rulePanel?.contains(link))setRuleSearch(false,false);
    });
    search?.addEventListener('input',()=>showGlossary(search.value));
    // Search inputs can consume Escape before the dialog's native cancel event.
    dialog?.addEventListener('keydown',e=>{if(e.key==='Escape'&&dialog.open){e.preventDefault();e.stopPropagation();dialog.close();}});
    dialog?.querySelector('[data-st-close]')?.addEventListener('click',()=>dialog.close());
    dialog?.addEventListener('close',()=>{if(lastTrigger?.isConnected)lastTrigger.focus();lastTrigger=null;});
    const update=()=>{
      if(header?.dataset.mode==='hero')header.classList.toggle('is-scrolled',scrollY>60);
      if(topButton)topButton.hidden=scrollY<400;
      const nav=[...document.querySelectorAll('.st-side-nav a[href^="#"]')];
      let current=null;for(const a of nav){const target=document.getElementById(a.hash.slice(1));if(target&&target.getBoundingClientRect().top<=(header?.offsetHeight||70)+60)current=a;}
      for(const a of nav){if(a===current)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current');}
    };
    global.addEventListener('scroll',update,{passive:true});update();
    topButton?.addEventListener('click',()=>{global.scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});document.querySelector('#main')?.focus({preventScroll:true});});
    return {openGlossary,showGlossary};
  }
  global.StarTrekDesign={init:initDesignSystem,buildRuleIndex,findRuleMatches};
})(window);
