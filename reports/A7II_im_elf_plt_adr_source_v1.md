# A7 / A7 II im.elf PLT and AV-CAM address producer inspection

Read-only ELF inspection. No relocations are applied and no firmware is modified.

Tool SHA-256: ab527676a77ed45720fbe8aa146f73fb1780e3c398723c996f4851fe1fadddbd.

## A7

- im.elf SHA-256: 1878e474c04fea3599657e60e67b12ac529195d74244a50884d7f6a5ff179a7d.
- PLT: 0x8e30, size 744 bytes; .rel.plt entries: 58.
- Section-size layout candidates: [{"header_size": 44, "entry_stride": 12, "trailing_bytes": 4}, {"header_size": 48, "entry_stride": 12, "trailing_bytes": 0}]

### Ordered .rel.plt entries

| Index | Symbol | GOT address | Relocation type |
|---:|---|---:|---:|
| 0 | open | 0x15150 | 22 |
| 1 | mmap | 0x15154 | 22 |
| 2 | abort | 0x15158 | 22 |
| 3 | __libc_start_main | 0x1515c | 22 |
| 4 | signal | 0x15160 | 22 |
| 5 | Backup_read | 0x15164 | 22 |
| 6 | osal_wait_thread_exit | 0x15168 | 22 |
| 7 | __gmon_start__ | 0x1516c | 22 |
| 8 | osal_reg_sync_msg_queue_cb | 0x15170 | 22 |
| 9 | osal_thread_id | 0x15174 | 22 |
| 10 | system | 0x15178 | 22 |
| 11 | strchr | 0x1517c | 22 |
| 12 | __cxa_atexit | 0x15180 | 22 |
| 13 | dlclose | 0x15184 | 22 |
| 14 | memset | 0x15188 | 22 |
| 15 | statfs | 0x1518c | 22 |
| 16 | dlopen | 0x15190 | 22 |
| 17 | IMDB_find_entry | 0x15194 | 22 |
| 18 | osal_set_cpu | 0x15198 | 22 |
| 19 | usleep | 0x1519c | 22 |
| 20 | umount | 0x151a0 | 22 |
| 21 | free | 0x151a4 | 22 |
| 22 | read | 0x151a8 | 22 |
| 23 | write | 0x151ac | 22 |
| 24 | IMDB_find_target_bit | 0x151b0 | 22 |
| 25 | osal_rcv_msg_tmo | 0x151b4 | 22 |
| 26 | ioctl | 0x151b8 | 22 |
| 27 | osal_valloc_msg_wait | 0x151bc | 22 |
| 28 | osal_unreg_msg_queue_cb | 0x151c0 | 22 |
| 29 | osal_sig_sem | 0x151c4 | 22 |
| 30 | Backup_write | 0x151c8 | 22 |
| 31 | osal_snd_msg | 0x151cc | 22 |
| 32 | waitpid | 0x151d0 | 22 |
| 33 | printf | 0x151d4 | 22 |
| 34 | osal_create_waitable_thread | 0x151d8 | 22 |
| 35 | putenv | 0x151dc | 22 |
| 36 | close | 0x151e0 | 22 |
| 37 | mount | 0x151e4 | 22 |
| 38 | osal_wai_sem_tmo | 0x151e8 | 22 |
| 39 | malloc | 0x151ec | 22 |
| 40 | dlerror | 0x151f0 | 22 |
| 41 | sleep | 0x151f4 | 22 |
| 42 | puts | 0x151f8 | 22 |
| 43 | getpid | 0x151fc | 22 |
| 44 | fork | 0x15200 | 22 |
| 45 | osal_dynamic_id | 0x15204 | 22 |
| 46 | munmap | 0x15208 | 22 |
| 47 | __fxstat | 0x1520c | 22 |
| 48 | snprintf | 0x15210 | 22 |
| 49 | strncmp | 0x15214 | 22 |
| 50 | syscall | 0x15218 | 22 |
| 51 | osal_snd_sync_direct | 0x1521c | 22 |
| 52 | strcmp | 0x15220 | 22 |
| 53 | exit | 0x15224 | 22 |
| 54 | dlsym | 0x15228 | 22 |
| 55 | IMDB_get_entries | 0x1522c | 22 |
| 56 | osal_snd_sync_msg | 0x15230 | 22 |
| 57 | osal_free_msg | 0x15234 | 22 |

### Caller call targets and candidate PLT mappings

- Target 0x8ef8; in .plt=True; candidates=[{"header_size": 20, "entry_stride": 12, "relocation_index": 15, "index": 15, "symbol": "statfs", "got_address": "0x1518c", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 14, "index": 14, "symbol": "memset", "got_address": "0x15188", "relocation_type": 22}, {"header_size": 44, "entry_stride": 12, "relocation_index": 13, "index": 13, "symbol": "dlclose", "got_address": "0x15184", "relocation_type": 22}]
- Target 0x8e80; in .plt=True; candidates=[{"header_size": 20, "entry_stride": 12, "relocation_index": 5, "index": 5, "symbol": "Backup_read", "got_address": "0x15164", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 4, "index": 4, "symbol": "signal", "got_address": "0x15160", "relocation_type": 22}, {"header_size": 32, "entry_stride": 16, "relocation_index": 3, "index": 3, "symbol": "__libc_start_main", "got_address": "0x1515c", "relocation_type": 22}, {"header_size": 44, "entry_stride": 12, "relocation_index": 3, "index": 3, "symbol": "__libc_start_main", "got_address": "0x1515c", "relocation_type": 22}, {"header_size": 48, "entry_stride": 16, "relocation_index": 2, "index": 2, "symbol": "abort", "got_address": "0x15158", "relocation_type": 22}]
- Target 0x8e80; in .plt=True; candidates=[{"header_size": 20, "entry_stride": 12, "relocation_index": 5, "index": 5, "symbol": "Backup_read", "got_address": "0x15164", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 4, "index": 4, "symbol": "signal", "got_address": "0x15160", "relocation_type": 22}, {"header_size": 32, "entry_stride": 16, "relocation_index": 3, "index": 3, "symbol": "__libc_start_main", "got_address": "0x1515c", "relocation_type": 22}, {"header_size": 44, "entry_stride": 12, "relocation_index": 3, "index": 3, "symbol": "__libc_start_main", "got_address": "0x1515c", "relocation_type": 22}, {"header_size": 48, "entry_stride": 16, "relocation_index": 2, "index": 2, "symbol": "abort", "got_address": "0x15158", "relocation_type": 22}]
- Target 0xad50; in .plt=False; candidates=[]
- Target 0xad3c; in .plt=False; candidates=[]
- Target 0x909c; in .plt=True; candidates=[{"header_size": 20, "entry_stride": 12, "relocation_index": 50, "index": 50, "symbol": "syscall", "got_address": "0x15218", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 49, "index": 49, "symbol": "strncmp", "got_address": "0x15214", "relocation_type": 22}, {"header_size": 44, "entry_stride": 12, "relocation_index": 48, "index": 48, "symbol": "snprintf", "got_address": "0x15210", "relocation_type": 22}, {"header_size": 44, "entry_stride": 16, "relocation_index": 36, "index": 36, "symbol": "close", "got_address": "0x151e0", "relocation_type": 22}]
- Target 0xb2d0; in .plt=False; candidates=[]

### Caller PC-relative literal references

- 0xb38c: literal 0xb414 (.text, word 0xfa007c); pointed string=null; direct string="|"
- 0xb3ac: literal 0xb418 (.text, word 0xfa0076); pointed string=null; direct string="v"
- 0xb3b8: literal 0xb41c (.text, word 0xc2f00000); pointed string=null; direct string=null
- 0xb3c2: literal 0xb42c (.text, word 0xc638); pointed string=null; direct string=null
- 0xb3c6: literal 0xb420 (.text, word 0xc3ab); pointed string="delay=1"; direct string=null
- 0xb3dc: literal 0xb424 (.text, word 0xc3b3); pointed string="fn=/system/av-cam.bin load=1 debug=1"; direct string=null
- 0xb3e2: literal 0xb428 (.text, word 0xc3d8); pointed string="%s adr=0x%x %s %s"; direct string=null

### Wrapper call targets

- Target 0xadfc; in .plt=False; candidates=[]
- Target 0x8e44; in .plt=True; candidates=[{"header_size": 20, "entry_stride": 12, "relocation_index": 0, "index": 0, "symbol": "open", "got_address": "0x15150", "relocation_type": 22}, {"header_size": 20, "entry_stride": 16, "relocation_index": 0, "index": 0, "symbol": "open", "got_address": "0x15150", "relocation_type": 22}]
- Target 0xbef4; in .plt=False; candidates=[]
- Target 0x8e50; in .plt=True; candidates=[{"header_size": 20, "entry_stride": 12, "relocation_index": 1, "index": 1, "symbol": "mmap", "got_address": "0x15154", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 0, "index": 0, "symbol": "open", "got_address": "0x15150", "relocation_type": 22}, {"header_size": 32, "entry_stride": 16, "relocation_index": 0, "index": 0, "symbol": "open", "got_address": "0x15150", "relocation_type": 22}]
- Target 0x90b8; in .plt=True; candidates=[{"header_size": 48, "entry_stride": 12, "relocation_index": 50, "index": 50, "symbol": "syscall", "got_address": "0x15218", "relocation_type": 22}]
- Target 0x9080; in .plt=True; candidates=[{"header_size": 32, "entry_stride": 16, "relocation_index": 35, "index": 35, "symbol": "putenv", "got_address": "0x151dc", "relocation_type": 22}, {"header_size": 48, "entry_stride": 16, "relocation_index": 34, "index": 34, "symbol": "osal_create_waitable_thread", "got_address": "0x151d8", "relocation_type": 22}, {"header_size": 52, "entry_stride": 12, "relocation_index": 45, "index": 45, "symbol": "osal_dynamic_id", "got_address": "0x15204", "relocation_type": 22}]
- Target 0x9008; in .plt=True; candidates=[{"header_size": 52, "entry_stride": 12, "relocation_index": 35, "index": 35, "symbol": "putenv", "got_address": "0x151dc", "relocation_type": 22}]
- Target 0xadfc; in .plt=False; candidates=[]

### Direct PLT target windows

#### 0x8e44

- Relocation candidates: [{"header_size": 20, "entry_stride": 12, "relocation_index": 0, "index": 0, "symbol": "open", "got_address": "0x15150", "relocation_type": 22}, {"header_size": 20, "entry_stride": 16, "relocation_index": 0, "index": 0, "symbol": "open", "got_address": "0x15150", "relocation_type": 22}]

ARM:
~~~asm
0x00008E44: add       ip, pc, #0, #12 [00c68fe2]
0x00008E48: add       ip, ip, #12, #20 [0cca8ce2]
0x00008E4C: ldr       pc, [ip, #0x304]! [04f3bce5]
0x00008E50: add       ip, pc, #0, #12 [00c68fe2]
0x00008E54: add       ip, ip, #12, #20 [0cca8ce2]
0x00008E58: ldr       pc, [ip, #0x2fc]! [fcf2bce5]
~~~

Thumb:
~~~asm
~~~

#### 0x8e50

- Relocation candidates: [{"header_size": 20, "entry_stride": 12, "relocation_index": 1, "index": 1, "symbol": "mmap", "got_address": "0x15154", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 0, "index": 0, "symbol": "open", "got_address": "0x15150", "relocation_type": 22}, {"header_size": 32, "entry_stride": 16, "relocation_index": 0, "index": 0, "symbol": "open", "got_address": "0x15150", "relocation_type": 22}]

ARM:
~~~asm
0x00008E50: add       ip, pc, #0, #12 [00c68fe2]
0x00008E54: add       ip, ip, #12, #20 [0cca8ce2]
0x00008E58: ldr       pc, [ip, #0x2fc]! [fcf2bce5]
0x00008E5C: add       ip, pc, #0, #12 [00c68fe2]
0x00008E60: add       ip, ip, #12, #20 [0cca8ce2]
0x00008E64: ldr       pc, [ip, #0x2f4]! [f4f2bce5]
~~~

Thumb:
~~~asm
~~~

#### 0x8e80

- Relocation candidates: [{"header_size": 20, "entry_stride": 12, "relocation_index": 5, "index": 5, "symbol": "Backup_read", "got_address": "0x15164", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 4, "index": 4, "symbol": "signal", "got_address": "0x15160", "relocation_type": 22}, {"header_size": 32, "entry_stride": 16, "relocation_index": 3, "index": 3, "symbol": "__libc_start_main", "got_address": "0x1515c", "relocation_type": 22}, {"header_size": 44, "entry_stride": 12, "relocation_index": 3, "index": 3, "symbol": "__libc_start_main", "got_address": "0x1515c", "relocation_type": 22}, {"header_size": 48, "entry_stride": 16, "relocation_index": 2, "index": 2, "symbol": "abort", "got_address": "0x15158", "relocation_type": 22}]

ARM:
~~~asm
0x00008E80: add       ip, pc, #0, #12 [00c68fe2]
0x00008E84: add       ip, ip, #12, #20 [0cca8ce2]
0x00008E88: ldr       pc, [ip, #0x2dc]! [dcf2bce5]
0x00008E8C: add       ip, pc, #0, #12 [00c68fe2]
0x00008E90: add       ip, ip, #12, #20 [0cca8ce2]
0x00008E94: ldr       pc, [ip, #0x2d4]! [d4f2bce5]
~~~

Thumb:
~~~asm
~~~

#### 0x8ef8

- Relocation candidates: [{"header_size": 20, "entry_stride": 12, "relocation_index": 15, "index": 15, "symbol": "statfs", "got_address": "0x1518c", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 14, "index": 14, "symbol": "memset", "got_address": "0x15188", "relocation_type": 22}, {"header_size": 44, "entry_stride": 12, "relocation_index": 13, "index": 13, "symbol": "dlclose", "got_address": "0x15184", "relocation_type": 22}]

ARM:
~~~asm
0x00008EF8: add       ip, pc, #0, #12 [00c68fe2]
0x00008EFC: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F00: ldr       pc, [ip, #0x288]! [88f2bce5]
0x00008F04: add       ip, pc, #0, #12 [00c68fe2]
0x00008F08: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F0C: ldr       pc, [ip, #0x280]! [80f2bce5]
~~~

Thumb:
~~~asm
~~~

#### 0x909c

- Relocation candidates: [{"header_size": 20, "entry_stride": 12, "relocation_index": 50, "index": 50, "symbol": "syscall", "got_address": "0x15218", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 49, "index": 49, "symbol": "strncmp", "got_address": "0x15214", "relocation_type": 22}, {"header_size": 44, "entry_stride": 12, "relocation_index": 48, "index": 48, "symbol": "snprintf", "got_address": "0x15210", "relocation_type": 22}, {"header_size": 44, "entry_stride": 16, "relocation_index": 36, "index": 36, "symbol": "close", "got_address": "0x151e0", "relocation_type": 22}]

ARM:
~~~asm
0x0000909C: add       ip, pc, #0, #12 [00c68fe2]
0x000090A0: add       ip, ip, #12, #20 [0cca8ce2]
0x000090A4: ldr       pc, [ip, #0x16c]! [6cf1bce5]
0x000090A8: add       ip, pc, #0, #12 [00c68fe2]
0x000090AC: add       ip, ip, #12, #20 [0cca8ce2]
0x000090B0: ldr       pc, [ip, #0x164]! [64f1bce5]
~~~

Thumb:
~~~asm
~~~

### Complete .plt ARM disassembly

~~~asm
0x00008E30: str       lr, [sp, #-4]! [04e02de5]
0x00008E34: ldr       lr, [pc, #4] [04e09fe5]
0x00008E38: add       lr, pc, lr [0ee08fe0]
0x00008E3C: ldr       pc, [lr, #8]! [08f0bee5]
0x00008E40: andeq     ip, r0, r4, lsl #6 [04c30000]
0x00008E44: add       ip, pc, #0, #12 [00c68fe2]
0x00008E48: add       ip, ip, #12, #20 [0cca8ce2]
0x00008E4C: ldr       pc, [ip, #0x304]! [04f3bce5]
0x00008E50: add       ip, pc, #0, #12 [00c68fe2]
0x00008E54: add       ip, ip, #12, #20 [0cca8ce2]
0x00008E58: ldr       pc, [ip, #0x2fc]! [fcf2bce5]
0x00008E5C: add       ip, pc, #0, #12 [00c68fe2]
0x00008E60: add       ip, ip, #12, #20 [0cca8ce2]
0x00008E64: ldr       pc, [ip, #0x2f4]! [f4f2bce5]
0x00008E68: add       ip, pc, #0, #12 [00c68fe2]
0x00008E6C: add       ip, ip, #12, #20 [0cca8ce2]
0x00008E70: ldr       pc, [ip, #0x2ec]! [ecf2bce5]
0x00008E74: add       ip, pc, #0, #12 [00c68fe2]
0x00008E78: add       ip, ip, #12, #20 [0cca8ce2]
0x00008E7C: ldr       pc, [ip, #0x2e4]! [e4f2bce5]
0x00008E80: add       ip, pc, #0, #12 [00c68fe2]
0x00008E84: add       ip, ip, #12, #20 [0cca8ce2]
0x00008E88: ldr       pc, [ip, #0x2dc]! [dcf2bce5]
0x00008E8C: add       ip, pc, #0, #12 [00c68fe2]
0x00008E90: add       ip, ip, #12, #20 [0cca8ce2]
0x00008E94: ldr       pc, [ip, #0x2d4]! [d4f2bce5]
0x00008E98: uxtab16mi r4, r0, r8, ror #8 [7847c046]
0x00008E9C: add       ip, pc, #0, #12 [00c68fe2]
0x00008EA0: add       ip, ip, #12, #20 [0cca8ce2]
0x00008EA4: ldr       pc, [ip, #0x2c8]! [c8f2bce5]
0x00008EA8: add       ip, pc, #0, #12 [00c68fe2]
0x00008EAC: add       ip, ip, #12, #20 [0cca8ce2]
0x00008EB0: ldr       pc, [ip, #0x2c0]! [c0f2bce5]
0x00008EB4: add       ip, pc, #0, #12 [00c68fe2]
0x00008EB8: add       ip, ip, #12, #20 [0cca8ce2]
0x00008EBC: ldr       pc, [ip, #0x2b8]! [b8f2bce5]
0x00008EC0: add       ip, pc, #0, #12 [00c68fe2]
0x00008EC4: add       ip, ip, #12, #20 [0cca8ce2]
0x00008EC8: ldr       pc, [ip, #0x2b0]! [b0f2bce5]
0x00008ECC: uxtab16mi r4, r0, r8, ror #8 [7847c046]
0x00008ED0: add       ip, pc, #0, #12 [00c68fe2]
0x00008ED4: add       ip, ip, #12, #20 [0cca8ce2]
0x00008ED8: ldr       pc, [ip, #0x2a4]! [a4f2bce5]
0x00008EDC: uxtab16mi r4, r0, r8, ror #8 [7847c046]
0x00008EE0: add       ip, pc, #0, #12 [00c68fe2]
0x00008EE4: add       ip, ip, #12, #20 [0cca8ce2]
0x00008EE8: ldr       pc, [ip, #0x298]! [98f2bce5]
0x00008EEC: add       ip, pc, #0, #12 [00c68fe2]
0x00008EF0: add       ip, ip, #12, #20 [0cca8ce2]
0x00008EF4: ldr       pc, [ip, #0x290]! [90f2bce5]
0x00008EF8: add       ip, pc, #0, #12 [00c68fe2]
0x00008EFC: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F00: ldr       pc, [ip, #0x288]! [88f2bce5]
0x00008F04: add       ip, pc, #0, #12 [00c68fe2]
0x00008F08: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F0C: ldr       pc, [ip, #0x280]! [80f2bce5]
0x00008F10: add       ip, pc, #0, #12 [00c68fe2]
0x00008F14: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F18: ldr       pc, [ip, #0x278]! [78f2bce5]
0x00008F1C: add       ip, pc, #0, #12 [00c68fe2]
0x00008F20: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F24: ldr       pc, [ip, #0x270]! [70f2bce5]
0x00008F28: add       ip, pc, #0, #12 [00c68fe2]
0x00008F2C: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F30: ldr       pc, [ip, #0x268]! [68f2bce5]
0x00008F34: add       ip, pc, #0, #12 [00c68fe2]
0x00008F38: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F3C: ldr       pc, [ip, #0x260]! [60f2bce5]
0x00008F40: add       ip, pc, #0, #12 [00c68fe2]
0x00008F44: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F48: ldr       pc, [ip, #0x258]! [58f2bce5]
0x00008F4C: uxtab16mi r4, r0, r8, ror #8 [7847c046]
0x00008F50: add       ip, pc, #0, #12 [00c68fe2]
0x00008F54: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F58: ldr       pc, [ip, #0x24c]! [4cf2bce5]
0x00008F5C: add       ip, pc, #0, #12 [00c68fe2]
0x00008F60: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F64: ldr       pc, [ip, #0x244]! [44f2bce5]
0x00008F68: add       ip, pc, #0, #12 [00c68fe2]
0x00008F6C: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F70: ldr       pc, [ip, #0x23c]! [3cf2bce5]
0x00008F74: add       ip, pc, #0, #12 [00c68fe2]
0x00008F78: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F7C: ldr       pc, [ip, #0x234]! [34f2bce5]
0x00008F80: add       ip, pc, #0, #12 [00c68fe2]
0x00008F84: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F88: ldr       pc, [ip, #0x22c]! [2cf2bce5]
0x00008F8C: add       ip, pc, #0, #12 [00c68fe2]
0x00008F90: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F94: ldr       pc, [ip, #0x224]! [24f2bce5]
0x00008F98: add       ip, pc, #0, #12 [00c68fe2]
0x00008F9C: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FA0: ldr       pc, [ip, #0x21c]! [1cf2bce5]
0x00008FA4: add       ip, pc, #0, #12 [00c68fe2]
0x00008FA8: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FAC: ldr       pc, [ip, #0x214]! [14f2bce5]
0x00008FB0: add       ip, pc, #0, #12 [00c68fe2]
0x00008FB4: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FB8: ldr       pc, [ip, #0x20c]! [0cf2bce5]
0x00008FBC: add       ip, pc, #0, #12 [00c68fe2]
0x00008FC0: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FC4: ldr       pc, [ip, #0x204]! [04f2bce5]
0x00008FC8: add       ip, pc, #0, #12 [00c68fe2]
0x00008FCC: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FD0: ldr       pc, [ip, #0x1fc]! [fcf1bce5]
0x00008FD4: add       ip, pc, #0, #12 [00c68fe2]
0x00008FD8: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FDC: ldr       pc, [ip, #0x1f4]! [f4f1bce5]
0x00008FE0: uxtab16mi r4, r0, r8, ror #8 [7847c046]
0x00008FE4: add       ip, pc, #0, #12 [00c68fe2]
0x00008FE8: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FEC: ldr       pc, [ip, #0x1e8]! [e8f1bce5]
0x00008FF0: add       ip, pc, #0, #12 [00c68fe2]
0x00008FF4: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FF8: ldr       pc, [ip, #0x1e0]! [e0f1bce5]
0x00008FFC: add       ip, pc, #0, #12 [00c68fe2]
0x00009000: add       ip, ip, #12, #20 [0cca8ce2]
0x00009004: ldr       pc, [ip, #0x1d8]! [d8f1bce5]
0x00009008: add       ip, pc, #0, #12 [00c68fe2]
0x0000900C: add       ip, ip, #12, #20 [0cca8ce2]
0x00009010: ldr       pc, [ip, #0x1d0]! [d0f1bce5]
0x00009014: add       ip, pc, #0, #12 [00c68fe2]
0x00009018: add       ip, ip, #12, #20 [0cca8ce2]
0x0000901C: ldr       pc, [ip, #0x1c8]! [c8f1bce5]
0x00009020: add       ip, pc, #0, #12 [00c68fe2]
0x00009024: add       ip, ip, #12, #20 [0cca8ce2]
0x00009028: ldr       pc, [ip, #0x1c0]! [c0f1bce5]
0x0000902C: add       ip, pc, #0, #12 [00c68fe2]
0x00009030: add       ip, ip, #12, #20 [0cca8ce2]
0x00009034: ldr       pc, [ip, #0x1b8]! [b8f1bce5]
0x00009038: add       ip, pc, #0, #12 [00c68fe2]
0x0000903C: add       ip, ip, #12, #20 [0cca8ce2]
0x00009040: ldr       pc, [ip, #0x1b0]! [b0f1bce5]
0x00009044: add       ip, pc, #0, #12 [00c68fe2]
0x00009048: add       ip, ip, #12, #20 [0cca8ce2]
0x0000904C: ldr       pc, [ip, #0x1a8]! [a8f1bce5]
0x00009050: add       ip, pc, #0, #12 [00c68fe2]
0x00009054: add       ip, ip, #12, #20 [0cca8ce2]
0x00009058: ldr       pc, [ip, #0x1a0]! [a0f1bce5]
0x0000905C: add       ip, pc, #0, #12 [00c68fe2]
0x00009060: add       ip, ip, #12, #20 [0cca8ce2]
0x00009064: ldr       pc, [ip, #0x198]! [98f1bce5]
0x00009068: add       ip, pc, #0, #12 [00c68fe2]
0x0000906C: add       ip, ip, #12, #20 [0cca8ce2]
0x00009070: ldr       pc, [ip, #0x190]! [90f1bce5]
0x00009074: add       ip, pc, #0, #12 [00c68fe2]
0x00009078: add       ip, ip, #12, #20 [0cca8ce2]
0x0000907C: ldr       pc, [ip, #0x188]! [88f1bce5]
0x00009080: add       ip, pc, #0, #12 [00c68fe2]
0x00009084: add       ip, ip, #12, #20 [0cca8ce2]
0x00009088: ldr       pc, [ip, #0x180]! [80f1bce5]
0x0000908C: uxtab16mi r4, r0, r8, ror #8 [7847c046]
0x00009090: add       ip, pc, #0, #12 [00c68fe2]
0x00009094: add       ip, ip, #12, #20 [0cca8ce2]
0x00009098: ldr       pc, [ip, #0x174]! [74f1bce5]
0x0000909C: add       ip, pc, #0, #12 [00c68fe2]
0x000090A0: add       ip, ip, #12, #20 [0cca8ce2]
0x000090A4: ldr       pc, [ip, #0x16c]! [6cf1bce5]
0x000090A8: add       ip, pc, #0, #12 [00c68fe2]
0x000090AC: add       ip, ip, #12, #20 [0cca8ce2]
0x000090B0: ldr       pc, [ip, #0x164]! [64f1bce5]
0x000090B4: uxtab16mi r4, r0, r8, ror #8 [7847c046]
0x000090B8: add       ip, pc, #0, #12 [00c68fe2]
0x000090BC: add       ip, ip, #12, #20 [0cca8ce2]
0x000090C0: ldr       pc, [ip, #0x158]! [58f1bce5]
0x000090C4: add       ip, pc, #0, #12 [00c68fe2]
0x000090C8: add       ip, ip, #12, #20 [0cca8ce2]
0x000090CC: ldr       pc, [ip, #0x150]! [50f1bce5]
0x000090D0: add       ip, pc, #0, #12 [00c68fe2]
0x000090D4: add       ip, ip, #12, #20 [0cca8ce2]
0x000090D8: ldr       pc, [ip, #0x148]! [48f1bce5]
0x000090DC: add       ip, pc, #0, #12 [00c68fe2]
0x000090E0: add       ip, ip, #12, #20 [0cca8ce2]
0x000090E4: ldr       pc, [ip, #0x140]! [40f1bce5]
0x000090E8: add       ip, pc, #0, #12 [00c68fe2]
0x000090EC: add       ip, ip, #12, #20 [0cca8ce2]
0x000090F0: ldr       pc, [ip, #0x138]! [38f1bce5]
0x000090F4: add       ip, pc, #0, #12 [00c68fe2]
0x000090F8: add       ip, ip, #12, #20 [0cca8ce2]
0x000090FC: ldr       pc, [ip, #0x130]! [30f1bce5]
0x00009100: add       ip, pc, #0, #12 [00c68fe2]
0x00009104: add       ip, ip, #12, #20 [0cca8ce2]
0x00009108: ldr       pc, [ip, #0x128]! [28f1bce5]
0x0000910C: add       ip, pc, #0, #12 [00c68fe2]
0x00009110: add       ip, ip, #12, #20 [0cca8ce2]
0x00009114: ldr       pc, [ip, #0x120]! [20f1bce5]
~~~

## A7 II

- im.elf SHA-256: 33d629a30d02d5d3cc93ccd7efdabb6e68f39cda494d6f5765d043aa1ef295ff.
- PLT: 0x8ef4, size 756 bytes; .rel.plt entries: 59.
- Section-size layout candidates: [{"header_size": 44, "entry_stride": 12, "trailing_bytes": 4}, {"header_size": 48, "entry_stride": 12, "trailing_bytes": 0}]

### Ordered .rel.plt entries

| Index | Symbol | GOT address | Relocation type |
|---:|---|---:|---:|
| 0 | open | 0x15158 | 22 |
| 1 | mmap | 0x1515c | 22 |
| 2 | abort | 0x15160 | 22 |
| 3 | __libc_start_main | 0x15164 | 22 |
| 4 | signal | 0x15168 | 22 |
| 5 | Backup_read | 0x1516c | 22 |
| 6 | osal_wait_thread_exit | 0x15170 | 22 |
| 7 | __gmon_start__ | 0x15174 | 22 |
| 8 | osal_reg_sync_msg_queue_cb | 0x15178 | 22 |
| 9 | osal_thread_id | 0x1517c | 22 |
| 10 | system | 0x15180 | 22 |
| 11 | strchr | 0x15184 | 22 |
| 12 | __cxa_atexit | 0x15188 | 22 |
| 13 | dlclose | 0x1518c | 22 |
| 14 | memset | 0x15190 | 22 |
| 15 | statfs | 0x15194 | 22 |
| 16 | dlopen | 0x15198 | 22 |
| 17 | IMDB_find_entry | 0x1519c | 22 |
| 18 | osal_set_cpu | 0x151a0 | 22 |
| 19 | usleep | 0x151a4 | 22 |
| 20 | umount | 0x151a8 | 22 |
| 21 | free | 0x151ac | 22 |
| 22 | read | 0x151b0 | 22 |
| 23 | write | 0x151b4 | 22 |
| 24 | IMDB_find_target_bit | 0x151b8 | 22 |
| 25 | osal_rcv_msg_tmo | 0x151bc | 22 |
| 26 | ioctl | 0x151c0 | 22 |
| 27 | osal_valloc_msg_wait | 0x151c4 | 22 |
| 28 | osal_unreg_msg_queue_cb | 0x151c8 | 22 |
| 29 | osal_sig_sem | 0x151cc | 22 |
| 30 | Backup_write | 0x151d0 | 22 |
| 31 | osal_snd_msg | 0x151d4 | 22 |
| 32 | waitpid | 0x151d8 | 22 |
| 33 | printf | 0x151dc | 22 |
| 34 | osal_create_waitable_thread | 0x151e0 | 22 |
| 35 | putenv | 0x151e4 | 22 |
| 36 | close | 0x151e8 | 22 |
| 37 | mount | 0x151ec | 22 |
| 38 | osal_wai_sem_tmo | 0x151f0 | 22 |
| 39 | malloc | 0x151f4 | 22 |
| 40 | dlerror | 0x151f8 | 22 |
| 41 | sleep | 0x151fc | 22 |
| 42 | puts | 0x15200 | 22 |
| 43 | getpid | 0x15204 | 22 |
| 44 | fork | 0x15208 | 22 |
| 45 | osal_dynamic_id | 0x1520c | 22 |
| 46 | munmap | 0x15210 | 22 |
| 47 | __fxstat | 0x15214 | 22 |
| 48 | snprintf | 0x15218 | 22 |
| 49 | strncmp | 0x1521c | 22 |
| 50 | jemalloc_show_simple_stat | 0x15220 | 22 |
| 51 | syscall | 0x15224 | 22 |
| 52 | osal_snd_sync_direct | 0x15228 | 22 |
| 53 | strcmp | 0x1522c | 22 |
| 54 | exit | 0x15230 | 22 |
| 55 | dlsym | 0x15234 | 22 |
| 56 | IMDB_get_entries | 0x15238 | 22 |
| 57 | osal_snd_sync_msg | 0x1523c | 22 |
| 58 | osal_free_msg | 0x15240 | 22 |

### Caller call targets and candidate PLT mappings

- Target 0x8fbc; in .plt=True; candidates=[{"header_size": 20, "entry_stride": 12, "relocation_index": 15, "index": 15, "symbol": "statfs", "got_address": "0x15194", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 14, "index": 14, "symbol": "memset", "got_address": "0x15190", "relocation_type": 22}, {"header_size": 44, "entry_stride": 12, "relocation_index": 13, "index": 13, "symbol": "dlclose", "got_address": "0x1518c", "relocation_type": 22}]
- Target 0x8f44; in .plt=True; candidates=[{"header_size": 20, "entry_stride": 12, "relocation_index": 5, "index": 5, "symbol": "Backup_read", "got_address": "0x1516c", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 4, "index": 4, "symbol": "signal", "got_address": "0x15168", "relocation_type": 22}, {"header_size": 32, "entry_stride": 16, "relocation_index": 3, "index": 3, "symbol": "__libc_start_main", "got_address": "0x15164", "relocation_type": 22}, {"header_size": 44, "entry_stride": 12, "relocation_index": 3, "index": 3, "symbol": "__libc_start_main", "got_address": "0x15164", "relocation_type": 22}, {"header_size": 48, "entry_stride": 16, "relocation_index": 2, "index": 2, "symbol": "abort", "got_address": "0x15160", "relocation_type": 22}]
- Target 0x8f44; in .plt=True; candidates=[{"header_size": 20, "entry_stride": 12, "relocation_index": 5, "index": 5, "symbol": "Backup_read", "got_address": "0x1516c", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 4, "index": 4, "symbol": "signal", "got_address": "0x15168", "relocation_type": 22}, {"header_size": 32, "entry_stride": 16, "relocation_index": 3, "index": 3, "symbol": "__libc_start_main", "got_address": "0x15164", "relocation_type": 22}, {"header_size": 44, "entry_stride": 12, "relocation_index": 3, "index": 3, "symbol": "__libc_start_main", "got_address": "0x15164", "relocation_type": 22}, {"header_size": 48, "entry_stride": 16, "relocation_index": 2, "index": 2, "symbol": "abort", "got_address": "0x15160", "relocation_type": 22}]
- Target 0xae80; in .plt=False; candidates=[]
- Target 0xae6c; in .plt=False; candidates=[]
- Target 0x9160; in .plt=True; candidates=[{"header_size": 20, "entry_stride": 12, "relocation_index": 50, "index": 50, "symbol": "jemalloc_show_simple_stat", "got_address": "0x15220", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 49, "index": 49, "symbol": "strncmp", "got_address": "0x1521c", "relocation_type": 22}, {"header_size": 44, "entry_stride": 12, "relocation_index": 48, "index": 48, "symbol": "snprintf", "got_address": "0x15218", "relocation_type": 22}, {"header_size": 44, "entry_stride": 16, "relocation_index": 36, "index": 36, "symbol": "close", "got_address": "0x151e8", "relocation_type": 22}]
- Target 0xb400; in .plt=False; candidates=[]

### Caller PC-relative literal references

- 0xb4bc: literal 0xb544 (.text, word 0xfa007c); pointed string=null; direct string="|"
- 0xb4dc: literal 0xb548 (.text, word 0xfa0076); pointed string=null; direct string="v"
- 0xb4e8: literal 0xb54c (.text, word 0xc2f00000); pointed string=null; direct string=null
- 0xb4f2: literal 0xb55c (.text, word 0xc76c); pointed string=null; direct string=null
- 0xb4f6: literal 0xb550 (.text, word 0xc4df); pointed string="delay=1"; direct string=null
- 0xb50c: literal 0xb554 (.text, word 0xc4e7); pointed string="fn=/system/av-cam.bin load=1 debug=1"; direct string=null
- 0xb512: literal 0xb558 (.text, word 0xc50c); pointed string="%s adr=0x%x %s %s"; direct string=null

### Wrapper call targets

- Target 0xaf2c; in .plt=False; candidates=[]
- Target 0x8f08; in .plt=True; candidates=[{"header_size": 20, "entry_stride": 12, "relocation_index": 0, "index": 0, "symbol": "open", "got_address": "0x15158", "relocation_type": 22}, {"header_size": 20, "entry_stride": 16, "relocation_index": 0, "index": 0, "symbol": "open", "got_address": "0x15158", "relocation_type": 22}]
- Target 0xc024; in .plt=False; candidates=[]
- Target 0x8f14; in .plt=True; candidates=[{"header_size": 20, "entry_stride": 12, "relocation_index": 1, "index": 1, "symbol": "mmap", "got_address": "0x1515c", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 0, "index": 0, "symbol": "open", "got_address": "0x15158", "relocation_type": 22}, {"header_size": 32, "entry_stride": 16, "relocation_index": 0, "index": 0, "symbol": "open", "got_address": "0x15158", "relocation_type": 22}]
- Target 0x9188; in .plt=True; candidates=[{"header_size": 20, "entry_stride": 16, "relocation_index": 40, "index": 40, "symbol": "dlerror", "got_address": "0x151f8", "relocation_type": 22}, {"header_size": 48, "entry_stride": 12, "relocation_index": 51, "index": 51, "symbol": "syscall", "got_address": "0x15224", "relocation_type": 22}, {"header_size": 52, "entry_stride": 16, "relocation_index": 38, "index": 38, "symbol": "osal_wai_sem_tmo", "got_address": "0x151f0", "relocation_type": 22}]
- Target 0x9144; in .plt=True; candidates=[{"header_size": 32, "entry_stride": 16, "relocation_index": 35, "index": 35, "symbol": "putenv", "got_address": "0x151e4", "relocation_type": 22}, {"header_size": 48, "entry_stride": 16, "relocation_index": 34, "index": 34, "symbol": "osal_create_waitable_thread", "got_address": "0x151e0", "relocation_type": 22}, {"header_size": 52, "entry_stride": 12, "relocation_index": 45, "index": 45, "symbol": "osal_dynamic_id", "got_address": "0x1520c", "relocation_type": 22}]
- Target 0x90cc; in .plt=True; candidates=[{"header_size": 52, "entry_stride": 12, "relocation_index": 35, "index": 35, "symbol": "putenv", "got_address": "0x151e4", "relocation_type": 22}]
- Target 0xaf2c; in .plt=False; candidates=[]

### Direct PLT target windows

#### 0x8f08

- Relocation candidates: [{"header_size": 20, "entry_stride": 12, "relocation_index": 0, "index": 0, "symbol": "open", "got_address": "0x15158", "relocation_type": 22}, {"header_size": 20, "entry_stride": 16, "relocation_index": 0, "index": 0, "symbol": "open", "got_address": "0x15158", "relocation_type": 22}]

ARM:
~~~asm
0x00008F08: add       ip, pc, #0, #12 [00c68fe2]
0x00008F0C: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F10: ldr       pc, [ip, #0x248]! [48f2bce5]
0x00008F14: add       ip, pc, #0, #12 [00c68fe2]
0x00008F18: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F1C: ldr       pc, [ip, #0x240]! [40f2bce5]
~~~

Thumb:
~~~asm
~~~

#### 0x8f14

- Relocation candidates: [{"header_size": 20, "entry_stride": 12, "relocation_index": 1, "index": 1, "symbol": "mmap", "got_address": "0x1515c", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 0, "index": 0, "symbol": "open", "got_address": "0x15158", "relocation_type": 22}, {"header_size": 32, "entry_stride": 16, "relocation_index": 0, "index": 0, "symbol": "open", "got_address": "0x15158", "relocation_type": 22}]

ARM:
~~~asm
0x00008F14: add       ip, pc, #0, #12 [00c68fe2]
0x00008F18: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F1C: ldr       pc, [ip, #0x240]! [40f2bce5]
0x00008F20: add       ip, pc, #0, #12 [00c68fe2]
0x00008F24: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F28: ldr       pc, [ip, #0x238]! [38f2bce5]
~~~

Thumb:
~~~asm
~~~

#### 0x8f44

- Relocation candidates: [{"header_size": 20, "entry_stride": 12, "relocation_index": 5, "index": 5, "symbol": "Backup_read", "got_address": "0x1516c", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 4, "index": 4, "symbol": "signal", "got_address": "0x15168", "relocation_type": 22}, {"header_size": 32, "entry_stride": 16, "relocation_index": 3, "index": 3, "symbol": "__libc_start_main", "got_address": "0x15164", "relocation_type": 22}, {"header_size": 44, "entry_stride": 12, "relocation_index": 3, "index": 3, "symbol": "__libc_start_main", "got_address": "0x15164", "relocation_type": 22}, {"header_size": 48, "entry_stride": 16, "relocation_index": 2, "index": 2, "symbol": "abort", "got_address": "0x15160", "relocation_type": 22}]

ARM:
~~~asm
0x00008F44: add       ip, pc, #0, #12 [00c68fe2]
0x00008F48: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F4C: ldr       pc, [ip, #0x220]! [20f2bce5]
0x00008F50: add       ip, pc, #0, #12 [00c68fe2]
0x00008F54: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F58: ldr       pc, [ip, #0x218]! [18f2bce5]
~~~

Thumb:
~~~asm
~~~

#### 0x8fbc

- Relocation candidates: [{"header_size": 20, "entry_stride": 12, "relocation_index": 15, "index": 15, "symbol": "statfs", "got_address": "0x15194", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 14, "index": 14, "symbol": "memset", "got_address": "0x15190", "relocation_type": 22}, {"header_size": 44, "entry_stride": 12, "relocation_index": 13, "index": 13, "symbol": "dlclose", "got_address": "0x1518c", "relocation_type": 22}]

ARM:
~~~asm
0x00008FBC: add       ip, pc, #0, #12 [00c68fe2]
0x00008FC0: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FC4: ldr       pc, [ip, #0x1cc]! [ccf1bce5]
0x00008FC8: add       ip, pc, #0, #12 [00c68fe2]
0x00008FCC: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FD0: ldr       pc, [ip, #0x1c4]! [c4f1bce5]
~~~

Thumb:
~~~asm
~~~

#### 0x9160

- Relocation candidates: [{"header_size": 20, "entry_stride": 12, "relocation_index": 50, "index": 50, "symbol": "jemalloc_show_simple_stat", "got_address": "0x15220", "relocation_type": 22}, {"header_size": 32, "entry_stride": 12, "relocation_index": 49, "index": 49, "symbol": "strncmp", "got_address": "0x1521c", "relocation_type": 22}, {"header_size": 44, "entry_stride": 12, "relocation_index": 48, "index": 48, "symbol": "snprintf", "got_address": "0x15218", "relocation_type": 22}, {"header_size": 44, "entry_stride": 16, "relocation_index": 36, "index": 36, "symbol": "close", "got_address": "0x151e8", "relocation_type": 22}]

ARM:
~~~asm
0x00009160: add       ip, pc, #0, #12 [00c68fe2]
0x00009164: add       ip, ip, #12, #20 [0cca8ce2]
0x00009168: ldr       pc, [ip, #0xb0]! [b0f0bce5]
0x0000916C: add       ip, pc, #0, #12 [00c68fe2]
0x00009170: add       ip, ip, #12, #20 [0cca8ce2]
0x00009174: ldr       pc, [ip, #0xa8]! [a8f0bce5]
~~~

Thumb:
~~~asm
~~~

### Complete .plt ARM disassembly

~~~asm
0x00008EF4: str       lr, [sp, #-4]! [04e02de5]
0x00008EF8: ldr       lr, [pc, #4] [04e09fe5]
0x00008EFC: add       lr, pc, lr [0ee08fe0]
0x00008F00: ldr       pc, [lr, #8]! [08f0bee5]
0x00008F04: andeq     ip, r0, r8, asr #4 [48c20000]
0x00008F08: add       ip, pc, #0, #12 [00c68fe2]
0x00008F0C: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F10: ldr       pc, [ip, #0x248]! [48f2bce5]
0x00008F14: add       ip, pc, #0, #12 [00c68fe2]
0x00008F18: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F1C: ldr       pc, [ip, #0x240]! [40f2bce5]
0x00008F20: add       ip, pc, #0, #12 [00c68fe2]
0x00008F24: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F28: ldr       pc, [ip, #0x238]! [38f2bce5]
0x00008F2C: add       ip, pc, #0, #12 [00c68fe2]
0x00008F30: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F34: ldr       pc, [ip, #0x230]! [30f2bce5]
0x00008F38: add       ip, pc, #0, #12 [00c68fe2]
0x00008F3C: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F40: ldr       pc, [ip, #0x228]! [28f2bce5]
0x00008F44: add       ip, pc, #0, #12 [00c68fe2]
0x00008F48: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F4C: ldr       pc, [ip, #0x220]! [20f2bce5]
0x00008F50: add       ip, pc, #0, #12 [00c68fe2]
0x00008F54: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F58: ldr       pc, [ip, #0x218]! [18f2bce5]
0x00008F5C: uxtab16mi r4, r0, r8, ror #8 [7847c046]
0x00008F60: add       ip, pc, #0, #12 [00c68fe2]
0x00008F64: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F68: ldr       pc, [ip, #0x20c]! [0cf2bce5]
0x00008F6C: add       ip, pc, #0, #12 [00c68fe2]
0x00008F70: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F74: ldr       pc, [ip, #0x204]! [04f2bce5]
0x00008F78: add       ip, pc, #0, #12 [00c68fe2]
0x00008F7C: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F80: ldr       pc, [ip, #0x1fc]! [fcf1bce5]
0x00008F84: add       ip, pc, #0, #12 [00c68fe2]
0x00008F88: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F8C: ldr       pc, [ip, #0x1f4]! [f4f1bce5]
0x00008F90: uxtab16mi r4, r0, r8, ror #8 [7847c046]
0x00008F94: add       ip, pc, #0, #12 [00c68fe2]
0x00008F98: add       ip, ip, #12, #20 [0cca8ce2]
0x00008F9C: ldr       pc, [ip, #0x1e8]! [e8f1bce5]
0x00008FA0: uxtab16mi r4, r0, r8, ror #8 [7847c046]
0x00008FA4: add       ip, pc, #0, #12 [00c68fe2]
0x00008FA8: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FAC: ldr       pc, [ip, #0x1dc]! [dcf1bce5]
0x00008FB0: add       ip, pc, #0, #12 [00c68fe2]
0x00008FB4: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FB8: ldr       pc, [ip, #0x1d4]! [d4f1bce5]
0x00008FBC: add       ip, pc, #0, #12 [00c68fe2]
0x00008FC0: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FC4: ldr       pc, [ip, #0x1cc]! [ccf1bce5]
0x00008FC8: add       ip, pc, #0, #12 [00c68fe2]
0x00008FCC: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FD0: ldr       pc, [ip, #0x1c4]! [c4f1bce5]
0x00008FD4: add       ip, pc, #0, #12 [00c68fe2]
0x00008FD8: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FDC: ldr       pc, [ip, #0x1bc]! [bcf1bce5]
0x00008FE0: add       ip, pc, #0, #12 [00c68fe2]
0x00008FE4: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FE8: ldr       pc, [ip, #0x1b4]! [b4f1bce5]
0x00008FEC: add       ip, pc, #0, #12 [00c68fe2]
0x00008FF0: add       ip, ip, #12, #20 [0cca8ce2]
0x00008FF4: ldr       pc, [ip, #0x1ac]! [acf1bce5]
0x00008FF8: add       ip, pc, #0, #12 [00c68fe2]
0x00008FFC: add       ip, ip, #12, #20 [0cca8ce2]
0x00009000: ldr       pc, [ip, #0x1a4]! [a4f1bce5]
0x00009004: add       ip, pc, #0, #12 [00c68fe2]
0x00009008: add       ip, ip, #12, #20 [0cca8ce2]
0x0000900C: ldr       pc, [ip, #0x19c]! [9cf1bce5]
0x00009010: uxtab16mi r4, r0, r8, ror #8 [7847c046]
0x00009014: add       ip, pc, #0, #12 [00c68fe2]
0x00009018: add       ip, ip, #12, #20 [0cca8ce2]
0x0000901C: ldr       pc, [ip, #0x190]! [90f1bce5]
0x00009020: add       ip, pc, #0, #12 [00c68fe2]
0x00009024: add       ip, ip, #12, #20 [0cca8ce2]
0x00009028: ldr       pc, [ip, #0x188]! [88f1bce5]
0x0000902C: add       ip, pc, #0, #12 [00c68fe2]
0x00009030: add       ip, ip, #12, #20 [0cca8ce2]
0x00009034: ldr       pc, [ip, #0x180]! [80f1bce5]
0x00009038: add       ip, pc, #0, #12 [00c68fe2]
0x0000903C: add       ip, ip, #12, #20 [0cca8ce2]
0x00009040: ldr       pc, [ip, #0x178]! [78f1bce5]
0x00009044: add       ip, pc, #0, #12 [00c68fe2]
0x00009048: add       ip, ip, #12, #20 [0cca8ce2]
0x0000904C: ldr       pc, [ip, #0x170]! [70f1bce5]
0x00009050: add       ip, pc, #0, #12 [00c68fe2]
0x00009054: add       ip, ip, #12, #20 [0cca8ce2]
0x00009058: ldr       pc, [ip, #0x168]! [68f1bce5]
0x0000905C: add       ip, pc, #0, #12 [00c68fe2]
0x00009060: add       ip, ip, #12, #20 [0cca8ce2]
0x00009064: ldr       pc, [ip, #0x160]! [60f1bce5]
0x00009068: add       ip, pc, #0, #12 [00c68fe2]
0x0000906C: add       ip, ip, #12, #20 [0cca8ce2]
0x00009070: ldr       pc, [ip, #0x158]! [58f1bce5]
0x00009074: add       ip, pc, #0, #12 [00c68fe2]
0x00009078: add       ip, ip, #12, #20 [0cca8ce2]
0x0000907C: ldr       pc, [ip, #0x150]! [50f1bce5]
0x00009080: add       ip, pc, #0, #12 [00c68fe2]
0x00009084: add       ip, ip, #12, #20 [0cca8ce2]
0x00009088: ldr       pc, [ip, #0x148]! [48f1bce5]
0x0000908C: add       ip, pc, #0, #12 [00c68fe2]
0x00009090: add       ip, ip, #12, #20 [0cca8ce2]
0x00009094: ldr       pc, [ip, #0x140]! [40f1bce5]
0x00009098: add       ip, pc, #0, #12 [00c68fe2]
0x0000909C: add       ip, ip, #12, #20 [0cca8ce2]
0x000090A0: ldr       pc, [ip, #0x138]! [38f1bce5]
0x000090A4: uxtab16mi r4, r0, r8, ror #8 [7847c046]
0x000090A8: add       ip, pc, #0, #12 [00c68fe2]
0x000090AC: add       ip, ip, #12, #20 [0cca8ce2]
0x000090B0: ldr       pc, [ip, #0x12c]! [2cf1bce5]
0x000090B4: add       ip, pc, #0, #12 [00c68fe2]
0x000090B8: add       ip, ip, #12, #20 [0cca8ce2]
0x000090BC: ldr       pc, [ip, #0x124]! [24f1bce5]
0x000090C0: add       ip, pc, #0, #12 [00c68fe2]
0x000090C4: add       ip, ip, #12, #20 [0cca8ce2]
0x000090C8: ldr       pc, [ip, #0x11c]! [1cf1bce5]
0x000090CC: add       ip, pc, #0, #12 [00c68fe2]
0x000090D0: add       ip, ip, #12, #20 [0cca8ce2]
0x000090D4: ldr       pc, [ip, #0x114]! [14f1bce5]
0x000090D8: add       ip, pc, #0, #12 [00c68fe2]
0x000090DC: add       ip, ip, #12, #20 [0cca8ce2]
0x000090E0: ldr       pc, [ip, #0x10c]! [0cf1bce5]
0x000090E4: add       ip, pc, #0, #12 [00c68fe2]
0x000090E8: add       ip, ip, #12, #20 [0cca8ce2]
0x000090EC: ldr       pc, [ip, #0x104]! [04f1bce5]
0x000090F0: add       ip, pc, #0, #12 [00c68fe2]
0x000090F4: add       ip, ip, #12, #20 [0cca8ce2]
0x000090F8: ldr       pc, [ip, #0xfc]! [fcf0bce5]
0x000090FC: add       ip, pc, #0, #12 [00c68fe2]
0x00009100: add       ip, ip, #12, #20 [0cca8ce2]
0x00009104: ldr       pc, [ip, #0xf4]! [f4f0bce5]
0x00009108: add       ip, pc, #0, #12 [00c68fe2]
0x0000910C: add       ip, ip, #12, #20 [0cca8ce2]
0x00009110: ldr       pc, [ip, #0xec]! [ecf0bce5]
0x00009114: add       ip, pc, #0, #12 [00c68fe2]
0x00009118: add       ip, ip, #12, #20 [0cca8ce2]
0x0000911C: ldr       pc, [ip, #0xe4]! [e4f0bce5]
0x00009120: add       ip, pc, #0, #12 [00c68fe2]
0x00009124: add       ip, ip, #12, #20 [0cca8ce2]
0x00009128: ldr       pc, [ip, #0xdc]! [dcf0bce5]
0x0000912C: add       ip, pc, #0, #12 [00c68fe2]
0x00009130: add       ip, ip, #12, #20 [0cca8ce2]
0x00009134: ldr       pc, [ip, #0xd4]! [d4f0bce5]
0x00009138: add       ip, pc, #0, #12 [00c68fe2]
0x0000913C: add       ip, ip, #12, #20 [0cca8ce2]
0x00009140: ldr       pc, [ip, #0xcc]! [ccf0bce5]
0x00009144: add       ip, pc, #0, #12 [00c68fe2]
0x00009148: add       ip, ip, #12, #20 [0cca8ce2]
0x0000914C: ldr       pc, [ip, #0xc4]! [c4f0bce5]
0x00009150: uxtab16mi r4, r0, r8, ror #8 [7847c046]
0x00009154: add       ip, pc, #0, #12 [00c68fe2]
0x00009158: add       ip, ip, #12, #20 [0cca8ce2]
0x0000915C: ldr       pc, [ip, #0xb8]! [b8f0bce5]
0x00009160: add       ip, pc, #0, #12 [00c68fe2]
0x00009164: add       ip, ip, #12, #20 [0cca8ce2]
0x00009168: ldr       pc, [ip, #0xb0]! [b0f0bce5]
0x0000916C: add       ip, pc, #0, #12 [00c68fe2]
0x00009170: add       ip, ip, #12, #20 [0cca8ce2]
0x00009174: ldr       pc, [ip, #0xa8]! [a8f0bce5]
0x00009178: add       ip, pc, #0, #12 [00c68fe2]
0x0000917C: add       ip, ip, #12, #20 [0cca8ce2]
0x00009180: ldr       pc, [ip, #0xa0]! [a0f0bce5]
0x00009184: uxtab16mi r4, r0, r8, ror #8 [7847c046]
0x00009188: add       ip, pc, #0, #12 [00c68fe2]
0x0000918C: add       ip, ip, #12, #20 [0cca8ce2]
0x00009190: ldr       pc, [ip, #0x94]! [94f0bce5]
0x00009194: add       ip, pc, #0, #12 [00c68fe2]
0x00009198: add       ip, ip, #12, #20 [0cca8ce2]
0x0000919C: ldr       pc, [ip, #0x8c]! [8cf0bce5]
0x000091A0: add       ip, pc, #0, #12 [00c68fe2]
0x000091A4: add       ip, ip, #12, #20 [0cca8ce2]
0x000091A8: ldr       pc, [ip, #0x84]! [84f0bce5]
0x000091AC: add       ip, pc, #0, #12 [00c68fe2]
0x000091B0: add       ip, ip, #12, #20 [0cca8ce2]
0x000091B4: ldr       pc, [ip, #0x7c]! [7cf0bce5]
0x000091B8: add       ip, pc, #0, #12 [00c68fe2]
0x000091BC: add       ip, ip, #12, #20 [0cca8ce2]
0x000091C0: ldr       pc, [ip, #0x74]! [74f0bce5]
0x000091C4: add       ip, pc, #0, #12 [00c68fe2]
0x000091C8: add       ip, ip, #12, #20 [0cca8ce2]
0x000091CC: ldr       pc, [ip, #0x6c]! [6cf0bce5]
0x000091D0: add       ip, pc, #0, #12 [00c68fe2]
0x000091D4: add       ip, ip, #12, #20 [0cca8ce2]
0x000091D8: ldr       pc, [ip, #0x64]! [64f0bce5]
0x000091DC: add       ip, pc, #0, #12 [00c68fe2]
0x000091E0: add       ip, ip, #12, #20 [0cca8ce2]
0x000091E4: ldr       pc, [ip, #0x5c]! [5cf0bce5]
~~~
