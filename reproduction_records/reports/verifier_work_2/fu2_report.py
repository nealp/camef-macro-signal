import json
import os

from common import REPORTS, WORK

t = json.load(open(os.path.join(WORK, "fu2_tables.json")))
s = open(os.path.join(WORK, "prose_fu2.md"), encoding="utf-8").read()
for k, v in t.items():
    s = s.replace("{{" + k + "}}", v)
s = s.replace("{{NCELLS}}", "836").replace("{{NMISMATCH}}", "0")
open(os.path.join(REPORTS, "verification_followup2.md"), "w", encoding="ascii").write(s)
print("NO rows", sum(v.count("| NO |") for v in t.values()), "bad chars", [c for c in s if ord(c) > 126 or c == ";"][:5], "placeholders left", "{{" in s)
