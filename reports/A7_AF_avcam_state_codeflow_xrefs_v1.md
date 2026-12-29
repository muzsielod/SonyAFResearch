# Sony A7 / A7 II AV-CAM AF state seeded control-flow scan

Read-only static analysis. Only instruction paths reachable from known AF state virtual-method entries are decoded.

| Metric | A7 | A7 II |
|---|---:|---:|
| State-method entry points | 28 | 41 |
| Decoded instructions (sum per entry) | 283 | 484 |
| Direct call edges | 38 | 63 |
| Data-address references from decoded code | 0 | 0 |

## A7

AV-CAM SHA-256: `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`

### Direct calls from state methods
- `0x20c1f8` (N6Camera2LC13CPafStateNoneE slot 9) at `0x20c22c` calls `lr`; known target: not in catalog
- `0x20c1f8` (N6Camera2LC13CPafStateNoneE slot 9) at `0x20c20e` calls `lr`; known target: not in catalog
- `0x20c23c` (N6Camera2LC14CPafStateEnterE slot 9, N6Camera2LC11CPafStateS1E slot 9, N6Camera2LC15CPafStateNormalE slot 9, N6Camera2LC18CPafStateSelfTimerE slot 9, N6Camera2LC17CPafStateEyeStartE slot 9) at `0x20c24c` calls `lr`; known target: not in catalog
- `0x20c23c` (N6Camera2LC14CPafStateEnterE slot 9, N6Camera2LC11CPafStateS1E slot 9, N6Camera2LC15CPafStateNormalE slot 9, N6Camera2LC18CPafStateSelfTimerE slot 9, N6Camera2LC17CPafStateEyeStartE slot 9) at `0x20c27c` calls `lr`; known target: not in catalog
- `0x20c23c` (N6Camera2LC14CPafStateEnterE slot 9, N6Camera2LC11CPafStateS1E slot 9, N6Camera2LC15CPafStateNormalE slot 9, N6Camera2LC18CPafStateSelfTimerE slot 9, N6Camera2LC17CPafStateEyeStartE slot 9) at `0x20c25e` calls `lr`; known target: not in catalog
- `0x20c28c` (N6Camera2LC14CPafStateSmileE slot 9) at `0x20c2ba` calls `lr`; known target: not in catalog
- `0x20c28c` (N6Camera2LC14CPafStateSmileE slot 9) at `0x20c29c` calls `lr`; known target: not in catalog
- `0x447230` (N6Camera2LC9CPafStateE slot 1, N6Camera2LC9CPafStateE slot 2, N6Camera2LC9CPafStateE slot 3, N6Camera2LC9CPafStateE slot 4, N6Camera2LC9CPafStateE slot 5, N6Camera2LC9CPafStateE slot 9) at `0x44723c` calls `0x45a150`; known target: not in catalog
- `0x447230` (N6Camera2LC9CPafStateE slot 1, N6Camera2LC9CPafStateE slot 2, N6Camera2LC9CPafStateE slot 3, N6Camera2LC9CPafStateE slot 4, N6Camera2LC9CPafStateE slot 5, N6Camera2LC9CPafStateE slot 9) at `0x447240` calls `0x44693c`; known target: not in catalog
- `0x447230` (N6Camera2LC9CPafStateE slot 1, N6Camera2LC9CPafStateE slot 2, N6Camera2LC9CPafStateE slot 3, N6Camera2LC9CPafStateE slot 4, N6Camera2LC9CPafStateE slot 5, N6Camera2LC9CPafStateE slot 9) at `0x44724c` calls `0x446280`; known target: not in catalog
- `0x5701ca` (N6Camera2LC14CPafStateEnterE slot 7, N6Camera2LC11CPafStateS1E slot 7, N6Camera2LC9CPafStateE slot 7, N6Camera2LC15CPafStateNormalE slot 7, N6Camera2LC14CPafStateSmileE slot 7, N6Camera2LC13CPafStateNoneE slot 7, N6Camera2LC17CPafStateEyeStartE slot 7, N6Camera2LC20CPafStateTrackSelectE slot 7) at `0x5701ca` calls `lr`; known target: not in catalog
- `0x5701cc` (N6Camera2LC14CPafStateEnterE slot 8, N6Camera2LC11CPafStateS1E slot 8, N6Camera2LC9CPafStateE slot 8, N6Camera2LC15CPafStateNormalE slot 8, N6Camera2LC14CPafStateSmileE slot 8, N6Camera2LC13CPafStateNoneE slot 8, N6Camera2LC17CPafStateEyeStartE slot 8, N6Camera2LC20CPafStateTrackSelectE slot 8) at `0x5701ce` calls `lr`; known target: not in catalog
- `0x5701d0` (N6Camera2LC11CPafStateS1E slot 10, N6Camera2LC9CPafStateE slot 10, N6Camera2LC15CPafStateNormalE slot 10, N6Camera2LC14CPafStateSmileE slot 10, N6Camera2LC13CPafStateNoneE slot 10, N6Camera2LC17CPafStateEyeStartE slot 10) at `0x5701d0` calls `lr`; known target: not in catalog
- `0x5701d2` (N6Camera2LC13CPafStateNoneE slot 1) at `0x5701d2` calls `lr`; known target: not in catalog
- `0x5701d4` (N6Camera2LC13CPafStateNoneE slot 2) at `0x5701d4` calls `lr`; known target: not in catalog
- `0x5701d6` (N6Camera2LC13CPafStateNoneE slot 3) at `0x5701d8` calls `lr`; known target: not in catalog
- `0x5701da` (N6Camera2LC13CPafStateNoneE slot 4) at `0x5701dc` calls `lr`; known target: not in catalog
- `0x5701de` (N6Camera2LC14CPafStateEnterE slot 2, N6Camera2LC15CPafStateNormalE slot 2, N6Camera2LC14CPafStateSmileE slot 2, N6Camera2LC18CPafStateSelfTimerE slot 2, N6Camera2LC17CPafStateEyeStartE slot 2, N6Camera2LC20CPafStateTrackSelectE slot 2) at `0x5701de` calls `lr`; known target: not in catalog
- `0x5701e0` (N6Camera2LC14CPafStateEnterE slot 3, N6Camera2LC15CPafStateNormalE slot 3, N6Camera2LC14CPafStateSmileE slot 3, N6Camera2LC18CPafStateSelfTimerE slot 3, N6Camera2LC17CPafStateEyeStartE slot 3, N6Camera2LC20CPafStateTrackSelectE slot 3) at `0x5701e2` calls `lr`; known target: not in catalog
- `0x5701e4` (N6Camera2LC13CPafStateNoneE slot 5) at `0x5701f6` calls `lr`; known target: not in catalog
- `0x5701f8` (N6Camera2LC14CPafStateEnterE slot 1, N6Camera2LC11CPafStateS1E slot 1, N6Camera2LC15CPafStateNormalE slot 1, N6Camera2LC14CPafStateSmileE slot 1, N6Camera2LC18CPafStateSelfTimerE slot 1, N6Camera2LC17CPafStateEyeStartE slot 1, N6Camera2LC20CPafStateTrackSelectE slot 1) at `0x5701fc` calls `lr`; known target: not in catalog
- `0x5701fe` (N6Camera2LC14CPafStateEnterE slot 4, N6Camera2LC11CPafStateS1E slot 4, N6Camera2LC15CPafStateNormalE slot 4, N6Camera2LC14CPafStateSmileE slot 4, N6Camera2LC18CPafStateSelfTimerE slot 4, N6Camera2LC17CPafStateEyeStartE slot 4, N6Camera2LC20CPafStateTrackSelectE slot 4) at `0x570202` calls `lr`; known target: not in catalog
- `0x570204` (N6Camera2LC14CPafStateEnterE slot 5, N6Camera2LC11CPafStateS1E slot 5, N6Camera2LC15CPafStateNormalE slot 5, N6Camera2LC18CPafStateSelfTimerE slot 5, N6Camera2LC20CPafStateTrackSelectE slot 5) at `0x570240` calls `lr`; known target: not in catalog
- `0x570204` (N6Camera2LC14CPafStateEnterE slot 5, N6Camera2LC11CPafStateS1E slot 5, N6Camera2LC15CPafStateNormalE slot 5, N6Camera2LC18CPafStateSelfTimerE slot 5, N6Camera2LC20CPafStateTrackSelectE slot 5) at `0x570218` calls `[pc, r3]`; known target: not in catalog
- `0x570242` (N6Camera2LC11CPafStateS1E slot 2) at `0x57025c` calls `lr`; known target: not in catalog
- `0x57025e` (N6Camera2LC11CPafStateS1E slot 3) at `0x570262` calls `lr`; known target: not in catalog
- `0x570264` (N6Camera2LC18CPafStateSelfTimerE slot 10) at `0x57026c` calls `lr`; known target: not in catalog
- `0x5702b2` (N6Camera2LC18CPafStateSelfTimerE slot 8) at `0x5702b4` calls `lr`; known target: not in catalog
- `0x5702b6` (N6Camera2LC20CPafStateTrackSelectE slot 10) at `0x5702da` calls `lr`; known target: not in catalog
- `0x5702b6` (N6Camera2LC20CPafStateTrackSelectE slot 10) at `0x5702d4` calls `lr`; known target: not in catalog
- `0x5702dc` (N6Camera2LC20CPafStateTrackSelectE slot 9) at `0x5702e2` calls `lr`; known target: not in catalog
- `0x5702e4` (N6Camera2LC17CPafStateEyeStartE slot 5) at `0x5702fa` calls `lr`; known target: not in catalog
- `0x5702fc` (N6Camera2LC14CPafStateSmileE slot 5) at `0x570312` calls `lr`; known target: not in catalog
- `0x570314` (N6Camera2LC14CPafStateEnterE slot 10) at `0x570328` calls `0x56ee78`; known target: not in catalog
- `0x570340` (N6Camera2LC14CPafStateEnterE slot 6, N6Camera2LC11CPafStateS1E slot 6, N6Camera2LC9CPafStateE slot 6, N6Camera2LC15CPafStateNormalE slot 6, N6Camera2LC14CPafStateSmileE slot 6, N6Camera2LC18CPafStateSelfTimerE slot 6, N6Camera2LC13CPafStateNoneE slot 6, N6Camera2LC17CPafStateEyeStartE slot 6, N6Camera2LC20CPafStateTrackSelectE slot 6) at `0x570348` calls `0x56ee78`; known target: not in catalog
- `0x570340` (N6Camera2LC14CPafStateEnterE slot 6, N6Camera2LC11CPafStateS1E slot 6, N6Camera2LC9CPafStateE slot 6, N6Camera2LC15CPafStateNormalE slot 6, N6Camera2LC14CPafStateSmileE slot 6, N6Camera2LC18CPafStateSelfTimerE slot 6, N6Camera2LC13CPafStateNoneE slot 6, N6Camera2LC17CPafStateEyeStartE slot 6, N6Camera2LC20CPafStateTrackSelectE slot 6) at `0x570352` calls `0x56ee78`; known target: not in catalog
- `0x570340` (N6Camera2LC14CPafStateEnterE slot 6, N6Camera2LC11CPafStateS1E slot 6, N6Camera2LC9CPafStateE slot 6, N6Camera2LC15CPafStateNormalE slot 6, N6Camera2LC14CPafStateSmileE slot 6, N6Camera2LC18CPafStateSelfTimerE slot 6, N6Camera2LC13CPafStateNoneE slot 6, N6Camera2LC17CPafStateEyeStartE slot 6, N6Camera2LC20CPafStateTrackSelectE slot 6) at `0x57037e` calls `r3`; known target: not in catalog
- `0x570340` (N6Camera2LC14CPafStateEnterE slot 6, N6Camera2LC11CPafStateS1E slot 6, N6Camera2LC9CPafStateE slot 6, N6Camera2LC15CPafStateNormalE slot 6, N6Camera2LC14CPafStateSmileE slot 6, N6Camera2LC18CPafStateSelfTimerE slot 6, N6Camera2LC13CPafStateNoneE slot 6, N6Camera2LC17CPafStateEyeStartE slot 6, N6Camera2LC20CPafStateTrackSelectE slot 6) at `0x57039a` calls `r3`; known target: not in catalog

### State-method references to known data addresses
- No matching references found along decoded state-method paths.

## A7 II

AV-CAM SHA-256: `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`

### Direct calls from state methods
- `0x35cdcc` (N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 13) at `0x35ce02` calls `lr`; known target: not in catalog
- `0x35cdcc` (N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 13) at `0x35cde2` calls `lr`; known target: not in catalog
- `0x35ce10` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 13, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 13, N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 13, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 13, N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 13, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 13) at `0x35ce28` calls `lr`; known target: not in catalog
- `0x35ce10` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 13, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 13, N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 13, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 13, N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 13, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 13) at `0x35ce3a` calls `lr`; known target: not in catalog
- `0x35ce10` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 13, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 13, N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 13, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 13, N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 13, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 13) at `0x35ce5a` calls `lr`; known target: not in catalog
- `0x35ce68` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 13) at `0x35ce78` calls `lr`; known target: not in catalog
- `0x35ce68` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 13) at `0x35ce98` calls `lr`; known target: not in catalog
- `0x35cea8` (N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 1) at `0x35cec0` calls `0x5fef66`; known target: not in catalog
- `0x35ced4` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 5) at `0x35cefa` calls `0x2f09d0`; known target: not in catalog
- `0x35ced4` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 5) at `0x35cf34` calls `0x230cf4`; known target: not in catalog
- `0x35ced4` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 5) at `0x35cf10` calls `0x230cf4`; known target: not in catalog
- `0x35ced4` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 5) at `0x230d6a` calls `0x5dd8ec`; known target: not in catalog
- `0x35ced4` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 5) at `0x230d7c` calls `0x23848`; known target: not in catalog
- `0x35ced4` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 5) at `0x230dc0` calls `0x23848`; known target: not in catalog
- `0x35ced4` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 5) at `0x230d98` calls `0x230c54`; known target: not in catalog
- `0x35ced4` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 5) at `0x230daa` calls `0x230c98`; known target: not in catalog
- `0x35ced4` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 5) at `0x230db2` calls `0x23784`; known target: not in catalog
- `0x35ced4` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 5) at `0x230d4e` calls `0x5dd8ec`; known target: not in catalog
- `0x35ced4` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 5) at `0x230dda` calls `0x230c54`; known target: not in catalog
- `0x35ced4` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 5) at `0x230de0` calls `0x230c98`; known target: not in catalog
- `0x35ced4` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 5) at `0x230de8` calls `0x237a0`; known target: not in catalog
- `0x35ced4` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 5) at `0x230df0` calls `0x23864`; known target: not in catalog
- `0x4a4fd8` (N6Camera2LC7PhaseAF5State9CPafStateE slot 4, N6Camera2LC7PhaseAF5State9CPafStateE slot 6, N6Camera2LC7PhaseAF5State9CPafStateE slot 7, N6Camera2LC7PhaseAF5State9CPafStateE slot 13) at `0x4a4fe4` calls `0x4b8094`; known target: not in catalog
- `0x4a4fd8` (N6Camera2LC7PhaseAF5State9CPafStateE slot 4, N6Camera2LC7PhaseAF5State9CPafStateE slot 6, N6Camera2LC7PhaseAF5State9CPafStateE slot 7, N6Camera2LC7PhaseAF5State9CPafStateE slot 13) at `0x4a4fe8` calls `0x4a46e4`; known target: not in catalog
- `0x4a4fd8` (N6Camera2LC7PhaseAF5State9CPafStateE slot 4, N6Camera2LC7PhaseAF5State9CPafStateE slot 6, N6Camera2LC7PhaseAF5State9CPafStateE slot 7, N6Camera2LC7PhaseAF5State9CPafStateE slot 13) at `0x4a4ff4` calls `0x4a4028`; known target: not in catalog
- `0x618e18` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 2, N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 2, N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 2, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 2, N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 2, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 2, N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 2, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 2, N6Camera2LC7PhaseAF5State9CPafStateE slot 2) at `0x618e1a` calls `lr`; known target: not in catalog
- `0x618e1c` (N6Camera2LC7PhaseAF5State9CPafStateE slot 3) at `0x618e1e` calls `lr`; known target: not in catalog
- `0x618e20` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 5, N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 5, N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 5, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 5, N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 5, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 5, N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 5, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 5, N6Camera2LC7PhaseAF5State9CPafStateE slot 5) at `0x618e20` calls `lr`; known target: not in catalog
- `0x618e22` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 9, N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 9, N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 9, N6Camera2LC7PhaseAF5State11CPafStateS1E slot 9, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 9, N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 9, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 9, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 9, N6Camera2LC7PhaseAF5State9CPafStateE slot 9) at `0x618e22` calls `lr`; known target: not in catalog
- `0x618e24` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 10, N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 10, N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 10, N6Camera2LC7PhaseAF5State11CPafStateS1E slot 10, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 10, N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 10, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 10, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 10, N6Camera2LC7PhaseAF5State9CPafStateE slot 10) at `0x618e26` calls `lr`; known target: not in catalog
- `0x618e28` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 11, N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 11, N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 11, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 11, N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 11, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 11, N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 11, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 11, N6Camera2LC7PhaseAF5State9CPafStateE slot 11) at `0x618e2a` calls `lr`; known target: not in catalog
- `0x618e2c` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 12, N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 12, N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 12, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 12, N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 12, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 12, N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 12, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 12, N6Camera2LC7PhaseAF5State9CPafStateE slot 12) at `0x618e2e` calls `lr`; known target: not in catalog
- `0x618e30` (N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 3) at `0x618e32` calls `lr`; known target: not in catalog
- `0x618e34` (N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 4) at `0x618e34` calls `lr`; known target: not in catalog
- `0x618e36` (N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 6) at `0x618e38` calls `lr`; known target: not in catalog
- `0x618e3a` (N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 3) at `0x618e3c` calls `lr`; known target: not in catalog
- `0x618e3e` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 2) at `0x618e42` calls `lr`; known target: not in catalog
- `0x618e44` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 3) at `0x618e46` calls `lr`; known target: not in catalog
- `0x618e48` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 11) at `0x618e4c` calls `lr`; known target: not in catalog
- `0x618e4e` (N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 3) at `0x618e50` calls `lr`; known target: not in catalog
- `0x618e52` (N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 3) at `0x618e54` calls `lr`; known target: not in catalog
- `0x618e56` (N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 3) at `0x618e58` calls `lr`; known target: not in catalog
- `0x618e5a` (N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 3) at `0x618e5c` calls `lr`; known target: not in catalog
- `0x618e5e` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 3) at `0x618e60` calls `lr`; known target: not in catalog
- `0x618e62` (N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 3) at `0x618e64` calls `lr`; known target: not in catalog
- `0x618e66` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 1, N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 1, N6Camera2LC7PhaseAF5State11CPafStateS1E slot 1, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 1, N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 1, N6Camera2LC7PhaseAF5State9CPafStateE slot 1) at `0x618e72` calls `r3`; known target: not in catalog
- `0x618e86` (N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 7) at `0x618e98` calls `lr`; known target: not in catalog
- `0x618e9a` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 4, N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 4, N6Camera2LC7PhaseAF5State11CPafStateS1E slot 4, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 4, N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 4, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 4, N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 4, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 4) at `0x618e9e` calls `lr`; known target: not in catalog
- `0x618ea0` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 6, N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 6, N6Camera2LC7PhaseAF5State11CPafStateS1E slot 6, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 6, N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 6, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 6, N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 6, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 6) at `0x618ea4` calls `lr`; known target: not in catalog
- `0x618ea6` (N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 7, N6Camera2LC7PhaseAF5State11CPafStateS1E slot 7, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 7, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 7, N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 7, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 7) at `0x618ee2` calls `lr`; known target: not in catalog
- `0x618ea6` (N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 7, N6Camera2LC7PhaseAF5State11CPafStateS1E slot 7, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 7, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 7, N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 7, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 7) at `0x618eba` calls `[pc, r3]`; known target: not in catalog
- `0x618ee4` (N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 1) at `0x618ee8` calls `0x618e66`; known target: virtual_method_code_offset N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 1; virtual_method_code_offset N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 1; virtual_method_code_offset N6Camera2LC7PhaseAF5State11CPafStateS1E slot 1; virtual_method_code_offset N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 1
- `0x618f38` (N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 10) at `0x618f3a` calls `lr`; known target: not in catalog
- `0x618f3c` (N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 13) at `0x618f42` calls `lr`; known target: not in catalog
- `0x618f44` (N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 7) at `0x618f5a` calls `lr`; known target: not in catalog
- `0x618f5c` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 7) at `0x618f72` calls `lr`; known target: not in catalog
- `0x618f74` (N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 1) at `0x618f84` calls `lr`; known target: not in catalog
- `0x618f86` (N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 1) at `0x618f8e` calls `0x5fef66`; known target: not in catalog
- `0x618f96` (N6Camera2LC7PhaseAF5State11CPafStateS1E slot 12) at `0x618f9c` calls `0x62a910`; known target: not in catalog
- `0x618fc8` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 8, N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 8, N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 8, N6Camera2LC7PhaseAF5State11CPafStateS1E slot 8, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 8, N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 8, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 8, N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 8, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 8, N6Camera2LC7PhaseAF5State9CPafStateE slot 8) at `0x618fd0` calls `0x5ff824`; known target: not in catalog
- `0x618fc8` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 8, N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 8, N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 8, N6Camera2LC7PhaseAF5State11CPafStateS1E slot 8, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 8, N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 8, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 8, N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 8, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 8, N6Camera2LC7PhaseAF5State9CPafStateE slot 8) at `0x618ffc` calls `r3`; known target: not in catalog
- `0x618fc8` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 8, N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 8, N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 8, N6Camera2LC7PhaseAF5State11CPafStateS1E slot 8, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 8, N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 8, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 8, N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 8, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 8, N6Camera2LC7PhaseAF5State9CPafStateE slot 8) at `0x619006` calls `r3`; known target: not in catalog
- `0x618fc8` (N6Camera2LC7PhaseAF5State14CPafStateSmileE slot 8, N6Camera2LC7PhaseAF5State20CPafStateTrackSelectE slot 8, N6Camera2LC7PhaseAF5State13CPafStateNoneE slot 8, N6Camera2LC7PhaseAF5State11CPafStateS1E slot 8, N6Camera2LC7PhaseAF5State15CPafStateNormalE slot 8, N6Camera2LC7PhaseAF5State17CPafStateEyeStartE slot 8, N6Camera2LC7PhaseAF5State14CPafStateEnterE slot 8, N6Camera2LC7PhaseAF5State18CPafStateSelfTimerE slot 8, N6Camera2LC7PhaseAF5State17CPafStateEyeFocusE slot 8, N6Camera2LC7PhaseAF5State9CPafStateE slot 8) at `0x619010` calls `r3`; known target: not in catalog

### State-method references to known data addresses
- No matching references found along decoded state-method paths.

## Limits

- This is not a whole-image function discovery pass. It cannot prove that a constructor/factory absent from the known method graph does not exist.
- Direct calls are recorded but not followed; indirect dispatch, TBB/TBH jump tables, runtime relocations, and data-driven state tables need separate analysis.
- Decoded methods provide a stronger code/data distinction than scanning raw bytes, but runtime execution and autofocus performance are not established.
