import json, time, urllib.request

B = "http://scheduleapi.iek.irk.ru/API/"

def get(p, tries=3):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(B + p, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            last = e
            time.sleep(3)
    raise last

groups = get("groups")
settings = get("GetSettings")
sch = {}
for g in groups:
    if g.get("isVisible"):
        sch[str(g["id"])] = get("GroupScheduleByID?id=%s" % g["id"])
out = {"t": int(time.time() * 1000), "groups": groups, "settings": settings, "sch": sch}
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
print("groups:", len(sch))
