# A7 / A7S Silent-Shutter Probe 9

Generated: `2026-12-30T09:01:12+00:00` UTC
Python: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\tools\fwtool-repackaged-pr57\.venv\Scripts\python.exe` (3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)])
Capstone: `5.0.7`

Read-only static analysis. Firmware inputs were hash-verified and not modified.

## Question

Probe 8 found four Thumb-tagged function-pointer words referencing four of the five wrappers, but no direct BL/BLX callers to any wrapper. Probe 9 inspects the data around those words and searches for code references and indirect-dispatch context.

## Wrapper pointer references

| Wrapper | Raw references | Data locations |
|---|---:|---|
| `0x437BB984` (lookup_caller_1) | 1 | 0x43F73378 |
| `0x437BBC78` (lookup_caller_2) | 1 | 0x43F733A8 |
| `0x437BC0C8` (lookup_caller_3) | 1 | 0x43F73440 |
| `0x43846310` (lookup_caller_4) | 0 | â€” |
| `0x43846B80` (lookup_caller_5) | 1 | 0x43F88C6C |

## Aligned data windows

### Window 1: slot `0x43F73378`

| Data VA | Raw word | Points into image | Wrapper target |
|---|---|---|---|
| `0x43F73328` | `0x43F88BC0` | yes | `â€”` |
| `0x43F7332C` | `0x43F7336C` | yes | `â€”` |
| `0x43F73330` | `0x43F733E8` | yes | `â€”` |
| `0x43F73334` | `0x43F88C60` | yes | `â€”` |
| `0x43F73338` | `0x43F88BA8` | yes | `â€”` |
| `0x43F7333C` | `0x43F88C00` | yes | `â€”` |
| `0x43F73340` | `0x43F88BE8` | yes | `â€”` |
| `0x43F73344` | `0x43F88C90` | yes | `â€”` |
| `0x43F73348` | `0x43F88C30` | yes | `â€”` |
| `0x43F7334C` | `0x43F88C78` | yes | `â€”` |
| `0x43F73350` | `0x43F733B4` | yes | `â€”` |
| `0x43F73354` | `0x43F73418` | yes | `â€”` |
| `0x43F73358` | `0x43F73400` | yes | `â€”` |
| `0x43F7335C` | `0x43F73434` | yes | `â€”` |
| `0x43F73360` | `0x43F7339C` | yes | `â€”` |
| `0x43F73364` | `0x43F88C18` | yes | `â€”` |
| `0x43F73368` | `0x43F733D0` | yes | `â€”` |
| `0x43F7336C` | `0x00000003` | no | `â€”` |
| `0x43F73370` | `0x00000000` | no | `â€”` |
| `0x43F73374` | `0x00000000` | no | `â€”` |
| `0x43F73378` | `0x437BB985` | yes | `lookup_caller_1` |
| `0x43F7337C` | `0x00000000` | no | `â€”` |
| `0x43F73380` | `0x43ABA961` | yes | `â€”` |
| `0x43F73384` | `0x00000000` | no | `â€”` |
| `0x43F73388` | `0x00000000` | no | `â€”` |
| `0x43F7338C` | `0x00000000` | no | `â€”` |
| `0x43F73390` | `0x43ABAA03` | yes | `â€”` |
| `0x43F73394` | `0x00000000` | no | `â€”` |
| `0x43F73398` | `0x43ABAA05` | yes | `â€”` |
| `0x43F7339C` | `0x00000010` | no | `â€”` |
| `0x43F733A0` | `0x00000000` | no | `â€”` |
| `0x43F733A4` | `0x00000000` | no | `â€”` |
| `0x43F733A8` | `0x437BBC79` | yes | `lookup_caller_2` |
| `0x43F733AC` | `0x00000000` | no | `â€”` |
| `0x43F733B0` | `0x43ABAA7D` | yes | `â€”` |
| `0x43F733B4` | `0x0000000C` | no | `â€”` |
| `0x43F733B8` | `0x43ABAABF` | yes | `â€”` |
| `0x43F733BC` | `0x43ABAB3D` | yes | `â€”` |
| `0x43F733C0` | `0x43ABAAFD` | yes | `â€”` |
| `0x43F733C4` | `0x437BBEFD` | yes | `â€”` |
| `0x43F733C8` | `0x43ABAAC5` | yes | `â€”` |

### Window 2: slot `0x43F733A8`

| Data VA | Raw word | Points into image | Wrapper target |
|---|---|---|---|
| `0x43F73358` | `0x43F73400` | yes | `â€”` |
| `0x43F7335C` | `0x43F73434` | yes | `â€”` |
| `0x43F73360` | `0x43F7339C` | yes | `â€”` |
| `0x43F73364` | `0x43F88C18` | yes | `â€”` |
| `0x43F73368` | `0x43F733D0` | yes | `â€”` |
| `0x43F7336C` | `0x00000003` | no | `â€”` |
| `0x43F73370` | `0x00000000` | no | `â€”` |
| `0x43F73374` | `0x00000000` | no | `â€”` |
| `0x43F73378` | `0x437BB985` | yes | `lookup_caller_1` |
| `0x43F7337C` | `0x00000000` | no | `â€”` |
| `0x43F73380` | `0x43ABA961` | yes | `â€”` |
| `0x43F73384` | `0x00000000` | no | `â€”` |
| `0x43F73388` | `0x00000000` | no | `â€”` |
| `0x43F7338C` | `0x00000000` | no | `â€”` |
| `0x43F73390` | `0x43ABAA03` | yes | `â€”` |
| `0x43F73394` | `0x00000000` | no | `â€”` |
| `0x43F73398` | `0x43ABAA05` | yes | `â€”` |
| `0x43F7339C` | `0x00000010` | no | `â€”` |
| `0x43F733A0` | `0x00000000` | no | `â€”` |
| `0x43F733A4` | `0x00000000` | no | `â€”` |
| `0x43F733A8` | `0x437BBC79` | yes | `lookup_caller_2` |
| `0x43F733AC` | `0x00000000` | no | `â€”` |
| `0x43F733B0` | `0x43ABAA7D` | yes | `â€”` |
| `0x43F733B4` | `0x0000000C` | no | `â€”` |
| `0x43F733B8` | `0x43ABAABF` | yes | `â€”` |
| `0x43F733BC` | `0x43ABAB3D` | yes | `â€”` |
| `0x43F733C0` | `0x43ABAAFD` | yes | `â€”` |
| `0x43F733C4` | `0x437BBEFD` | yes | `â€”` |
| `0x43F733C8` | `0x43ABAAC5` | yes | `â€”` |
| `0x43F733CC` | `0x00000000` | no | `â€”` |
| `0x43F733D0` | `0x00000012` | no | `â€”` |
| `0x43F733D4` | `0x00000000` | no | `â€”` |
| `0x43F733D8` | `0x00000000` | no | `â€”` |
| `0x43F733DC` | `0x43ABAB7F` | yes | `â€”` |
| `0x43F733E0` | `0x00000000` | no | `â€”` |
| `0x43F733E4` | `0x43ABAB41` | yes | `â€”` |
| `0x43F733E8` | `0x00000004` | no | `â€”` |
| `0x43F733EC` | `0x00000000` | no | `â€”` |
| `0x43F733F0` | `0x00000000` | no | `â€”` |
| `0x43F733F4` | `0x43ABABF3` | yes | `â€”` |
| `0x43F733F8` | `0x00000000` | no | `â€”` |

### Window 3: slot `0x43F73440`

| Data VA | Raw word | Points into image | Wrapper target |
|---|---|---|---|
| `0x43F733F0` | `0x00000000` | no | `â€”` |
| `0x43F733F4` | `0x43ABABF3` | yes | `â€”` |
| `0x43F733F8` | `0x00000000` | no | `â€”` |
| `0x43F733FC` | `0x43ABAB87` | yes | `â€”` |
| `0x43F73400` | `0x0000000E` | no | `â€”` |
| `0x43F73404` | `0x00000000` | no | `â€”` |
| `0x43F73408` | `0x00000000` | no | `â€”` |
| `0x43F7340C` | `0x00000000` | no | `â€”` |
| `0x43F73410` | `0x00000000` | no | `â€”` |
| `0x43F73414` | `0x43ABAC0F` | yes | `â€”` |
| `0x43F73418` | `0x0000000D` | no | `â€”` |
| `0x43F7341C` | `0x00000000` | no | `â€”` |
| `0x43F73420` | `0x00000000` | no | `â€”` |
| `0x43F73424` | `0x00000000` | no | `â€”` |
| `0x43F73428` | `0x00000000` | no | `â€”` |
| `0x43F7342C` | `0x43ABAC45` | yes | `â€”` |
| `0x43F73430` | `0x00000002` | no | `â€”` |
| `0x43F73434` | `0x0000000F` | no | `â€”` |
| `0x43F73438` | `0x437BBF79` | yes | `â€”` |
| `0x43F7343C` | `0x00000000` | no | `â€”` |
| `0x43F73440` | `0x437BC0C9` | yes | `lookup_caller_3` |
| `0x43F73444` | `0x00000000` | no | `â€”` |
| `0x43F73448` | `0x437BBF89` | yes | `â€”` |
| `0x43F7344C` | `0x00020486` | no | `â€”` |
| `0x43F73450` | `0x43E3E0CC` | yes | `â€”` |
| `0x43F73454` | `0x00020487` | no | `â€”` |
| `0x43F73458` | `0x43E3E0CE` | yes | `â€”` |
| `0x43F7345C` | `0x00020488` | no | `â€”` |
| `0x43F73460` | `0x43E3E0D0` | yes | `â€”` |
| `0x43F73464` | `0x00020489` | no | `â€”` |
| `0x43F73468` | `0x43E3E0D2` | yes | `â€”` |
| `0x43F7346C` | `0x0002048A` | no | `â€”` |
| `0x43F73470` | `0x43E3E0D4` | yes | `â€”` |
| `0x43F73474` | `0x0002048B` | no | `â€”` |
| `0x43F73478` | `0x43E3E0D8` | yes | `â€”` |
| `0x43F7347C` | `0x0002048C` | no | `â€”` |
| `0x43F73480` | `0x43E3E0DA` | yes | `â€”` |
| `0x43F73484` | `0x0002048D` | no | `â€”` |
| `0x43F73488` | `0x43E3E0DC` | yes | `â€”` |
| `0x43F7348C` | `0x00020486` | no | `â€”` |
| `0x43F73490` | `0x43E3E0CC` | yes | `â€”` |

### Window 4: slot `0x43F88C6C`

| Data VA | Raw word | Points into image | Wrapper target |
|---|---|---|---|
| `0x43F88C1C` | `0x00000000` | no | `â€”` |
| `0x43F88C20` | `0x00000000` | no | `â€”` |
| `0x43F88C24` | `0x43AD8CB7` | yes | `â€”` |
| `0x43F88C28` | `0x00000000` | no | `â€”` |
| `0x43F88C2C` | `0x43AD8C85` | yes | `â€”` |
| `0x43F88C30` | `0x0000000A` | no | `â€”` |
| `0x43F88C34` | `0x00000000` | no | `â€”` |
| `0x43F88C38` | `0x00000000` | no | `â€”` |
| `0x43F88C3C` | `0x00000000` | no | `â€”` |
| `0x43F88C40` | `0x00000000` | no | `â€”` |
| `0x43F88C44` | `0x43AD8CBB` | yes | `â€”` |
| `0x43F88C48` | `0x00000001` | no | `â€”` |
| `0x43F88C4C` | `0x00000000` | no | `â€”` |
| `0x43F88C50` | `0x00000000` | no | `â€”` |
| `0x43F88C54` | `0x43AD8D9F` | yes | `â€”` |
| `0x43F88C58` | `0x00000000` | no | `â€”` |
| `0x43F88C5C` | `0x43AD8D0F` | yes | `â€”` |
| `0x43F88C60` | `0x00000005` | no | `â€”` |
| `0x43F88C64` | `0x00000000` | no | `â€”` |
| `0x43F88C68` | `0x00000000` | no | `â€”` |
| `0x43F88C6C` | `0x43846B81` | yes | `lookup_caller_5` |
| `0x43F88C70` | `0x00000000` | no | `â€”` |
| `0x43F88C74` | `0x43AD8EDD` | yes | `â€”` |
| `0x43F88C78` | `0x0000000B` | no | `â€”` |
| `0x43F88C7C` | `0x00000000` | no | `â€”` |
| `0x43F88C80` | `0x00000000` | no | `â€”` |
| `0x43F88C84` | `0x00000000` | no | `â€”` |
| `0x43F88C88` | `0x00000000` | no | `â€”` |
| `0x43F88C8C` | `0x43AD8F4B` | yes | `â€”` |
| `0x43F88C90` | `0x00000009` | no | `â€”` |
| `0x43F88C94` | `0x00000000` | no | `â€”` |
| `0x43F88C98` | `0x00000000` | no | `â€”` |
| `0x43F88C9C` | `0x00000000` | no | `â€”` |
| `0x43F88CA0` | `0x00000000` | no | `â€”` |
| `0x43F88CA4` | `0x43AD8F8B` | yes | `â€”` |
| `0x43F88CA8` | `0x43E89948` | yes | `â€”` |
| `0x43F88CAC` | `0x43E89949` | yes | `â€”` |
| `0x43F88CB0` | `0x43E8994A` | yes | `â€”` |
| `0x43F88CB4` | `0x43E8994B` | yes | `â€”` |
| `0x43F88CB8` | `0x43E8994C` | yes | `â€”` |
| `0x43F88CBC` | `0x43E8994D` | yes | `â€”` |

## Contiguous pointer-word clusters

- `0x43F73328` to (exclusive) `0x43F7336C`: 17 consecutive image-pointer words; wrapper entries: none.
- `0x43F73378` to (exclusive) `0x43F7337C`: 1 consecutive image-pointer words; wrapper entries: lookup_caller_1.
- `0x43F733A8` to (exclusive) `0x43F733AC`: 1 consecutive image-pointer words; wrapper entries: lookup_caller_2.
- `0x43F733B8` to (exclusive) `0x43F733CC`: 5 consecutive image-pointer words; wrapper entries: none.
- `0x43F73440` to (exclusive) `0x43F73444`: 1 consecutive image-pointer words; wrapper entries: lookup_caller_3.
- `0x43F88C6C` to (exclusive) `0x43F88C70`: 1 consecutive image-pointer words; wrapper entries: lookup_caller_5.
- `0x43F88CA4` to (exclusive) `0x43F88CC0`: 7 consecutive image-pointer words; wrapper entries: none.

## LDR-literal / ADR references to candidate slots and bases

No 16-bit LDR-literal, ADR, or recognized 32-bit LDR-literal instruction resolved to a candidate address.

## Recovered code-reference contexts

## A7 wrapper code windows

### `0x437BB984` â€” lookup_caller_1

```text
0x437BB984  2d e9 f0 4f  push.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x437BB988  93 b0        sub        sp, #0x4c
0x437BB98A  1d 46        mov        r5, r3
0x437BB98C  91 46        mov        sb, r2
0x437BB98E  1f 9b        ldr        r3, [sp, #0x7c]
0x437BB990  0c 46        mov        r4, r1
0x437BB992  1e 9a        ldr        r2, [sp, #0x78]
0x437BB994  b6 48        ldr        r0, [pc, #0x2d8]
0x437BB996  0a 93        str        r3, [sp, #0x28]
0x437BB998  24 9b        ldr        r3, [sp, #0x90]
0x437BB99A  78 44        add        r0, pc
0x437BB99C  0f 92        str        r2, [sp, #0x3c]
0x437BB99E  09 90        str        r0, [sp, #0x24]
0x437BB9A0  21 98        ldr        r0, [sp, #0x84]
0x437BB9A2  23 9a        ldr        r2, [sp, #0x8c]
0x437BB9A4  0d 93        str        r3, [sp, #0x34]
0x437BB9A6  27 9b        ldr        r3, [sp, #0x9c]
0x437BB9A8  0b 90        str        r0, [sp, #0x2c]
0x437BB9AA  0c 92        str        r2, [sp, #0x30]
0x437BB9AC  25 98        ldr        r0, [sp, #0x94]
0x437BB9AE  26 9a        ldr        r2, [sp, #0x98]
0x437BB9B0  11 93        str        r3, [sp, #0x44]
0x437BB9B2  91 f8 68 32  ldrb.w     r3, [r1, #0x268]
0x437BB9B6  dd f8 70 a0  ldr.w      sl, [sp, #0x70]
0x437BB9BA  dd f8 74 80  ldr.w      r8, [sp, #0x74]
0x437BB9BE  dd f8 80 b0  ldr.w      fp, [sp, #0x80]
0x437BB9C2  22 9e        ldr        r6, [sp, #0x88]
0x437BB9C4  10 90        str        r0, [sp, #0x40]
0x437BB9C6  0e 92        str        r2, [sp, #0x38]
0x437BB9C8  00 2b        cmp        r3, #0
0x437BB9CA  40 f0 4d 81  bne.w      #0x437bbc68
0x437BB9CE  91 f8 69 c2  ldrb.w     ip, [r1, #0x269]
0x437BB9D2  bc f1 00 0f  cmp.w      ip, #0
0x437BB9D6  40 f0 47 81  bne.w      #0x437bbc68
0x437BB9DA  61 46        mov        r1, ip
0x437BB9DC  24 20        movs       r0, #0x24
0x437BB9DE  cd f8 20 c0  str.w      ip, [sp, #0x20]
0x437BB9E2  80 f0 99 fc  bl         #0x4383c318
0x437BB9E6  42 46        mov        r2, r8
0x437BB9E8  33 46        mov        r3, r6
0x437BB9EA  20 46        mov        r0, r4
0x437BB9EC  29 46        mov        r1, r5
0x437BB9EE  cd f8 00 a0  str.w      sl, [sp]
0x437BB9F2  07 f0 ad fd  bl         #0x437c3550
0x437BB9F6  24 20        movs       r0, #0x24
0x437BB9F8  01 21        movs       r1, #1
0x437BB9FA  80 f0 8d fc  bl         #0x4383c318
0x437BB9FE  dd f8 20 c0  ldr.w      ip, [sp, #0x20]
0x437BBA02  25 20        movs       r0, #0x25
0x437BBA04  61 46        mov        r1, ip
0x437BBA06  80 f0 87 fc  bl         #0x4383c318
0x437BBA0A  20 46        mov        r0, r4
0x437BBA0C  8a f0 6e fb  bl         #0x438460ec
0x437BBA10  25 20        movs       r0, #0x25
0x437BBA12  01 21        movs       r1, #1
0x437BBA14  80 f0 80 fc  bl         #0x4383c318
0x437BBA18  e7 7a        ldrb       r7, [r4, #0xb]
0x437BBA1A  dd f8 20 c0  ldr.w      ip, [sp, #0x20]
0x437BBA1E  01 2f        cmp        r7, #1
0x437BBA20  0d d1        bne        #0x437bba3e
0x437BBA22  61 46        mov        r1, ip
0x437BBA24  26 20        movs       r0, #0x26
0x437BBA26  80 f0 77 fc  bl         #0x4383c318
0x437BBA2A  20 46        mov        r0, r4
0x437BBA2C  31 46        mov        r1, r6
0x437BBA2E  0e 9a        ldr        r2, [sp, #0x38]
0x437BBA30  4b 46        mov        r3, sb
0x437BBA32  03 f0 19 fa  bl         #0x437bee68
0x437BBA36  26 20        movs       r0, #0x26
0x437BBA38  39 46        mov        r1, r7
0x437BBA3A  80 f0 6d fc  bl         #0x4383c318
0x437BBA3E  09 98        ldr        r0, [sp, #0x24]
0x437BBA40  8c 4b        ldr        r3, [pc, #0x230]
0x437BBA42  e7 7a        ldrb       r7, [r4, #0xb]
0x437BBA44  c3 58        ldr        r3, [r0, r3]
0x437BBA46  01 2f        cmp        r7, #1
0x437BBA48  09 93        str        r3, [sp, #0x24]
0x437BBA4A  36 d1        bne        #0x437bbaba
0x437BBA4C  28 20        movs       r0, #0x28
0x437BBA4E  00 21        movs       r1, #0
0x437BBA50  80 f0 62 fc  bl         #0x4383c318
0x437BBA54  0a 9a        ldr        r2, [sp, #0x28]
0x437BBA56  0b 9b        ldr        r3, [sp, #0x2c]
0x437BBA58  20 46        mov        r0, r4
0x437BBA5A  49 46        mov        r1, sb
0x437BBA5C  00 92        str        r2, [sp]
0x437BBA5E  32 46        mov        r2, r6
0x437BBA60  01 93        str        r3, [sp, #4]
0x437BBA62  2b 46        mov        r3, r5
0x437BBA64  0e f0 16 fe  bl         #0x437ca694
0x437BBA68  28 20        movs       r0, #0x28
0x437BBA6A  39 46        mov        r1, r7
0x437BBA6C  80 f0 54 fc  bl         #0x4383c318
0x437BBA70  29 20        movs       r0, #0x29
0x437BBA72  00 21        movs       r1, #0
0x437BBA74  80 f0 50 fc  bl         #0x4383c318
0x437BBA78  09 98        ldr        r0, [sp, #0x24]
0x437BBA7A  90 f8 ca 30  ldrb.w     r3, [r0, #0xca]
0x437BBA7E  01 2b        cmp        r3, #1
0x437BBA80  09 d1        bne        #0x437bba96
0x437BBA82  0a 9a        ldr        r2, [sp, #0x28]
```

### `0x437BBC78` â€” lookup_caller_2

```text
0x437BBC78  2d e9 f0 4f  push.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x437BBC7C  1d 46        mov        r5, r3
0x437BBC7E  df f8 6c 82  ldr.w      r8, [pc, #0x26c]
0x437BBC82  8b b0        sub        sp, #0x2c
0x437BBC84  9a 4b        ldr        r3, [pc, #0x268]
0x437BBC86  0c 46        mov        r4, r1
0x437BBC88  f8 44        add        r8, pc
0x437BBC8A  17 46        mov        r7, r2
0x437BBC8C  dd f8 50 90  ldr.w      sb, [sp, #0x50]
0x437BBC90  58 f8 03 30  ldr.w      r3, [r8, r3]
0x437BBC94  dd f8 64 a0  ldr.w      sl, [sp, #0x64]
0x437BBC98  1a 9e        ldr        r6, [sp, #0x68]
0x437BBC9A  b3 f8 dc 10  ldrh.w     r1, [r3, #0xdc]
0x437BBC9E  09 93        str        r3, [sp, #0x24]
0x437BBCA0  09 b9        cbnz       r1, #0x437bbca6
0x437BBCA2  b4 f8 0c 15  ldrh.w     r1, [r4, #0x50c]
0x437BBCA6  09 98        ldr        r0, [sp, #0x24]
0x437BBCA8  b0 f8 de 30  ldrh.w     r3, [r0, #0xde]
0x437BBCAC  90 f8 40 b0  ldrb.w     fp, [r0, #0x40]
0x437BBCB0  00 2b        cmp        r3, #0
0x437BBCB2  08 bf        it         eq
0x437BBCB4  4f f4 98 43  moveq.w    r3, #0x4c00
0x437BBCB8  bb f1 02 0f  cmp.w      fp, #2
0x437BBCBC  3b d0        beq        #0x437bbd36
0x437BBCBE  bb f1 03 0f  cmp.w      fp, #3
0x437BBCC2  4f f0 01 02  mov.w      r2, #1
0x437BBCC6  12 d0        beq        #0x437bbcee
0x437BBCC8  93 45        cmp        fp, r2
0x437BBCCA  28 d1        bne        #0x437bbd1e
0x437BBCCC  d4 f8 b4 02  ldr.w      r0, [r4, #0x2b4]
0x437BBCD0  d4 f8 28 13  ldr.w      r1, [r4, #0x328]
0x437BBCD4  08 93        str        r3, [sp, #0x20]
0x437BBCD6  18 f3 cd fc  bl         #0x43ad4674
0x437BBCDA  08 9b        ldr        r3, [sp, #0x20]
0x437BBCDC  02 28        cmp        r0, #2
0x437BBCDE  2a d0        beq        #0x437bbd36
0x437BBCE0  84 f8 a0 b5  strb.w     fp, [r4, #0x5a0]
0x437BBCE4  a5 f8 24 31  strh.w     r3, [r5, #0x124]
0x437BBCE8  a5 f8 2a 31  strh.w     r3, [r5, #0x12a]
0x437BBCEC  23 e0        b          #0x437bbd36
0x437BBCEE  84 f8 8c 20  strb.w     r2, [r4, #0x8c]
0x437BBCF2  4f f4 80 50  mov.w      r0, #0x1000
0x437BBCF6  84 f8 86 20  strb.w     r2, [r4, #0x86]
0x437BBCFA  84 f8 8a 20  strb.w     r2, [r4, #0x8a]
0x437BBCFE  84 f8 89 20  strb.w     r2, [r4, #0x89]
0x437BBD02  84 f8 88 20  strb.w     r2, [r4, #0x88]
0x437BBD06  78 4a        ldr        r2, [pc, #0x1e0]
0x437BBD08  a4 f8 94 10  strh.w     r1, [r4, #0x94]
0x437BBD0C  52 1a        subs       r2, r2, r1
0x437BBD0E  a4 f8 92 00  strh.w     r0, [r4, #0x92]
0x437BBD12  9b 18        adds       r3, r3, r2
0x437BBD14  a4 f8 98 00  strh.w     r0, [r4, #0x98]
0x437BBD18  a4 f8 96 30  strh.w     r3, [r4, #0x96]
0x437BBD1C  0b e0        b          #0x437bbd36
0x437BBD1E  84 f8 8c 20  strb.w     r2, [r4, #0x8c]
0x437BBD22  84 f8 86 20  strb.w     r2, [r4, #0x86]
0x437BBD26  84 f8 8a 20  strb.w     r2, [r4, #0x8a]
0x437BBD2A  4f f4 80 52  mov.w      r2, #0x1000
0x437BBD2E  a4 f8 94 10  strh.w     r1, [r4, #0x94]
0x437BBD32  a4 f8 92 20  strh.w     r2, [r4, #0x92]
0x437BBD36  6f 4b        ldr        r3, [pc, #0x1bc]
0x437BBD38  94 f8 a1 25  ldrb.w     r2, [r4, #0x5a1]
0x437BBD3C  58 f8 03 30  ldr.w      r3, [r8, r3]
0x437BBD40  83 f8 9f 25  strb.w     r2, [r3, #0x59f]
0x437BBD44  94 f8 a0 25  ldrb.w     r2, [r4, #0x5a0]
0x437BBD48  83 f8 a0 25  strb.w     r2, [r3, #0x5a0]
0x437BBD4C  94 f8 8c 20  ldrb.w     r2, [r4, #0x8c]
0x437BBD50  83 f8 a1 25  strb.w     r2, [r3, #0x5a1]
0x437BBD54  94 f8 86 20  ldrb.w     r2, [r4, #0x86]
0x437BBD58  83 f8 a2 25  strb.w     r2, [r3, #0x5a2]
0x437BBD5C  94 f8 8a 20  ldrb.w     r2, [r4, #0x8a]
0x437BBD60  83 f8 a3 25  strb.w     r2, [r3, #0x5a3]
0x437BBD64  94 f8 88 20  ldrb.w     r2, [r4, #0x88]
0x437BBD68  83 f8 a4 25  strb.w     r2, [r3, #0x5a4]
0x437BBD6C  94 f8 89 20  ldrb.w     r2, [r4, #0x89]
0x437BBD70  83 f8 a5 25  strb.w     r2, [r3, #0x5a5]
0x437BBD74  b4 f8 94 00  ldrh.w     r0, [r4, #0x94]
```

### `0x437BC0C8` â€” lookup_caller_3

```text
0x437BC0C8  2d e9 f0 4f  push.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x437BC0CC  8f b0        sub        sp, #0x3c
0x437BC0CE  1e 46        mov        r6, r3
0x437BC0D0  17 46        mov        r7, r2
0x437BC0D2  1a 9b        ldr        r3, [sp, #0x68]
0x437BC0D4  0c 46        mov        r4, r1
0x437BC0D6  19 9a        ldr        r2, [sp, #0x64]
0x437BC0D8  48 48        ldr        r0, [pc, #0x120]
0x437BC0DA  0a 93        str        r3, [sp, #0x28]
0x437BC0DC  20 9b        ldr        r3, [sp, #0x80]
0x437BC0DE  78 44        add        r0, pc
0x437BC0E0  09 92        str        r2, [sp, #0x24]
0x437BC0E2  1f 9a        ldr        r2, [sp, #0x7c]
0x437BC0E4  0c 93        str        r3, [sp, #0x30]
0x437BC0E6  cb 7a        ldrb       r3, [r1, #0xb]
0x437BC0E8  0b 92        str        r2, [sp, #0x2c]
0x437BC0EA  01 2b        cmp        r3, #1
0x437BC0EC  44 4b        ldr        r3, [pc, #0x110]
0x437BC0EE  dd f8 60 a0  ldr.w      sl, [sp, #0x60]
0x437BC0F2  dd f8 6c b0  ldr.w      fp, [sp, #0x6c]
0x437BC0F6  c3 58        ldr        r3, [r0, r3]
0x437BC0F8  dd f8 70 90  ldr.w      sb, [sp, #0x70]
0x437BC0FC  dd f8 74 80  ldr.w      r8, [sp, #0x74]
0x437BC100  1e 9d        ldr        r5, [sp, #0x78]
0x437BC102  22 9a        ldr        r2, [sp, #0x88]
0x437BC104  0d 93        str        r3, [sp, #0x34]
0x437BC106  4f d1        bne        #0x437bc1a8
0x437BC108  08 46        mov        r0, r1
0x437BC10A  3b 46        mov        r3, r7
0x437BC10C  29 46        mov        r1, r5
0x437BC10E  02 f0 ab fe  bl         #0x437bee68
0x437BC112  20 46        mov        r0, r4
0x437BC114  39 46        mov        r1, r7
0x437BC116  2a 46        mov        r2, r5
0x437BC118  33 46        mov        r3, r6
0x437BC11A  cd f8 00 b0  str.w      fp, [sp]
0x437BC11E  cd f8 04 80  str.w      r8, [sp, #4]
0x437BC122  0e f0 b7 fa  bl         #0x437ca694
0x437BC126  20 46        mov        r0, r4
0x437BC128  39 46        mov        r1, r7
0x437BC12A  2a 46        mov        r2, r5
0x437BC12C  33 46        mov        r3, r6
0x437BC12E  8d e8 00 03  stm.w      sp, {r8, sb}
0x437BC132  1b f3 11 fd  bl         #0x43ad7b58
0x437BC136  09 9a        ldr        r2, [sp, #0x24]
0x437BC138  20 46        mov        r0, r4
0x437BC13A  0b 9b        ldr        r3, [sp, #0x2c]
0x437BC13C  29 46        mov        r1, r5
0x437BC13E  cd f8 00 90  str.w      sb, [sp]
0x437BC142  01 92        str        r2, [sp, #4]
0x437BC144  3a 46        mov        r2, r7
0x437BC146  06 93        str        r3, [sp, #0x18]
0x437BC148  0c 9b        ldr        r3, [sp, #0x30]
0x437BC14A  02 96        str        r6, [sp, #8]
0x437BC14C  cd f8 0c a0  str.w      sl, [sp, #0xc]
0x437BC150  cd f8 10 b0  str.w      fp, [sp, #0x10]
0x437BC154  cd f8 14 80  str.w      r8, [sp, #0x14]
0x437BC158  7a f0 20 fb  bl         #0x4383679c
0x437BC15C  0d 9a        ldr        r2, [sp, #0x34]
0x437BC15E  92 f8 ca 30  ldrb.w     r3, [r2, #0xca]
0x437BC162  01 2b        cmp        r3, #1
0x437BC164  20 d1        bne        #0x437bc1a8
0x437BC166  2a 46        mov        r2, r5
0x437BC168  33 46        mov        r3, r6
0x437BC16A  20 46        mov        r0, r4
0x437BC16C  39 46        mov        r1, r7
0x437BC16E  cd f8 00 b0  str.w      fp, [sp]
0x437BC172  cd f8 04 80  str.w      r8, [sp, #4]
0x437BC176  00 f3 a6 fa  bl         #0x43abc6c6
0x437BC17A  38 46        mov        r0, r7
0x437BC17C  31 46        mov        r1, r6
0x437BC17E  1b f3 1b fe  bl         #0x43ad7db8
0x437BC182  09 9b        ldr        r3, [sp, #0x24]
0x437BC184  0b 9a        ldr        r2, [sp, #0x2c]
0x437BC186  20 46        mov        r0, r4
0x437BC188  29 46        mov        r1, r5
0x437BC18A  cd f8 00 90  str.w      sb, [sp]
0x437BC18E  01 93        str        r3, [sp, #4]
0x437BC190  06 92        str        r2, [sp, #0x18]
0x437BC192  3a 46        mov        r2, r7
0x437BC194  0c 9b        ldr        r3, [sp, #0x30]
0x437BC196  02 96        str        r6, [sp, #8]
0x437BC198  cd f8 0c a0  str.w      sl, [sp, #0xc]
0x437BC19C  cd f8 10 b0  str.w      fp, [sp, #0x10]
0x437BC1A0  cd f8 14 80  str.w      r8, [sp, #0x14]
0x437BC1A4  78 f0 c0 fa  bl         #0x43834728
0x437BC1A8  09 9b        ldr        r3, [sp, #0x24]
0x437BC1AA  20 46        mov        r0, r4
0x437BC1AC  0a 9a        ldr        r2, [sp, #0x28]
0x437BC1AE  29 46        mov        r1, r5
0x437BC1B0  8d e8 40 04  stm.w      sp, {r6, sl}
0x437BC1B4  02 93        str        r3, [sp, #8]
0x437BC1B6  4b 46        mov        r3, sb
0x437BC1B8  75 f0 ec f9  bl         #0x43831594
0x437BC1BC  0d 9a        ldr        r2, [sp, #0x34]
0x437BC1BE  92 f8 ca 30  ldrb.w     r3, [r2, #0xca]
0x437BC1C2  01 2b        cmp        r3, #1
0x437BC1C4  09 d1        bne        #0x437bc1da
0x437BC1C6  09 9b        ldr        r3, [sp, #0x24]
```

### `0x43846310` â€” lookup_caller_4

```text
0x43846310  2d e9 f0 4f  push.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x43846314  91 b0        sub        sp, #0x44
0x43846316  1e 46        mov        r6, r3
0x43846318  17 46        mov        r7, r2
0x4384631A  1b 9b        ldr        r3, [sp, #0x6c]
0x4384631C  81 46        mov        sb, r0
0x4384631E  1a 9a        ldr        r2, [sp, #0x68]
0x43846320  0c 46        mov        r4, r1
0x43846322  df f8 60 c1  ldr.w      ip, [pc, #0x160]
0x43846326  0b 93        str        r3, [sp, #0x2c]
0x43846328  21 9b        ldr        r3, [sp, #0x84]
0x4384632A  fc 44        add        ip, pc
0x4384632C  0a 92        str        r2, [sp, #0x28]
0x4384632E  1c 9a        ldr        r2, [sp, #0x70]
0x43846330  0d 93        str        r3, [sp, #0x34]
0x43846332  03 6a        ldr        r3, [r0, #0x20]
0x43846334  0c 92        str        r2, [sp, #0x30]
0x43846336  22 9a        ldr        r2, [sp, #0x88]
0x43846338  00 2b        cmp        r3, #0
0x4384633A  dd f8 74 b0  ldr.w      fp, [sp, #0x74]
0x4384633E  dd f8 78 a0  ldr.w      sl, [sp, #0x78]
0x43846342  dd f8 7c 80  ldr.w      r8, [sp, #0x7c]
0x43846346  20 9d        ldr        r5, [sp, #0x80]
0x43846348  0e 92        str        r2, [sp, #0x38]
0x4384634A  dd f8 90 e0  ldr.w      lr, [sp, #0x90]
0x4384634E  01 dd        ble        #0x43846354
0x43846350  01 3b        subs       r3, #1
0x43846352  03 62        str        r3, [r0, #0x20]
0x43846354  e3 7a        ldrb       r3, [r4, #0xb]
0x43846356  01 2b        cmp        r3, #1
0x43846358  10 d1        bne        #0x4384637c
0x4384635A  99 f8 18 30  ldrb.w     r3, [sb, #0x18]
0x4384635E  1b b1        cbz        r3, #0x43846368
0x43846360  94 f8 34 26  ldrb.w     r2, [r4, #0x634]
0x43846364  9a 42        cmp        r2, r3
0x43846366  09 d3        blo        #0x4384637c
0x43846368  20 46        mov        r0, r4
0x4384636A  29 46        mov        r1, r5
0x4384636C  72 46        mov        r2, lr
0x4384636E  3b 46        mov        r3, r7
0x43846370  cd f8 24 c0  str.w      ip, [sp, #0x24]
0x43846374  78 f7 78 fd  bl         #0x437bee68
0x43846378  dd f8 24 c0  ldr.w      ip, [sp, #0x24]
0x4384637C  e3 7a        ldrb       r3, [r4, #0xb]
0x4384637E  01 2b        cmp        r3, #1
0x43846380  41 4b        ldr        r3, [pc, #0x104]
0x43846382  5c f8 03 30  ldr.w      r3, [ip, r3]
0x43846386  0f 93        str        r3, [sp, #0x3c]
0x43846388  54 d1        bne        #0x43846434
0x4384638A  99 f8 18 30  ldrb.w     r3, [sb, #0x18]
0x4384638E  1b b1        cbz        r3, #0x43846398
0x43846390  94 f8 34 26  ldrb.w     r2, [r4, #0x634]
0x43846394  9a 42        cmp        r2, r3
0x43846396  4d d3        blo        #0x43846434
0x43846398  20 46        mov        r0, r4
0x4384639A  39 46        mov        r1, r7
0x4384639C  2a 46        mov        r2, r5
0x4384639E  33 46        mov        r3, r6
0x438463A0  cd f8 00 b0  str.w      fp, [sp]
0x438463A4  cd f8 04 80  str.w      r8, [sp, #4]
0x438463A8  84 f7 74 f9  bl         #0x437ca694
0x438463AC  20 46        mov        r0, r4
0x438463AE  39 46        mov        r1, r7
0x438463B0  2a 46        mov        r2, r5
0x438463B2  33 46        mov        r3, r6
0x438463B4  8d e8 00 05  stm.w      sp, {r8, sl}
0x438463B8  91 f2 ce fb  bl         #0x43ad7b58
0x438463BC  0b 9b        ldr        r3, [sp, #0x2c]
0x438463BE  20 46        mov        r0, r4
0x438463C0  0a 9a        ldr        r2, [sp, #0x28]
0x438463C2  29 46        mov        r1, r5
0x438463C4  cd f8 00 a0  str.w      sl, [sp]
0x438463C8  01 93        str        r3, [sp, #4]
0x438463CA  0d 9b        ldr        r3, [sp, #0x34]
0x438463CC  03 92        str        r2, [sp, #0xc]
0x438463CE  3a 46        mov        r2, r7
0x438463D0  02 96        str        r6, [sp, #8]
0x438463D2  06 93        str        r3, [sp, #0x18]
0x438463D4  0e 9b        ldr        r3, [sp, #0x38]
0x438463D6  cd f8 10 b0  str.w      fp, [sp, #0x10]
0x438463DA  cd f8 14 80  str.w      r8, [sp, #0x14]
0x438463DE  f0 f7 dd f9  bl         #0x4383679c
0x438463E2  0f 9a        ldr        r2, [sp, #0x3c]
0x438463E4  92 f8 ca 30  ldrb.w     r3, [r2, #0xca]
0x438463E8  01 2b        cmp        r3, #1
0x438463EA  20 d1        bne        #0x4384642e
0x438463EC  2a 46        mov        r2, r5
0x438463EE  33 46        mov        r3, r6
0x438463F0  20 46        mov        r0, r4
0x438463F2  39 46        mov        r1, r7
0x438463F4  cd f8 00 b0  str.w      fp, [sp]
0x438463F8  cd f8 04 80  str.w      r8, [sp, #4]
0x438463FC  76 f2 63 f9  bl         #0x43abc6c6
0x43846400  38 46        mov        r0, r7
0x43846402  31 46        mov        r1, r6
0x43846404  91 f2 d8 fc  bl         #0x43ad7db8
0x43846408  0b 9b        ldr        r3, [sp, #0x2c]
0x4384640A  0a 9a        ldr        r2, [sp, #0x28]
0x4384640C  20 46        mov        r0, r4
0x4384640E  29 46        mov        r1, r5
```

### `0x43846B80` â€” lookup_caller_5

```text
0x43846B80  2d e9 f0 4f  push.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x43846B84  91 b0        sub        sp, #0x44
0x43846B86  99 48        ldr        r0, [pc, #0x264]
0x43846B88  90 46        mov        r8, r2
0x43846B8A  1d 46        mov        r5, r3
0x43846B8C  1c 9a        ldr        r2, [sp, #0x70]
0x43846B8E  78 44        add        r0, pc
0x43846B90  1f 9b        ldr        r3, [sp, #0x7c]
0x43846B92  0b 90        str        r0, [sp, #0x2c]
0x43846B94  0c 46        mov        r4, r1
0x43846B96  21 98        ldr        r0, [sp, #0x84]
0x43846B98  0d 92        str        r2, [sp, #0x34]
0x43846B9A  08 93        str        r3, [sp, #0x20]
0x43846B9C  09 90        str        r0, [sp, #0x24]
0x43846B9E  22 9a        ldr        r2, [sp, #0x88]
0x43846BA0  23 9b        ldr        r3, [sp, #0x8c]
0x43846BA2  24 98        ldr        r0, [sp, #0x90]
0x43846BA4  0a 92        str        r2, [sp, #0x28]
0x43846BA6  0f 93        str        r3, [sp, #0x3c]
0x43846BA8  0c 90        str        r0, [sp, #0x30]
0x43846BAA  25 9a        ldr        r2, [sp, #0x94]
0x43846BAC  90 4b        ldr        r3, [pc, #0x240]
0x43846BAE  0b 98        ldr        r0, [sp, #0x2c]
0x43846BB0  0e 92        str        r2, [sp, #0x38]
0x43846BB2  dd f8 68 a0  ldr.w      sl, [sp, #0x68]
0x43846BB6  c3 58        ldr        r3, [r0, r3]
0x43846BB8  1b 9f        ldr        r7, [sp, #0x6c]
0x43846BBA  dd f8 74 b0  ldr.w      fp, [sp, #0x74]
0x43846BBE  93 f8 51 30  ldrb.w     r3, [r3, #0x51]
0x43846BC2  dd f8 78 90  ldr.w      sb, [sp, #0x78]
0x43846BC6  20 9e        ldr        r6, [sp, #0x80]
0x43846BC8  00 2b        cmp        r3, #0
0x43846BCA  65 d0        beq        #0x43846c98
0x43846BCC  89 4b        ldr        r3, [pc, #0x224]
0x43846BCE  c3 58        ldr        r3, [r0, r3]
0x43846BD0  5b 78        ldrb       r3, [r3, #1]
0x43846BD2  00 2b        cmp        r3, #0
0x43846BD4  60 d0        beq        #0x43846c98
0x43846BD6  91 f8 dc 33  ldrb.w     r3, [r1, #0x3dc]
0x43846BDA  00 2b        cmp        r3, #0
0x43846BDC  5c d1        bne        #0x43846c98
0x43846BDE  08 46        mov        r0, r1
0x43846BE0  33 46        mov        r3, r6
0x43846BE2  29 46        mov        r1, r5
0x43846BE4  3a 46        mov        r2, r7
0x43846BE6  cd f8 00 a0  str.w      sl, [sp]
0x43846BEA  7c f7 b1 fc  bl         #0x437c3550
0x43846BEE  e3 7a        ldrb       r3, [r4, #0xb]
0x43846BF0  01 2b        cmp        r3, #1
0x43846BF2  05 d1        bne        #0x43846c00
0x43846BF4  20 46        mov        r0, r4
0x43846BF6  31 46        mov        r1, r6
0x43846BF8  0c 9a        ldr        r2, [sp, #0x30]
0x43846BFA  43 46        mov        r3, r8
0x43846BFC  78 f7 34 f9  bl         #0x437bee68
0x43846C00  e3 7a        ldrb       r3, [r4, #0xb]
0x43846C02  01 2b        cmp        r3, #1
0x43846C04  2a d1        bne        #0x43846c5c
0x43846C06  08 9a        ldr        r2, [sp, #0x20]
0x43846C08  20 46        mov        r0, r4
0x43846C0A  41 46        mov        r1, r8
0x43846C0C  2b 46        mov        r3, r5
0x43846C0E  cd f8 00 b0  str.w      fp, [sp]
0x43846C12  01 92        str        r2, [sp, #4]
0x43846C14  32 46        mov        r2, r6
0x43846C16  83 f7 3d fd  bl         #0x437ca694
0x43846C1A  20 46        mov        r0, r4
0x43846C1C  0c 99        ldr        r1, [sp, #0x30]
0x43846C1E  0a 9a        ldr        r2, [sp, #0x28]
0x43846C20  0f 9b        ldr        r3, [sp, #0x3c]
0x43846C22  83 f7 8d fe  bl         #0x437ca940
0x43846C26  08 9b        ldr        r3, [sp, #0x20]
0x43846C28  20 46        mov        r0, r4
0x43846C2A  41 46        mov        r1, r8
0x43846C2C  32 46        mov        r2, r6
0x43846C2E  8d e8 08 02  stm.w      sp, {r3, sb}
0x43846C32  2b 46        mov        r3, r5
0x43846C34  90 f2 90 ff  bl         #0x43ad7b58
0x43846C38  08 98        ldr        r0, [sp, #0x20]
0x43846C3A  09 9a        ldr        r2, [sp, #0x24]
0x43846C3C  31 46        mov        r1, r6
0x43846C3E  0a 9b        ldr        r3, [sp, #0x28]
0x43846C40  05 90        str        r0, [sp, #0x14]
0x43846C42  20 46        mov        r0, r4
0x43846C44  06 92        str        r2, [sp, #0x18]
0x43846C46  42 46        mov        r2, r8
0x43846C48  cd f8 00 90  str.w      sb, [sp]
0x43846C4C  01 97        str        r7, [sp, #4]
0x43846C4E  02 95        str        r5, [sp, #8]
0x43846C50  cd f8 0c a0  str.w      sl, [sp, #0xc]
0x43846C54  cd f8 10 b0  str.w      fp, [sp, #0x10]
0x43846C58  ef f7 a0 fd  bl         #0x4383679c
0x43846C5C  4b 46        mov        r3, sb
0x43846C5E  20 46        mov        r0, r4
0x43846C60  31 46        mov        r1, r6
0x43846C62  0d 9a        ldr        r2, [sp, #0x34]
0x43846C64  8d e8 20 04  stm.w      sp, {r5, sl}
0x43846C68  02 97        str        r7, [sp, #8]
0x43846C6A  ea f7 93 fc  bl         #0x43831594
0x43846C6E  e3 7a        ldrb       r3, [r4, #0xb]
0x43846C70  01 2b        cmp        r3, #1
0x43846C72  75 d1        bne        #0x43846d60
0x43846C74  09 9b        ldr        r3, [sp, #0x24]
0x43846C76  20 46        mov        r0, r4
0x43846C78  52 46        mov        r2, sl
0x43846C7A  0e 99        ldr        r1, [sp, #0x38]
0x43846C7C  00 93        str        r3, [sp]
0x43846C7E  3b 46        mov        r3, r7
```

## Interpretation constraints

- The four raw function-pointer words are observations only; their data structures may be vtables, callbacks, registration records, or unrelated tables.
- A 32-bit value that falls inside the firmware image is only classified as an image pointer candidate; it is not proven to be executable code or a live pointer.
- LDR-literal/ADR xref scanning recognizes 16-bit forms and a subset of 32-bit LDR-literal forms. MOVW/MOVT, computed addresses, object-relative loads, relocations, and other encodings may be missed.
- Function-start recovery uses heuristic PUSH patterns. Disassembly windows may include data or may begin at an alternative prologue candidate.
- Only BLX-register instructions inside recovered xref windows are reported. This does not constitute a complete indirect-call graph and does not resolve every vtable slot/index.
- No pointer or argument has yet been tied to the A7 Silent Shutter setter-derived state block 0x43E2CA2C / field 0x43E2CC4C.
- Even a proven read of the setting byte would not establish electronic sensor readout, shutter policy, image transfer, or mechanical-curtain suppression.
- No firmware image is modified, repacked, uploaded, or flashed by the analysis.
