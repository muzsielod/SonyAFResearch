# Probe 73 — A7S silent-state pointer-cell provenance and A7 control

## Probe definition

- **Hypothesis:** the object returned through A7S getter `0x437B38EC` and consumed at `[object+0x250]` is the state block whose setter-derived field is `0x43EA1FD4`.
- **Direct relevance:** validates whether the donor capture-policy path consumes the Silent Shutter setter state rather than an unrelated object with the same field offset.
- **Expected evidence:** exact references and writes to pointer cell `0x43EA70A0`; code-side address construction and access; evidence linking the stored pointer to `0x43EA1D84`, or an explicit static-analysis limit.
- **Exit criterion:** establish a static alias from the getter cell to the setter-derived block, or document the supported reference/writer forms and remaining uncertainty.
- **Suspension conditions:** do not repeat global displacement scans or inspect unrelated tables; stop if no supported pointer-cell writer or alias is recovered. No runtime execution, firmware modification, camera access, or hardware testing.

## Input identity

- A7: 10884172 bytes, SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54` — verified.
- A7S: 11455416 bytes, SHA-256 `b857d33879d610abd185148d676de7ea0f753af3a08389994e788d617925103e` — verified.

## Targets, references, and accesses

### A7

Targets and static words:

- setter_state_base: `0x43e2ca2c`, static word `0x0`.
- setter_state_field: `0x43e2cc4c`, static word `0x0`.

#### THUMB

- Linear-sweep instructions: 4757539.
- Literal references: 0; MOVW/MOVT pairs: 0.
- Relative-PC construction counts: {'setter_state_base': 254}.
- Exact modeled accesses: 1.

```json
{
  "exact_accesses": [
    {
      "access": "write",
      "address": "0x43785ec0",
      "base_register": "r4",
      "base_value": "0x43e2ca2c",
      "displacement": 0,
      "effective_address": "0x43e2ca2c",
      "matches_known_setter": false,
      "mnemonic": "strh",
      "mode": "thumb",
      "op_str": "r5, [r4]",
      "target_kind": "state_field"
    }
  ],
  "literal_references": [],
  "movw_movt_pairs": []
}
```


#### ARM

- Linear-sweep instructions: 2721043.
- Literal references: 0; MOVW/MOVT pairs: 0.
- Relative-PC construction counts: {}.
- Exact modeled accesses: 0.

```json
{
  "exact_accesses": [],
  "literal_references": [],
  "movw_movt_pairs": []
}
```

### A7S

Targets and static words:

- getter_pointer_cell: `0x43ea70a0`, static word `0x0`.
- setter_state_base: `0x43ea1d84`, static word `0x0`.
- setter_state_field: `0x43ea1fd4`, static word `0x0`.

#### THUMB

- Linear-sweep instructions: 5019348.
- Literal references: 0; MOVW/MOVT pairs: 0.
- Relative-PC construction counts: {'setter_state_base': 264, 'getter_pointer_cell': 122}.
- Exact modeled accesses: 5.

```json
{
  "exact_accesses": [
    {
      "access": "write",
      "address": "0x437aae82",
      "base_register": "r4",
      "base_value": "0x43ea1d84",
      "displacement": 0,
      "effective_address": "0x43ea1d84",
      "matches_known_setter": false,
      "mnemonic": "strh",
      "mode": "thumb",
      "op_str": "r5, [r4]",
      "target_kind": "state_field"
    },
    {
      "access": "read",
      "address": "0x437b3522",
      "base_register": "r3",
      "base_value": "0x43ea70a0",
      "displacement": 0,
      "effective_address": "0x43ea70a0",
      "matches_known_setter": false,
      "mnemonic": "ldr",
      "mode": "thumb",
      "op_str": "r2, [r3]",
      "target_kind": "state_base"
    },
    {
      "access": "read",
      "address": "0x437b6d0e",
      "base_register": "r3",
      "base_value": "0x43ea70a0",
      "displacement": 0,
      "effective_address": "0x43ea70a0",
      "matches_known_setter": false,
      "mnemonic": "ldr",
      "mode": "thumb",
      "op_str": "r2, [r3]",
      "target_kind": "state_base"
    },
    {
      "access": "read",
      "address": "0x437b6f6c",
      "base_register": "sb",
      "base_value": "0x43ea70a0",
      "displacement": 0,
      "effective_address": "0x43ea70a0",
      "matches_known_setter": false,
      "mnemonic": "ldr.w",
      "mode": "thumb",
      "op_str": "r3, [sb]",
      "target_kind": "state_base"
    },
    {
      "access": "read",
      "address": "0x437b75f6",
      "base_register": "r1",
      "base_value": "0x43ea70a0",
      "displacement": 0,
      "effective_address": "0x43ea70a0",
      "matches_known_setter": false,
      "mnemonic": "ldr",
      "mode": "thumb",
      "op_str": "r3, [r1]",
      "target_kind": "state_base"
    }
  ],
  "literal_references": [],
  "movw_movt_pairs": []
}
```


#### ARM

- Linear-sweep instructions: 2863854.
- Literal references: 0; MOVW/MOVT pairs: 0.
- Relative-PC construction counts: {}.
- Exact modeled accesses: 0.

```json
{
  "exact_accesses": [],
  "literal_references": [],
  "movw_movt_pairs": []
}
```

## Direct A7S consumer path

The sequence constructs the getter cell, dereferences its current value, reads `[object+0x250]`, and calls the known converter. It proves a direct consumer of the cell's object field, not that the runtime pointer aliases the setter-derived block.

```text
0x437b6f60: ldr.w sb, [pc, #0x300]
0x437b6f68: add sb, pc
0x437b6f6c: ldr.w r3, [sb]
0x437b6f70: ldr.w r0, [r3, #0x250]
0x437b6f74: bl #0x4379ec04
0x437b6f7e: str.w r0, [r7, #0x7e8]
```

## Raw pointer-word matches

Raw matches are file offsets only; they do not establish code references or runtime pointer values.

```json
{
  "A7": {
    "0x43e2ca2c": [],
    "0x43e2cc4c": []
  },
  "A7S": {
    "0x43ea1d84": [],
    "0x43ea1fd4": [],
    "0x43ea70a0": []
  }
}
```

## Interpretation and limitations

- This probe tests whether the pointer cell returned by A7S getter 0x437B38EC can be statically linked to setter-derived block 0x43EA1D84 and field 0x43EA1FD4.
- The A7S Thumb scan finds 122 relative-PC address constructions for pointer cell 0x43EA70A0 and four exact modeled reads from that cell, but no modeled write to it. At 0x437B6F60-0x437B6F74, code constructs the cell address, loads its pointer, reads object+0x250, and calls converter 0x4379EC04; this is a direct state-field consumer, but does not prove the cell contains 0x43EA1D84 at runtime.
- A7 is included as a negative control using its independently resolved setter base 0x43E2CA2C and field 0x43E2CC4C; it has no established counterpart to the A7S getter cell.
- Address constructions and accesses are limited to the modeled literal/ADD-PC, adjacent MOVW/MOVT, and simple MOV-alias forms. A matching offset or raw pointer word alone does not prove runtime identity.
- No conclusion about the A7 state object, sensor-mode semantics, electronic readout, or mechanical-curtain behavior follows unless an explicit object/call path is recovered.

## Reproducibility

Run `Probe73.py --self-test`, then `Probe73.py --output-dir <path>` with `--input-root` set to the local extracted firmware root. Use `--upload` only after reviewing the generated JSON/Markdown; it stages only this report directory on `research/a7-ilce7-silent-shutter`.
