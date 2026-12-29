# A7 / A7 II libbackup function trace

Read-only ARM ELF disassembly; firmware files are not modified.

Tool SHA-256: 44f6701fa4c1cf2f099527767136882c4927ff9ca5c9339489dc7de036b2bd28.

## A7

- File size: 11180 bytes; SHA-256: 029f6e15a0716f5bd065c1bd3bc5e742664120a4a367babee1918fe0d9c55f45.
- Dependencies: libpthread.so.0, libstdc++.so.6, libm.so.6, libdl.so.2, libgcc_s.so.1, libc.so.6, librt.so.1.
- Selected imports: memcpy, memset.

### Backup_read

- Value 0x14f5; code address 0x14f4; size 48; mode Thumb.

~~~asm
0x000014F4: push      {r7, lr} [80b5]
0x000014F6: sub       sp, #0x10 [84b0]
0x000014F8: add       r7, sp, #8 [02af]
0x000014FA: add.w     r3, r7, #8 [07f10803]
0x000014FE: mov.w     r2, #-1 [4ff0ff32]
0x00001502: str       r2, [r3, #-0x4]! [43f8042d]
0x00001506: adds      r2, #4 [0432]
0x00001508: stm.w     sp, {r0, r1} [8de80300]
0x0000150C: mov       r0, r3 [1846]
0x0000150E: ldr       r1, [pc, #0x10] [0449]
0x00001510: movs      r3, #2 [0223]
0x00001512: blx       #0xddc [fff764ec]
0x00001516: ldr       r0, [r7, #4] [7868]
0x00001518: add.w     r7, r7, #8 [07f10807]
0x0000151C: mov       sp, r7 [bd46]
0x0000151E: pop       {r7, pc} [80bd]
0x00001520: lsls      r5, r1, #5 [4d01]
0x00001522: movs      r6, r7 [3e00]
~~~

PC-relative literals:
- 0x150e -> 0x1520 (.text), word=0x3e014d

### Backup_write

- Value 0x1649; code address 0x1648; size 48; mode Thumb.

~~~asm
0x00001648: push      {r4, r7, lr} [90b5]
0x0000164A: sub       sp, #0x1c [87b0]
0x0000164C: add       r7, sp, #0x10 [04af]
0x0000164E: add.w     r3, r7, #8 [07f10803]
0x00001652: mov.w     r4, #-1 [4ff0ff34]
0x00001656: str       r4, [r3, #-0x4]! [43f8044d]
0x0000165A: stm.w     sp, {r0, r1, r2} [8de80700]
0x0000165E: mov       r0, r3 [1846]
0x00001660: ldr       r1, [pc, #0x10] [0449]
0x00001662: movs      r2, #8 [0822]
0x00001664: movs      r3, #3 [0323]
0x00001666: blx       #0xddc [fff7baeb]
0x0000166A: ldr       r0, [r7, #4] [7868]
0x0000166C: add.w     r7, r7, #0xc [07f10c07]
0x00001670: mov       sp, r7 [bd46]
0x00001672: pop       {r4, r7, pc} [90bd]
0x00001674: lsls      r5, r1, #5 [4d01]
0x00001676: movs      r6, r7 [3e00]
~~~

PC-relative literals:
- 0x1660 -> 0x1674 (.text), word=0x3e014d

## A7 II

- File size: 9160 bytes; SHA-256: f3d6bfb2580ff31780cc5a25d107ce7601ad18354166b9379b33bf49cc848724.
- Dependencies: libpthread.so.0, libstdc++.so.6, libm.so.6, libdl.so.2, libgcc_s.so.1, libc.so.6, librt.so.1.
- Selected imports: memcpy.

### Backup_read

- Value 0x11ad; code address 0x11ac; size 48; mode Thumb.

~~~asm
0x000011AC: push      {r7, lr} [80b5]
0x000011AE: sub       sp, #0x10 [84b0]
0x000011B0: add       r7, sp, #8 [02af]
0x000011B2: add.w     r3, r7, #8 [07f10803]
0x000011B6: mov.w     r2, #-1 [4ff0ff32]
0x000011BA: str       r2, [r3, #-0x4]! [43f8042d]
0x000011BE: adds      r2, #4 [0432]
0x000011C0: stm.w     sp, {r0, r1} [8de80300]
0x000011C4: mov       r0, r3 [1846]
0x000011C6: ldr       r1, [pc, #0x10] [0449]
0x000011C8: movs      r3, #2 [0223]
0x000011CA: blx       #0xd50 [fff7c2ed]
0x000011CE: ldr       r0, [r7, #4] [7868]
0x000011D0: add.w     r7, r7, #8 [07f10807]
0x000011D4: mov       sp, r7 [bd46]
0x000011D6: pop       {r7, pc} [80bd]
0x000011D8: lsls      r5, r1, #5 [4d01]
0x000011DA: movs      r6, r7 [3e00]
~~~

PC-relative literals:
- 0x11c6 -> 0x11d8 (.text), word=0x3e014d

### Backup_write

- Value 0x1301; code address 0x1300; size 48; mode Thumb.

~~~asm
0x00001300: push      {r4, r7, lr} [90b5]
0x00001302: sub       sp, #0x1c [87b0]
0x00001304: add       r7, sp, #0x10 [04af]
0x00001306: add.w     r3, r7, #8 [07f10803]
0x0000130A: mov.w     r4, #-1 [4ff0ff34]
0x0000130E: str       r4, [r3, #-0x4]! [43f8044d]
0x00001312: stm.w     sp, {r0, r1, r2} [8de80700]
0x00001316: mov       r0, r3 [1846]
0x00001318: ldr       r1, [pc, #0x10] [0449]
0x0000131A: movs      r2, #8 [0822]
0x0000131C: movs      r3, #3 [0323]
0x0000131E: blx       #0xd50 [fff718ed]
0x00001322: ldr       r0, [r7, #4] [7868]
0x00001324: add.w     r7, r7, #0xc [07f10c07]
0x00001328: mov       sp, r7 [bd46]
0x0000132A: pop       {r4, r7, pc} [90bd]
0x0000132C: lsls      r5, r1, #5 [4d01]
0x0000132E: movs      r6, r7 [3e00]
~~~

PC-relative literals:
- 0x1318 -> 0x132c (.text), word=0x3e014d

## Interpretation limits

- Function disassembly describes the visible wrapper only; selector semantics and indirect kernel interfaces require separate tracing.
- No relocated runtime address or runtime behavior is inferred.
