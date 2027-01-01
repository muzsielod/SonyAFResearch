# Probe 74 — A7 IMX157 shutter-mode dispatch and input provenance

## Probe definition

- **Hypothesis:** the A7 routine at `0x436C5886` reads a shutter-mode parameter at `[r1+7]`, validates it, and dispatches mode-specific sensor/timing operations through `TBB` at `0x436C598A`.
- **Direct relevance:** tests the only current A7-specific anchor connecting shutter-mode validation to sensor configuration, without importing A7S semantics.
- **Expected evidence:** complete bounded CFG/TBB targets, mode-specific paths and calls, input register/provenance, direct/embedded caller evidence, and conditional examination of `0x43B8E584`.
- **Exit criterion:** resolve all reachable switch paths and supported caller evidence, or state exact unresolved indirect forms and semantic limits.
- **Suspension conditions:** no broad pointer/helper expansion; do not inspect `0x43B8E584` without a concrete reference; stop before firmware/device/hardware changes.

## Firmware identity

- A7: 10884172 bytes, SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54` — verified.
- A7S: 11455416 bytes, SHA-256 `b857d33879d610abd185148d676de7ea0f753af3a08389994e788d617925103e` — verified.

## Entry and mode input

The entry saves incoming `r1` to `sb`; the main path loads a byte from `[r1+7]` into `fp` at `0x436C58C8`. It compares `fp` unsigned against 4; `BHI` at `0x436C5986` routes values greater than 4 to the diagnostic path, while the next instruction is `TBB [pc, fp]`.

An earlier `cmp r3,#0x11` / `bne` at `0x436C588A–0x436C5896` separates a special path from the main dispatch; `[r1+7]` is read only when `r3 != 0x11`. The push at `0x436C5886` and matching restoring pop at `0x436C5B7C` bound a strong function-shape candidate, but a function symbol or caller was not found.

No direct immediate BL/BLX caller, exact embedded function-pointer word, or supported-form PC-relative code reference was recovered by the bounded full-image scans. This does not exclude computed/indirect registration. The input field is structurally a dispatch selector, but its object type, caller-supplied semantic name, and runtime values remain unknown.

The three direct callees between the `[r1+7]` load and `TBB` were bounded separately: `0x43AA3DEC`, `0x436C6D68`, and `0x43AA40E6`. Their analyzed CFGs return without a reachable write to `r11`, supporting preservation of the selector across these calls within the recovered paths. Exact helper behavior and instruction listings are in JSON.

## TBB targets and reachable paths

| Selector byte | TBB table byte | Target | Reachable instructions |
|---:|---:|---:|---:|
| 0 | `0x03` | `0x436c5994` | 85 |
| 1 | `0x0b` | `0x436c59a4` | 89 |
| 2 | `0x2b` | `0x436c59e4` | 102 |
| 3 | `0x60` | `0x436c5a4e` | 78 |
| 4 | `0x7a` | `0x436c5a82` | 84 |

The bounded CFG contains 290 reachable instructions, one return, and no unresolved direct-flow edges; the full instruction listing, edges and calls are in JSON. The mode paths update data structures/flags and use timing/calculation helpers. Calls `0x43AA3F2C`, `0x43AA3EAE`, and `0x4355D118` are not traced beyond their bounded entry evidence.

### Branch-local operations observed

- **Selector 0:** At 0x436C5994-0x436C59A2 and shared code at 0x436C5A90 onward, edits bitfields in bytes at [r4+2] and [r7+2], then uses coefficients 0x18C and 0x0C with values/lookup data and stores a halfword at [r5+0x340].
- **Selector 1:** At 0x436C59A4-0x436C59E2, edits bitfields at [r4+2] and [r7+2], forms a lookup/index expression using 0x630 and 0x30, calls 0x4355D118 with scale 1000, then stores a halfword at [r5+0x340].
- **Selector 2:** At 0x436C59E4-0x436C5A4C, edits bitfields at [r4+2] and [r7+2], copies bytes from [sb+6] and [sb+0x12] to two objects loaded through [r6+index], computes another 0x630/0x30 lookup expression, calls 0x4355D118, and stores a halfword at [r5+0x340].
- **Selector 3:** At 0x436C5A4E-0x436C5A80, edits bitfields at [r4+2] and [r7+2], loads a halfword from [sb+0x0E], calls 0x4355D118 with scale 1000, then stores a halfword at [r5+0x340].
- **Selector 4:** At 0x436C5A82-0x436C5AC0, edits bitfields at [r4+2] and [r7+2], uses coefficients 0x18C and 0x0C with a table lookup, and stores a halfword at [r5+0x340].

## Calls, dataflow, and unresolved semantics

- `0x436c589e`: `bl 0x436c6c10`
- `0x436c58b6`: `bl 0x436c4da4`
- `0x436c58fe`: `bl 0x43aa3dec`
- `0x436c5912`: `bl 0x43aa3dec`
- `0x436c592a`: `bl 0x436c4da4`
- `0x436c5936`: `bl 0x438daa80`
- `0x436c594e`: `bl 0x43aa3dec`
- `0x436c595c`: `bl 0x436c6d68`
- `0x436c597e`: `bl 0x43aa40e6`
- `0x436c5a46`: `bl 0x4355d118`
- `0x436c5a76`: `bl 0x4355d118`
- `0x436c5ad0`: `bl 0x436c4da4`
- `0x436c5ada`: `bl 0x438daa80`
- `0x436c5af6`: `bl 0x43aa3f2c`
- `0x436c5b10`: `bl 0x43aa3eae`
- `0x436c5b18`: `bl 0x436c6c10`
- `0x436c5b40`: `bl 0x436c4da4`
- `0x436c5b48`: `bl 0x436c6c10`
- `0x436c5b70`: `bl 0x436c4da4`

Stores and loads in the paths target controller/capture structure fields based on entry arguments and a global table base. This probe does not prove those calls program sensor registers; without callee semantics they are not labeled sensor configuration or electronic readout.

The CFG expands ordinary conditional/unconditional branches and the bounded TBB cases; it does not constrain IT-block predicate conditions, so predicated instructions are retained but not assigned to a single path.

The input `r1` provenance beyond this entry is unresolved: no direct callers, exact static function-pointer words, or supported-form code-side constructions were found. The full image scan cannot rule out computed dispatch. Consequently selectors 0–4 remain unnamed, and this report makes no claim that any case is electronic or mechanical shutter behavior.

## Candidate table `0x43B8E584`

Supported-form literal/PC-relative/MOVW-MOVT scans are included in JSON. The contents were not inspected because this probe did not establish a concrete code/data-flow reference to the address. No static semantic relationship is claimed.

## Interpretation and limits

- The routine candidate has an earlier r3==0x11 branch that bypasses the mode read. On the other path, a byte loaded from [r1+7] into fp is unsigned-compared with 4; values 0 through 4 index five inline byte entries. Values above 4 branch to a diagnostic/logger path and return 1.
- The five in-range entries lead to five distinct Thumb paths. The complete CFG records each reachable instruction, direct call, branch, and return; calls are treated as returning to their fallthrough and their callee internals are not included.
- The routine modifies capture/controller structure fields and computes/stores values including [r5], [r5+0x340], and flag bytes through registers derived from entry arguments and a global table base. The bounded pre-dispatch helpers 0x43AA3DEC, 0x436C6D68, and 0x43AA40E6 return without reachable r11 writes or unresolved CFG edges, supporting selector preservation across these calls.
- The 0x43AA3DEC leaf writes bytes to caller-supplied objects at offsets +2; 0x436C6D68 performs a byte-table lookup; 0x43AA40E6 searches an array. Mode-specific code edits structure flags, performs lookup-based arithmetic, calls timing/calculation candidates, and stores results. No direct sensor-register address or actuator/curtain command is identified in this routine.
- The per-mode call to 0x4355D118 enters a computed-dispatch arithmetic routine. Its full semantics are outside this bounded probe; calls to 0x43AA3F2C and 0x43AA3EAE likewise remain unresolved.
- A full ARM/Thumb scan checks direct BL/BLX targets; raw target-word scans check only exact embedded pointers. Neither absence excludes indirect registration, computed calls, or dynamic dispatch.
- The parameter structure's identity and callers' supplied values remain unknown; range validation plus TBB use proves dispatch control, not the human meaning of modes 0..4.
- Address 0x43B8E584 is not inspected absent a concrete supported-form reference; its contents and any relationship to this dispatch remain unknown.
- A7S is hash-verified as a comparison input only. No A7S mode values are assigned to A7.
- The CFG tracks ordinary direct branches and the bounded TBB switch, but does not model IT-block predicate conditions as path constraints; the serialized instruction list preserves those predicated operations.

## Reproducibility

Run `Probe74.py --self-test`, then `Probe74.py --output-dir <path>` with the extracted firmware root. Use `--upload` only after reviewing the complete JSON/Markdown real-input outputs; it stages only this report directory on `research/a7-ilce7-silent-shutter`.
