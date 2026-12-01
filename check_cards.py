#!/usr/bin/env python3
"""Check that card references in index.md resolve in the MTG image index."""
import difflib, json, os, re, sys, urllib.request

cache = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".mtgimg-cache.json")
try: idx = json.load(open(cache))
except OSError:
    idx = json.load(urllib.request.urlopen("https://konradhoeffner.github.io/mtgindex/mtgimg.json"))
    json.dump(idx, open(cache, "w"))
src = open(sys.argv[1] if len(sys.argv) > 1 else "index.md", encoding="utf-8").read()
# Blank out scripts, styles and comments (drafts, ${name} templates) but keep line numbers.
src = re.sub(r"(?s)<script.*?</script>|<style.*?</style>|<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), src)
refs = [(n.strip(), src[:m.start()].count("\n") + 1)
        for m in re.finditer(r'<mtg-cards? names?="([^"]*)"', src) for n in m.group(1).split("|")]
bad = [(n, l) for n, l in refs if n not in idx]
for n, l in bad:
    close = difflib.get_close_matches(n, idx, n=1, cutoff=.85)
    print(f"{l}: {n!r}" + (f" -> {close[0]!r}?" if close else ""))
print(f"{len(refs)} refs, {len(bad)} bad")
sys.exit(bool(bad))
