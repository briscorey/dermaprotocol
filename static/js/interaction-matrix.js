/* DermaProtocol — Interaction Matrix */
(function(){
var ITEMS=[
{id:"retinol",name:"Retinol",t:"topical"},{id:"vitc_top",name:"Vit C (topical)",t:"topical"},
{id:"niacin_top",name:"Niacinamide",t:"topical"},{id:"aha",name:"AHAs",t:"topical"},
{id:"bha",name:"BHA (Salicylic)",t:"topical"},{id:"azelaic",name:"Azelaic Acid",t:"topical"},
{id:"benzoyl",name:"Benzoyl Peroxide",t:"topical"},{id:"ceramides",name:"Ceramides",t:"topical"},
{id:"hyaluronic",name:"Hyaluronic Acid",t:"topical"},{id:"spf",name:"Sunscreen",t:"topical"},
{id:"vitc_oral",name:"Vit C (oral)",t:"supplement"},{id:"vitd",name:"Vitamin D3",t:"supplement"},
{id:"omega3",name:"Omega-3",t:"supplement"},{id:"zinc_oral",name:"Zinc (oral)",t:"supplement"},
{id:"collagen",name:"Collagen",t:"supplement"},{id:"nicotinamide",name:"Nicotinamide",t:"supplement"},
{id:"selenium",name:"Selenium",t:"supplement"},{id:"astaxanthin",name:"Astaxanthin",t:"supplement"},
{id:"magnesium",name:"Magnesium",t:"supplement"},{id:"probiotics",name:"Probiotics",t:"supplement"}
];
var IX={
"retinol|vitc_top":{type:"caution",title:"Use at different times",desc:"Both effective but irritating together. Vitamin C AM, retinol PM."},
"retinol|aha":{type:"conflict",title:"Avoid same night",desc:"Both speed up shedding. Together they raise the risk of irritation and barrier damage. Alternate nights."},
"retinol|bha":{type:"caution",title:"Alternate or buffer",desc:"BHA gentler than AHAs with retinol but still increases irritation."},
"retinol|azelaic":{type:"synergy",title:"Complementary actives",desc:"A sensible pairing for acne and dark marks, as they work in different ways. Both can sting, so start one at a time."},
"retinol|benzoyl":{type:"conflict",title:"BP can break down retinoids",desc:"Benzoyl peroxide breaks down tretinoin on contact, and probably retinol too (adapalene is stable). Use at different times of day."},
"retinol|ceramides":{type:"synergy",title:"Essential pairing",desc:"Ceramide moisturiser after retinol supports barrier and reduces irritation."},
"retinol|hyaluronic":{type:"synergy",title:"Hydration support",desc:"HA before retinol buffers dryness. Apply HA to damp skin first."},
"retinol|spf":{type:"synergy",title:"Mandatory pairing",desc:"Retinoids can make skin more sensitive to the sun. Use SPF 30+ every morning."},
"retinol|vitc_oral":{type:"synergy",title:"Inside-out collagen",desc:"Retinol raises collagen production in the skin; vitamin C is needed to make collagen. Most diets already supply enough vitamin C."},
"retinol|collagen":{type:"neutral",title:"Complementary",desc:"Different routes: retinol raises collagen production in the skin; oral collagen peptides have modest trial evidence for elasticity and hydration. Not tested together."},
"retinol|nicotinamide":{type:"neutral",title:"NAD+ and repair",desc:"No known conflict. Oral nicotinamide may help skin repair UV damage to DNA; retinol works on cell turnover and collagen."},
"retinol|niacin_top":{type:"synergy",title:"Works well together",desc:"Generally well tolerated together. Niacinamide supports the barrier and may make retinol easier to tolerate."},
"vitc_top|aha":{type:"caution",title:"pH sensitivity",desc:"Both need low pH. Layer can irritate. Use at different times."},
"vitc_top|azelaic":{type:"synergy",title:"Complementary brighteners",desc:"Both slow pigment production, by different routes. A reasonable pairing for dark marks; both can sting, so add one at a time."},
"vitc_top|benzoyl":{type:"conflict",title:"Oxidation risk",desc:"BP oxidises L-ascorbic acid. Vitamin C AM, BP PM."},
"vitc_top|spf":{type:"synergy",title:"Photoprotection boost",desc:"A well-studied AM pairing. Vitamin C may mop up some free radicals that get past sunscreen."},
"vitc_top|vitc_oral":{type:"synergy",title:"Different mechanisms",desc:"A low-pH serum raises vitamin C in the skin you apply it to far more than tablets can; food or tablets cover the whole body's needs. One does not replace the other."},
"vitc_top|niacin_top":{type:"synergy",title:"Safe to combine",desc:"The old warning that they cancel each other out doesn't apply to modern products. Fine to use together."},
"niacin_top|aha":{type:"synergy",title:"Buffering effect",desc:"No conflict, and niacinamide may make an AHA easier to tolerate. Use the AHA first, then niacinamide."},
"niacin_top|nicotinamide":{type:"neutral",title:"Same molecule",desc:"Both are vitamin B3, used two ways: on the skin for blotchiness and dark spots, by mouth (studied for skin-cancer prevention in high-risk people). No known problem using both; no study has tested whether it adds anything."},
"aha|bha":{type:"caution",title:"Double exfoliation",desc:"Both exfoliate differently. Choose one per session or alternate."},
"aha|azelaic":{type:"caution",title:"Irritation stacking",desc:"Both acids. Use on alternate nights."},
"aha|spf":{type:"synergy",title:"SPF mandatory",desc:"AHAs can make skin burn more easily. Use SPF 30+ every day."},
"bha|azelaic":{type:"synergy",title:"Acne combination",desc:"Salicylic acid helps unclog pores; azelaic acid reduces acne bacteria and inflammation. A reasonable pairing; both can sting."},
"benzoyl|zinc_oral":{type:"neutral",title:"Different routes",desc:"Benzoyl peroxide kills C. acnes on the skin; oral zinc has limited evidence for inflamed spots (less than antibiotics). Not tested together."},
"benzoyl|azelaic":{type:"neutral",title:"Same routine is fine",desc:"Both are recommended acne treatments and can go in the same routine, often one in the morning and one at night. Together they can be drying: if your skin gets irritated, use them on different days."},
"ceramides|omega3":{type:"neutral",title:"Inside-out barrier",desc:"No conflict. Ceramide creams top up barrier fats directly; evidence that omega-3 supplements help dry skin is limited."},
"ceramides|hyaluronic":{type:"synergy",title:"Good layering",desc:"HA draws water in; a ceramide moisturiser on top helps keep it there. A sensible hydration routine."},
"spf|vitd":{type:"neutral",title:"No conflict",desc:"Sunscreen blocks vitamin D production in the lab, but real-life use hasn't been shown to cause deficiency. Take vitamin D if you get little sun or have tested low."},
"spf|astaxanthin":{type:"synergy",title:"Internal photoprotection",desc:"Small trials suggest astaxanthin may give a little protection from within. It doesn't replace SPF."},
"spf|nicotinamide":{type:"synergy",title:"DNA repair support",desc:"Sunscreen blocks UV; nicotinamide may help repair some of the damage from UV that gets through. In the ONTRAC trial, people who had already had skin cancers had 23% fewer new non-melanoma skin cancers."},
"vitc_oral|collagen":{type:"synergy",title:"Collagen synthesis",desc:"Vitamin C is needed to make collagen. Most diets supply enough, and there's no evidence they need to be taken at the same time."},
"vitc_oral|zinc_oral":{type:"neutral",title:"No conflict",desc:"Studies in people found that vitamin C, even at 1 to 2 g, does not change zinc absorption. Take them whenever suits you."},
"vitd|magnesium":{type:"synergy",title:"Activation support",desc:"The enzymes that activate vitamin D need magnesium, so a magnesium deficiency may blunt its effect. With an adequate diet there's no need to add magnesium for this."},
"zinc_oral|omega3":{type:"neutral",title:"Anti-inflammatory stack",desc:"No conflict. Both have limited evidence for acne, possibly through effects on inflammation."},
"zinc_oral|magnesium":{type:"neutral",title:"No need to separate",desc:"Only very high zinc doses (around 140 mg a day) have been shown to reduce magnesium absorption. At usual supplement doses they can be taken together."},
"zinc_oral|selenium":{type:"neutral",title:"No direct interaction",desc:"No direct interaction between zinc and selenium. The thing to watch is copper: high zinc over months can lower copper, so stay within the zinc upper limit (25 mg a day in Europe, 40 mg in the US) unless a doctor advises more."},
"collagen|omega3":{type:"neutral",title:"Structural support",desc:"No conflict. Collagen peptides have modest evidence for elasticity and hydration; omega-3's skin evidence is limited."},
"probiotics|omega3":{type:"neutral",title:"Gut-skin axis",desc:"No conflict. Both are studied for the gut-skin link, but evidence for skin benefits is limited."},
"astaxanthin|vitc_oral":{type:"neutral",title:"Antioxidant network",desc:"No conflict. One is fat-soluble and one water-soluble antioxidant; skin benefits of either by mouth are modest or unproven."},
"astaxanthin|omega3":{type:"neutral",title:"Lipid protection",desc:"No conflict. In lab tests astaxanthin helps protect omega-3 oils from oxidation; whether that matters in the body is unknown."},
"nicotinamide|zinc_oral":{type:"neutral",title:"Acne stack",desc:"No conflict, and no irritation on the skin. Evidence for either by mouth for acne is limited."},
"nicotinamide|vitc_oral":{type:"synergy",title:"Antioxidant + repair",desc:"Vitamin C for defence. Nicotinamide for NAD+ and DNA repair. Complementary."},
"retinol|omega3":{type:"neutral",title:"No conflict",desc:"No known interaction. There's no good evidence that omega-3 reduces retinol irritation."}
};
var TC={synergy:{c:"#3D7A52",bg:"rgba(61,122,82,0.12)",l:"Synergy",e:"✅"},caution:{c:"#A68A30",bg:"rgba(166,138,48,0.12)",l:"Caution",e:"⚠️"},conflict:{c:"#A84040",bg:"rgba(168,64,64,0.12)",l:"Conflict",e:"🚫"},neutral:{c:"#7A7D76",bg:"rgba(122,125,118,0.08)",l:"Neutral",e:"—"}};
var filter="all",root=document.getElementById("matrixApp");

function gi(a,b){return IX[a+"|"+b]||IX[b+"|"+a]||null}

function render(sel){
  var items=filter==="all"?ITEMS:ITEMS.filter(function(i){return i.t===filter});
  var h='<div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-bottom:12px">';
  Object.keys(TC).forEach(function(k){var c=TC[k];h+='<div style="display:flex;align-items:center;gap:4px"><div style="width:14px;height:14px;border-radius:3px;background:'+c.bg+';border:1.5px solid '+c.c+'"></div><span style="font-size:11px;color:var(--text-secondary)">'+c.l+'</span></div>'});
  h+='</div>';
  h+='<div style="display:flex;gap:6px;justify-content:center;margin-bottom:16px">';
  [["all","All"],["topical","Topicals"],["supplement","Supplements"]].forEach(function(f){
    h+='<button onclick="window._mxFilter(\''+f[0]+'\')" style="padding:5px 14px;font-size:11px;font-weight:600;border-radius:100px;border:1.5px solid '+(filter===f[0]?'var(--accent)':'var(--border-light)')+';background:'+(filter===f[0]?'var(--accent-wash)':'var(--bg-card)')+';color:'+(filter===f[0]?'var(--accent)':'var(--text-muted)')+';cursor:pointer;font-family:var(--font-body)">'+f[1]+'</button>';
  });
  h+='</div>';
  h+='<div style="overflow-x:auto"><table style="border-collapse:separate;border-spacing:2px;width:100%"><thead><tr><th style="width:100px"></th>';
  items.forEach(function(col){h+='<th style="font-size:8px;font-weight:600;color:'+(col.t==="supplement"?"var(--accent)":"var(--info)")+';padding:3px 1px;text-align:center;font-family:var(--font-mono);writing-mode:vertical-rl;text-orientation:mixed;height:80px;white-space:nowrap">'+col.name+'</th>'});
  h+='</tr></thead><tbody>';
  items.forEach(function(row){
    h+='<tr><td style="font-size:9px;font-weight:600;color:'+(row.t==="supplement"?"var(--accent)":"var(--info)")+';padding:3px 6px;text-align:right;font-family:var(--font-mono);white-space:nowrap">'+row.name+'</td>';
    items.forEach(function(col){
      if(row.id===col.id){h+='<td style="background:var(--bg-muted);border-radius:3px;width:26px;height:26px"></td>';return}
      var ix=gi(row.id,col.id);
      if(!ix){h+='<td style="background:var(--bg-hero);border-radius:3px;width:26px;height:26px"></td>';return}
      var tc=TC[ix.type];
      h+='<td onclick="window._mxClick(\''+row.id+'\',\''+col.id+'\')" style="background:'+tc.bg+';border-radius:3px;width:26px;height:26px;cursor:pointer;text-align:center;font-size:10px;border:1px solid '+tc.c+'33" title="'+row.name+' × '+col.name+'">'+tc.e+'</td>';
    });
    h+='</tr>';
  });
  h+='</tbody></table></div>';

  if(sel){
    var tc=TC[sel.type];
    h+='<div style="margin-top:20px;padding:20px;background:'+tc.bg+';border:1.5px solid '+tc.c+'40;border-radius:16px">';
    h+='<div style="display:flex;align-items:center;gap:8px;margin-bottom:8px"><span style="font-size:18px">'+tc.e+'</span><span style="font-size:10px;font-weight:700;color:'+tc.c+';font-family:var(--font-mono);letter-spacing:0.08em;text-transform:uppercase">'+tc.l+'</span></div>';
    h+='<h3 style="font-family:var(--font-display);font-size:18px;font-weight:500;margin-bottom:4px">'+sel.rn+' × '+sel.cn+'</h3>';
    h+='<h4 style="font-size:14px;font-weight:600;color:'+tc.c+';margin-bottom:8px">'+sel.title+'</h4>';
    h+='<p style="font-size:13px;color:var(--text-secondary);line-height:1.7">'+sel.desc+'</p>';
    h+='<button onclick="window._mxClose()" style="margin-top:12px;padding:6px 16px;background:transparent;border:1px solid '+tc.c+'40;border-radius:100px;font-size:11px;font-weight:600;cursor:pointer;color:var(--text-muted);font-family:var(--font-body)">Close</button></div>';
  }
  root.innerHTML=h;
}

var currentSel=null;
window._mxFilter=function(f){filter=f;render(currentSel)};
window._mxClick=function(a,b){
  var ix=gi(a,b);if(!ix)return;
  var rn=ITEMS.find(function(i){return i.id===a}).name;
  var cn=ITEMS.find(function(i){return i.id===b}).name;
  currentSel={type:ix.type,title:ix.title,desc:ix.desc,rn:rn,cn:cn};
  render(currentSel);
};
window._mxClose=function(){currentSel=null;render(null)};
/* ?add=retinol,vitamin-c (item ids or site slugs): two known items open their cell; one lists everything it meets in the grid */
var SL={"vitamin-c":"vitc_top",niacinamide:"niacin_top","glycolic-acid":"aha","lactic-acid":"aha","mandelic-acid":"aha","salicylic-acid":"bha","azelaic-acid":"azelaic","benzoyl-peroxide":"benzoyl","hyaluronic-acid":"hyaluronic",sunscreen:"spf","vitamin-c-oral":"vitc_oral","vitamin-d":"vitd","omega-3":"omega3",zinc:"zinc_oral","collagen-peptides":"collagen"};
function byId(id){return ITEMS.filter(function(i){return i.id===id})[0]}
function pre(){var q;try{q=new URLSearchParams(location.search).get("add")}catch(e){}if(!q)return null;
  var ids=[];q.toLowerCase().split(",").slice(0,4).forEach(function(k){k=k.trim();var id=byId(k)?k:SL[k];if(id&&ids.indexOf(id)<0)ids.push(id)});
  if(ids.length>=2&&gi(ids[0],ids[1])){window._mxClick(ids[0],ids[1]);return true}
  if(!ids.length)return null;
  var it=byId(ids[0]),rows=ITEMS.filter(function(o){return o.id!==it.id&&gi(it.id,o.id)});if(!rows.length)return null;
  var order={conflict:0,caution:1,synergy:2,neutral:3};rows.sort(function(a,b){return order[gi(it.id,a.id).type]-order[gi(it.id,b.id).type]});
  render(null);var box=document.createElement("div");box.className="mx-focus";box.style.cssText="margin-top:20px;padding:18px 20px;border:1.5px solid var(--border-light);border-radius:16px;background:var(--bg-card)";
  box.innerHTML='<h3 style="font-family:var(--font-display);font-size:18px;font-weight:500;margin:0 0 10px">'+it.name+' with…</h3><ul style="list-style:none;margin:0;padding:0">'+rows.map(function(o){var ix=gi(it.id,o.id),tc=TC[ix.type];return '<li style="padding:8px 0;border-top:1px solid var(--border-light)"><button type="button" onclick="window._mxClick(\''+it.id+'\',\''+o.id+'\')" style="background:none;border:0;padding:0;margin:0;text-align:left;font:inherit;color:inherit;cursor:pointer;display:block;width:100%"><span style="font-size:10px;font-weight:700;color:'+tc.c+';font-family:var(--font-mono);text-transform:uppercase;letter-spacing:.06em">'+tc.l+'</span> <b style="font-size:14px">'+o.name+'</b><span style="display:block;font-size:13px;color:var(--text-secondary)">'+ix.title+'</span></button></li>'}).join("")+'</ul>';
  root.appendChild(box);return true}
if(!pre())render(null);
})();
