# Probe 50 — STILL_REC reference anchors
Probe 49 verified @M00F maps to model/STILL_REC in both models. This probe searches libObj for exact string pointers and Thumb PC-relative references; CAMERA is a comparison control, not an EFCS control. Raw pointers and linear disassembly are candidates, not proven registration or handler reachability. ARM and indirect references are not covered. Both libObj hashes verified.
## A7
Targets: {"0xf9553b": "@M00F", "0x1023fbe": "model/STILL_REC", "0xf954b6": "@M00B", "0x1033cb3": "model/CAMERA"}
Pointer candidates: 49
Thumb references: 1212
Symbol candidates: 16
## A7S
Targets: {"0xb9a162": "@M00F", "0xc2b763": "model/STILL_REC", "0xb9a0dd": "@M00B"}
Pointer candidates: 0
Thumb references: 15
Symbol candidates: 13
