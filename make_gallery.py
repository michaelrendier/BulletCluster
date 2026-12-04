"""Build gallery.html: every full-frame composite scaffold (IFU cubes and single filters are not listed), raw beside false colour, synced zoom/pan, blink and wipe.  stdlib only.  Run in this directory."""
import os, re, json, glob
items = []
def rawfile(t, stem):
    for c in (stem + "_raw.png", stem.split("_", 3)[-1] + "_raw.png"):
        if os.path.exists(f"{t}/raw/{c}"): return f"{t}/raw/{c}"
    m = glob.glob(f"{t}/raw/*{stem}*_raw.png")
    return m[0] if m else None
for t in sorted(d for d in os.listdir(".") if os.path.isdir(d)):
    fc = sorted(os.listdir(f"{t}/false_color")); seen = set()
    for f in fc:
        if f.endswith("_rgb_lupton.png"):                                  # composite: sky-subtracted + original
            base = f[:-4]; txt = open(f"{t}/false_color/{base}.txt").read() if os.path.exists(f"{t}/false_color/{base}.txt") else ""
            stems = []
            m = re.search(r"channels \(blue -> red\): (.*)", txt)
            if m: stems = [s.strip() for g in m.group(1).split("|") for s in g.split(",")]; stems = list(dict.fromkeys(stems))   # a filter feeding two colours is listed once
            raws = [(re.sub(r"^.*?(miri|nircam)", r"\1", s), rawfile(t, s)) for s in stems]
            items.append({"target": t, "title": base.replace("_rgb_lupton", "").replace(t + "_", "") + " composite",
                          "false": [(a, p) for a, p in [("sky-subtracted", f"{t}/false_color/{f}"), ("original algorithm (no sky subtraction)", f"{t}/false_color/{base}_nosky.png")] if os.path.exists(p)],
                          "raw": [(a, b) for a, b in raws if b], "note": txt.strip()})
html = open("gallery_template.html").read().replace("/*DATA*/", json.dumps(items))
open("gallery.html", "w").write(html)
n = sum(len(i["raw"]) for i in items); print(len(items), "scaffold items,", sum(len(i["false"]) for i in items), "false-colour images,", n, "raw images paired")
