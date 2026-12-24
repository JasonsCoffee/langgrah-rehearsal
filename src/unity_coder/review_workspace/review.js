"use strict";
const $ = id => document.getElementById(id);
const token = location.hash.slice(1);
history.replaceState(null, "", "/");
let view, timer, serial = 0;
const urls = new Set();
async function post(path, value) {
  const response = await fetch(path, {method:"POST", cache:"no-store",
    headers:{"Content-Type":"application/json","X-Review":token}, body:JSON.stringify(value)});
  if (!response.ok) throw Error("Refresh the session, permission and selected evidence.");
  return path === "/media" ? response.blob() : response.json();
}
function clearFrames() {
  for (const url of urls) URL.revokeObjectURL(url);
  urls.clear();
  for (const id of ["before","after"]) $(id).removeAttribute("src");
  $("metrics").textContent = "";
}
function stop() {
  if (timer) clearTimeout(timer.id);
  timer = null;
  $("play").textContent = "▶ Play";
}
function denied(error) {
  stop(); serial++; clearFrames(); view = null;
  $("work").hidden = true;
  $("error").textContent = error.message;
}
function choose(id, values, initial) {
  const selected = $(id).value || initial;
  $(id).replaceChildren(...values.map(([value, text])=>new Option(text, value)));
  if (values.some(([v])=>v===selected)) $(id).value = selected;
}
function list(id, contents, tag) {
  $(id).replaceChildren(...contents.map(text=>{
    const el=document.createElement(tag); el.textContent=text; return el;
  }));
}
async function frame() {
  if (!view) return;
  const epoch = ++serial;
  const i = Number($("time").value);
  const t = view.times[i];
  $("stamp").textContent = "Loading…";
  const group = ["asset","host","size","locale"].map(k=>$(k).value).join("/");
  const rows = ["left","right"].map(k=>view.revisions.find(r=>r.id===$(k).value));
  const pair = rows.map(r=>r.frames[group]?.[i]);
  for (const id of ["leftid","rightid"]) {
    $(id).textContent = "Loading…";
    $(id).title = "";
  }
  $("launch").disabled = rows[1].id!==view.candidate || !view.launch;
  for (const button of $("actions").children) button.disabled=rows[1].id!==view.candidate;
  if (!pair.every(f=>f && f.key && f.state && f.time===t) || !pair[0].camera || JSON.stringify(pair[0].camera)!==JSON.stringify(pair[1].camera) || pair[0].state!==pair[1].state) {
    clearFrames(); stop(); $("match").textContent="Unavailable · no aligned evidence"; return;
  }
  try {
    const data = await Promise.all(pair.map(f=>post("/media",{key:f.key})));
    if (epoch!==serial) return;
    clearFrames();
    data.forEach((blob,j)=>{
      const url=URL.createObjectURL(blob); urls.add(url); $(j?"after":"before").src=url;
    });
    $("stamp").textContent = t.toFixed(2)+" s";
    ["leftid","rightid"].forEach((id,j)=>{
      $(id).textContent = rows[j].id.slice(0,8)+" · "+(pair[j]?.digest.slice(0,8)||"missing");
      $(id).title = rows[j].id+" / "+(pair[j]?.digest||"");
    });
    $("match").textContent = $("size").value+" · "+pair[0].state+" · sampled";
    $("metrics").textContent = pair.map((f,j)=>rows[j].label+" · "+f.measure).join("    /    ");
  } catch(e) { if(epoch===serial) denied(e); }
}
function step(n) {
  $("time").value=(Number($("time").value)+n+view.times.length)%view.times.length;
  return frame();
}
async function effect(action, label) {
  if (!view || view.archive || !confirm(label+" · "+view.candidate.slice(0,12)+"?")) return;
  stop();
  $("launch").disabled=true;
  for(const button of $("actions").children) button.disabled=true;
  try {
    const answer=await post("/review",{action,stamp:view.stamp,note:$("note").value,operation:crypto.randomUUID()});
    $("note").value=""; $("notice").textContent=answer.message; await refresh();
  } catch(e) {denied(e);}
}
async function refresh() {
  stop();
  try {
    const old=view?.candidate;
    view=await post("/review",{action:"inspect"});
    $("error").textContent=""; $("work").hidden=false;
    $("title").textContent=view.title; $("state").textContent=view.state;
    const archived = Boolean(view.archive);
    for(const id of ["launch","decision-note","actions"]) $(id).hidden=archived;
    $("guide-label").textContent=archived?"RECORDED PLAYTEST":"PLAYTEST";
    $("run").textContent=(archived?view.archive+"  /  ":"")+view.run+"  /  "+view.candidate.slice(0,12);
    list("capacity",view.summary,"span");
    for(const id of ["asset","host","size","locale"]) choose(id,view[id].map(x=>[x,x]));
    const options=view.revisions.map(r=>[r.id,r.label]);
    if(old!==view.candidate) $("right").replaceChildren();
    choose("left",options,options[0][0]); choose("right",options,view.candidate);
    $("time").max=view.times.length-1;
    list("steps",view.steps,"li");
    for (const id of ["limitations","checks","pending"]) $(id).textContent=view[id];
    $("history").textContent=JSON.stringify({state:view.state, version:view.version, history:view.history,usage:view.usage,
      candidate:view.candidate,build:view.build,scope:view.scope,results:view.results},null,2);
    $("actions").replaceChildren(...Object.entries(view.actions).map(([key,label])=>{
      const b=document.createElement("button"); b.textContent=label; b.onclick=()=>effect(key,label);return b;
    }));
    await frame();
  } catch(e) {denied(e);}
}
$("refresh").onclick=refresh;
$("launch").onclick=()=>effect("launch","Launch pinned player");
for(const id of ["left","right","host","locale","size","asset","time"]) $(id).oninput=()=>{stop();frame();};
$("prev").onclick=()=>{stop();step(-1);};
$("next").onclick=()=>{stop();step(1);};
$("play").onclick=()=>{
  if(timer) return stop();
  $("play").textContent="Pause";
  // A slow archive check must finish before another step supersedes it.
  const playback = {};
  timer = playback;
  async function tick() {
    await step(1);
    if (timer === playback) {
      playback.id = setTimeout(tick, 250);
    }
  }
  playback.id = setTimeout(tick, 250);
};
$("native").onclick=()=>{
  $("native").textContent=$("work").classList.toggle("actual")?"Fit panes":"1:1 pixels";
};
addEventListener("pagehide",()=>{stop();clearFrames();});
setInterval(async()=>{
  if (!view) return;
  try {
    const check=await post("/review",{action:"current"});
    if (check.stamp!==view?.stamp) denied(Error("Review changed. Refresh before continuing."));
  } catch(e) {denied(e);}
},10000);
refresh();
