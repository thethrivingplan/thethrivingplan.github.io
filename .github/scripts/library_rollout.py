#!/usr/bin/env python3
"""TTP library rollout transformer (Dec 14, 2026).

Patches ONLY the explicit audited surfaces in a checkout of the live repo.
Every page's live content is preserved except: a prior TTP LIBRARY DOORS
block is replaced, and one marked v2 block is inserted before </body>
(my-library.html gets a small cleanup block instead of Add/Go). Old static
controls are removed at runtime by narrow DOM selectors, never by broad
regex over page content. Idempotent: a second run produces byte-identical
pages (sw.js is bumped only when at least one page changed).
Fails loudly and writes nothing if any expected surface is missing, has no
</body>, or the count does not close at 469.
Usage: library_rollout.py [--dry-run] [--root DIR] [--only a.html,b.html]
--only is for local representative testing; the repo workflow never uses it.
"""
import argparse, json, re, sys
from pathlib import Path

SURFACES = [
 "a-modern-day-brontosaurus.html",
 "agriculture-blueprint.html",
 "ai-and-the-world-s-jobs-the-data.html",
 "animal-husbandry-blueprint.html",
 "any-legal-case-the-record.html",
 "armor-blueprint.html",
 "auto-repair.html",
 "backgammon.html",
 "baseball.html",
 "basketball-the-shot.html",
 "bikes-blueprint.html",
 "blackjack.html",
 "block-party.html",
 "board-games.html",
 "bowling.html",
 "can-we-fix-this-the-loop-to-play-with.html",
 "card-games.html",
 "card-table.html",
 "cars-blueprint.html",
 "chart/index.html",
 "checkers.html",
 "chess.html",
 "city-builder.html",
 "code-breaker.html",
 "contracts.html",
 "cooking-game.html",
 "copyleft-vs-copyright.html",
 "copyleft.html",
 "craps.html",
 "create-your-own-story.html",
 "cribbage.html",
 "crosswords.html",
 "darryl-anka-the-man-who-channels-bashar.html",
 "dave-chappelle-the-criticism-broken-down.html",
 "detective.html",
 "dice-and-chance.html",
 "doctor-simulator.html",
 "dominoes.html",
 "don-t-jump.html",
 "dragons-everywhere.html",
 "driving-simulator.html",
 "dutch-bros-the-windmill.html",
 "economy.html",
 "education.html",
 "electricity-blueprint.html",
 "ember-iron.html",
 "entertainment.html",
 "escape-room.html",
 "event-planner.html",
 "everything.html",
 "eye-tests.html",
 "find-a-coupon.html",
 "first-sounds.html",
 "first-things.html",
 "five-dice.html",
 "flash-back.html",
 "fleet-battle.html",
 "flight-simulator.html",
 "football-the-throw.html",
 "for-veterans-the-record.html",
 "four-in-a-row.html",
 "freckle-map-game-zoom.html",
 "freckle-map-game.html",
 "fresh-record-debate.html",
 "games.html",
 "gin-rummy.html",
 "go-for-it.html",
 "golf.html",
 "health.html",
 "hear-it.html",
 "hearts.html",
 "helicopters-blueprint.html",
 "hidden-object.html",
 "hockey.html",
 "hot-dice.html",
 "how-we-got-here.html",
 "idle-game.html",
 "index.html",
 "invention-help-by-the-record.html",
 "jigsaw.html",
 "karaoke-studio.html",
 "keep-it.html",
 "last-card.html",
 "launch-page.html",
 "legal.html",
 "life-choices-game.html",
 "life-sustaining-blueprint.html",
 "life-the-game.html",
 "little-farm-rows.html",
 "lonsdaleite-the-three-modes.html",
 "mahjong.html",
 "make-your-own-fan-page.html",
 "mancala.html",
 "match-the-cards.html",
 "matching.html",
 "mining-blueprint.html",
 "mkultra-and-mind-control-the-record.html",
 "my-library.html",
 "natalie-kyriacou.html",
 "never-locked.html",
 "nuclear-fission-blueprint.html",
 "nuclear-fusion-blueprint.html",
 "number-place.html",
 "number-rings-sprint.html",
 "odd-one-out.html",
 "offense-blueprint.html",
 "officials-resigned-since-the-election.html",
 "on-the-air-cb-walkie-talkie.html",
 "page-creator-studio.html",
 "pages.html",
 "palm-reading.html",
 "paper-airplane.html",
 "pattern-games.html",
 "pitch-training.html",
 "pixel-run.html",
 "planes-blueprint.html",
 "poker.html",
 "pottery-blueprint.html",
 "pottery.html",
 "protection-blueprint.html",
 "psychic-training.html",
 "psychics-superhumans-record-check.html",
 "purple-halloween-string-lights-side-by-side.html",
 "quick-games.html",
 "read-the-room.html",
 "resume-builder.html",
 "reversi.html",
 "riddles.html",
 "ring-number-hunt.html",
 "rocketry-blueprint.html",
 "roulette.html",
 "rulers-test-abdullah.html",
 "rulers-test-abela.html",
 "rulers-test-abinader.html",
 "rulers-test-abiy.html",
 "rulers-test-adeang.html",
 "rulers-test-afwerki.html",
 "rulers-test-akhundzada.html",
 "rulers-test-al-alimi.html",
 "rulers-test-albanese.html",
 "rulers-test-ali.html",
 "rulers-test-aliyev.html",
 "rulers-test-anutin.html",
 "rulers-test-anwar.html",
 "rulers-test-aoun.html",
 "rulers-test-arevalo.html",
 "rulers-test-asfura.html",
 "rulers-test-azali.html",
 "rulers-test-babis.html",
 "rulers-test-barrasso.html",
 "rulers-test-beccari.html",
 "rulers-test-berdimuhamedow.html",
 "rulers-test-bessent.html",
 "rulers-test-bio.html",
 "rulers-test-biya.html",
 "rulers-test-blanche.html",
 "rulers-test-boakai.html",
 "rulers-test-boko.html",
 "rulers-test-bolkiah.html",
 "rulers-test-briceno.html",
 "rulers-test-browne.html",
 "rulers-test-bukele.html",
 "rulers-test-burhan.html",
 "rulers-test-carney.html",
 "rulers-test-chapo.html",
 "rulers-test-christodoulides.html",
 "rulers-test-christopher-luxon.html",
 "rulers-test-correia-e-silva.html",
 "rulers-test-davis.html",
 "rulers-test-dbeibah.html",
 "rulers-test-de-wever.html",
 "rulers-test-deby.html",
 "rulers-test-diaz-canel.html",
 "rulers-test-dissanayake.html",
 "rulers-test-doumbouya.html",
 "rulers-test-drew.html",
 "rulers-test-emmer.html",
 "rulers-test-erdogan.html",
 "rulers-test-espot.html",
 "rulers-test-fakafanua.html",
 "rulers-test-faye.html",
 "rulers-test-fernandez.html",
 "rulers-test-fico.html",
 "rulers-test-fils-aime.html",
 "rulers-test-frederiksen.html",
 "rulers-test-friday.html",
 "rulers-test-frieden.html",
 "rulers-test-frostadottir.html",
 "rulers-test-fujimori.html",
 "rulers-test-geerlings-simons.html",
 "rulers-test-ghazouani.html",
 "rulers-test-gnassingbe.html",
 "rulers-test-goita.html",
 "rulers-test-golob.html",
 "rulers-test-guelleh.html",
 "rulers-test-gusmao.html",
 "rulers-test-haas.html",
 "rulers-test-haitham.html",
 "rulers-test-hamad.html",
 "rulers-test-hegseth.html",
 "rulers-test-heine.html",
 "rulers-test-herminie.html",
 "rulers-test-hichilema.html",
 "rulers-test-holness.html",
 "rulers-test-horta.html",
 "rulers-test-hun-manet.html",
 "rulers-test-jansa.html",
 "rulers-test-japarov.html",
 "rulers-test-jeffries.html",
 "rulers-test-jetten.html",
 "rulers-test-johnson.html",
 "rulers-test-kagame.html",
 "rulers-test-kast.html",
 "rulers-test-kiir.html",
 "rulers-test-kim.html",
 "rulers-test-kristersson.html",
 "rulers-test-kristo.html",
 "rulers-test-kulbergs.html",
 "rulers-test-kurti.html",
 "rulers-test-lawrence-wong.html",
 "rulers-test-lee-jae-myung.html",
 "rulers-test-lourenco.html",
 "rulers-test-lukashenko.html",
 "rulers-test-lula.html",
 "rulers-test-maamau.html",
 "rulers-test-macron.html",
 "rulers-test-maduro.html",
 "rulers-test-magyar.html",
 "rulers-test-mahama.html",
 "rulers-test-marape.html",
 "rulers-test-marcos.html",
 "rulers-test-martin.html",
 "rulers-test-matekane.html",
 "rulers-test-mbs.html",
 "rulers-test-mbz.html",
 "rulers-test-meloni.html",
 "rulers-test-merz.html",
 "rulers-test-michal.html",
 "rulers-test-mickoski.html",
 "rulers-test-milei.html",
 "rulers-test-min-aung-hlaing.html",
 "rulers-test-mirmand.html",
 "rulers-test-mirziyoyev.html",
 "rulers-test-mishal.html",
 "rulers-test-mitchell.html",
 "rulers-test-mitsotakis.html",
 "rulers-test-mnangagwa.html",
 "rulers-test-modi.html",
 "rulers-test-mohammed-vi.html",
 "rulers-test-mohamud.html",
 "rulers-test-montenegro.html",
 "rulers-test-mottley.html",
 "rulers-test-mswati.html",
 "rulers-test-muizzu.html",
 "rulers-test-mulino.html",
 "rulers-test-mullin.html",
 "rulers-test-munteanu.html",
 "rulers-test-museveni.html",
 "rulers-test-mutharika.html",
 "rulers-test-nandi-ndaitwah.html",
 "rulers-test-napat.html",
 "rulers-test-ndayishimiye.html",
 "rulers-test-netanyahu.html",
 "rulers-test-noboa.html",
 "rulers-test-obiang.html",
 "rulers-test-oligui-nguema.html",
 "rulers-test-orban.html",
 "rulers-test-orpo.html",
 "rulers-test-orsi.html",
 "rulers-test-ortega.html",
 "rulers-test-ouattara.html",
 "rulers-test-pashinyan.html",
 "rulers-test-paz.html",
 "rulers-test-pena.html",
 "rulers-test-persad-bissessar.html",
 "rulers-test-petro.html",
 "rulers-test-pezeshkian.html",
 "rulers-test-pierre.html",
 "rulers-test-plenkovic.html",
 "rulers-test-prabowo.html",
 "rulers-test-putin.html",
 "rulers-test-rabuka.html",
 "rulers-test-rahmon.html",
 "rulers-test-rama.html",
 "rulers-test-ramaphosa.html",
 "rulers-test-ramgoolam.html",
 "rulers-test-ramos.html",
 "rulers-test-randrianirina.html",
 "rulers-test-roberts.html",
 "rulers-test-rubio.html",
 "rulers-test-ruginiene.html",
 "rulers-test-ruto.html",
 "rulers-test-saied.html",
 "rulers-test-samia.html",
 "rulers-test-sanchez.html",
 "rulers-test-sassou-nguesso.html",
 "rulers-test-scalise.html",
 "rulers-test-schmidt.html",
 "rulers-test-schumer.html",
 "rulers-test-shah.html",
 "rulers-test-sharaa.html",
 "rulers-test-shehbaz.html",
 "rulers-test-sheinbaum.html",
 "rulers-test-silina.html",
 "rulers-test-simina.html",
 "rulers-test-sinkevicius.html",
 "rulers-test-sisi.html",
 "rulers-test-skerrit.html",
 "rulers-test-spajic.html",
 "rulers-test-starmer.html",
 "rulers-test-stocker.html",
 "rulers-test-store.html",
 "rulers-test-takaichi.html",
 "rulers-test-talon.html",
 "rulers-test-tamim.html",
 "rulers-test-tarique-rahman.html",
 "rulers-test-tchiani.html",
 "rulers-test-tebboune.html",
 "rulers-test-teo.html",
 "rulers-test-thongloun.html",
 "rulers-test-thune.html",
 "rulers-test-ties-america.html",
 "rulers-test-tinubu.html",
 "rulers-test-to-lam.html",
 "rulers-test-tobgay.html",
 "rulers-test-tokayev.html",
 "rulers-test-touadera.html",
 "rulers-test-traore.html",
 "rulers-test-trump.html",
 "rulers-test-tshisekedi.html",
 "rulers-test-tusk.html",
 "rulers-test-uchral.html",
 "rulers-test-vance.html",
 "rulers-test-vucic.html",
 "rulers-test-wale.html",
 "rulers-test-warsh.html",
 "rulers-test-whipps.html",
 "rulers-test-xi.html",
 "rulers-test-zaidi.html",
 "rulers-test-zelenskyy.html",
 "scenario/index.html",
 "sentence-builder.html",
 "sewing-simulator.html",
 "simulator-games.html",
 "sleep-sounds.html",
 "slots.html",
 "soccer.html",
 "social.html",
 "solitaire.html",
 "sort-the-sky.html",
 "spirit-animal.html",
 "sports-games.html",
 "spot-the-rig.html",
 "spot-the-scam.html",
 "star-chart.html",
 "star-maker.html",
 "start-page.html",
 "stephen-miller-the-record.html",
 "story-games.html",
 "structures-blueprint.html",
 "style-studio.html",
 "submarines-blueprint.html",
 "surgery-simulator.html",
 "table/index.html",
 "tattoo-simulator.html",
 "technology.html",
 "ten-runs.html",
 "test-runs-the-results.html",
 "texas-senate-2026-the-record.html",
 "text-survival.html",
 "the-airbike-blueprint.html",
 "the-answer-board.html",
 "the-astrolabe-blueprint.html",
 "the-best-laptop-computer.html",
 "the-business-of-belief-side-by-side.html",
 "the-city-system.html",
 "the-code-forge.html",
 "the-code-how-this-ai-is-run.html",
 "the-cookbook.html",
 "the-darkest-goddesses-the-record.html",
 "the-decoder.html",
 "the-deepest-weve-ever-gone.html",
 "the-delve.html",
 "the-earth-system.html",
 "the-flow.html",
 "the-growing-season.html",
 "the-haven.html",
 "the-holiday-shopping-list.html",
 "the-honor-board.html",
 "the-hoverboard-blueprint.html",
 "the-hub-fed-machine-blueprint.html",
 "the-hub-the-three-and-the-four.html",
 "the-idea-door.html",
 "the-issue-game-your-ballot-2026.html",
 "the-ladder-studio.html",
 "the-layered-hold.html",
 "the-long-shore.html",
 "the-loop-drive-blueprint.html",
 "the-method-of-free-will.html",
 "the-mobile-bar-blueprint.html",
 "the-murder-mystery.html",
 "the-music-player.html",
 "the-nice-list-deep-dive.html",
 "the-no-money-switch.html",
 "the-p-vs-np-attempt.html",
 "the-rulers-test.html",
 "the-seven-maybes.html",
 "the-ship-blueprint.html",
 "the-skill-bench.html",
 "the-spark-kalpana-pot-s-whole-story.html",
 "the-spectrum-spectacles-blueprint.html",
 "the-spectrum-spectacles-simulation.html",
 "the-stereogram-both-ways.html",
 "the-studio.html",
 "the-super-engine-blueprint.html",
 "the-super-suit-blueprint.html",
 "the-survival-shelf.html",
 "the-tech-tree-blueprints.html",
 "the-tellings.html",
 "the-thing-blueprint.html",
 "the-thought-process.html",
 "the-three-body-test-yes-no-otherwise.html",
 "the-three-body-test.html",
 "the-thriving-plan.html",
 "the-trait-library.html",
 "the-trump-record-visual-map.html",
 "the-twelve-schemes.html",
 "the-ufo-blueprint.html",
 "the-universal-screw-blueprint.html",
 "the-uso-blueprint.html",
 "the-video-release-template.html",
 "the-weave-studio.html",
 "the-whole-thing.html",
 "the-zero-dimension-blueprint.html",
 "tile-slide.html",
 "time-management.html",
 "tournament-builder.html",
 "tower-defense.html",
 "trivia.html",
 "trump-and-minors-question-examined.html",
 "trump-in-the-epstein-files-the-count.html",
 "tycoon.html",
 "unicorns-do-not-exist.html",
 "universal-babble-board.html",
 "us-flights-grounded-november-13-2026.html",
 "videos/index.html",
 "war-games.html",
 "was-hitler-a-socialist.html",
 "wayfinder.html",
 "welding.html",
 "westward.html",
 "what-abortion-is.html",
 "what-are-we-missing.html",
 "what-happened.html",
 "what-would-prove-it-ufos-and-uap.html",
 "wheel-of-phrases.html",
 "wheel-of-words.html",
 "when-was-it.html",
 "which-party-votes-to-keep-prices-high-the-stats.html",
 "who-s-the-hub.html",
 "why-it-flows.html",
 "word-association.html",
 "word-games.html",
 "word-tiles.html",
 "word-whirl.html",
 "word-worlds.html",
 "work-board.html",
 "writing-blueprint.html",
 "your-details.html"
]
SPECIAL_SHELF = {"the-idea-door.html": "The Idea Door"}
START = "<!-- TTP LIBRARY DOORS v2 (Dec 14, 2026)"
OLD_START = "<!-- TTP LIBRARY DOORS (Dec 14, 2026)"

CSS = """
.ttp-libdoors{position:fixed;z-index:59;left:calc(.4rem + env(safe-area-inset-left));right:calc(.4rem + env(safe-area-inset-right));bottom:calc(.55rem + env(safe-area-inset-bottom));display:flex;gap:.3rem;flex-wrap:nowrap;justify-content:center;align-items:center}
.ttp-libdoors.ttp-lib-top{position:static;display:flex;gap:.3rem;flex-wrap:nowrap;justify-content:flex-start;align-items:center;margin:.5rem 0}
.ttp-bottom-row{left:calc(.4rem + env(safe-area-inset-left))!important;right:calc(.4rem + env(safe-area-inset-right))!important;display:flex!important;gap:.3rem!important;flex-wrap:nowrap!important;justify-content:center!important;align-items:center!important;transform:none!important;max-width:none!important}
.ttp-bottom-row.ttp-row-tight .ttp-lib-btn,.ttp-bottom-row.ttp-row-tight>a,.ttp-bottom-row.ttp-row-tight>button{font-size:min(.72rem,2.75vw);padding:.4rem .38rem}
.ttp-lib-btn,.ttp-bottom-row .ttp-sd-btn,.ttp-bottom-row .dockbtn,.ttp-bottom-row .ttp-dockbtn,.ttp-bottom-row>a,.ttp-bottom-row>button{font-family:inherit;font-size:min(.84rem,3.3vw);font-weight:600;cursor:pointer;text-decoration:none;white-space:nowrap;min-height:2.5rem;display:inline-flex;align-items:center;justify-content:center;padding:.48rem .55rem;border-radius:999px;border:2px solid var(--accent,#2f5fb3);background:var(--panel,#ffffff);color:var(--ink,#0a1120);box-shadow:0 6px 14px -4px rgba(2,4,16,.55);line-height:1.15}
.ttp-lib-btn[aria-pressed="true"]{border-color:#1d9e5f}
body.ttp-lib-pad{padding-bottom:4.75rem}
.ttp-topbar.ttp-lib-line{display:flex;gap:.3rem;flex-wrap:nowrap;align-items:center}
.ttp-topbar.ttp-lib-line>a:first-child{white-space:nowrap;font-size:min(.9rem,3.5vw)}
"""

JS = r"""
(function(){
var CFG=__CFG__,K="ttp-library-v1";
function rm(e){if(e&&e.parentNode)e.parentNode.removeChild(e)}
function all(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
/* Narrow cleanup of old controls (DOM only; page prose/templates untouched). */
all("#libadd,#addLib,#addLibBtn,a.libpill").forEach(rm);
all(".ttp-topbar a,.cornerdock a,.ttp-cornerdock a,.freebar a,.dock a").forEach(function(a){
  if(/(^|\/)my-library\.html([?#].*)?$/.test(a.getAttribute("href")||""))rm(a)});
if(CFG.page==="never-locked.html")all("#libPill,#libOverlay").forEach(rm);
if(CFG.page==="page-creator-studio.html")all("#myLibBtn,#libLayer").forEach(rm);
if(CFG.page==="the-idea-door.html"){var mb=document.getElementById("myLibBtn");
  if(mb)mb.textContent="\uD83C\uDFA8 Colors";
  var lh=document.querySelector("#libLayer h2");if(lh)lh.textContent="Colors";}
all("p.librow").forEach(function(p){if(!p.textContent.trim()&&!p.querySelector("button,a"))rm(p)});
if(CFG.library){
  /* The library itself: no Add/Go (Go to library here is nonsense).
     Back fix, Start, Share, colors stay exactly as they are. */
  document.body.innerHTML=document.body.innerHTML; return;}
var btn=document.getElementById("ttp-lib-add"),door=document.getElementById("ttp-lib-door"),
    wrap=document.getElementById("ttp-library-doors"),url=CFG.url;
function lib(){try{var l=JSON.parse(localStorage.getItem(K)||"[]");return Array.isArray(l)?l:[]}catch(e){return[]}}
function paint(){var has=lib().some(function(e){return e&&e.url===url});
  btn.textContent=has?"In library \u2713":"Add to library";
  btn.title=has?"Tap to remove from library":"Add to library";
  btn.setAttribute("aria-label",has?"In library \u2014 tap to remove":"Add to library");
  btn.setAttribute("aria-pressed",has?"true":"false")}
btn.addEventListener("click",function(ev){ev.preventDefault();ev.stopPropagation();var l=lib();
  if(l.some(function(e){return e&&e.url===url}))l=l.filter(function(e){return !(e&&e.url===url)});
  else l.push({title:CFG.title||(document.title||url).trim(),url:url,shelf:CFG.shelf,added:Date.now()});
  try{localStorage.setItem(K,JSON.stringify(l))}catch(e){}paint();});
door.addEventListener("click",function(){try{sessionStorage.setItem("ttp-library-return",location.href)}catch(e){}});
/* Compass / page-bar family: a fixed or sticky bottom dock would bury or be
   covered by bottom pills, so the library line lives in flow at the top. */
function compass(){ if(document.getElementById("compassBtn"))return true;
  return all(".lane,.dock,.dockbar,#dockbar,.compass-wrap").some(function(e){
    if(e.getAttribute("aria-label")==="Corner dock")return false;
    var s=getComputedStyle(e),r=e.getBoundingClientRect();
    return (s.position==="fixed"||s.position==="sticky")&&r.height>=48&&r.bottom>innerHeight-8&&r.width>innerWidth*.5;});}
if(compass()){
  var top=document.querySelector(".ttp-topbar");
  if(top){top.classList.add("ttp-lib-line");top.appendChild(btn);top.appendChild(door);rm(wrap);
    if(top.scrollWidth>top.clientWidth+1){ /* does not truly fit: own line under */
      var w=document.createElement("div");w.className="ttp-libdoors ttp-lib-top";w.id="ttp-library-doors";
      w.appendChild(btn);w.appendChild(door);top.parentNode.insertBefore(w,top.nextSibling);}}
  else{wrap.classList.add("ttp-lib-top");
    var host=document.querySelector("main")||document.body;host.insertBefore(wrap,host.firstChild);}
}else{
  var row=document.querySelector(".cornerdock")||document.querySelector(".ttp-cornerdock")||
          document.querySelector('.dock[aria-label="Corner dock"]')||document.querySelector(".ttp-sharedoor");
  if(row){row.classList.add("ttp-bottom-row");
    var first=null;for(var i=0;i<row.children.length;i++){if(/^(A|BUTTON)$/.test(row.children[i].tagName)){first=row.children[i];break}}
    row.insertBefore(btn,first);row.insertBefore(door,first);rm(wrap);
    if(row.scrollWidth>row.clientWidth+1)row.classList.add("ttp-row-tight");
    if(!row.classList.contains("cornerdock"))document.body.classList.add("ttp-lib-pad");}
  else document.body.classList.add("ttp-lib-pad");
  /* One-screen apps sized to the viewport: give the row its space instead
     of overlaying the game. */
  var app=document.getElementById("app");
  if(app&&app.getBoundingClientRect().height>=innerHeight-2)
    app.style.height="calc(100dvh - 3.7rem)";
}
paint();})();
"""

def strip_prior(s):
    for marker in (START, OLD_START):
        while marker in s:
            i = s.index(marker)
            j = s.find('id="ttp-library-doors-js"', i)
            if j < 0: raise ValueError("library block start without its script")
            k = s.find("</script>", j)
            if k < 0: raise ValueError("library script not closed")
            s = s[:i] + s[k+len("</script>"):].lstrip("\n")
    s = s.replace("<style>#addLib,#addLibBtn{display:none!important}</style>", "")
    return s

def metadata(page, s):
    title = shelf = url = None
    for m in re.finditer(r'window\.TTP_PAGE\s*=\s*(\{[^{}]*\})', s):
        try: d = json.loads(m.group(1))
        except Exception: continue
        if d.get("url"): title, url, shelf = d.get("title"), d["url"], d.get("shelf")
    if page == "my-library.html": title = url = shelf = None
    if not url:
        url = page[:-len("index.html")] if page.endswith("/index.html") else page
    if not shelf:
        shelf = SPECIAL_SHELF.get(page) or ("Blueprints" if page.endswith("-blueprint.html") else "Kept")
    return {"page": page, "url": url, "shelf": shelf, "title": title,
            "library": page == "my-library.html"}

def family(page, s):
    if page == "my-library.html": return "library-itself"
    if page in ("never-locked.html","page-creator-studio.html","the-idea-door.html"): return "broken-alternate"
    body = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    if 'id="compassBtn"' in body or re.search(r'class="dock[^"]*"[^>]*aria-label="(Page bar|Page dock|Compass[^"]*|House compass|Page compass|Bottom dock|Cookbook dock)"', body) or 'class="lane"' in body or 'class="dockbar"' in body:
        return "compass-top-line (predicted; runtime rect decides)"
    if re.search(r'class="[^"]*\bcornerdock\b', body): return "cornerdock-row"
    if 'class="ttp-cornerdock"' in body or 'aria-label="Corner dock"' in body: return "corner-dock-row"
    if 'class="ttp-sharedoor"' in body: return "start-share-row"
    return "standalone-bottom-row"

def block(cfg):
    depth = "../" if "/" in cfg["page"] else ""
    controls = "" if cfg["library"] else (
      '<div class="ttp-libdoors" id="ttp-library-doors">'
      '<button type="button" class="ttp-lib-btn" id="ttp-lib-add" aria-pressed="false">Add to library</button>'
      f'<a class="ttp-lib-btn" id="ttp-lib-door" href="{depth}my-library.html">Go to library</a></div>\n')
    js = JS.replace("__CFG__", json.dumps(cfg, ensure_ascii=False))
    if cfg["library"]:
        # prose label fix, runtime text nodes only
        js = js.replace('document.body.innerHTML=document.body.innerHTML; return;',
          'var w=document.createTreeWalker(document.body,4),n;while(n=w.nextNode())'
          'n.nodeValue=n.nodeValue.replace(/Add to my library/g,"Add to library");return;')
    return (START + ': Add to library + Go to library, one line. On-device only, ttp-library-v1. -->\n'
            '<style id="ttp-library-doors-css">' + CSS + '</style>\n' + controls +
            '<script id="ttp-library-doors-js">' + js + '</script>\n')

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--root", default="."); ap.add_argument("--only", default="")
    a = ap.parse_args(); root = Path(a.root)
    pages = a.only.split(",") if a.only else SURFACES
    if not a.only and len(SURFACES) != 469: sys.exit("FATAL: surface list is not 469")
    missing = [p for p in pages if not (root/p).is_file()]
    if missing: sys.exit("FATAL, nothing written. Missing expected surfaces: " + ", ".join(missing))
    out, counts = {}, {}
    for p in pages:
        s = (root/p).read_text(encoding="utf-8", errors="strict")
        clean = strip_prior(s)
        if "</body>" not in clean: sys.exit(f"FATAL, nothing written. No </body> in {p}")
        f = family(p, clean); counts[f] = counts.get(f, 0) + 1
        i = clean.rfind("</body>")
        out[p] = clean[:i] + block(metadata(p, clean)) + clean[i:]
    changed = [p for p in pages if out[p] != (root/p).read_text(encoding="utf-8")]
    print(f"surfaces={len(pages)} changed={len(changed)} unchanged={len(pages)-len(changed)}")
    for f in sorted(counts): print(f"  {f}: {counts[f]}")
    if a.dry_run: print("dry-run: nothing written"); return
    for p in changed: (root/p).write_text(out[p], encoding="utf-8")
    if changed and not a.only:
        sw = root/"sw.js"
        if not sw.is_file(): sys.exit("FATAL: sw.js missing after page writes")
        s = sw.read_text(encoding="utf-8")
        m = re.search(r"ttp-apps-v(\d+)", s)
        if not m: sys.exit("FATAL: no ttp-apps-vN cache name in sw.js")
        sw.write_text(s[:m.start()] + f"ttp-apps-v{int(m.group(1))+1}" + s[m.end():], encoding="utf-8")
        print(f"sw.js cache ttp-apps-v{m.group(1)} -> ttp-apps-v{int(m.group(1))+1}")
if __name__ == "__main__": main()
