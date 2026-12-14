#!/usr/bin/env python3
"""Insert the Parallel Vote Record door into the LIVE the-rulers-test.html, in place.
Fails loudly, writing nothing, if the anchor is not exactly as expected.
Never run against a stale local copy for publishing: local lacks the Dec 14
library block, so uploading local would roll the live page backwards."""
import re, sys
from pathlib import Path

p = Path(sys.argv[1] if len(sys.argv) > 1 else "the-rulers-test.html")
s = p.read_text(encoding="utf-8")
MARK = "<!-- PARALLEL VOTE RECORD DOOR (Dec 14, 2026) -->"
if MARK in s:
    print("changed=0 (door already present)"); raise SystemExit(0)
ANCHOR = '  <figure class="diagram"'
if s.count(ANCHOR) != 1:
    sys.exit(f"FATAL, nothing written: anchor count {s.count(ANCHOR)}, expected 1")
if "TTP LIBRARY DOORS v2" not in s and "--allow-no-library" not in sys.argv:
    sys.exit("FATAL, nothing written: no Dec 14 library block — this is not the live file")
door = MARK + """
  <section aria-label="The Parallel Vote Record" style="margin:22px 0 0;border:1px solid var(--line-strong);background:var(--surface);border-radius:var(--radius);padding:18px 22px">
    <p style="font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-3);font-weight:800;margin:0 0 6px">The receipts lane</p>
    <h2 style="font-family:var(--serif);font-size:22px;margin:0 0 6px"><a href="parallel-vote-record.html">The Parallel Vote Record &rarr;</a></h2>
    <p style="margin:0;font-size:14.5px;color:var(--ink-2);line-height:1.6">Mark your call before they decide, on your own device, then lay the official receipt beside it. No account, nothing sent, no scoreboard &mdash; one person&rsquo;s trajectory, with receipts. We&rsquo;re not claiming ownership of anything; it&rsquo;s a good idea, factored in, and the page credits where it was seen.</p>
  </section>

"""
s = s.replace(ANCHOR, door + ANCHOR, 1)
p.write_text(s, encoding="utf-8")
print("changed=1")
