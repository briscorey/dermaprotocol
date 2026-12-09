/* DermaProtocol — Timeline Tracker */
(function(){
var TL={
retinol:{name:"Retinol (0.25–0.5%)",cat:"Retinoid",phases:[
{w:0,e:1,l:"Adjustment",d:"Possible mild dryness, flaking, tightness. Normal — your skin is adapting.",c:"#B86420",i:"🔄"},
{w:1,e:4,l:"Retinisation",d:"Peeling, sensitivity, possible purging. The hardest phase — it passes.",c:"#A84040",i:"⚡"},
{w:4,e:12,l:"Texture improvement",d:"Skin may begin to feel smoother.",c:"#A68A30",i:"✨"},
{w:12,e:24,l:"Visible results",d:"Fine lines may soften and tone may look more even.",c:"#3D7A52",i:"🎯"},
{w:24,e:52,l:"Longer-term benefits",d:"Fine wrinkles can keep improving: in one trial, 0.4% retinol for 24 weeks raised collagen production in older skin.",c:"#3D7A52",i:"💎"}
],ev:"Moderate (fine wrinkles and texture)",tip:"Don't increase frequency until retinisation passes. More is not better during adaptation."},

tretinoin:{name:"Tretinoin (Rx)",cat:"Retinoid",phases:[
{w:0,e:4,l:"Retinisation (intense)",d:"Peeling, redness, dryness. More intense than OTC retinol. Buffer with moisturiser.",c:"#A84040",i:"⚡"},
{w:4,e:8,l:"Adaptation",d:"Irritation subsides. Skin adjusts to new turnover rate.",c:"#B86420",i:"🔄"},
{w:8,e:16,l:"Texture + tone",d:"Smoother skin, reduced fine lines, improved pigmentation.",c:"#A68A30",i:"✨"},
{w:16,e:52,l:"Full remodelling",d:"Progressive collagen rebuilding. Peak results at 6-12 months.",c:"#3D7A52",i:"💎"}
],ev:"Strong (photoageing and acne)",tip:"Improvement can continue for many months of consistent use, so give it time."},

vitamin_c:{name:"Vitamin C Serum (L-AA)",cat:"Antioxidant",phases:[
{w:0,e:2,l:"Antioxidant on the skin",d:"It can mop up some UV free radicals from the day you start, but it is not a sunscreen.",c:"#3D7A52",i:"🛡️"},
{w:2,e:8,l:"Brightness boost",d:"Skin may look a little brighter.",c:"#A68A30",i:"✨"},
{w:8,e:16,l:"Pigmentation fading",d:"Dark spots and marks may lighten slowly with consistent morning use (limited evidence).",c:"#3D7A52",i:"🎯"},
{w:16,e:24,l:"Fine lines",d:"Small trials found skin a little smoother and less wrinkled after about 3 months or more.",c:"#3D7A52",i:"💎"}
],ev:"Moderate for fine lines; limited for dark spots",tip:"Store in cool, dark place. If serum turns brown/orange, it's oxidised — replace it."},

niacinamide:{name:"Niacinamide (4-5%)",cat:"Vitamin B3",phases:[
{w:0,e:2,l:"Barrier support begins",d:"Skin may feel more comfortable. In lab studies niacinamide raises ceramide production.",c:"#A68A30",i:"🛡️"},
{w:2,e:8,l:"Oil control + pores",d:"Some people see less oiliness and mild brightening.",c:"#3D7A52",i:"✨"},
{w:8,e:16,l:"Full benefits",d:"In a 12-week trial, 5% niacinamide improved fine lines, blotchiness and dark spots.",c:"#3D7A52",i:"🎯"}
],ev:"Moderate (ageing signs and dark spots)",tip:"One of the most well-tolerated actives. Can use AM and PM. Works with nearly everything."},

azelaic:{name:"Azelaic Acid (10-15%)",cat:"Multi-functional",phases:[
{w:0,e:4,l:"Anti-bacterial action",d:"Reducing C. acnes and calming inflammation. Mild tingling normal.",c:"#A68A30",i:"🔄"},
{w:4,e:12,l:"Acne + pigmentation",d:"Inflammatory lesions reduce. Post-acne marks start fading.",c:"#3D7A52",i:"✨"},
{w:12,e:24,l:"Sustained improvement",d:"Significant reduction in lesions and hyperpigmentation.",c:"#3D7A52",i:"🎯"}
],ev:"Strong for rosacea (15–20%); moderate for acne and dark marks",tip:"Prescription strengths (15% gel, 20% cream) are the best studied. Used for rosacea, and usually considered suitable in pregnancy."},

aha:{name:"AHAs (Glycolic/Lactic)",cat:"Exfoliant",phases:[
{w:0,e:2,l:"Surface exfoliation",d:"Dead cells shed faster. Smoother feel almost immediately.",c:"#A68A30",i:"⚡"},
{w:2,e:6,l:"Texture refinement",d:"Rough patches smooth. Skin reflects light more evenly — the 'glow'.",c:"#3D7A52",i:"✨"},
{w:6,e:12,l:"Pigmentation + tone",d:"Sun spots and dark marks may begin to fade.",c:"#3D7A52",i:"🎯"},
{w:12,e:24,l:"Longer-term",d:"Small studies suggest glycolic acid at an effective strength and pH may increase collagen; the evidence is limited.",c:"#3D7A52",i:"💎"}
],ev:"Moderate (texture and fine lines)",tip:"AHAs can make skin burn more easily, so use SPF daily. Start 2x/week and increase slowly."},

collagen_supp:{name:"Collagen Peptides (5-10g oral)",cat:"Supplement",phases:[
{w:0,e:4,l:"Absorption phase",d:"Small collagen fragments are absorbed into the blood. No visible change yet.",c:"#7A7D76",i:"🔄"},
{w:4,e:8,l:"Hydration improvement",d:"Some studies show measurable hydration increase at 4-8 weeks.",c:"#A68A30",i:"💧"},
{w:8,e:16,l:"Elasticity improvement",d:"Trials show modest gains in elasticity at 8-12 weeks.",c:"#3D7A52",i:"✨"},
{w:16,e:24,l:"Wrinkle reduction",d:"Some studies show measurable wrinkle depth reduction at 12-24 weeks.",c:"#3D7A52",i:"🎯"}
],ev:"Limited (hydration and elasticity)",tip:"Consistency over months matters. Your body needs vitamin C to make collagen, but a normal diet with fruit and vegetables usually covers it."},

omega3_supp:{name:"Omega-3 (1-2g EPA+DHA oral)",cat:"Supplement",phases:[
{w:0,e:4,l:"Membrane incorporation",d:"EPA and DHA build up in cell membranes over weeks. No visible change yet.",c:"#7A7D76",i:"🔄"},
{w:4,e:8,l:"Inflammation reduction",d:"Some people notice less redness or irritation; the evidence is limited.",c:"#A68A30",i:"✨"},
{w:8,e:16,l:"Barrier improvement",d:"Skin may feel less dry (small studies).",c:"#3D7A52",i:"🛡️"},
{w:16,e:24,l:"Judge it",d:"If you have noticed nothing by now, it is unlikely to help your skin.",c:"#3D7A52",i:"🎯"}
],ev:"Limited",tip:"Take with a fat-containing meal. Higher EPA ratio better for inflammatory conditions."},

zinc_supp:{name:"Zinc (30mg oral)",cat:"Supplement",phases:[
{w:0,e:4,l:"Zinc levels rising",d:"Zinc levels rise if they were low. No visible change yet.",c:"#A68A30",i:"🔄"},
{w:4,e:12,l:"Acne improvement",d:"In trials, inflamed spots fell modestly by 8-12 weeks, less than with antibiotics.",c:"#3D7A52",i:"🎯"}
],ev:"Limited (inflamed acne)",tip:"Take with food if it upsets your stomach. Long term, stay within the upper limit (25mg a day in Europe, 40mg in the US) unless a doctor advises more."},

spf:{name:"Daily Sunscreen (SPF 30+)",cat:"Photoprotection",phases:[
{w:0,e:1,l:"Immediate UV protection",d:"Protects from the moment it's on, if you use enough.",c:"#3D7A52",i:"🛡️"},
{w:4,e:12,l:"Pigmentation fading",d:"With less UV, existing dark spots may slowly fade as pigmented cells shed.",c:"#A68A30",i:"✨"},
{w:12,e:52,l:"Less ageing over years",d:"In a 4.5-year trial, daily users showed no detectable increase in skin ageing.",c:"#3D7A52",i:"💎"}
],ev:"Moderate (photoageing and some skin cancers; one large trial each)",tip:"Reapply about every 2 hours outdoors. It is the best-tested way to prevent sun-related ageing."}
};

var ITEMS=Object.keys(TL).map(function(id){return {id:id,name:TL[id].name,cat:TL[id].cat}});
var PAGE={retinol:"/ingredients/retinol/",tretinoin:"/ingredients/tretinoin/",vitamin_c:"/ingredients/vitamin-c/",niacinamide:"/ingredients/niacinamide/",azelaic:"/ingredients/azelaic-acid/",aha:"/ingredients/glycolic-acid/",collagen_supp:"/supplements/collagen-peptides/",omega3_supp:"/supplements/omega-3/",zinc_supp:"/supplements/zinc/",spf:"/ingredients/sunscreen/"};
var root=document.getElementById("timelineApp"),selId=null,startDate="",KEY="dp-timeline";
(function(){var q=new URLSearchParams(location.search),i=q.get("i")||q.get("add"),d=q.get("d"),sv=null;
  try{sv=JSON.parse(localStorage.getItem(KEY)||"null");}catch(e){}
  /* ?add= also takes a site slug (vitamin-c, zinc, glycolic-acid): map it through PAGE */
  if(i&&!TL[i]){i=String(i).toLowerCase().split(",")[0].trim();var m=null;Object.keys(PAGE).forEach(function(k){if(!m&&PAGE[k].split("/")[2]===i)m=k});if(!m&&TL[i.replace(/-/g,"_")])m=i.replace(/-/g,"_");i=m;}
  if(i&&TL[i]&&/^\d{4}-\d{2}-\d{2}$/.test(d||"")){selId=i;startDate=d;}
  else if(i&&TL[i]){selId=i;startDate=sv&&sv.i===i?sv.d||"":"";}
  else if(sv&&TL[sv.i]){selId=sv.i;startDate=sv.d||"";}})();
function save(){try{if(selId)localStorage.setItem(KEY,JSON.stringify({i:selId,d:startDate}));else localStorage.removeItem(KEY);}catch(e){}}
function shareUrl(){return location.origin+"/timeline-tracker/?i="+selId+"&d="+startDate;}
function ymd(dt){return dt.getFullYear()+String(dt.getMonth()+1).padStart(2,"0")+String(dt.getDate()).padStart(2,"0");}
function icsEsc(t){return String(t).replace(/\\/g,"\\\\").replace(/[,;]/g,function(c){return "\\"+c}).replace(/\n/g,"\\n");}
function phaseAt(tl,w){var r=tl.phases[0];tl.phases.forEach(function(p){if(w>=p.w)r=p});return r;}
function buildIcs(){
  var tl=TL[selId],start=new Date(startDate+"T12:00:00"),url=shareUrl(),now=new Date(),stamp=now.toISOString().replace(/[-:]/g,"").slice(0,15)+"Z";
  var L=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//DermaProtocol//Timeline Tracker//EN","CALSCALE:GREGORIAN","METHOD:PUBLISH"];
  [4,8,12].forEach(function(w){
    var d=new Date(start);d.setDate(d.getDate()+w*7);var e=new Date(d);e.setDate(e.getDate()+1);var p=phaseAt(tl,w);
    var desc="Week "+w+" of "+tl.name+".\nWhere you should be: "+p.l+". "+p.d+"\n\nTip: "+tl.tip+(w===12?"\n\nWeek 12 is a fair point to judge whether it is working. Not improving? Ask a pharmacist or doctor.":"")+"\n\nYour timeline: "+url;
    L.push("BEGIN:VEVENT","UID:dp-"+selId+"-"+startDate+"-w"+w+"@dermaprotocol.org","DTSTAMP:"+stamp,"DTSTART;VALUE=DATE:"+ymd(d),"DTEND;VALUE=DATE:"+ymd(e),
      "SUMMARY:"+icsEsc("Skin check-in: week "+w+" of "+tl.name),"DESCRIPTION:"+icsEsc(desc),"URL:"+url,
      "BEGIN:VALARM","ACTION:DISPLAY","DESCRIPTION:"+icsEsc("Skin check-in: week "+w),"TRIGGER:PT9H","END:VALARM","END:VEVENT");
  });
  L.push("END:VCALENDAR");
  function fold(l){var o="";while(l.length>70){o+=l.slice(0,70)+"\r\n ";l=l.slice(70);}return o+l;}
  var blob=new Blob([L.map(fold).join("\r\n")+"\r\n"],{type:"text/calendar;charset=utf-8"}),a=document.createElement("a");
  a.href=URL.createObjectURL(blob);a.download="skin-check-ins-"+selId.replace(/_/g,"-")+".ics";document.body.appendChild(a);a.click();
  setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},500);
  var m=document.getElementById("tlIcsMsg");if(m)m.textContent="Downloaded. Open the file to add 3 check-ins (weeks 4, 8 and 12) to your calendar.";
}
window._tlIcs=buildIcs;
window._tlCopy=function(){var u=shareUrl(),m=document.getElementById("tlIcsMsg");
  (navigator.clipboard?navigator.clipboard.writeText(u):Promise.reject()).then(function(){if(m)m.textContent="Link copied. Bookmark it to come back to this timeline.";},function(){if(m)m.textContent=u;});};

function fmt(d){return d.toLocaleDateString("en-GB",{day:"numeric",month:"short"})}

function renderSelect(){
  var h='<div style="margin-bottom:16px"><label style="font-size:12px;font-weight:600;color:var(--text-secondary);display:block;margin-bottom:6px">What did you start?</label>';
  h+='<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">';
  ITEMS.forEach(function(item){
    var a=selId===item.id;
    h+='<button onclick="window._tlSelect(\''+item.id+'\')" style="padding:10px 14px;text-align:left;background:'+(a?'var(--accent-wash)':'var(--bg-card)')+';border:1.5px solid '+(a?'var(--accent)':'var(--border-light)')+';border-radius:12px;cursor:pointer;font-family:var(--font-body)">';
    h+='<div style="font-size:13px;font-weight:600;color:'+(a?'var(--accent)':'var(--text)')+'">'+item.name+'</div>';
    h+='<div style="font-size:10px;color:var(--text-muted);font-family:var(--font-mono)">'+item.cat+'</div></button>';
  });
  h+='</div></div>';

  if(selId){
    h+='<div style="margin-bottom:24px"><label style="font-size:12px;font-weight:600;color:var(--text-secondary);display:block;margin-bottom:6px">When did you start?</label>';
    h+='<input type="date" id="tlDate" value="'+startDate+'" onchange="window._tlDate(this.value)" style="padding:10px 16px;border:1.5px solid var(--border-light);border-radius:12px;font-size:13px;font-family:var(--font-body);background:var(--bg-card);color:var(--text);outline:none;max-width:240px;width:100%"></div>';
  }

  if(selId&&startDate){
    var tl=TL[selId],start=new Date(startDate),now=new Date();
    h+='<div style="display:flex;align-items:center;gap:8px;margin-bottom:16px;padding:8px 14px;background:var(--accent-wash);border-radius:10px">';
    h+='<span style="font-size:10px;font-weight:700;color:var(--accent);font-family:var(--font-mono);letter-spacing:0.06em;text-transform:uppercase">Evidence: '+tl.ev+'</span></div>';

    h+='<div style="position:relative;padding-left:30px">';
    h+='<div style="position:absolute;left:13px;top:8px;bottom:8px;width:2px;background:var(--border-light)"></div>';

    tl.phases.forEach(function(p){
      var from=new Date(start);from.setDate(from.getDate()+p.w*7);
      var to=new Date(start);to.setDate(to.getDate()+p.e*7);
      var prog=Math.max(0,Math.min(1,(now-from)/(to-from)));
      var st=now<from?"upcoming":now>to?"complete":"active";
      var dotBg=st==="complete"?"var(--accent)":st==="active"?p.c:"var(--border-light)";

      h+='<div style="position:relative;margin-bottom:20px;padding-left:24px">';
      h+='<div style="position:absolute;left:-24px;top:4px;width:18px;height:18px;border-radius:50%;background:'+dotBg+';'+(st==="active"?'border:3px solid '+p.c+'40;':'')+';display:flex;align-items:center;justify-content:center">';
      if(st==="complete")h+='<span style="color:var(--bg);font-size:10px">✓</span>';
      h+='</div>';

      h+='<div style="padding:14px 18px;background:'+(st==="active"?p.c+'08':'var(--bg-card)')+';border:1.5px solid '+(st==="active"?p.c+'30':'var(--border-light)')+';border-radius:14px;opacity:'+(st==="upcoming"?'0.6':'1')+'">';
      h+='<div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:4px">';
      h+='<div style="display:flex;align-items:center;gap:6px"><span style="font-size:14px">'+p.i+'</span><span style="font-size:13px;font-weight:600;color:'+(st==="active"?p.c:'var(--text)')+'">'+p.l+'</span></div>';
      h+='<span style="font-size:10px;color:var(--text-muted);font-family:var(--font-mono)">'+(p.w===0?'Start':'Week '+p.w)+' → Week '+p.e+'</span></div>';

      h+='<div style="font-size:10px;color:'+(st==="complete"?'var(--accent)':'var(--text-light)')+';font-family:var(--font-mono);margin-bottom:6px">';
      h+=fmt(from)+' — '+fmt(to);
      if(st==="complete")h+=' ✓ Complete';
      if(st==="active")h+=' (You are here — '+Math.round(prog*100)+'% through)';
      h+='</div>';

      if(st==="active"){
        h+='<div style="height:4px;background:var(--border-light);border-radius:2px;margin-bottom:8px"><div style="height:100%;width:'+(prog*100)+'%;background:'+p.c+';border-radius:2px"></div></div>';
      }

      h+='<p style="font-size:12px;color:var(--text-secondary);line-height:1.6">'+p.d+'</p>';
      h+='</div></div>';
    });
    h+='</div>';

    h+='<div class="tl-remind"><h3 class="tl-remind__t">Don\'t give up at week 3</h3><p>Most people quit before results show. Add three check-ins to your calendar and we\'ll tell you what should be happening at weeks 4, 8 and 12.</p>';
    h+='<div class="tl-remind__btns"><button type="button" class="tl-btn tl-btn--main" onclick="window._tlIcs()">Add check-ins to my calendar</button><button type="button" class="tl-btn" onclick="window._tlCopy()">Copy link to this timeline</button>'+(PAGE[selId]?'<a class="tl-btn" href="'+PAGE[selId]+'">Read the evidence</a>':'')+'</div>';
    h+='<p class="tl-remind__msg" id="tlIcsMsg" aria-live="polite">Works with Google, Apple and Outlook calendars. Nothing is sent to us: the file is made in your browser.</p></div>';
    h+='<div style="padding:16px;background:var(--accent-wash);border:1.5px solid rgba(61,122,82,0.15);border-radius:14px;margin-top:8px;margin-bottom:16px">';
    h+='<h3 style="font-size:12px;font-weight:600;color:var(--accent);margin-bottom:4px">Key Insight</h3>';
    h+='<p style="font-size:12px;color:var(--text-secondary);line-height:1.6">'+tl.tip+'</p></div>';

    h+='<div style="text-align:center"><button onclick="window._tlReset()" style="padding:10px 28px;background:transparent;border:1.5px solid var(--border-light);border-radius:100px;font-size:13px;font-weight:600;cursor:pointer;color:var(--text-secondary);font-family:var(--font-body)">Track Something Else</button></div>';
  }
  root.innerHTML=h;
}

window._tlSelect=function(id){selId=id;save();renderSelect()};
window._tlDate=function(d){startDate=d;save();renderSelect()};
window._tlReset=function(){selId=null;startDate="";save();if(location.search)history.replaceState(null,"",location.pathname);renderSelect()};
renderSelect();
})();
