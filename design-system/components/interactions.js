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
    const records=Object.entries(data.records||{}).filter(([,r])=>!r.review).map(([rid,r])=>({rid,title:r.title,summary:r.summary||'',name:normalize(r.title),alias:(aliasesByRecord.get(rid)||[]).map(normalize),body:normalize([r.summary,r.search_text].filter(Boolean).join(' ')),category:r.category||'Rulebook',url:r.url,mini:r.mini}));
    for(const g of data.glossary||[])records.push({rid:g.primary_target,title:g.term,summary:g.summary,name:normalize(g.term),alias:(g.aliases||[]).map(normalize),body:normalize(g.summary),category:'Glossary',glossary:true});
    return records;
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
  function distance(a,b){
    let prev=Array.from({length:b.length+1},(_,i)=>i);
    for(let i=1;i<=a.length;i++){const row=[i];for(let j=1;j<=b.length;j++)row[j]=Math.min(row[j-1]+1,prev[j]+1,prev[j-1]+(a[i-1]===b[j-1]?0:1));prev=row;}
    return prev[b.length];
  }
  function findRuleMatches(index,query,category=''){
    const q=normalize(query);
    if(!q)return [];
    return index.filter(r=>!category||(category==='Field Guide'?!['Rulebook','Glossary','Adventures','Division 12'].includes(r.category):r.category===category)).map(r=>{
      let rank=searchRank(r,q);
      if(rank===99&&q.length>=4&&[r.name,...r.alias].some(n=>Math.abs(n.length-q.length)<=2&&distance(n,q)<=(q.length>=8?2:1)))rank=7;
      return [rank,r];
    }).filter(([rank])=>rank<99).sort((a,b)=>a[0]-b[0]||Number(!!a[1].glossary)-Number(!!b[1].glossary)||a[1].title.localeCompare(b[1].title)).map(([,r])=>r);
  }
  function initDesignSystem(options){
    const data=options.data,route=options.route,resolve=options.resolve||((id)=>id);
    const header=document.querySelector('.st-header'),menuButton=document.querySelector('[data-st-menu]'),menu=document.getElementById('st-menu');
    const searchButton=document.querySelector('[data-st-search-toggle]'),rulePanel=document.getElementById('st-rule-search-panel'),ruleInput=document.getElementById('st-rule-search'),ruleResults=document.getElementById('st-rule-search-results');
    const topButton=document.querySelector('.st-top'),dialog=document.getElementById('st-overlay'),title=document.getElementById('st-overlay-title'),search=document.getElementById('st-glossary-search'),results=document.getElementById('st-results');
    let lastTrigger=null;
    const get=k=>{try{return localStorage.getItem('division12:'+k);}catch{return null;}};
    const put=(k,v)=>{try{localStorage.setItem('division12:'+k,v);}catch{}};
    let mode=get('reading-mode')||'play';
    const explore=()=>mode==='explore';
    const modeData=()=>{
      if(!explore())return data;
      const records=Object.fromEntries(Object.entries(data.records||{}).filter(([,r])=>r.audience==='setting'||r.audience==='shared').map(([id,r])=>[id,{...r,summary:r.explore_summary||'',search_text:r.explore_text||'',category:r.category}]));
      const glossary=(data.glossary||[]).filter(g=>g.explore_target&&g.explore_summary).map(g=>({...g,primary_target:g.explore_target,targets:[g.explore_target],summary:g.explore_summary}));
      return {...data,records,glossary};
    };
    const main=document.getElementById('main');
    function applyMode(next,persist=false){
      mode=next;document.documentElement.dataset.readingMode=mode;
      if(persist)put('reading-mode',mode);
      document.querySelectorAll('[data-reader-toggle]').forEach(c=>c.checked=!explore());
      // A deliberate canonical fragment link into a mechanical block stays usable;
      // the preference remains unchanged for every other page.
      if(main?.dataset.fragmentFull!==undefined){delete main.dataset.fragmentFull;delete main.dataset.fullContent;}
      if(explore()&&location.hash){const el=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(el?.closest('[data-reader-view="play"]')&&!main.hasAttribute('data-full-content')){main.dataset.fullContent='';main.dataset.fragmentFull='';}}
      document.dispatchEvent(new Event('reader-mode-change'));
    }
    applyMode(mode);
    document.querySelectorAll('[data-reader-choice]').forEach(a=>a.addEventListener('click',()=>applyMode(a.dataset.readerChoice,true)));
    document.querySelectorAll('[data-reader-toggle]').forEach(c=>c.addEventListener('change',()=>applyMode(c.checked?'play':'explore',true)));
    // Expand only the current branch of the adaptive vertical menu.
    const breadcrumbTargets=new Set([...document.querySelectorAll('.st-breadcrumb a[href]')].map(a=>a.href));
    const currentPage=location.href.split('#')[0];
    const candidates=[...menu?.querySelectorAll('a[href]')||[]].filter(a=>a.href.split('#')[0]===currentPage||breadcrumbTargets.has(a.href)||(a.href.endsWith('/')&&location.href.startsWith(a.href)&&a.href!==location.origin+document.documentElement.dataset.base));
    const current=candidates.sort((a,b)=>b.href.length-a.href.length)[0];
    if(current){current.setAttribute('aria-current',current.href===location.href?'page':'location');let branch=current.closest('details');while(branch){branch.open=true;branch=branch.parentElement?.closest('details');}}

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
    let index=buildRuleIndex(modeData(),resolve);
    const categoryFilter=element('select');categoryFilter.setAttribute('aria-label','Search category');
    const categories=()=>{const old=categoryFilter.value;categoryFilter.replaceChildren();for(const cat of ['','Field Guide',...new Set(index.map(r=>r.category))]){const opt=element('option',cat||'All categories');opt.value=cat;categoryFilter.append(opt);}if([...categoryFilter.options].some(o=>o.value===old))categoryFilter.value=old;};
    categories();
    ruleInput?.after(categoryFilter);
    function miniNode(r,target=r.rid){
      const item=element('article');
      if(r.mini&&!r.glossary){const template=document.createElement('template');template.innerHTML=r.mini;item.append(template.content.cloneNode(true));}
      else {const d=element('details',undefined,'st-mini-entry');d.append(element('summary',r.title),element('p',r.summary||''));const a=r.url?element('a','Full entry'):refLink('Full entry',target);if(r.url)a.href=r.url;d.append(a);item.append(d);}
      return item;
    }
    function showRuleSearch(query){
      if(!ruleResults)return;ruleResults.replaceChildren();
      const q=normalize(query);
      if(!q)return;
      const hits=findRuleMatches(index,q,categoryFilter.value);
      const status=element('p',hits.length?((hits.length>24?'Showing 24 of ':'')+hits.length+' matching records'):'No matching records.','st-subtle');status.setAttribute('role','status');ruleResults.append(status);
      for(const r of hits.slice(0,24)){
        const item=miniNode(r);ruleResults.append(item);
      }
    }
    ruleInput?.addEventListener('input',()=>showRuleSearch(ruleInput.value));
    categoryFilter.addEventListener('change',()=>showRuleSearch(ruleInput.value));
    document.addEventListener('reader-mode-change',()=>{index=buildRuleIndex(modeData(),resolve);categories();showRuleSearch(ruleInput?.value||'');if(dialog?.open&&!search.hidden)showGlossary(search.value);});
    document.querySelector('[data-home-search]')?.addEventListener('click',()=>setRuleSearch(true));
    document.querySelector('[data-catalog-search]')?.addEventListener('click',()=>{categoryFilter.value='Field Guide';setRuleSearch(true);showRuleSearch(ruleInput.value);});
    // Local catalog filtering, no data mutation.
    const catalogQuery=document.querySelector('[data-catalog-query]'),catalogFilter=document.querySelector('[data-catalog-filter]');
    const filterCatalog=()=>{let count=0;for(const row of document.querySelectorAll('[data-catalog-entry]')){
      const tags=JSON.parse(row.dataset.tags);const q=normalize(catalogQuery?.value);const tag=catalogFilter?.value;
      const id=row.querySelector('[data-record-id]')?.dataset.recordId,r=data.records[id];
      const hay=explore()&&!main?.hasAttribute('data-full-content')?[r?.title,r?.explore_text].join(' '):row.textContent+' '+tags.join(' ');
      row.hidden=!(normalize(hay).includes(q)&&(!tag||tags.includes(tag)));
      if(!row.hidden)count++;
    }const status=document.querySelector('[data-catalog-count]');if(status)status.textContent=count+' entries';};
    catalogQuery?.addEventListener('input',filterCatalog);catalogFilter?.addEventListener('change',filterCatalog);filterCatalog();
    const applyCatalogMode=()=>{if(catalogFilter&&!main?.hasAttribute('data-full-content')){catalogFilter.closest('label').hidden=explore();if(explore())catalogFilter.value='';}filterCatalog();};
    document.addEventListener('reader-mode-change',applyCatalogMode);applyCatalogMode();
    const expanded=document.getElementById('st-home-expanded'),homeToggle=document.querySelector('[data-home-toggle]'),homeReset=document.querySelector('[data-home-reset]');
    if(expanded&&homeToggle&&homeReset){
      const apply=mode=>{expanded.hidden=mode==='compact';homeToggle.textContent=expanded.hidden?'Expand home':'Show compact home';homeToggle.setAttribute('aria-expanded',String(!expanded.hidden));};
      apply(get('home-mode')|| (get('home-visited')?'compact':'expanded'));put('home-visited','1');
      homeToggle.hidden=false;homeReset.hidden=false;
      homeToggle.addEventListener('click',()=>{const mode=expanded.hidden?'expanded':'compact';put('home-mode',mode);apply(mode);});
      homeReset.addEventListener('click',()=>{put('home-mode','');put('home-visited','1');apply('expanded');});
    }
    const creationBoxes=[...document.querySelectorAll('[data-creation-step]')];
    const creationProgress=()=>{const done=creationBoxes.filter(b=>b.checked).length;const label=document.querySelector('[data-creation-progress]'),meter=document.querySelector('[data-creation-meter]');if(label)label.textContent=done+' of '+creationBoxes.length+' steps complete';if(meter){meter.max=creationBoxes.length;meter.value=done;}};
    creationBoxes.forEach(box=>{const key='creation:'+box.dataset.creationStep;box.checked=get(key)==='1';box.addEventListener('change',()=>{put(key,box.checked?'1':'0');creationProgress();});});creationProgress();
    // Contextual record previews reuse the same canonical mini entry. Hover/focus
    // shows a nonmodal panel; touch activation opens it, and the full link navigates.
    if(!options.preview){
      let panel=null,trigger=null,hideTimer=null;
      const close=()=>{clearTimeout(hideTimer);panel?.remove();panel=null;trigger=null;};
      const deferClose=()=>{clearTimeout(hideTimer);hideTimer=setTimeout(close,180);};
      const show=link=>{
        if(panel?.contains(link)||link.closest('.st-mini-entry'))return;
        const original=link.dataset.recordRef;
        const term=link.dataset.glossaryTerm;
        const g=term&&(modeData().glossary||[]).find(x=>x.term===term);
        const target=g&&explore()&&!main?.hasAttribute('data-full-content')?g.primary_target:original;
        const resolved=resolve(target).split('#')[0],r=data.records[resolved];
        if(explore()&&!main?.hasAttribute('data-full-content')&&r?.audience==='mechanical')return;
        if(!r||!r.mini)return;
        if(trigger===link&&panel){clearTimeout(hideTimer);return;}
        close();trigger=link;
        panel=element('aside',undefined,'st-preview');panel.setAttribute('aria-label','Reference preview');
        const btn=element('button','Close');btn.type='button';btn.dataset.previewClose='';btn.addEventListener('click',()=>{const t=trigger;close();t?.focus({preventScroll:true});close();});panel.append(btn);
        if(g)panel.append(element('strong',g.term),element('p',g.summary));
        if(explore()&&!main?.hasAttribute('data-full-content')){
          if(!g)panel.append(element('h3',r.title),element('p',r.explore_summary||''));
          panel.append(refLink('Full entry',target));
        }else panel.append(miniNode({...r,rid:resolved},target));
        const disclosure=panel.querySelector('details');if(disclosure)disclosure.open=true;
        const full=panel.querySelector('a[data-record-ref]');if(full){full.href=route(target);full.dataset.recordRef=target;}
        document.body.append(panel);const rect=link.getBoundingClientRect(),box=panel.getBoundingClientRect();
        panel.style.left=Math.max(8,Math.min(rect.left,innerWidth-box.width-8))+'px';
        panel.style.top=Math.max(8,rect.bottom+box.height+8<innerHeight?rect.bottom+4:rect.top-box.height-4)+'px';
        panel.addEventListener('pointerenter',()=>clearTimeout(hideTimer));panel.addEventListener('pointerleave',deferClose);
        panel.addEventListener('focusin',()=>clearTimeout(hideTimer));panel.addEventListener('focusout',e=>{if(!panel?.contains(e.relatedTarget))deferClose();});
      };
      document.addEventListener('pointerover',e=>{const a=e.target.closest('a[data-record-ref]');if(a&&e.pointerType!=='touch')show(a);});
      document.addEventListener('pointerout',e=>{if(trigger&&trigger.contains(e.target)&&!trigger.contains(e.relatedTarget))deferClose();});
      document.addEventListener('focusin',e=>{const a=e.target.closest('a[data-record-ref]');if(a&&!matchMedia('(hover: none)').matches)show(a);else if(panel&&!panel.contains(e.target))deferClose();});
      document.addEventListener('focusout',e=>{if(trigger===e.target&&!panel?.contains(e.relatedTarget))deferClose();});
      document.addEventListener('keydown',e=>{if(e.key==='Escape'&&panel){e.stopPropagation();close();}else if(e.key==='ArrowDown'&&panel&&document.activeElement===trigger){e.preventDefault();panel.querySelector('button')?.focus();}});
      document.addEventListener('click',e=>{const a=e.target.closest('a[data-record-ref]');if(a&&matchMedia('(hover: none)').matches&&!a.closest('.st-mini-entry')&&!panel?.contains(a)&&trigger!==a){show(a);if(panel){e.preventDefault();panel.querySelector('button')?.focus();}}else if(!a&&!panel?.contains(e.target))close();});
      global.addEventListener('scroll',()=>{if(!trigger||!panel)return;const rect=trigger.getBoundingClientRect(),box=panel.getBoundingClientRect();if(rect.bottom<0||rect.top>innerHeight){close();return;}panel.style.top=Math.max(8,rect.bottom+box.height+8<innerHeight?rect.bottom+4:rect.top-box.height-4)+'px';},{passive:true});
      global.addEventListener('resize',close);document.addEventListener('reader-mode-change',close);
    }
    function showGlossary(query=''){
      const q=normalize(query);
      const entries=modeData().glossary.map(e=>[ranking(e,q),e]).filter(([rank])=>rank<198).sort((a,b)=>a[0]-b[0]||a[1].term.localeCompare(b[1].term));
      results.replaceChildren();
      const count=element('p',entries.length+' matching entr'+(entries.length===1?'y':'ies'),'st-subtle');count.setAttribute('role','status');results.append(count);
      for(const [,e] of entries){
        const item=element('article',undefined,'st-glossary-entry');
        item.append(element('h3',e.term),element('p',e.summary),refLink(explore()?'Full entry':'Full rule',e.primary_target));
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
    const openHash=()=>{const id=decodeURIComponent(location.hash.slice(1));const target=id&&document.getElementById(id);if(target){let parent=target.closest('details');while(parent){parent.open=true;parent=parent.parentElement?.closest('details');}if(location.hash)target.scrollIntoView({block:'start'});}};
    if(location.hash)openHash();global.addEventListener('hashchange',()=>{applyMode(mode);openHash();});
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
