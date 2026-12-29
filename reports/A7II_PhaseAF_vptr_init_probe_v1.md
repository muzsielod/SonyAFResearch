# A7 / A7 II PhaseAF vtable address-point initialization probe

**Scope:** Read-only candidate scan. This is not a verified executable map or a reachability proof.

## Input verification

- **A7:** 10,884,172 bytes; SHA-256 2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54 (verified).
- **A7 II:** 12,127,544 bytes; SHA-256 412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4 (verified).

Tool: avcam_vptr_init_probe_v1.py v1.0.0; SHA-256 59244ec53aea8d78e7b60166b2cc36adc01d873ccaa9ef923bd06e575b4451e2.

## A7

- Linked base: 0x43541000; address points scanned: 9.
- Raw Thumb opcode candidates: MOVW=21072, MOVT=1118.

| Class | AP absolute | Raw absolute hits | Raw offset hits | MOVW/MOVT absolute | MOVW/MOVT offset |
|---|---:|---:|---:|---:|---:|
| N6Camera2LC14CPafStateEnterE | 0x43f4ba10 | 0 | 0 | 0 | 0 |
| N6Camera2LC11CPafStateS1E | 0x43f4ba40 | 0 | 0 | 0 | 0 |
| N6Camera2LC9CPafStateE | 0x43f4baa0 | 0 | 0 | 0 | 0 |
| N6Camera2LC15CPafStateNormalE | 0x43f4bb00 | 0 | 0 | 0 | 0 |
| N6Camera2LC14CPafStateSmileE | 0x43f4bb30 | 0 | 0 | 0 | 0 |
| N6Camera2LC18CPafStateSelfTimerE | 0x43f4bad0 | 0 | 0 | 0 | 0 |
| N6Camera2LC13CPafStateNoneE | 0x43f4b9e0 | 0 | 0 | 0 | 0 |
| N6Camera2LC17CPafStateEyeStartE | 0x43f4b9b0 | 0 | 0 | 0 | 0 |
| N6Camera2LC20CPafStateTrackSelectE | 0x43f4ba70 | 0 | 0 | 0 | 0 |

## A7 II

- Linked base: 0x43541000; address points scanned: 10.
- Raw Thumb opcode candidates: MOVW=22467, MOVT=1369.

| Class | AP absolute | Raw absolute hits | Raw offset hits | MOVW/MOVT absolute | MOVW/MOVT offset |
|---|---:|---:|---:|---:|---:|
| N6Camera2LC7PhaseAF5State14CPafStateSmileE | 0x44070f90 | 0 | 0 | 0 | 0 |
| N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE | 0x44070dd0 | 0 | 0 | 0 | 0 |
| N6Camera2LC7PhaseAF5State13CPafStateNoneE | 0x44070ed0 | 0 | 0 | 0 | 0 |
| N6Camera2LC7PhaseAF5State11CPafStateS1E | 0x44070e10 | 0 | 0 | 0 | 0 |
| N6Camera2LC7PhaseAF5State15CPafStateNormalE | 0x44070fd0 | 0 | 0 | 0 | 0 |
| N6Camera2LC7PhaseAF5State17CPafStateEyeStartE | 0x44070e50 | 0 | 0 | 0 | 0 |
| N6Camera2LC7PhaseAF5State14CPafStateEnterE | 0x44070f10 | 0 | 0 | 0 | 0 |
| N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE | 0x44071010 | 0 | 0 | 0 | 0 |
| N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE | 0x44070e90 | 0 | 0 | 0 | 0 |
| N6Camera2LC7PhaseAF5State9CPafStateE | 0x44070f50 | 0 | 0 | 0 | 0 |

## Interpretation boundary

- Exact pointer hits and MOVW/MOVT pairs are leads, not proof of executable references.
- A candidate becomes materially stronger only after its location is shown to be executable code and its control/data flow demonstrates that the resulting address is used as an object vptr.
- A negative result does not prove that the class is unused: constructors may use other address-construction idioms, relocation tables, or code outside the examined pattern.
- Do not infer EyeFocus activation or an autofocus performance gain from a candidate reference.
