#!/usr/bin/env python3
"""Record edition-20 tweet ids and emit captions for the whole X backlog."""
import json, os

REPO = "/workspace/repo"
DATA = os.path.join(REPO, "data", "stories.json")
LIMIT = 275

NEW_IDS = {
 "us-air-force-cloud-one-breach": "2126394160458375612",
 "zelenskyy-warns-major-russian-attack": "2126394205777842375",
 "kenya-mackenzie-manslaughter-conviction": "2126394223561744675",
 "sudan-rsf-attacks-east-darfur-west-kordofan": "2126394240926138687",
 "kenya-high-court-ebola-quarantine-unconstitutional": "2126394266364592561",
 "nigeria-plateau-tafigana-attack-17-killed": "2126394282416226607",
 "nigeria-peter-obi-edo-rally-shooting": "2126394298501300729",
 "nigeria-emefiele-naira-redesign-court-witness": "2126394327123271844",
 "nvidia-sp-creditwatch-negative-governance": "2126394347885130010",
 "nigeria-naira-strengthens-ngx-snaps-losing-run": "2126394363550851472",
 "x-parental-controls-launch": "2126394382060331442",
 "bournemouth-celta-vigo-europa-league": "2126394408962543729",
 "crystal-palace-real-sociedad-frank-first-win": "2126394428495454209",
 "alabama-kansas-state-players-era-16": "2126394446736465991",
 "u2-netflix-nfl-thanksgiving-eve-halftime": "2126394470304190600",
 "who-measles-deaths-historic-low": "2126394488859812327",
 "uganda-mrna-ebola-vaccine-trial": "2126394506559856795",
 "homo-erectus-rainforest-china-teeth": "2126394523932570008",
 "narwhal-tusk-opposing-spirals-xray": "2126394542186266931",
 "pvc-upcycled-synthetic-lubricant-oil": "2126394558976082327",
}


def assemble(headline, summary, section, url):
    parts = [headline]
    if summary:
        parts.append(summary)
    parts.append(f"{section} · JagX Pulse")
    return "\n\n".join(parts) + "\n" + url


def build(story):
    headline = story["title"].strip()
    section = story["section"].upper()
    url = story["url"]
    summary = (story.get("summary") or "").strip()
    cap = assemble(headline, summary, section, url)
    if len(cap) <= LIMIT:
        return cap
    words = summary.split()
    while words:
        words.pop()
        cand = assemble(headline, " ".join(words) + "…", section, url)
        if len(cand) <= LIMIT:
            return cand
    hw = headline.split()
    while hw:
        hw.pop()
        cand = assemble(" ".join(hw) + "…", "", section, url)
        if len(cand) <= LIMIT:
            return cand
    return assemble(headline[:40], "", section, url)


def main():
    d = json.load(open(DATA))
    for s in d["stories"]:
        if s["slug"] in NEW_IDS:
            s["tweetId"] = NEW_IDS[s["slug"]]
    json.dump(d, open(DATA, "w"), indent=1, ensure_ascii=False)
    print("recorded", len(NEW_IDS), "tweet ids")

    un = [s for s in d["stories"] if not s.get("tweetId")]
    # newest first
    un.sort(key=lambda s: s.get("added", ""), reverse=True)
    out = []
    for s in un:
        cap = build(s)
        out.append({"slug": s["slug"], "section": s["section"], "len": len(cap), "text": cap})
    json.dump(out, open("/workspace/backlog20.json", "w"), ensure_ascii=False, indent=1)
    print("backlog captions:", len(out), "| max len", max(o["len"] for o in out))


if __name__ == "__main__":
    main()
