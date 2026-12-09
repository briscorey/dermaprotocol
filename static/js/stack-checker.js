/* DermaProtocol — Stack Checker v2 */
(function(){
  var known = {
    'retinol':{group:'retinoid',irritation:3,category:'topical'},'retinal':{group:'retinoid',irritation:2,category:'topical'},'retinaldehyde':{group:'retinoid',irritation:2,category:'topical'},'tretinoin':{group:'retinoid',irritation:4,category:'topical'},'adapalene':{group:'retinoid',irritation:3,category:'topical'},'tazarotene':{group:'retinoid',irritation:4,category:'topical'},'bakuchiol':{group:'retinoid-alt',irritation:1,category:'topical'},
    'vitamin c':{group:'antioxidant',irritation:2,category:'topical',ph:'low'},'l-ascorbic acid':{group:'antioxidant',irritation:2,category:'topical',ph:'low'},'ascorbyl glucoside':{group:'antioxidant',irritation:0,category:'topical'},'ethylated ascorbic acid':{group:'antioxidant',irritation:1,category:'topical'},
    'niacinamide':{group:'b-vitamin',irritation:0,category:'topical'},'azelaic acid':{group:'dicarboxylic',irritation:1,category:'topical'},'tranexamic acid':{group:'brightening',irritation:0,category:'topical'},'alpha arbutin':{group:'brightening',irritation:0,category:'topical'},'kojic acid':{group:'brightening',irritation:2,category:'topical'},'hydroquinone':{group:'brightening',irritation:3,category:'topical'},
    'salicylic acid':{group:'bha',irritation:2,category:'topical',ph:'low'},'glycolic acid':{group:'aha',irritation:3,category:'topical',ph:'low'},'lactic acid':{group:'aha',irritation:2,category:'topical',ph:'low'},'mandelic acid':{group:'aha',irritation:1,category:'topical',ph:'low'},'pha':{group:'pha',irritation:1,category:'topical'},'gluconolactone':{group:'pha',irritation:1,category:'topical'},
    'benzoyl peroxide':{group:'peroxide',irritation:3,category:'topical'},'aha':{group:'aha',irritation:2,category:'topical',ph:'low'},'bha':{group:'bha',irritation:2,category:'topical',ph:'low'},
    'ceramides':{group:'barrier',irritation:0,category:'topical'},'hyaluronic acid':{group:'humectant',irritation:0,category:'topical'},'squalane':{group:'emollient',irritation:0,category:'topical'},'peptides':{group:'peptide',irritation:0,category:'topical'},'copper peptides':{group:'peptide',irritation:1,category:'topical'},'centella asiatica':{group:'botanical',irritation:0,category:'topical'},'cica':{group:'botanical',irritation:0,category:'topical'},'madecassoside':{group:'botanical',irritation:0,category:'topical'},'tea tree oil':{group:'essential-oil',irritation:2,category:'topical'},
    'sunscreen':{group:'spf',irritation:0,category:'topical'},'zinc oxide':{group:'spf',irritation:0,category:'topical'},'spf':{group:'spf',irritation:0,category:'topical'},'ferulic acid':{group:'antioxidant',irritation:1,category:'topical'},'vitamin e':{group:'antioxidant',irritation:0,category:'topical'},'resveratrol':{group:'antioxidant',irritation:0,category:'topical'},
    'collagen':{group:'supp-collagen',irritation:0,category:'supplement'},'collagen peptides':{group:'supp-collagen',irritation:0,category:'supplement'},'omega-3':{group:'supp-omega3',irritation:0,category:'supplement'},'fish oil':{group:'supp-omega3',irritation:0,category:'supplement'},'zinc (oral)':{group:'supp-zinc',irritation:0,category:'supplement'},'oral zinc':{group:'supp-zinc',irritation:0,category:'supplement'},'zinc supplement':{group:'supp-zinc',irritation:0,category:'supplement'},
    'vitamin d':{group:'supp-vitd',irritation:0,category:'supplement'},'vitamin d3':{group:'supp-vitd',irritation:0,category:'supplement'},'vitamin c (oral)':{group:'supp-vitc',irritation:0,category:'supplement'},'oral vitamin c':{group:'supp-vitc',irritation:0,category:'supplement'},'nicotinamide':{group:'supp-b3',irritation:0,category:'supplement'},'niacinamide (oral)':{group:'supp-b3',irritation:0,category:'supplement'},
    'nicotinamide riboside':{group:'supp-nad',irritation:0,category:'supplement'},'nr':{group:'supp-nad',irritation:0,category:'supplement'},'nmn':{group:'supp-nad',irritation:0,category:'supplement'},'astaxanthin':{group:'supp-astax',irritation:0,category:'supplement'},'magnesium':{group:'supp-mag',irritation:0,category:'supplement'},'biotin':{group:'supp-biotin',irritation:0,category:'supplement'},'vitamin k2':{group:'supp-k2',irritation:0,category:'supplement'},'probiotics':{group:'supp-probiotics',irritation:0,category:'supplement'},'iron':{group:'supp-iron',irritation:0,category:'supplement'},'calcium':{group:'supp-calcium',irritation:0,category:'supplement'},'selenium':{group:'supp-selenium',irritation:0,category:'supplement'},'creatine':{group:'supp-creatine',irritation:0,category:'supplement'}
  };

  /* Medicines and situations (added Dec 2026): flagged with safety warnings, never 'all clear' */
  var meds = {'isotretinoin':'isotretinoin','roaccutane':'isotretinoin','accutane':'isotretinoin','doxycycline':'tetracycline','minocycline':'tetracycline','lymecycline':'tetracycline','tetracycline':'tetracycline','warfarin':'anticoagulant','apixaban':'anticoagulant','rivaroxaban':'anticoagulant','clopidogrel':'anticoagulant','aspirin':'anticoagulant','pregnant':'pregnancy','pregnancy':'pregnancy','breastfeeding':'pregnancy','levothyroxine':'thyroid','blood thinner':'anticoagulant','blood thinners':'anticoagulant'};
  ['zinc','zinc gluconate','zinc picolinate'].forEach(function(k){if(!known[k])known[k]={group:'supp-zinc',irritation:0,category:'supplement'}});
  /* New supplement guides (Dec 2026) */
  ['polypodium leucotomos','polypodium','fernblock'].forEach(function(k){known[k]={group:'supp-ple',irritation:0,category:'supplement'}});
  ['glutathione','oral glutathione'].forEach(function(k){known[k]={group:'supp-gsh',irritation:0,category:'supplement'}});
  ['oral hyaluronic acid','hyaluronic acid (oral)'].forEach(function(k){known[k]={group:'supp-ha',irritation:0,category:'supplement'}});
  known['vitamin a']={group:'supp-vita',irritation:0,category:'supplement'};known['vitamin a (oral)']={group:'supp-vita',irritation:0,category:'supplement'};known['cod liver oil']={group:'supp-vita',irritation:0,category:'supplement'};
  Object.keys(meds).forEach(function(k){known[k]={group:'med-'+meds[k],irritation:0,category:'medicine'}});
  function has(i,g){return i.some(function(x){return known[x]&&known[x].group===g})}
  function hasAny(i,gs){return gs.some(function(g){return has(i,g)})}

  var rules = [
    {test:function(i){return has(i,'med-isotretinoin')&&hasAny(i,['supp-vita','retinoid'])},type:'warning',msg:'Isotretinoin with vitamin A or another retinoid: do not combine. Isotretinoin is a vitamin A derivative; extra vitamin A raises the risk of toxicity, and topical retinoids are usually stopped during treatment unless your dermatologist says otherwise.'},
    {test:function(i){return has(i,'med-isotretinoin')},type:'warning',msg:'Isotretinoin needs medical supervision, strict pregnancy prevention and monitoring for mood changes. Check every product and supplement with your prescriber.'},
    {test:function(i){return has(i,'med-tetracycline')&&hasAny(i,['supp-zinc','supp-mag','supp-calcium','supp-iron'])},type:'warning',msg:'Tetracycline antibiotic (doxycycline, minocycline, lymecycline) with zinc, magnesium, calcium or iron: these minerals can stop the antibiotic being absorbed. Take the antibiotic at least 2 hours before or 4 to 6 hours after them, and check timing with your pharmacist.'},
    {test:function(i){return has(i,'med-tetracycline')&&!has(i,'peroxide')},type:'tip',msg:'Acne guidelines advise not using an antibiotic on its own: pair it with benzoyl peroxide (or, with tablets, a topical retinoid or benzoyl peroxide) to reduce antibiotic resistance. Ask your prescriber.'},
    {test:function(i){return has(i,'med-anticoagulant')&&hasAny(i,['supp-omega3'])},type:'warning',msg:'Blood thinner with omega-3: in trials omega-3 did not raise bleeding risk overall, but high-dose EPA caused a small increase. Check with your doctor or pharmacist before starting.'},
    {test:function(i){return has(i,'med-pregnancy')&&hasAny(i,['retinoid','supp-vita'])},type:'warning',msg:'Pregnancy or breastfeeding: retinoids (retinol, retinal, adapalene, tretinoin) and vitamin A supplements are not recommended. Speak to your doctor or midwife.'},
    {test:function(i){return has(i,'med-pregnancy')},type:'warning',msg:'Pregnancy or breastfeeding: check every active ingredient and supplement with your doctor, midwife or pharmacist. This tool cannot confirm safety in pregnancy.'},
    {test:function(i){return has(i,'med-thyroid')&&hasAny(i,['supp-mag','supp-calcium','supp-iron','supp-zinc'])},type:'warning',msg:'Levothyroxine with minerals (magnesium, calcium, iron, zinc): these can reduce absorption. Take levothyroxine on its own, usually at least 4 hours apart. Check with your pharmacist.'},
    {test:function(i){return i.filter(function(x){return known[x]&&known[x].group==='retinoid'}).length>1},type:'redundancy',msg:'You have multiple retinoids. Using more than one retinoid at a time increases irritation without proportional benefit. Choose one and use it consistently.'},
    {test:function(i){var r=i.some(function(x){return known[x]&&known[x].group==='retinoid'&&x!=='adapalene'});return r&&i.indexOf('benzoyl peroxide')>=0},type:'irritation',msg:'Retinol, retinal or tretinoin + benzoyl peroxide: BP can break these retinoids down on contact. Apply at different times of day (BP in AM, retinoid in PM) or on alternate nights. Adapalene is the exception: it is stable with BP and sold combined with it.'},
    {test:function(i){var r=i.some(function(x){return known[x]&&known[x].group==='retinoid'});var a=i.some(function(x){return known[x]&&(known[x].group==='aha'||known[x].group==='bha')});return r&&a},type:'irritation',msg:'Retinoid + exfoliating acid (AHA/BHA): using both in the same step increases irritation significantly. Alternate nights rather than layering.'},
    {test:function(i){return i.filter(function(x){return known[x]&&known[x].ph==='low'}).length>1},type:'overlap',msg:'Multiple low-pH actives. Layering several acidic products (vitamin C, AHA, BHA) in the same step increases irritation and may reduce efficacy. Spread across AM/PM or alternate days.'},
    {test:function(i){var v=i.some(function(x){return known[x]&&known[x].group==='antioxidant'});return v&&i.indexOf('benzoyl peroxide')>=0},type:'overlap',msg:'Vitamin C + benzoyl peroxide: BP may oxidise vitamin C, reducing effectiveness. Apply at different times of day.'},
    {test:function(i){return i.filter(function(x){return known[x]&&known[x].irritation>=2}).length>=3},type:'irritation',msg:'Three or more moderate-to-high irritation actives. This increases barrier damage risk. Consider simplifying to 1-2 actives and building tolerance gradually.'},
    {test:function(i){return i.length>=8},type:'tip',msg:'Complex stack detected. More products do not always mean better results. Consider whether each item serves a distinct purpose.'},
    {test:function(i){return i.filter(function(x){return known[x]&&known[x].group==='aha'}).length>1},type:'redundancy',msg:'Multiple AHAs. Using more than one (glycolic, lactic, mandelic) is usually unnecessary. Pick the one that suits your sensitivity level.'},
    {test:function(i){return i.indexOf('hydroquinone')>=0&&i.some(function(x){return known[x]&&known[x].group==='antioxidant'})},type:'tip',msg:'Hydroquinone + vitamin C: no known problem. Vitamin C is often added to hydroquinone creams to keep them stable. Both are brighteners, so keep the rest of your routine simple and use sunscreen daily.'},
    {test:function(i){return i.indexOf('copper peptides')>=0&&i.some(function(x){return known[x]&&known[x].group==='antioxidant'})},type:'overlap',msg:'Copper peptides + vitamin C: Copper ions can accelerate oxidation of L-ascorbic acid. Separate application times (vitamin C AM, copper peptides PM).'},
    {test:function(i){return i.filter(function(x){return known[x]&&known[x].group==='brightening'}).length>=3},type:'redundancy',msg:'Three or more brightening agents. Pigmentation responds best to 1-2 well-chosen actives with sunscreen, not a stack of brightening ingredients.'},
    {test:function(i){var noSPF=!i.some(function(x){return known[x]&&known[x].group==='spf'});var ps=i.some(function(x){return known[x]&&(known[x].group==='retinoid'||known[x].group==='aha')});return noSPF&&ps},type:'irritation',msg:'Photosensitising actives (retinoid or AHA) without sunscreen. Daily SPF 30+ is essential with these ingredients.'},
    {test:function(i){return has(i,'supp-biotin')},type:'warning',msg:'Biotin: high doses (common in hair, skin and nail products) can make some blood tests read falsely high or low, including thyroid tests and troponin, a heart attack test. Tell your doctor and the lab before any blood test. Deficiency is rare, and there is no good evidence biotin helps skin or hair in healthy people.'},
    {test:function(i){return has(i,'supp-gsh')},type:'warning',msg:'Glutathione: oral trials show only small, temporary lightening, and reviews call the evidence inconclusive. Avoid glutathione injections and drips: there is no good evidence they work and no long-term safety data. Daily sunscreen matters more for dark spots.'},
    {test:function(i){return has(i,'supp-ple')&&!has(i,'spf')},type:'warning',msg:'Polypodium leucotomos is not a sunscreen substitute. In studies it reduced sunburn redness, but far less than sunscreen does. Add a broad-spectrum SPF 30+ sunscreen.'},
    {test:function(i){return has(i,'supp-ple')&&has(i,'spf')},type:'synergy',msg:'Polypodium leucotomos + sunscreen: sunscreen blocks UV at the surface; the fern extract may reduce some of the damage from UV that gets through. Keep sunscreen as the main protection.'},
    {test:function(i){return has(i,'supp-ha')&&has(i,'humectant')},type:'tip',msg:'Oral + topical hyaluronic acid: no interaction. The serum hydrates the surface; capsules (120 mg a day in trials) gave modest gains in skin moisture over 6 to 12 weeks.'},
    /* Supplement-supplement */
    {test:function(i){var z=i.some(function(x){return known[x]&&known[x].group==='supp-zinc'});var ir=i.some(function(x){return known[x]&&known[x].group==='supp-iron'});return z&&ir},type:'overlap',msg:'Zinc + iron taken together compete for absorption. Separate doses by at least 2 hours.'},
    {test:function(i){var z=i.some(function(x){return known[x]&&known[x].group==='supp-zinc'});var c=i.some(function(x){return known[x]&&known[x].group==='supp-calcium'});return z&&c},type:'overlap',msg:'Zinc + calcium: large calcium doses may reduce zinc absorption a little. Taking them at different times of day is an easy precaution.'},
    {test:function(i){return i.filter(function(x){return known[x]&&(known[x].group==='supp-nad'||known[x].group==='supp-b3')}).length>1},type:'redundancy',msg:'Multiple NAD+ precursors (nicotinamide, NR, NMN). These raise NAD+ through overlapping pathways. Plain nicotinamide has the strongest direct skin evidence and is cheapest. Choose one.'},
    {test:function(i){var z=i.some(function(x){return known[x]&&known[x].group==='supp-zinc'});var m=i.some(function(x){return known[x]&&known[x].group==='supp-mag'});return z&&m},type:'tip',msg:'Zinc + magnesium: only very high zinc doses (around 140 mg a day) have been shown to reduce magnesium absorption. At normal doses no separation is needed; keep zinc within the upper limit from all sources (25 mg a day in Europe, 40 mg in the US).'},
    /* Oral-topical integration (DermaProtocol differentiator) */
    {test:function(i){var oc=i.some(function(x){return known[x]&&known[x].group==='supp-vitc'});var tc=i.some(function(x){return known[x]&&known[x].group==='antioxidant'});return oc&&tc},type:'tip',msg:'Oral + topical vitamin C: no interaction. Most people get enough vitamin C from food; extra tablets do not raise skin levels much once blood levels are saturated. Oral does not replace a topical vitamin C serum.'},
    {test:function(i){var col=i.some(function(x){return known[x]&&known[x].group==='supp-collagen'});var ret=i.some(function(x){return known[x]&&known[x].group==='retinoid'});return col&&ret},type:'tip',msg:'Oral collagen + topical retinoid: no known interaction. The topical retinoid has much stronger evidence for photoaged skin; independent trials of collagen supplements have not shown a clear benefit.'},
    {test:function(i){var col=i.some(function(x){return known[x]&&known[x].group==='supp-collagen'});var vc=!i.some(function(x){return known[x]&&(known[x].group==='supp-vitc'||known[x].group==='antioxidant')});return col&&vc},type:'tip',msg:'Collagen and vitamin C: your body needs vitamin C to make collagen, but most people get enough from fruit and vegetables. There is no evidence that adding a vitamin C supplement makes collagen work better.'},
    {test:function(i){var om=i.some(function(x){return known[x]&&known[x].group==='supp-omega3'});var cer=i.some(function(x){return known[x]&&known[x].group==='barrier'});return om&&cer},type:'tip',msg:'Omega-3 + topical ceramides: no interaction. Ceramide moisturisers have the evidence for dry or damaged skin barriers; omega-3 supplements have not been shown to repair the barrier.'},
    {test:function(i){var nb=i.some(function(x){return known[x]&&known[x].group==='supp-b3'});var nt=i.indexOf('niacinamide')>=0;return nb&&nt},type:'tip',msg:'Oral nicotinamide + topical niacinamide: these are the same vitamin used in different ways. Oral nicotinamide (500mg twice daily) is studied for skin-cancer prevention in high-risk people; topical niacinamide for blotchiness and dark spots. No study has tested whether using both adds anything.'},
    {test:function(i){var ax=i.some(function(x){return known[x]&&known[x].group==='supp-astax'});var vc=i.some(function(x){return known[x]&&known[x].group==='antioxidant'});var spf=i.some(function(x){return known[x]&&known[x].group==='spf'});return ax&&vc&&spf},type:'tip',msg:'Astaxanthin + topical vitamin C + sunscreen: sunscreen does the main work. Topical vitamin C adds some antioxidant protection; evidence that oral astaxanthin protects against UV is limited.'}
  ];

  var tags=[];var field=document.getElementById('checkerField');var tagsEl=document.getElementById('checkerTags');var results=document.getElementById('checkerResults');
  var suggestions=document.createElement('div');suggestions.className='checker-suggestions';suggestions.style.display='none';field.parentNode.appendChild(suggestions);

  function normalize(s){return s.toLowerCase().trim()}
  function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}

  function showSuggestions(val){
    if(!val||val.length<2){suggestions.style.display='none';return}
    var v=normalize(val);var matches=Object.keys(known).filter(function(k){return k.indexOf(v)>=0&&tags.indexOf(k)===-1}).slice(0,6);
    if(!matches.length){suggestions.style.display='none';return}
    suggestions.innerHTML='';
    matches.forEach(function(m){
      var div=document.createElement('div');div.className='checker-suggestion';
      var cat=known[m].category==='supplement'?'<span class="checker-suggestion__cat checker-suggestion__cat--supp">supplement</span>':(known[m].category==='medicine'?'<span class="checker-suggestion__cat">medicine / situation</span>':'<span class="checker-suggestion__cat">topical</span>');
      div.innerHTML=m+' '+cat;
      div.addEventListener('click',function(){if(tags.indexOf(m)===-1){tags.push(m);renderTags();runCheck()}field.value='';suggestions.style.display='none'});
      suggestions.appendChild(div);
    });
    suggestions.style.display='block';
  }

  field.addEventListener('input',function(){showSuggestions(field.value)});
  document.addEventListener('click',function(e){if(!field.contains(e.target)&&!suggestions.contains(e.target))suggestions.style.display='none'});

  function renderTags(){
    tagsEl.innerHTML='';
    tags.forEach(function(t,i){
      var el=document.createElement('span');var isSupp=known[t]&&known[t].category==='supplement';
      el.className='checker-tag'+(isSupp?' checker-tag--supp':'');
      el.innerHTML=esc(t)+' <button class="checker-tag__remove" data-idx="'+i+'" aria-label="Remove '+esc(t)+'">&times;</button>';
      tagsEl.appendChild(el);
    });
    tagsEl.querySelectorAll('.checker-tag__remove').forEach(function(btn){btn.addEventListener('click',function(){tags.splice(parseInt(btn.dataset.idx),1);renderTags();runCheck()})});
  }

  /* Pre-fill from ?add=a,b (used by the "Can I mix?" picker) */
  /* Also accepts site slugs (?add=vitamin-c,collagen-peptides) from the "Your next step" buttons on profile pages.
     Unknown names are kept as free-text tags, exactly as if typed. */
  var SLUG={'vitamin c oral':'vitamin c (oral)','hyaluronic acid oral':'oral hyaluronic acid'};
  function resolve(t){t=normalize(t).slice(0,40);if(!t||known[t])return t;var sp=t.replace(/-/g,' ').replace(/\s+/g,' ');if(known[sp])return sp;return SLUG[sp]||sp}
  setTimeout(function(){try{var q=new URLSearchParams(location.search).get('add');if(q){q.split(',').slice(0,8).map(resolve).forEach(function(t){if(t&&tags.indexOf(t)===-1)tags.push(t)});renderTags();runCheck();if(tags.length===1&&!results.innerHTML){results.innerHTML='<div class="checker-result checker-result--tip checker-prefill"><div class="checker-result__type">Next</div><div class="checker-result__text"><b>'+esc(tags[0])+'</b> is in. Now add the other products and supplements you use, and the checks will appear here.</div></div>';field.placeholder='Add what else you use, then press Enter...'}}}catch(e){}},0);

  function runCheck(){
    if(tags.length<1||(tags.length<2&&!tags.some(function(t){return known[normalize(t)]&&known[normalize(t)].category==='medicine'}))){results.innerHTML='';return}
    var normed=tags.map(normalize);var hits=[];
    rules.forEach(function(rule){if(rule.test(normed))hits.push(rule)});
    var unknown=normed.filter(function(x){return !known[x]});
    var unk=unknown.length?'<div class="checker-result checker-result--tip"><div class="checker-result__type">Not recognised</div><div class="checker-result__text">We don\'t have rules for: '+unknown.map(esc).join(', ')+'. They were not checked.</div></div>':'';
    if(!hits.length){results.innerHTML='<div class="checker-result checker-result--tip"><div class="checker-result__type">No known issues</div><div class="checker-result__text">None of our general rules flagged a problem. This does not guarantee safety: it doesn\'t check prescription medicines it doesn\'t recognise, your health conditions or product strengths.</div></div>'+unk;return}
    var groups={warning:[],synergy:[],irritation:[],overlap:[],redundancy:[],tip:[]};
    hits.forEach(function(h){if(groups[h.type])groups[h.type].push(h)});
    var h='';
    if(groups.warning.length){h+='<h3 style="margin:0 0 var(--sp-3);font-family:var(--font-display);font-size:1rem;color:var(--caution)">Check with a professional</h3>';groups.warning.forEach(function(hit){h+='<div class="checker-result checker-result--irritation" role="alert"><div class="checker-result__type">safety</div><div class="checker-result__text">'+hit.msg+'</div></div>'})}
    if(groups.synergy.length){h+='<h3 style="margin:0 0 var(--sp-3);font-family:var(--font-display);font-size:1rem;color:var(--green)">Complementary pairs (not necessarily tested together)</h3>';groups.synergy.forEach(function(hit){h+='<div class="checker-result checker-result--synergy"><div class="checker-result__type">synergy</div><div class="checker-result__text">'+hit.msg+'</div></div>'})}
    var warns=groups.irritation.concat(groups.overlap,groups.redundancy);
    if(warns.length){h+='<h3 style="margin:var(--sp-6) 0 var(--sp-3);font-family:var(--font-display);font-size:1rem;color:var(--amber)">Potential issues</h3>';warns.forEach(function(hit){var cls='checker-result--'+hit.type;h+='<div class="checker-result '+cls+'"><div class="checker-result__type">'+hit.type+'</div><div class="checker-result__text">'+hit.msg+'</div></div>'})}
    if(groups.tip.length){h+='<h3 style="margin:var(--sp-6) 0 var(--sp-3);font-family:var(--font-display);font-size:1rem;color:var(--text-muted)">Tips</h3>';groups.tip.forEach(function(hit){h+='<div class="checker-result checker-result--tip"><div class="checker-result__type">tip</div><div class="checker-result__text">'+hit.msg+'</div></div>'})}
    results.innerHTML=h+unk;
  }

  field.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===','){e.preventDefault();var val=field.value.trim().replace(/,$/,'');val=normalize(val);if(val&&tags.indexOf(val)===-1){tags.push(val);renderTags();runCheck()}field.value='';suggestions.style.display='none'}});
})();
