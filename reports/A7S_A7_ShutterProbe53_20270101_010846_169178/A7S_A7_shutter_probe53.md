# Probe 53 — Mode validation and command references
Hash-verified read-only libObj analysis. MOVW matches are candidates, not proven reachable instructions or receivers. IT blocks, indirect jumps, ARM code, literal and computed IDs, and external modules are not exhaustively resolved. Dispatcher prologues are unverified.
## A7
- mode_helper: 16 instructions; 0 calls; stops [['0x720422', 'pop'], ['0x720430', 'pop'], ['0x72042c', 'pop']]; pending []
- interface_helper: 4 instructions; 0 calls; stops [['0x451338', 'outside bound']]; pending []
- 0x291: 38 MOVW candidates
- 0x768e: 10 MOVW candidates
- 0x768f: 2 MOVW candidates
- 0x9983: 10 MOVW candidates
- 0x9984: 3 MOVW candidates
- 0x9985: 3 MOVW candidates
## A7S
- mode_helper: 16 instructions; 0 calls; stops [['0x5bd7de', 'pop'], ['0x5bd7ec', 'pop'], ['0x5bd7e8', 'pop']]; pending []
- interface_helper: 4 instructions; 0 calls; stops [['0x32ae1c', 'outside bound']]; pending []
- 0x291: 23 MOVW candidates
- 0x768e: 9 MOVW candidates
- 0x768f: 2 MOVW candidates
- 0x9983: 36 MOVW candidates
- 0x9984: 4 MOVW candidates
- 0x9985: 3 MOVW candidates
