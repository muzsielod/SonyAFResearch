# A7 / A7 II backup_sync_msg implementation trace

Read-only ARM ELF function disassembly. No firmware files are modified or included.

Tool SHA-256: fda44ca3ef87022b1d6c0c564561bcd6d551e03552f54206ad8e8fd63cafa737.

## A7

- Library: nflasha15_unpacked_unpacked/lib/libbackup.so; 11180 bytes; SHA-256 029f6e15a0716f5bd065c1bd3bc5e742664120a4a367babee1918fe0d9c55f45.
- Dependencies: libpthread.so.0, libstdc++.so.6, libm.so.6, libdl.so.2, libgcc_s.so.1, libc.so.6, librt.so.1.
- Function: backup_sync_msg at 0x10dc, 312 bytes, Thumb, section .text.

### backup_sync_msg disassembly

~~~asm
0x000010DC: push      {r3} [08b4]
0x000010DE: push.w    {r4, r5, r6, r7, r8, lr} [2de9f041]
0x000010E2: sub       sp, #0x24 [89b0]
0x000010E4: add       r7, sp, #0x10 [04af]
0x000010E6: add.w     r3, r7, #0x2c [07f12c03]
0x000010EA: mov       r8, r0 [8046]
0x000010EC: mov       r4, r1 [0c46]
0x000010EE: mov       r6, r2 [1646]
0x000010F0: ldr       r5, [r3], #4 [53f8045b]
0x000010F4: mov       r0, r1 [0846]
0x000010F6: movs      r2, #0x40 [4022]
0x000010F8: add.w     r1, r7, #8 [07f10801]
0x000010FC: str       r3, [r7, #0xc] [fb60]
0x000010FE: movs      r3, #1 [0123]
0x00001100: blx       #0xde8 [fff772ee]
0x00001104: cbz       r0, #0x1124 [70b1]
0x00001106: ldr       r3, [pc, #0xf4] [3d4b]
0x00001108: movs      r1, #0 [0021]
0x0000110A: str       r0, [sp, #8] [0290]
0x0000110C: movs      r2, #1 [0122]
0x0000110E: add       r3, pc [7b44]
0x00001110: str       r3, [sp] [0093]
0x00001112: ldr       r3, [pc, #0xec] [3b4b]
0x00001114: movs      r0, #0x3e [3e20]
0x00001116: add       r3, pc [7b44]
0x00001118: str       r3, [sp, #4] [0193]
0x0000111A: ldr       r3, [pc, #0xe8] [3a4b]
0x0000111C: add       r3, pc [7b44]
0x0000111E: bl        #0xee0 [fff7dffe]
0x00001122: b         #0x11e6 [60e0]
0x00001124: ldr       r3, [r7, #8] [bb68]
0x00001126: lsrs      r2, r6, #8 [320a]
0x00001128: strb      r6, [r3] [1e70]
0x0000112A: strb      r2, [r3, #1] [5a70]
0x0000112C: lsrs      r2, r6, #0x10 [320c]
0x0000112E: strb      r0, [r3, #4] [1871]
0x00001130: lsrs      r6, r6, #0x18 [360e]
0x00001132: strb      r2, [r3, #2] [9a70]
0x00001134: lsrs      r2, r5, #8 [2a0a]
0x00001136: strb      r6, [r3, #3] [de70]
0x00001138: strb      r2, [r3, #9] [5a72]
0x0000113A: lsrs      r2, r5, #0x10 [2a0c]
0x0000113C: strb      r0, [r3, #5] [5871]
0x0000113E: strb      r2, [r3, #0xa] [9a72]
0x00001140: lsrs      r2, r5, #0x18 [2a0e]
0x00001142: strb      r0, [r3, #6] [9871]
0x00001144: strb      r2, [r3, #0xb] [da72]
0x00001146: lsrs      r2, r4, #8 [220a]
0x00001148: strb      r0, [r3, #7] [d871]
0x0000114A: strb      r2, [r3, #0xd] [5a73]
0x0000114C: lsrs      r2, r4, #0x10 [220c]
0x0000114E: strb      r5, [r3, #8] [1d72]
0x00001150: strb      r2, [r3, #0xe] [9a73]
0x00001152: lsrs      r2, r4, #0x18 [220e]
0x00001154: strb      r4, [r3, #0xc] [1c73]
0x00001156: strb      r2, [r3, #0xf] [da73]
0x00001158: strb      r0, [r3, #0x10] [1874]
0x0000115A: strb      r0, [r3, #0x11] [5874]
0x0000115C: strb      r0, [r3, #0x12] [9874]
0x0000115E: strb      r0, [r3, #0x13] [d874]
0x00001160: strb      r0, [r3, #0x14] [1875]
0x00001162: strb      r0, [r3, #0x15] [5875]
0x00001164: strb      r0, [r3, #0x16] [9875]
0x00001166: strb      r0, [r3, #0x17] [d875]
0x00001168: ldr       r2, [r7, #0xc] [fa68]
0x0000116A: b         #0x1192 [12e0]
0x0000116C: ldrb.w    lr, [r1] [91f800e0]
0x00001170: adds      r6, r0, #6 [861d]
0x00001172: adds      r2, #4 [0432]
0x00001174: adds      r0, #1 [0130]
0x00001176: strb.w    lr, [r3, r6, lsl #2] [03f826e0]
0x0000117A: add.w     r6, r3, r6, lsl #2 [03eb8606]
0x0000117E: ldrb.w    lr, [r1, #1] [91f801e0]
0x00001182: strb.w    lr, [r6, #1] [86f801e0]
0x00001186: ldrb.w    lr, [r1, #2] [91f802e0]
0x0000118A: strb.w    lr, [r6, #2] [86f802e0]
0x0000118E: ldrb      r1, [r1, #3] [c978]
0x00001190: strb      r1, [r6, #3] [f170]
0x00001192: cmp       r0, r5 [a842]
0x00001194: mov       r1, r2 [1146]
0x00001196: blt       #0x116c [e9db]
0x00001198: mov       r1, r3 [1946]
0x0000119A: mov       r0, r4 [2046]
0x0000119C: str       r3, [r7, #4] [7b60]
0x0000119E: str       r2, [r7, #0xc] [fa60]
0x000011A0: blx       #0xe48 [fff752ee]
0x000011A4: ldr       r3, [r7, #4] [7b68]
0x000011A6: cbz       r0, #0x11c6 [70b1]
0x000011A8: ldr       r3, [pc, #0x5c] [174b]
0x000011AA: movs      r1, #0 [0021]
0x000011AC: str       r0, [sp, #8] [0290]
0x000011AE: movs      r2, #1 [0122]
0x000011B0: add       r3, pc [7b44]
0x000011B2: str       r3, [sp] [0093]
0x000011B4: ldr       r3, [pc, #0x54] [154b]
0x000011B6: movs      r0, #0x3e [3e20]
0x000011B8: add       r3, pc [7b44]
0x000011BA: str       r3, [sp, #4] [0193]
0x000011BC: ldr       r3, [pc, #0x50] [144b]
0x000011BE: add       r3, pc [7b44]
0x000011C0: bl        #0xee0 [fff78efe]
0x000011C4: b         #0x11de [0be0]
0x000011C6: ldrb      r1, [r3, #5] [5979]
0x000011C8: ldrb      r2, [r3, #4] [1a79]
0x000011CA: orr.w     r2, r2, r1, lsl #8 [42ea0122]
0x000011CE: ldrb      r1, [r3, #6] [9979]
0x000011D0: ldrb      r3, [r3, #7] [db79]
0x000011D2: orr.w     r2, r2, r1, lsl #16 [42ea0142]
0x000011D6: orr.w     r3, r2, r3, lsl #24 [42ea0363]
0x000011DA: str.w     r3, [r8] [c8f80030]
0x000011DE: ldr       r0, [pc, #0x18] [0648]
0x000011E0: ldr       r1, [r7, #8] [b968]
0x000011E2: blx       #0xe58 [fff73aee]
0x000011E6: movs      r0, #0 [0020]
0x000011E8: add.w     r7, r7, #0x14 [07f11407]
0x000011EC: mov       sp, r7 [bd46]
0x000011EE: pop.w     {r4, r5, r6, r7, r8, lr} [bde8f041]
0x000011F2: add       sp, #4 [01b0]
0x000011F4: bx        lr [7047]
0x000011F6: nop        [00bf]
0x000011F8: lsls      r5, r1, #5 [4d01]
0x000011FA: movs      r6, r7 [3e00]
0x000011FC: lsrs      r5, r3, #0x1a [9d0e]
0x000011FE: movs      r0, r0 [0000]
0x00001200: lsrs      r1, r3, #0x19 [590e]
0x00001202: movs      r0, r0 [0000]
0x00001204: lsrs      r4, r3, #0x1b [dc0e]
0x00001206: movs      r0, r0 [0000]
0x00001208: lsrs      r3, r7, #0x17 [fb0d]
0x0000120A: movs      r0, r0 [0000]
0x0000120C: lsrs      r7, r6, #0x16 [b70d]
0x0000120E: movs      r0, r0 [0000]
0x00001210: lsrs      r6, r3, #0x19 [5e0e]
0x00001212: movs      r0, r0 [0000]
~~~

### Direct calls

- 0x1100 -> 0xde8 (ARM, section .plt, symbol unresolved).
  - PLT: resolved; GOT 0xa644; relocations: R_ARM_JUMP_SLOT:osal_valloc_msg_wait.
- 0x111e -> 0xee0 (Thumb, section .text, symbol unresolved).
- 0x11a0 -> 0xe48 (ARM, section .plt, symbol unresolved).
  - PLT: resolved; GOT 0xa664; relocations: R_ARM_JUMP_SLOT:osal_snd_sync_msg.
- 0x11c0 -> 0xee0 (Thumb, section .text, symbol unresolved).
- 0x11e2 -> 0xe58 (ARM, section .plt, symbol unresolved).
  - PLT: resolved; GOT 0xa668; relocations: R_ARM_JUMP_SLOT:osal_free_msg.

### Indirect calls

- None identified.

### Supervisor calls

- None identified.

### PC-relative literal references

- 0x1106 -> 0x11fc: word 0xe9d, section .text, pointed string none.
- 0x1112 -> 0x1200: word 0xe59, section .text, pointed string none.
- 0x111a -> 0x1204: word 0xedc, section .text, pointed string X.
- 0x11a8 -> 0x1208: word 0xdfb, section .text, pointed string none.
- 0x11b4 -> 0x120c: word 0xdb7, section .text, pointed string none.
- 0x11bc -> 0x1210: word 0xe5e, section .text, pointed string none.
- 0x11de -> 0x11f8: word 0x3e014d, section .text, pointed string none.

### Wrapper linkage

- Backup_read at 0x14f4 calls backup_sync_msg via 1 matching direct call(s).
- Backup_write at 0x1648 calls backup_sync_msg via 1 matching direct call(s).

### Undefined dynamic symbols

_Jv_RegisterClasses, __aeabi_unwind_cpp_pr0, __aeabi_unwind_cpp_pr1, __cxa_finalize, __gmon_start__, free, malloc, memcpy, memset, osal_dynamic_id, osal_free_msg, osal_reg_msg_queue_cb, osal_snd_msg, osal_snd_sync_direct, osal_snd_sync_msg, osal_unreg_msg_queue_cb, osal_valloc_msg_wait, vsnprintf

## A7 II

- Library: nflasha15_unpacked_unpacked/lib/libbackup.so; 9160 bytes; SHA-256 f3d6bfb2580ff31780cc5a25d107ce7601ad18354166b9379b33bf49cc848724.
- Dependencies: libpthread.so.0, libstdc++.so.6, libm.so.6, libdl.so.2, libgcc_s.so.1, libc.so.6, librt.so.1.
- Function: backup_sync_msg at 0xf0c, 228 bytes, Thumb, section .text.

### backup_sync_msg disassembly

~~~asm
0x00000F0C: push      {r3} [08b4]
0x00000F0E: push.w    {r4, r5, r6, r7, r8, lr} [2de9f041]
0x00000F12: sub       sp, #0x14 [85b0]
0x00000F14: add       r7, sp, #0 [00af]
0x00000F16: add.w     r3, r7, #0x2c [07f12c03]
0x00000F1A: mov       r8, r0 [8046]
0x00000F1C: mov       r4, r1 [0c46]
0x00000F1E: mov       r6, r2 [1646]
0x00000F20: ldr       r5, [r3], #4 [53f8045b]
0x00000F24: mov       r0, r1 [0846]
0x00000F26: movs      r2, #0x40 [4022]
0x00000F28: add.w     r1, r7, #8 [07f10801]
0x00000F2C: str       r3, [r7, #0xc] [fb60]
0x00000F2E: movs      r3, #1 [0123]
0x00000F30: blx       #0xd5c [fff714ef]
0x00000F34: cmp       r0, #0 [0028]
0x00000F36: bne       #0xfdc [51d1]
0x00000F38: ldr       r3, [r7, #8] [bb68]
0x00000F3A: lsrs      r2, r6, #8 [320a]
0x00000F3C: strb      r6, [r3] [1e70]
0x00000F3E: strb      r2, [r3, #1] [5a70]
0x00000F40: lsrs      r2, r6, #0x10 [320c]
0x00000F42: strb      r0, [r3, #4] [1871]
0x00000F44: lsrs      r6, r6, #0x18 [360e]
0x00000F46: strb      r2, [r3, #2] [9a70]
0x00000F48: lsrs      r2, r5, #8 [2a0a]
0x00000F4A: strb      r6, [r3, #3] [de70]
0x00000F4C: strb      r2, [r3, #9] [5a72]
0x00000F4E: lsrs      r2, r5, #0x10 [2a0c]
0x00000F50: strb      r0, [r3, #5] [5871]
0x00000F52: strb      r2, [r3, #0xa] [9a72]
0x00000F54: lsrs      r2, r5, #0x18 [2a0e]
0x00000F56: strb      r0, [r3, #6] [9871]
0x00000F58: strb      r2, [r3, #0xb] [da72]
0x00000F5A: lsrs      r2, r4, #8 [220a]
0x00000F5C: strb      r0, [r3, #7] [d871]
0x00000F5E: strb      r2, [r3, #0xd] [5a73]
0x00000F60: lsrs      r2, r4, #0x10 [220c]
0x00000F62: strb      r5, [r3, #8] [1d72]
0x00000F64: strb      r2, [r3, #0xe] [9a73]
0x00000F66: lsrs      r2, r4, #0x18 [220e]
0x00000F68: strb      r4, [r3, #0xc] [1c73]
0x00000F6A: strb      r2, [r3, #0xf] [da73]
0x00000F6C: strb      r0, [r3, #0x10] [1874]
0x00000F6E: strb      r0, [r3, #0x11] [5874]
0x00000F70: strb      r0, [r3, #0x12] [9874]
0x00000F72: strb      r0, [r3, #0x13] [d874]
0x00000F74: strb      r0, [r3, #0x14] [1875]
0x00000F76: strb      r0, [r3, #0x15] [5875]
0x00000F78: strb      r0, [r3, #0x16] [9875]
0x00000F7A: strb      r0, [r3, #0x17] [d875]
0x00000F7C: ldr       r2, [r7, #0xc] [fa68]
0x00000F7E: b         #0xfa6 [12e0]
0x00000F80: ldrb.w    lr, [r1] [91f800e0]
0x00000F84: adds      r6, r0, #6 [861d]
0x00000F86: adds      r2, #4 [0432]
0x00000F88: adds      r0, #1 [0130]
0x00000F8A: strb.w    lr, [r3, r6, lsl #2] [03f826e0]
0x00000F8E: add.w     r6, r3, r6, lsl #2 [03eb8606]
0x00000F92: ldrb.w    lr, [r1, #1] [91f801e0]
0x00000F96: strb.w    lr, [r6, #1] [86f801e0]
0x00000F9A: ldrb.w    lr, [r1, #2] [91f802e0]
0x00000F9E: strb.w    lr, [r6, #2] [86f802e0]
0x00000FA2: ldrb      r1, [r1, #3] [c978]
0x00000FA4: strb      r1, [r6, #3] [f170]
0x00000FA6: cmp       r0, r5 [a842]
0x00000FA8: mov       r1, r2 [1146]
0x00000FAA: blt       #0xf80 [e9db]
0x00000FAC: mov       r1, r3 [1946]
0x00000FAE: mov       r0, r4 [2046]
0x00000FB0: str       r3, [r7, #4] [7b60]
0x00000FB2: str       r2, [r7, #0xc] [fa60]
0x00000FB4: blx       #0xdb0 [fff7fcee]
0x00000FB8: ldr       r3, [r7, #4] [7b68]
0x00000FBA: cbnz      r0, #0xfd4 [58b9]
0x00000FBC: ldrb      r1, [r3, #5] [5979]
0x00000FBE: ldrb      r2, [r3, #4] [1a79]
0x00000FC0: orr.w     r2, r2, r1, lsl #8 [42ea0122]
0x00000FC4: ldrb      r1, [r3, #6] [9979]
0x00000FC6: ldrb      r3, [r3, #7] [db79]
0x00000FC8: orr.w     r2, r2, r1, lsl #16 [42ea0142]
0x00000FCC: orr.w     r3, r2, r3, lsl #24 [42ea0363]
0x00000FD0: str.w     r3, [r8] [c8f80030]
0x00000FD4: ldr       r0, [pc, #0x14] [0548]
0x00000FD6: ldr       r1, [r7, #8] [b968]
0x00000FD8: blx       #0xdc0 [fff7f2ee]
0x00000FDC: movs      r0, #0 [0020]
0x00000FDE: add.w     r7, r7, #0x14 [07f11407]
0x00000FE2: mov       sp, r7 [bd46]
0x00000FE4: pop.w     {r4, r5, r6, r7, r8, lr} [bde8f041]
0x00000FE8: add       sp, #4 [01b0]
0x00000FEA: bx        lr [7047]
0x00000FEC: lsls      r5, r1, #5 [4d01]
0x00000FEE: movs      r6, r7 [3e00]
~~~

### Direct calls

- 0xf30 -> 0xd5c (ARM, section .plt, symbol unresolved).
  - PLT: resolved; GOT 0x9e64; relocations: R_ARM_JUMP_SLOT:osal_valloc_msg_wait.
- 0xfb4 -> 0xdb0 (ARM, section .plt, symbol unresolved).
  - PLT: resolved; GOT 0x9e80; relocations: R_ARM_JUMP_SLOT:osal_snd_sync_msg.
- 0xfd8 -> 0xdc0 (ARM, section .plt, symbol unresolved).
  - PLT: resolved; GOT 0x9e84; relocations: R_ARM_JUMP_SLOT:osal_free_msg.

### Indirect calls

- None identified.

### Supervisor calls

- None identified.

### PC-relative literal references

- 0xfd4 -> 0xfec: word 0x3e014d, section .text, pointed string none.

### Wrapper linkage

- Backup_read at 0x11ac calls backup_sync_msg via 1 matching direct call(s).
- Backup_write at 0x1300 calls backup_sync_msg via 1 matching direct call(s).

### Undefined dynamic symbols

_Jv_RegisterClasses, __aeabi_unwind_cpp_pr0, __aeabi_unwind_cpp_pr1, __cxa_finalize, __gmon_start__, free, malloc, memcpy, osal_dynamic_id, osal_free_msg, osal_reg_msg_queue_cb, osal_snd_msg, osal_snd_sync_msg, osal_unreg_msg_queue_cb, osal_valloc_msg_wait

## Interpretation limits

- Function disassembly establishes the static body and direct references, not runtime reachability.
- Indirect calls require separate vtable/register provenance before assigning a destination.
- Register constants and message fields are reported as observed values; protocol semantics are not inferred without corroborating callers or receivers.
- No autofocus algorithm, kernel effect, or camera runtime behaviour is inferred.
