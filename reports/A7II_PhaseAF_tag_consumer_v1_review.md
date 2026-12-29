# A7 / A7 II PhaseAF tag-consumer trace review

- **Date:** 2026-12-29
- **Scope:** Static, read-only analysis of local A7 and A7 II AV-CAM images.
- **Result report:** [JSON](A7II_PhaseAF_tag_consumer_v1.json) and [Markdown](A7II_PhaseAF_tag_consumer_v1.md)
- **Tool:** [avcam_phaseaf_trace_v1.py](../tools/avcam_phaseaf_trace_v1.py), version 1.0.0
- **Tests:** [test_avcam_phaseaf_trace_v1.py](../tests/test_avcam_phaseaf_trace_v1.py)

## Input availability and branch

The user-provided source directory `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements` was accessible. The A7 image measured 10,884,172 bytes with SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`; the A7 II image measured 12,127,544 bytes with SHA-256 `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`. Both matched the expected identities. The images were read only and neither was added to the repository.

The work is on the app-managed branch `muzsielod-research/phaseaf-tag-consumer`. The requested unprefixed name `research/phaseaf-tag-consumer` was not available as a raw branch name in this worktree; the user authorized continuing on this prefixed non-main branch.

## Confirmed instruction-level evidence

- A7 II method `0x618FC8` is slot 8 in ten PhaseAF vtables. `r4` preserves incoming `r0` (`this`); `r5` preserves incoming `r1` (the argument object).
- At `0x618FD0`, it calls `0x5FF824` with `r0=this+4`. The helper copies 16 bytes from `r1` to `r0` via word and halfword operations and returns. It does not copy or read `this+0x14`.
- The selector writer at `0x618FF0` writes `[this+0x20]`. Its byte calculation is:
  - argument byte `+0x18 == 0` -> zero;
  - otherwise word `+0x1c != 1` -> one;
  - otherwise preserve the nonzero argument byte only when the unsigned 16-bit subtraction `(arg_u16[+0x20] - 0x24c) mod 65536` is 0 or 1; clear it otherwise.
- State tag writers write `[this+0x14]` at `0x618E96`, `0x618EE0`, `0x618F58`, and `0x618F70`. They correspond to the None method, the shared TBB method, EyeStart, and Smile respectively. The TBB at `0x618EBA` uses table base `0x618EBE`; its seven outputs are `[9,2,3,4,1,5,10]`, with fallback 1.
- The field loads at `0x618FF8` and `0x618FB8` use `r5`, not the preserved receiver. `0x618FF8` passes the argument's word at `+0x14` to the receiver's slot-13 method; no evidence connects that argument word to the tag written through `this+0x14`. The `0x618FB8` load in S1 slot 12 is bypassed because its direct callee `0x62A910` returns zero and the caller branches directly to exit.
- The three calls resolve via the receiver's vtable at byte offsets `+0x30`, `+0x10`, and `+0x00`, which correspond to one-based catalog slots 13, 5, and 1. The JSON contains the catalogued targets for all ten classes. For EyeFocus these targets are `0x35CE10`, `0x618E20`, and `0x618F74`.

## Original A7 comparison

- The examined A7 state catalogue has nine state classes and no `CPafStateEyeFocus`.
- A7 selector method `0x570340` is slot 6 across those vtables. It writes `[this+0x40]` using an argument byte at `+0x1a`, with the same mode-word test at `+0x1c` and special halfwords `0x24c/0x24d`. It calls the A7 copy helper at `0x56EE78` twice.
- A7 tag-like outputs are stored at `[this+0x34]` by `CPafStateNone` (`0x5701E4`), `CPafStateEyeStart` (`0x5702E4`), and `CPafStateSmile` (`0x5702FC`). The latter two select 7/8 or 9 based on the selector byte. This is a structural analogue, not proof of an equivalent state factory or EyeFocus implementation.

## Inference, unresolved points, and correction boundaries

- The pairing of `[this+0x20]` writer/reader is supported by the common PhaseAF object layout and vtable entries, but execution order and selector semantics remain unknown.
- The number 9 correlates with EyeFocus's slot-3 return value, but multiple state methods can write 9. Numeric equality alone does not prove an EyeFocus object is constructed or activated.
- No verified receiver-based consumer of the `+0x14` tag, constructor/factory path, vptr initialization, runtime reachability, or image-processing behavior was found.
- The search is deliberately limited to exact disassembly, the cited vtable catalog, and its seeded methods. Existing whole-image candidate scans do not establish reliable code/data boundaries, so this report does not claim full-image xref coverage.
- The function register and field interpretations are based on explicit ARM Thumb disassembly and local register data flow. Semantic labels for the selector, argument fields, tag 10, and the `+0x22` byte remain unproven.
- Both images remain external local inputs. This repository contains only the tool, tests, and textual derived analysis.

## Continuation

Use the reproduction command in the result Markdown. The tool rejects image size or SHA-256 mismatches and writes only text outputs. The next work should recover verified code/data regions or independent function boundaries, then trace tag reads and vtable references into the state manager and any factory/constructor. Do not propose a backport until that path and the corresponding A7 behavior are established.
