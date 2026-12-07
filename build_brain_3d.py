# -*- coding: utf-8 -*-
"""Build brain-3d.html: a 3D map of this second brain.

    python build_brain_3d.py

Every file in the brain is a dot. A line joins two files when one links to or
names the other. Rebuild after adding or changing files. The page needs no
internet connection and no libraries: the layout and the 3D drawing are written
out in the page itself.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
SKIP_DIRS = {".git", "__pycache__", "audio", "audio-clone", "voice-input"}
GROUPS = [
    ("wiki/wylth/", "Wylth (product)"),
    ("wiki/audience/", "Audience"),
    ("wiki/craft/", "Craft"),
    ("raw/", "Sources (raw)"),
    ("context/", "Context"),
    (".claude/skills/", "Skills"),
    ("outputs/reel/", "The reel"),
    ("outputs/", "Outputs"),
    ("assets/", "Outputs"),
]
ROOT_GROUP = "Router and index"


def all_files():
    out = []
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            rel = os.path.relpath(os.path.join(base, f), ROOT).replace("\\", "/")
            out.append(rel)
    return sorted(out)


def group_of(path):
    for prefix, name in GROUPS:
        if path.startswith(prefix):
            return name
    return ROOT_GROUP


def summaries():
    """One-line summaries, taken from the tables in master-index.md."""
    found = {}
    text = open(os.path.join(ROOT, "master-index.md"), encoding="utf-8").read()
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        paths = re.findall(r"\]\(([^)#\s]+)", cells[0]) + re.findall(r"`([^`]+)`", cells[0])
        for p in paths:
            found[p.strip()] = re.sub(r"\*\*|`", "", cells[1])
    return found


def main():
    files = all_files()
    known = set(files)
    by_name = {}
    for f in files:
        by_name.setdefault(os.path.basename(f), []).append(f)
    notes = summaries()

    # Nodes: every markdown file, plus any other file that a markdown file points at.
    nodes, links = {}, set()
    for f in files:
        if f.endswith(".md"):
            nodes[f] = True

    def resolve(src, target):
        target = target.split("#")[0].strip()
        if not target or target.startswith(("http:", "https:", "mailto:")):
            return None
        for cand in (os.path.normpath(os.path.join(os.path.dirname(src), target)), os.path.normpath(target)):
            cand = cand.replace("\\", "/")
            if cand in known:
                return cand
        hits = by_name.get(os.path.basename(target), [])
        return hits[0] if len(hits) == 1 else None

    for src in [f for f in files if f.endswith(".md")]:
        text = open(os.path.join(ROOT, src), encoding="utf-8").read()
        text = re.sub(r"(?s)```.*?```", "", text)
        targets = re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r"`([^`\n]+\.[A-Za-z0-9]{2,4})`", text)
        for t in targets:
            dst = resolve(src, t)
            if dst and dst != src:
                nodes[dst] = True
                links.add((src, dst))

    ids = sorted(nodes)
    index = {p: i for i, p in enumerate(ids)}
    degree = {p: 0 for p in ids}
    for a, b in links:
        degree[a] += 1
        degree[b] += 1
    data = {
        "nodes": [{
            "id": p,
            "label": ("skill: " + p.split("/")[-2]) if p.endswith("SKILL.md") else os.path.basename(p),
            "group": group_of(p),
            "note": notes.get(p) or notes.get(os.path.basename(p)) or "",
            "deg": degree[p],
        } for p in ids],
        "links": sorted([index[a], index[b]] for a, b in links),
        "groups": [ROOT_GROUP] + [name for _, name in GROUPS],
    }
    html = TEMPLATE.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    open(os.path.join(ROOT, "brain-3d.html"), "w", encoding="utf-8", newline="\n").write(html)
    print("brain-3d.html written: %d files, %d links" % (len(ids), len(links)))
    for g in data["groups"]:
        print("  %-18s %d" % (g, sum(1 for n in data["nodes"] if n["group"] == g)))


TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Second Brain in 3D</title>
<style>
  :root { --bg:#070b14; --panel:rgba(16,22,36,.92); --line:#263149; --text:#e9edf5; --dim:#93a0b8; --accent:#4cd9a0; }
  * { box-sizing:border-box; }
  html, body { margin:0; height:100%; background:var(--bg); color:var(--text); font:15px/1.45 "Segoe UI", system-ui, sans-serif; overflow:hidden; }
  canvas { position:fixed; inset:0; width:100%; height:100%; display:block; cursor:grab; touch-action:none; }
  canvas.dragging { cursor:grabbing; }
  .card { position:fixed; background:var(--panel); border:1px solid var(--line); border-radius:14px; backdrop-filter:blur(6px); }
  #head { top:16px; left:16px; padding:14px 16px; max-width:min(340px, calc(100vw - 32px)); }
  #head h1 { margin:0 0 2px; font-size:19px; }
  #head p { margin:0; color:var(--dim); font-size:13px; }
  #search { margin-top:10px; width:100%; padding:8px 10px; border-radius:9px; border:1px solid var(--line); background:#0c1220; color:var(--text); font:inherit; }
  #legend { margin-top:10px; display:flex; flex-wrap:wrap; gap:6px; }
  .chip { display:inline-flex; align-items:center; gap:6px; padding:4px 9px; border-radius:99px; border:1px solid var(--line); background:#0c1220; color:var(--text); font-size:12.5px; cursor:pointer; user-select:none; }
  .chip i { width:10px; height:10px; border-radius:50%; display:inline-block; }
  .chip.off { opacity:.35; }
  #tools { margin-top:10px; display:flex; gap:6px; flex-wrap:wrap; }
  button { font:inherit; font-size:12.5px; color:var(--text); background:#0c1220; border:1px solid var(--line); border-radius:9px; padding:6px 10px; cursor:pointer; }
  button:hover, .chip:hover { border-color:#4a5a7c; }
  #info { right:16px; top:16px; width:min(360px, calc(100vw - 32px)); padding:14px 16px; max-height:calc(100vh - 32px); overflow:auto; display:none; }
  #info h2 { margin:0 26px 2px 0; font-size:17px; word-break:break-word; }
  #info .path { color:var(--dim); font-size:12.5px; word-break:break-all; }
  #info .note { margin:10px 0 0; }
  #info h3 { margin:14px 0 6px; font-size:12px; letter-spacing:.06em; text-transform:uppercase; color:var(--dim); }
  #info ul { margin:0; padding:0; list-style:none; }
  #info li { padding:4px 0; border-top:1px solid #1a2336; cursor:pointer; font-size:13.5px; display:flex; gap:8px; align-items:center; }
  #info li:hover { color:var(--accent); }
  #info li i { width:9px; height:9px; border-radius:50%; flex:none; }
  #close { position:absolute; right:10px; top:10px; padding:2px 8px; }
  #hint { left:16px; bottom:16px; padding:8px 12px; color:var(--dim); font-size:12.5px; }
  @media (max-width:700px) { #info { top:auto; bottom:16px; max-height:46vh; } #hint { display:none; } }
</style>
</head>
<body>
<canvas id="c"></canvas>
<div id="head" class="card">
  <h1>Second Brain in 3D</h1>
  <p><span id="count"></span>. Each dot is a file. A line means one file points to the other.</p>
  <input id="search" type="search" placeholder="Find a file…" autocomplete="off">
  <div id="legend"></div>
  <div id="tools"><button id="labels">Show all names</button><button id="spin">Pause spin</button><button id="reset">Reset view</button></div>
</div>
<div id="info" class="card"><button id="close" aria-label="Close">×</button><div id="body"></div></div>
<div id="hint" class="card">Drag to turn · scroll to zoom · click a dot to open it</div>
<script>
const DATA = __DATA__;
const COLORS = {"Router and index":"#f4c95d","Wylth (product)":"#4cd9a0","Audience":"#ff8a5c","Craft":"#c792ea",
  "Sources (raw)":"#8fa3c4","Context":"#9aa7ff","Skills":"#ff5c7a","The reel":"#5cc8ff","Outputs":"#6fe3e1"};
const N = DATA.nodes, L = DATA.links;
N.forEach((n, i) => { n.i = i; n.out = []; n.inn = []; });
L.forEach(([a, b]) => { N[a].out.push(b); N[b].inn.push(a); });

// ---- layout: springs along links, every dot pushes every other away, all in 3D ----
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
N.forEach(n => { n.x = (rnd() - .5) * 400; n.y = (rnd() - .5) * 400; n.z = (rnd() - .5) * 400; n.vx = n.vy = n.vz = 0; });
function step(heat) {
  for (let i = 0; i < N.length; i++) for (let j = i + 1; j < N.length; j++) {
    const a = N[i], b = N[j]; let dx = a.x - b.x, dy = a.y - b.y, dz = a.z - b.z;
    let d2 = dx * dx + dy * dy + dz * dz + 1; const f = 5200 / d2, d = Math.sqrt(d2);
    dx = dx / d * f; dy = dy / d * f; dz = dz / d * f;
    a.vx += dx; a.vy += dy; a.vz += dz; b.vx -= dx; b.vy -= dy; b.vz -= dz;
  }
  for (const [s, t] of L) {
    const a = N[s], b = N[t]; const dx = b.x - a.x, dy = b.y - a.y, dz = b.z - a.z;
    const d = Math.sqrt(dx * dx + dy * dy + dz * dz) + .01;
    const rest = 95 + 5 * Math.min(a.deg, b.deg), f = (d - rest) * .012 / Math.sqrt(Math.max(1, Math.min(a.deg, b.deg) / 3));
    a.vx += dx / d * f * d * .1; a.vy += dy / d * f * d * .1; a.vz += dz / d * f * d * .1;
    b.vx -= dx / d * f * d * .1; b.vy -= dy / d * f * d * .1; b.vz -= dz / d * f * d * .1;
  }
  for (const n of N) {
    n.vx -= n.x * .004; n.vy -= n.y * .004; n.vz -= n.z * .004;
    const v = Math.sqrt(n.vx * n.vx + n.vy * n.vy + n.vz * n.vz), cap = 30 * heat;
    const k = v > cap ? cap / v : 1;
    n.x += n.vx * k; n.y += n.vy * k; n.z += n.vz * k; n.vx *= .6; n.vy *= .6; n.vz *= .6;
  }
}
for (let k = 0; k < 420; k++) step(1 - k / 460);
let rad = 1; N.forEach(n => rad = Math.max(rad, Math.hypot(n.x, n.y, n.z)));

// ---- view ----
const cv = document.getElementById("c"), ctx = cv.getContext("2d");
let W = 0, H = 0, DPR = 1, yaw = .6, pitch = -.25, zoom = 1, spin = true, showAll = false;
let hover = null, picked = null, query = "", off = new Set(), drag = null, moved = 0;
function size() { DPR = Math.min(2, window.devicePixelRatio || 1); W = innerWidth; H = innerHeight; cv.width = W * DPR; cv.height = H * DPR; }
addEventListener("resize", size); size();
function project(n) {
  const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
  const x = n.x * cy + n.z * sy, z1 = -n.x * sy + n.z * cy, y = n.y * cp - z1 * sp, z = n.y * sp + z1 * cp;
  const cam = rad * 2.6, s = cam / (cam + z) * Math.min(W, H) / (rad * 2.5) * zoom;
  n.sx = W / 2 + x * s + (W > 900 ? 40 : 0); n.sy = H / 2 + y * s; n.sz = z; n.ss = s;
  n.r = (4.5 + Math.sqrt(n.deg) * 1.9) * Math.max(.55, Math.min(1.7, s * 1.1));
}
const visible = n => !off.has(n.group);
const matches = n => query && (n.label + " " + n.id + " " + n.note).toLowerCase().includes(query);
function near(n) { if (!picked && !hover) return false; const f = picked || hover; return n === f || f.out.includes(n.i) || f.inn.includes(n.i); }
function draw() {
  if (spin && !drag) yaw += .0022;
  ctx.setTransform(DPR, 0, 0, DPR, 0, 0); ctx.clearRect(0, 0, W, H);
  const g = ctx.createRadialGradient(W / 2, H / 2, 0, W / 2, H / 2, Math.max(W, H) * .7);
  g.addColorStop(0, "#111a2e"); g.addColorStop(1, "#070b14"); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  N.forEach(project);
  const focus = picked || hover;
  for (const [s, t] of L) {
    const a = N[s], b = N[t]; if (!visible(a) || !visible(b)) continue;
    const on = focus && (a === focus || b === focus);
    const depth = Math.max(.12, Math.min(1, 1 - ((a.sz + b.sz) / 2 + rad) / (rad * 2.6)));
    ctx.strokeStyle = on ? "rgba(255,255,255,.85)" : "rgba(140,165,215," + (focus ? .05 : .16 * depth + .04) + ")";
    ctx.lineWidth = on ? 1.6 : .8; ctx.beginPath(); ctx.moveTo(a.sx, a.sy); ctx.lineTo(b.sx, b.sy); ctx.stroke();
  }
  const order = N.filter(visible).sort((a, b) => b.sz - a.sz);
  for (const n of order) {
    const col = COLORS[n.group] || "#fff", lit = !focus || near(n), hit = matches(n);
    const depth = Math.max(.35, Math.min(1, 1 - (n.sz + rad) / (rad * 2.8)));
    ctx.globalAlpha = (lit ? 1 : .18) * (query && !hit ? .25 : 1) * depth;
    ctx.shadowColor = col; ctx.shadowBlur = lit ? 16 : 0;
    ctx.fillStyle = col; ctx.beginPath(); ctx.arc(n.sx, n.sy, n.r, 0, 6.2832); ctx.fill(); ctx.shadowBlur = 0;
    if (n === picked || hit) { ctx.strokeStyle = "#fff"; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(n.sx, n.sy, n.r + 4, 0, 6.2832); ctx.stroke(); }
    const label = showAll || n === hover || hit || (focus ? near(n) : n.deg >= 14);
    if (label) {
      ctx.globalAlpha = (lit ? 1 : .25) * Math.min(1, depth + .25);
      ctx.font = (n === focus ? "600 14px" : "12.5px") + ' "Segoe UI", system-ui, sans-serif';
      ctx.lineWidth = 3.5; ctx.strokeStyle = "rgba(7,11,20,.9)"; ctx.strokeText(n.label, n.sx + n.r + 6, n.sy + 4);
      ctx.fillStyle = "#e9edf5"; ctx.fillText(n.label, n.sx + n.r + 6, n.sy + 4);
    }
    ctx.globalAlpha = 1;
  }
  requestAnimationFrame(draw);
}
function pick(x, y) {
  let best = null, bd = 1e9;
  for (const n of N) { if (!visible(n)) continue; const d = Math.hypot(n.sx - x, n.sy - y) - n.r; if (d < 12 && d < bd) { bd = d; best = n; } }
  return best;
}
cv.addEventListener("pointerdown", e => { drag = { x: e.clientX, y: e.clientY }; moved = 0; cv.setPointerCapture(e.pointerId); cv.classList.add("dragging"); });
cv.addEventListener("pointermove", e => {
  if (drag) { const dx = e.clientX - drag.x, dy = e.clientY - drag.y; moved += Math.abs(dx) + Math.abs(dy);
    yaw += dx * .006; pitch = Math.max(-1.45, Math.min(1.45, pitch + dy * .006)); drag = { x: e.clientX, y: e.clientY }; }
  else hover = pick(e.clientX, e.clientY);
  cv.style.cursor = hover && !drag ? "pointer" : "";
});
cv.addEventListener("pointerup", e => { cv.classList.remove("dragging"); if (moved < 6) show(pick(e.clientX, e.clientY)); drag = null; });
cv.addEventListener("pointerleave", () => { hover = null; });
cv.addEventListener("wheel", e => { e.preventDefault(); zoom = Math.max(.4, Math.min(4, zoom * (e.deltaY < 0 ? 1.1 : .91))); }, { passive: false });

// ---- panels ----
const esc = s => s.replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
function list(title, ids) {
  if (!ids.length) return "";
  return "<h3>" + title + " (" + ids.length + ")</h3><ul>" + ids.map(i => '<li data-i="' + i + '"><i style="background:' + COLORS[N[i].group] + '"></i>' + esc(N[i].label) + "</li>").join("") + "</ul>";
}
function show(n) {
  picked = n; const box = document.getElementById("info");
  if (!n) { box.style.display = "none"; return; }
  document.getElementById("body").innerHTML = "<h2>" + esc(n.label) + '</h2><div class="path">' + esc(n.id) + " · " + esc(n.group) + "</div>" +
    (n.note ? '<p class="note">' + esc(n.note) + "</p>" : "") + list("Points to", n.out) + list("Pointed to by", n.inn);
  box.style.display = "block"; box.scrollTop = 0;
}
document.getElementById("body").addEventListener("click", e => { const li = e.target.closest("li"); if (li) show(N[+li.dataset.i]); });
document.getElementById("close").onclick = () => show(null);
document.getElementById("count").textContent = N.length + " files, " + L.length + " links";
const legend = document.getElementById("legend");
DATA.groups.forEach(gname => {
  const c = N.filter(n => n.group === gname).length; if (!c) return;
  const el = document.createElement("span"); el.className = "chip";
  el.innerHTML = '<i style="background:' + COLORS[gname] + '"></i>' + esc(gname) + " " + c;
  el.onclick = () => { off.has(gname) ? off.delete(gname) : off.add(gname); el.classList.toggle("off"); };
  legend.appendChild(el);
});
document.getElementById("search").addEventListener("input", e => { query = e.target.value.trim().toLowerCase(); });
document.getElementById("labels").onclick = e => { showAll = !showAll; e.target.textContent = showAll ? "Show fewer names" : "Show all names"; };
document.getElementById("spin").onclick = e => { spin = !spin; e.target.textContent = spin ? "Pause spin" : "Resume spin"; };
document.getElementById("reset").onclick = () => { yaw = .6; pitch = -.25; zoom = 1; show(null); };
addEventListener("keydown", e => { if (e.key === "Escape") show(null); });
draw();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
