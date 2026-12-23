"""CrossLifting Club: второй телефон (директ 22.12, голосовые расшифровал Азамат). Поле phone2 — тип в src/data/index.ts, вывод в zal/[slug].astro."""
import json
def sub(f, a, b):
    s = open(f).read()
    if b in s: return
    assert s.count(a) == 1, (f, s.count(a))
    open(f, "w").write(s.replace(a, b))
sub("src/data/index.ts", "  metro_near?: boolean; amenities?: string[];",
    "  metro_near?: boolean; amenities?: string[];\n  /** 23.12: второй телефон, если клуб сам его прислал */\n  phone2?: string;")
sub("src/pages/[lang]/zal/[slug].astro", "<dd>{gym.phone ?? c.unknown}</dd>",
    "<dd>{gym.phone ?? c.unknown}{gym.phone2 && <div>{gym.phone2}</div>}</dd>")
P = "src/data/gyms.json"
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "crosslifting-club":
        g["phone2"] = "+998 93 918 70 62"
        assert [(h["code"], h["open"], h["close"]) for h in g["hours"]] == [("Mo-Fr", "07:00", "22:00"), ("Sa-Su", "17:00", "19:00")]
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
