# A7 / A7S Silent-Shutter Probe 8

Generated: `2026-12-30T08:52:07+00:00` UTC
Python: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\tools\fwtool-repackaged-pr57\.venv\Scripts\python.exe` (3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)])
Capstone: `5.0.7`

Read-only static analysis. Firmware inputs were hash-verified and not modified.

## Question

Probe 8 established that the five direct callers of the A7 five-record lookup pass the lookup's seventh argument from their own incoming `r3`. Probe 8 follows that argument further upstream through direct callers, recording the register/value origin at each call site.

## Starting wrapper functions

| Function | Role | Direct callers |
|---|---|---:|
| `0x437BB984` | lookup_caller_1 | 0 |
| `0x437BBC78` | lookup_caller_2 | 0 |
| `0x437BC0C8` | lookup_caller_3 | 0 |
| `0x43846310` | lookup_caller_4 | 0 |
| `0x43846B80` | lookup_caller_5 | 0 |

## Caller chain and argument provenance

## Direct references

Raw state-block/field references found: **0**.

- `0x437BB984`: 1 raw pointer occurrences
- `0x437BBC78`: 1 raw pointer occurrences
- `0x437BC0C8`: 1 raw pointer occurrences
- `0x43846310`: 0 raw pointer occurrences
- `0x43846B80`: 1 raw pointer occurrences

## Interpretation constraints

- Only direct Thumb BL/BLX call edges are followed. Virtual dispatch, callbacks, tail calls and function pointers may be missed.
- Containing-function starts are heuristic PUSH-based recoveries; every caller record retains alternative candidates for review.
- Register tracing is local and linear. It can identify argument-register forwarding and literal values, but does not perform full interprocedural alias analysis or dereference arbitrary data pointers.
- A raw pointer occurrence is not proof of a live reference. Absence of a raw pointer does not exclude computed or indirect references.
- Even a proven pointer to the LIRO state block would establish only a consumer of the setting byte, not a sensor readout mode, shutter policy, or curtain suppression path.
- No firmware image is modified, repacked, uploaded, or flashed by the analysis.
