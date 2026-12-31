# Probe 54 — Interface resolver and command contexts
Hash-verified read-only libObj analysis. MOVW matches are candidates, not proven reachable instructions or receivers. IT blocks, indirect jumps, ARM code, literal and computed IDs, and external modules are not exhaustively resolved. Dispatcher prologues are unverified.
## A7
- mode_helper: 16 instructions; 0 calls; stops [['0x720422', 'pop'], ['0x720430', 'pop'], ['0x72042c', 'pop']]; pending []
- interface_helper: 7 instructions; 1 calls; stops [['0x45f444', 'outside bound'], ['0x45134a', 'pop']]; pending []
- resolver_0x451338: 7 instructions; 1 calls; stops [['0x45f444', 'outside bound'], ['0x45134a', 'pop']]; pending []
- resolver_0x4512e0: 30 instructions; 5 calls; stops [['0x451330', 'pop']]; pending []
- resolver_0x45f444: 23 instructions; 2 calls; stops [['0x45f476', 'pop']]; pending []
- resolver_0x4512d6: 4 instructions; 1 calls; stops [['0x4512de', 'pop']]; pending []
- resolver_0x4505c2: 4 instructions; 1 calls; stops [['0x4505ca', 'pop']]; pending []
- resolver_0x44fe5e: 6 instructions; 0 calls; stops [['0x44fe68', 'it']]; pending []
- resolver_0x44fe6e: 5 instructions; 0 calls; stops [['0x44fe76', 'pop']]; pending []
- resolver_0x44fb3e: 22 instructions; 2 calls; stops [['0x44fb74', 'pop']]; pending []
- resolver_0x45f104: 26 instructions; 2 calls; stops [['0x45f148', 'pop']]; pending []
- 0x768e: 10 MOVW candidates
- 0x768f: 2 MOVW candidates
- 0x9983: 10 MOVW candidates
- 0x9984: 3 MOVW candidates
- 0x9985: 3 MOVW candidates
## A7S
- mode_helper: 16 instructions; 0 calls; stops [['0x5bd7de', 'pop'], ['0x5bd7ec', 'pop'], ['0x5bd7e8', 'pop']]; pending []
- interface_helper: 7 instructions; 1 calls; stops [['0x2ea1e4', 'outside bound'], ['0x32ae2e', 'pop']]; pending []
- resolver_0x32ae1c: 7 instructions; 1 calls; stops [['0x2ea1e4', 'outside bound'], ['0x32ae2e', 'pop']]; pending []
- resolver_0x32adc4: 30 instructions; 5 calls; stops [['0x32ae14', 'pop']]; pending []
- resolver_0x2ea1e4: 23 instructions; 2 calls; stops [['0x2ea216', 'pop']]; pending []
- resolver_0x32adb8: 4 instructions; 1 calls; stops [['0x32adc0', 'pop']]; pending []
- resolver_0x32a540: 4 instructions; 1 calls; stops [['0x32a548', 'pop']]; pending []
- resolver_0x32a066: 6 instructions; 0 calls; stops [['0x32a070', 'it']]; pending []
- resolver_0x32a076: 5 instructions; 0 calls; stops [['0x32a07e', 'pop']]; pending []
- resolver_0x329d7e: 22 instructions; 2 calls; stops [['0x329db4', 'pop']]; pending []
- resolver_0x2e9e7c: 26 instructions; 2 calls; stops [['0x2e9ec0', 'pop']]; pending []
- 0x768e: 9 MOVW candidates
- 0x768f: 2 MOVW candidates
- 0x9983: 36 MOVW candidates
- 0x9984: 4 MOVW candidates
- 0x9985: 3 MOVW candidates
## Next research steps
Compare resolver field accesses, interface selector 8 and registration candidates; classify command references using register uses and call context. Nearby calls are not proven consumers. No hardware support conclusion is implied.
