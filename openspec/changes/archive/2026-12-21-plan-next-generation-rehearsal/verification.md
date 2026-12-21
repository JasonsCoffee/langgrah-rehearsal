# Roadmap publication verification

**Change** `plan-next-generation-rehearsal`, Superpowers schema, base `7563bc3`. Documentation scope only. The owner approved the roadmap. The following reviews were inline self-review.

## Acceptance record

| Tasks | Result | Evidence |
|---|---|---|
| 1.1–1.2 | PASS | 12 decisions and 389 forward and reverse links agree. The four approved inputs match the starting revision. D-24, D-26, Judge routing, explicit reconciliation and current budget rules remain binding. D-33 stays pending. |
| 2.1–2.3 | PASS | All ten outcomes and rollback controls appear in docs/implementation-roadmap.md. The index and four roadmap links resolve. Both ID sets have zero missing, extra and duplicate IDs. All 95 direct edges have zero inversions. |
| 3.1 | PASS | Specification review against the approved architecture and proposal found no behavioral change, spending, delivery, promotion or implementation authority. M01–M10 remain pending. |
| 3.2 | PASS | Subsequent quality and scope review found only the roadmap, index and change artifacts. Portable paths, whitespace and links checked. No product code or dependency changes. |
| 3.3–3.4 | PASS | Strict validation succeeded. Four planning artifacts complete and specs intentionally skipped. This report records publication evidence. |

No unmet publication criteria. No runtime tests were authored or frozen. RED, GREEN, graph discovery, live verification and implementation milestone acceptance are outside this documentation change. No milestone has been verified. No blocking review findings remain.

## Commands and observations

The following commands exited 0 in the design worktree. The existing pinned OpenSpec 2.0.0 binary was on PATH. The pnpm option disables implicit installation in this linked checkout.

```powershell
git diff --exit-code 7563bc3 -- docs/framework-capabilities.md docs/engineering-requirements.md docs/requirements-traceability.md docs/superpowers/specs/2026-12-21-rehearsal-next-generation-design.md
git status --short -uall
git diff --check
git diff --exit-code 7563bc3 -- . ':(exclude)docs/README.md'
Test-Path docs/implementation-roadmap.md
pnpm --config.verify-deps-before-run=false exec openspec validate plan-next-generation-rehearsal --strict
pnpm --config.verify-deps-before-run=false exec openspec status --change plan-next-generation-rehearsal
```

The first input audit exited 1 because the audit helper retained leading table padding. Trimming the cell before splitting fixed the helper without changing any approved input. Both corrected modes exited 0. Run the following body through `python - inputs` for source coverage or `python - published` for the full check, using Python 3 with the body on standard input.

```python
from pathlib import Path
import re,sys
from collections import Counter
def read(f):return Path('docs',f+'.md').read_text(encoding='utf8')
a=read('framework-capabilities')
e=read('engineering-requirements')
m=read('requirements-traceability')
q=read('superpowers/specs/2026-12-21-rehearsal-next-generation-design')
ids=re.findall(r'^### ([A-Z]{3}-\d{3})$',a,re.M)
eng=re.findall(r'^\| ([A-J]\d) \|',e,re.M)
qs=set(re.findall(r'^## (Q\d+) ',q,re.M))
req={}; rev={x:set() for x in qs|set(eng)}
for l in m.splitlines():
 if re.match(r'^\| \[[A-Z]{3}-\d{3}\]',l):
  cells=l.split('|');key=cells[1][2:9];assert key not in req
  req[key]=re.findall(r'\[([A-Z]{3}-\d{3})\]',cells[4])
  for v in cells[2:4]:
   for k in v.strip().split(', '):rev[k].add(key)
assert len(ids)==len(set(ids))==69 and len(eng)==len(set(eng))==41 and len(qs)==12
assert set(ids)==set(req) and all(rev.values())
for k,expected in rev.items():
 row=next(l for l in m.splitlines() if l.startswith('| ['+k+(' ' if k in qs else ']')))
 assert set(re.findall(r'\[([A-Z]{3}-\d{3})\]',row))==expected
print(len(ids),len(eng),len(qs),sum(map(len,rev.values())))
if 'published' not in sys.argv:sys.exit()
r=read('implementation-roadmap')
rows=[l.split('|') for l in r.splitlines() if re.match(r'^\| M\d\d ',l)]
assert len(rows)==10
assert [l[1].strip() for l in rows]==re.findall(r'^#### (M\d\d .+)$',r,re.M)
def compare(actual,reference):
 missing=set(reference)-set(actual);extra=set(actual)-set(reference)
 dup=[k for k,v in Counter(actual).items() if v>1]
 print('missing',sorted(missing),'extra',sorted(extra),'duplicates',dup)
 assert not (missing or extra or dup)
order=[k for l in rows for k in re.findall(r'[A-Z]{3}-\d+',l[2])]
compare(order,ids)
compare([k for l in rows for k in re.findall(r'\b[A-J]\d+\b',l[3])],eng)
bad=[(k,d) for k in req for d in req[k] if order.index(d)>=order.index(k)]
print('edges',sum(map(len,req.values())),'inversions',bad);assert not bad
for dest in re.findall(r'\]\(([^)]+)\)',r):assert Path('docs',dest).is_file(),dest
assert not re.search(r'(?m)[ \t]+$|[A-Za-z]:[\\/]',r)
print('milestones',len(rows),'links OK')
```
