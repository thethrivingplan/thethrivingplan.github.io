#!/usr/bin/env python3
"""Region/space/world Daily Paper library row + contrast (staged Dec 16 2026, NOT published).

These 9 paper pages were never in the Dec 14 469-surface rollout. Audit of the
newest local copy of each: no ttp-library-doors-css, no contrast rule, exactly
one cornerdock (Start page + old my-library anchor), Share door present, no
compass/lane/dockbar, window.TTP_PAGE url matching the filename, shelf Current
Events. This fixer checks ALL 9 + sw.js first and reports every problem at
once, writing nothing on any unknown. A missing-v2 page is patched ONLY under
those strict guards, inserting the Dec 14 tested library_rollout.py CSS/JS
verbatim (same block the Dec 16 what-happened.html restoration used) plus the
Dec 16 contrast rule before </body>; its JS removes the old My Library anchor
and folds Add/Go into the cornerdock beside the existing Start/Share. News
content and navigation are byte-preserved outside the inserted block. A page
already carrying v2 gets only the contrast rule if absent. Idempotent; sw.js
validated before any write and bumped by one only if a page changed.

RECURRENCE WARNING: daily paper builds carry local copies forward. Publishing
this against the live repo alone can be overwritten by the next run that
changes a region page. At publish time also patch/sync the canonical local
copies (~/workspace/your_files/current-events/ + the newest hidden build copy)
and extend the paper cron guard to these pages. See REGION-PAPER.md."""
import argparse,json,re,sys
from pathlib import Path
SURFACES=['what-happened-world.html', 'what-happened-africa.html', 'what-happened-asia.html', 'what-happened-europe.html', 'what-happened-north-america.html', 'what-happened-south-america.html', 'what-happened-oceania.html', 'what-happened-middle-east.html', 'what-happened-in-space.html']
MARK="/* TTP button contrast fix Dec 16 2026 */"
RULE='/* TTP button contrast fix Dec 16 2026 */.ttp-lib-btn,.ttp-bottom-row>a,.ttp-bottom-row>button,.cornerdock>a,.cornerdock>button,#ttp-sd-start,#ttp-sd-share,.ttp-sd-btn,.ttp-sd-toast{background:#ffffff!important;color:#0a1120!important;-webkit-text-fill-color:#0a1120!important}\n'
# Dec 14 library_rollout.py CSS/JS, verbatim (via button_contrast_fix.py)
LIB_CSS='\n.ttp-libdoors{position:fixed;z-index:59;left:calc(.4rem + env(safe-area-inset-left));right:calc(.4rem + env(safe-area-inset-right));bottom:calc(.55rem + env(safe-area-inset-bottom));display:flex;gap:.3rem;flex-wrap:nowrap;justify-content:center;align-items:center}\n.ttp-libdoors.ttp-lib-top{position:static;display:flex;gap:.3rem;flex-wrap:nowrap;justify-content:flex-start;align-items:center;margin:.5rem 0}\n.ttp-bottom-row{left:calc(.4rem + env(safe-area-inset-left))!important;right:calc(.4rem + env(safe-area-inset-right))!important;display:flex!important;gap:.3rem!important;flex-wrap:nowrap!important;justify-content:center!important;align-items:center!important;transform:none!important;max-width:none!important}\n.ttp-bottom-row.ttp-row-tight .ttp-lib-btn,.ttp-bottom-row.ttp-row-tight>a,.ttp-bottom-row.ttp-row-tight>button{font-size:min(.72rem,2.75vw);padding:.4rem .38rem}\n.ttp-lib-btn,.ttp-bottom-row .ttp-sd-btn,.ttp-bottom-row .dockbtn,.ttp-bottom-row .ttp-dockbtn,.ttp-bottom-row>a,.ttp-bottom-row>button{font-family:inherit;font-size:min(.84rem,3.3vw);font-weight:600;cursor:pointer;text-decoration:none;white-space:nowrap;min-height:2.5rem;display:inline-flex;align-items:center;justify-content:center;padding:.48rem .55rem;border-radius:999px;border:2px solid var(--accent,#2f5fb3);background:var(--panel,#ffffff);color:var(--ink,#0a1120);box-shadow:0 6px 14px -4px rgba(2,4,16,.55);line-height:1.15}\n.ttp-lib-btn[aria-pressed="true"]{border-color:#1d9e5f}\nbody.ttp-lib-pad{padding-bottom:4.75rem}\n.ttp-topbar.ttp-lib-line{display:flex;gap:.3rem;flex-wrap:nowrap;align-items:center}\n.ttp-topbar.ttp-lib-line>a:first-child{white-space:nowrap;font-size:min(.9rem,3.5vw)}\n'
LIB_JS='\n(function(){\nvar CFG=__CFG__,K="ttp-library-v1";\nfunction rm(e){if(e&&e.parentNode)e.parentNode.removeChild(e)}\nfunction all(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}\n/* Narrow cleanup of old controls (DOM only; page prose/templates untouched). */\nall("#libadd,#addLib,#addLibBtn,a.libpill").forEach(rm);\nall(".ttp-topbar a,.cornerdock a,.ttp-cornerdock a,.freebar a,.dock a").forEach(function(a){\n  if(/(^|\\/)my-library\\.html([?#].*)?$/.test(a.getAttribute("href")||""))rm(a)});\nif(CFG.page==="never-locked.html")all("#libPill,#libOverlay").forEach(rm);\nif(CFG.page==="page-creator-studio.html")all("#myLibBtn,#libLayer").forEach(rm);\nif(CFG.page==="the-idea-door.html"){var mb=document.getElementById("myLibBtn");\n  if(mb)mb.textContent="\\uD83C\\uDFA8 Colors";\n  var lh=document.querySelector("#libLayer h2");if(lh)lh.textContent="Colors";}\nall("p.librow").forEach(function(p){if(!p.textContent.trim()&&!p.querySelector("button,a"))rm(p)});\nif(CFG.library){\n  /* The library itself: no Add/Go (Go to library here is nonsense).\n     Back fix, Start, Share, colors stay exactly as they are. */\n  document.body.innerHTML=document.body.innerHTML; return;}\nvar btn=document.getElementById("ttp-lib-add"),door=document.getElementById("ttp-lib-door"),\n    wrap=document.getElementById("ttp-library-doors"),url=CFG.url;\nfunction lib(){try{var l=JSON.parse(localStorage.getItem(K)||"[]");return Array.isArray(l)?l:[]}catch(e){return[]}}\nfunction paint(){var has=lib().some(function(e){return e&&e.url===url});\n  btn.textContent=has?"In library \\u2713":"Add to library";\n  btn.title=has?"Tap to remove from library":"Add to library";\n  btn.setAttribute("aria-label",has?"In library \\u2014 tap to remove":"Add to library");\n  btn.setAttribute("aria-pressed",has?"true":"false")}\nbtn.addEventListener("click",function(ev){ev.preventDefault();ev.stopPropagation();var l=lib();\n  if(l.some(function(e){return e&&e.url===url}))l=l.filter(function(e){return !(e&&e.url===url)});\n  else l.push({title:CFG.title||(document.title||url).trim(),url:url,shelf:CFG.shelf,added:Date.now()});\n  try{localStorage.setItem(K,JSON.stringify(l))}catch(e){}paint();});\ndoor.addEventListener("click",function(){try{sessionStorage.setItem("ttp-library-return",location.href)}catch(e){}});\n/* Compass / page-bar family: a fixed or sticky bottom dock would bury or be\n   covered by bottom pills, so the library line lives in flow at the top. */\nfunction compass(){ if(document.getElementById("compassBtn"))return true;\n  return all(".lane,.dock,.dockbar,#dockbar,.compass-wrap").some(function(e){\n    if(e.getAttribute("aria-label")==="Corner dock")return false;\n    var s=getComputedStyle(e),r=e.getBoundingClientRect();\n    return (s.position==="fixed"||s.position==="sticky")&&r.height>=48&&r.bottom>innerHeight-8&&r.width>innerWidth*.5;});}\nif(compass()){\n  var top=document.querySelector(".ttp-topbar");\n  if(top){top.classList.add("ttp-lib-line");top.appendChild(btn);top.appendChild(door);rm(wrap);\n    if(top.scrollWidth>top.clientWidth+1){ /* does not truly fit: own line under */\n      var w=document.createElement("div");w.className="ttp-libdoors ttp-lib-top";w.id="ttp-library-doors";\n      w.appendChild(btn);w.appendChild(door);top.parentNode.insertBefore(w,top.nextSibling);}}\n  else{wrap.classList.add("ttp-lib-top");\n    var host=document.querySelector("main")||document.body;host.insertBefore(wrap,host.firstChild);}\n}else{\n  var row=document.querySelector(".cornerdock")||document.querySelector(".ttp-cornerdock")||\n          document.querySelector(\'.dock[aria-label="Corner dock"]\')||document.querySelector(".ttp-sharedoor");\n  if(row){row.classList.add("ttp-bottom-row");\n    var first=null;for(var i=0;i<row.children.length;i++){if(/^(A|BUTTON)$/.test(row.children[i].tagName)){first=row.children[i];break}}\n    row.insertBefore(btn,first);row.insertBefore(door,first);rm(wrap);\n    if(row.scrollWidth>row.clientWidth+1)row.classList.add("ttp-row-tight");\n    if(!row.classList.contains("cornerdock"))document.body.classList.add("ttp-lib-pad");}\n  else document.body.classList.add("ttp-lib-pad");\n  /* One-screen apps sized to the viewport: give the row its space instead\n     of overlaying the game. */\n  var app=document.getElementById("app");\n  if(app&&app.getBoundingClientRect().height>=innerHeight-2)\n    app.style.height="calc(100dvh - 3.7rem)";\n}\npaint();})();\n'
def restore(p,s):
 body=re.sub(r"<!--.*?-->","",s,flags=re.S)
 checks=[
  ("v2 remnants present", not any(k in s for k in ("ttp-library-doors","ttp-lib-btn","TTP LIBRARY DOORS"))),
  ("not exactly one cornerdock", len(re.findall(r'class="[^"]*\bcornerdock\b',body))==1),
  ("no Share door", 'id="ttp-share-door-css"' in s and 'id="ttp-sd-share"' in s and 'id="ttp-share-door-js"' in s),
  ("compass present", "compassBtn" not in body and 'class="lane"' not in body and 'class="dockbar"' not in body),
  ("no </body>", "</body>" in s)]
 m=re.search(r'<div class="cornerdock">(.*?)</div>',body,re.S)
 checks.append(("cornerdock lacks Start+my-library anchors", bool(m) and re.search(r"Start( page)?</a>",m.group(1)) is not None and 'href="my-library.html"' in m.group(1)))
 cfg=None
 for mm in re.finditer(r'window\.TTP_PAGE\s*=\s*(\{[^{}]*\})',s):
  try: d=json.loads(mm.group(1))
  except Exception: continue
  if d.get("url")==p: cfg={"page":p,"url":d["url"],"shelf":d.get("shelf") or "Current Events","title":d.get("title"),"library":False}
 checks.append(("TTP_PAGE url does not match filename", cfg is not None))
 bad=[w for w,ok in checks if not ok]
 if bad: return None,"; ".join(bad)
 block=("<!-- TTP LIBRARY DOORS v2 (Dec 14, 2026): Add to library + Go to library, one line. On-device only, ttp-library-v1. -->\n"
  '<style id="ttp-library-doors-css">'+LIB_CSS+RULE+'</style>\n'
  '<div class="ttp-libdoors" id="ttp-library-doors">'
  '<button type="button" class="ttp-lib-btn" id="ttp-lib-add" aria-pressed="false">Add to library</button>'
  '<a class="ttp-lib-btn" id="ttp-lib-door" href="my-library.html">Go to library</a></div>\n'
  '<script id="ttp-library-doors-js">'+LIB_JS.replace("__CFG__",json.dumps(cfg,ensure_ascii=False))+'</script>\n')
 i=s.rfind("</body>"); return s[:i]+block+s[i:],None
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--dry-run",action="store_true");ap.add_argument("--root",default=".");ap.add_argument("--only",default="")
 a=ap.parse_args();root=Path(a.root);pages=a.only.split(",") if a.only else SURFACES
 problems=[];out={};orig={};restored=[]
 for p in pages:
  if p not in SURFACES: problems.append(f"NOT A REGION PAPER PAGE: {p}"); continue
  if not (root/p).is_file(): problems.append(f"MISSING SURFACE: {p}"); continue
  try: s=(root/p).read_text(encoding="utf-8",errors="strict")
  except Exception as e: problems.append(f"UNREADABLE {p}: {e}"); continue
  orig[p]=s; i=s.find('id="ttp-library-doors-css"')
  if i<0:
   fixed,why=restore(p,s)
   if fixed is None: problems.append(f"MISSING V2, restoration guards failed ({why}): {p}")
   else: out[p]=fixed; restored.append(p)
   continue
  j=s.find("</style>",i)
  if j<0: problems.append(f"V2 STYLE NOT CLOSED: {p}"); continue
  out[p]=s if MARK in s[i:j] else s[:j]+RULE+s[j:]
 sw_new=None
 if not a.only:
  sw=root/"sw.js"
  if not sw.is_file(): problems.append("MISSING: sw.js")
  else:
   sw_old=sw.read_text(encoding="utf-8");m=re.search(r"ttp-apps-v(\d+)",sw_old)
   if not m: problems.append("NO ttp-apps-vN in sw.js")
   else: sw_new=(sw_old[:m.start()]+f"ttp-apps-v{int(m.group(1))+1}"+sw_old[m.end():],m.group(1))
 print(f"checked={len(pages)} problems={len(problems)} restored={','.join(restored) or 'none'}")
 if problems:
  print("FATAL, nothing written. Complete problem list:")
  for x in problems: print("  "+x)
  sys.exit(1)
 changed=[p for p in pages if out[p]!=orig[p]]
 print(f"surfaces={len(pages)} changed={len(changed)} unchanged={len(pages)-len(changed)}")
 if a.dry_run: print("dry-run: nothing written"); return
 for p in changed: (root/p).write_text(out[p],encoding="utf-8")
 if changed and sw_new:
  (root/"sw.js").write_text(sw_new[0],encoding="utf-8")
  print(f"sw.js cache ttp-apps-v{sw_new[1]} -> ttp-apps-v{int(sw_new[1])+1}")
if __name__=="__main__": main()
