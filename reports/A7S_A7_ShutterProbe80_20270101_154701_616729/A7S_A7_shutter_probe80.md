# Probe 80 — Mode dataflow and switch candidates

Exact SHA-256 verified inputs. Static analysis only. No firmware changes.
Candidate switch entries are not proof of reachability; IT predicates and indirect calls are unresolved. Call contexts are address ordered, not proven dataflow.

## A7
Mode call sites: 12
Switch: ['0x436c598a', 'tbb', '[pc, fp]']
- Selector 0: 0x436c5994 (candidate)
- Selector 1: 0x436c59a4 (candidate)
- Selector 2: 0x436c59e4 (candidate)
- Selector 3: 0x436c5a4e (candidate)
- Selector 4: 0x436c5a82 (candidate)

## A7S
Mode call sites: 12
Switch: ['0x436f4242', 'tbb', '[pc, r6]']
- Selector 0: 0x436f424c (candidate)
- Selector 1: 0x436f425c (candidate)
- Selector 2: 0x436f42fc (candidate)
- Selector 3: 0x436f4290 (candidate)
- Selector 4: 0x436f42c4 (candidate)
