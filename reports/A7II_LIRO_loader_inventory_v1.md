# A7 / A7 II LIRO loader inventory

**Scope:** Read-only ELF, symbol, string, and relocation inventory. Relocations were not applied.

Tool: avcam_liro_loader_inventory_v1.py v1.0.0; SHA-256 956eea38d4fe65ad0f2e336d969a31bf383173698d6bf3328157c20ab728bae4.

## A7

### im.elf (nflasha15_unpacked_unpacked/bin/im.elf)

- Size: 23,108 bytes; SHA-256 1878e474c04fea3599657e60e67b12ac529195d74244a50884d7f6a5ff179a7d.
- ELF type: 2; machine: 40; entry: 0x9119.
- Sections: 27; symbol tables: .dynsym=71
- Relocations: 59; interesting named relocations: 3.

#### Relevant strings

- 0x7d0 __gmon_start__
- 0xaaf __libc_start_main
- 0xaf7 __bss_start
- 0xb03 __bss_start__
- 0x3fc4 /proc/udm/upm_bootmode
- 0x4163 /proc
- 0x43b3 fn=/system/av-cam.bin load=1 debug=1
- 0x43d8 %s adr=0x%x %s %s

#### Relevant symbols

- __gmon_start__ value 0x0, size 0, type 0, bind 2, section 0
- __libc_start_main value 0x8e68, size 0, type 2, bind 1, section 0
- __bss_start value 0x154b4, size 0, type 0, bind 1, section 65521
- __bss_start__ value 0x154b4, size 0, type 0, bind 1, section 65521

#### Relevant relocations

- .rel.dyn ->  offset 0x15238, type 21, symbol __gmon_start__
- .rel.plt -> .plt offset 0x1515c, type 22, symbol __libc_start_main
- .rel.plt -> .plt offset 0x1516c, type 22, symbol __gmon_start__

### liro.ko (nflasha15_unpacked_unpacked/kmod/liro.ko)

- Size: 65,160 bytes; SHA-256 7846c11c02d81397284abe6822d00749c45797a3abbb04369004a4b041016a1d.
- ELF type: 1; machine: 40; entry: 0x0.
- Sections: 30; symbol tables: .symtab=339
- Relocations: 1408; interesting named relocations: 50.

#### Relevant strings

- 0x8f64 liro_resume_async
- 0x8f92 load
- 0x8ffb parmtype=liro_resume_async:int
- 0x906a parmtype=load:int
- 0x908f parmtype=adr:uint
- 0x90e4 [LIRO]: liro resume
- 0x90f9 LIRO resume start
- 0x910b [LIRO]: liro resume (WBI)
- 0x9162 [LIRO]: liro resume error ft:%p cp:%p
- 0x9189 cache maint start
- 0x91ab [LIRO]: entry_resume:%p(%d)
- 0x91c9 liroapp resume start
- 0x91de LIRO: resume error(kthread_suspend)
- 0x9203 [LIRO]: bind task_resume to cpu%d
- 0x9226 wait for liroapp resume
- 0x923e liroapp resume end
- 0x9251 [LIRO]: liro resume complete
- 0x926f LIRO resume end
- 0x927f [LIRO]: entry_suspend:%p(%d)
- 0x929d liro-RESUME
- 0x92a9 LIRO: suspend error(kthread_create)
- 0x92ce [LIRO]: liro suspend (WBI)
- 0x92ea [LIRO]: liro suspend error!
- 0x9307 [LIRO]: liro suspend complete!
- 0x9327 liro thread_resume start
- 0x9340 liro thread_resume end
- 0x9357 liro start
- 0x9393 LIRO (%s) rev:%s
- 0x93a5 liro
- 0x93e6 liro_init_start
- 0x93f6 Address not set, firmware will no be loaded!
- 0x9436 liro-%s
- 0x945c liro_init_end
- 0x946a Error creating /proc/susres!
- 0x9499 start
- 0x949f Error creating /proc/liro/start!
- 0x94c1 LIRO Waiting for writing /proc/liro/start
- 0x94ec LIRO start
- 0x94f8 start entry_main(%p)
- 0x950e entry_main start
- 0x9545 liro_entry
- 0x9564 Load firmware %s to %x
- 0x96e8 start entry_pre(%p)
- 0x975d /home4/jp10239/git-work/build/141H/141H.DSLR.IC_UUG.reco.LATEST.diadem.set/Etools-LIRO_131H/driver/os/os.c
- 0x97ce liro
- 0x97ea liro
- 0x97f5 liro
- 0x982a kliro_%d
- 0x984b udif_liro
- 0x9867 liro_remove_entry
- 0x9879 liro_create_entry
- 0x988b liro_free
- 0x9895 liro_malloc
- 0x9d14 liro
- 0xa178 liro
- 0xa7c7 .rel.gnu.linkonce.this_module
- 0xc1f5 get_cp_start
- 0xc225 liro_resume
- 0xc231 liro_suspend
- 0xc26a liro_exit
- 0xc274 liro_init
- 0xc2aa liro_osal_rcv_msg_tmo
- 0xc39a udif_liro
- 0xc3f5 liro_enable_hook
- 0xc422 liro_proc_dir
- 0xc4cf __this_module
- 0xc58e liro_proc_init
- 0xc5c6 cleanup_module
- 0xc604 memcpy
- 0xc761 init_module
- 0xc92d liro_proc_exit
- 0xca16 liro_free
- 0xcb5e liro_remove_entry
- 0xcbcc liro_debug
- 0xcffb liro_create_entry
- 0xd017 liro_malloc
- 0xd112 liro_disable_hook

#### Relevant symbols

- get_cp_start value 0x30, size 36, type 2, bind 0, section 1
- liro_resume value 0xe8, size 608, type 2, bind 0, section 1
- liro_suspend value 0x348, size 452, type 2, bind 0, section 1
- liro_exit value 0x0, size 452, type 2, bind 0, section 3
- liro_init value 0x0, size 348, type 2, bind 0, section 5
- liro_osal_rcv_msg_tmo value 0x9d4, size 60, type 2, bind 0, section 1
- udif_liro value 0x6c, size 100, type 1, bind 1, section 17
- liro_enable_hook value 0x8104, size 104, type 2, bind 1, section 1
- liro_proc_dir value 0x130, size 4, type 1, bind 1, section 23
- __this_module value 0x0, size 300, type 1, bind 1, section 21
- liro_proc_init value 0x6e8, size 44, type 2, bind 1, section 5
- cleanup_module value 0x1f4, size 48, type 2, bind 1, section 3
- memcpy value 0x0, size 0, type 0, bind 1, section 0
- init_module value 0x538, size 48, type 2, bind 1, section 5
- liro_proc_exit value 0x234, size 32, type 2, bind 1, section 3
- liro_free value 0x7f90, size 76, type 2, bind 1, section 1
- liro_remove_entry value 0x1194, size 32, type 2, bind 1, section 1
- liro_debug value 0x24, size 4, type 1, bind 1, section 23
- liro_create_entry value 0x1170, size 36, type 2, bind 1, section 1
- liro_malloc value 0x7f38, size 88, type 2, bind 1, section 1
- liro_disable_hook value 0x8098, size 108, type 2, bind 1, section 1

#### Relevant relocations

- .rel.text -> .text offset 0x1c8, type 28, symbol memcpy
- .rel.text -> .text offset 0x1d8, type 28, symbol memcpy
- .rel.text -> .text offset 0x4b8, type 28, symbol memcpy
- .rel.text -> .text offset 0x4cc, type 28, symbol memcpy
- .rel.text -> .text offset 0x66c, type 28, symbol memcpy
- .rel.text -> .text offset 0x680, type 28, symbol memcpy
- .rel.text -> .text offset 0x760, type 28, symbol memcpy
- .rel.text -> .text offset 0x770, type 28, symbol memcpy
- .rel.text -> .text offset 0x9ec, type 28, symbol liro_disable_hook
- .rel.text -> .text offset 0xa04, type 28, symbol liro_enable_hook
- .rel.text -> .text offset 0xa44, type 28, symbol liro_create_entry
- .rel.text -> .text offset 0xa9c, type 28, symbol liro_remove_entry
- .rel.text -> .text offset 0x1414, type 2, symbol liro_debug
- .rel.text -> .text offset 0x2830, type 2, symbol liro_debug
- .rel.text -> .text offset 0x2bd0, type 2, symbol liro_debug
- .rel.text -> .text offset 0x46b0, type 28, symbol memcpy
- .rel.text -> .text offset 0x46c0, type 28, symbol memcpy
- .rel.text -> .text offset 0x4ab4, type 28, symbol memcpy
- .rel.text -> .text offset 0x4e30, type 28, symbol memcpy
- .rel.text -> .text offset 0x4e40, type 28, symbol memcpy
- .rel.text -> .text offset 0x4ecc, type 28, symbol memcpy
- .rel.text -> .text offset 0x800c, type 28, symbol liro_free
- .rel.exit.text -> .exit.text offset 0xf0, type 28, symbol get_cp_start
- .rel.exit.text -> .exit.text offset 0x15c, type 28, symbol memcpy
- .rel.exit.text -> .exit.text offset 0x160, type 28, symbol get_cp_start
- .rel.exit.text -> .exit.text offset 0x170, type 28, symbol memcpy
- .rel.exit.text -> .exit.text offset 0x180, type 28, symbol liro_remove_entry
- .rel.exit.text -> .exit.text offset 0x280, type 28, symbol liro_proc_exit
- .rel.init.text -> .init.text offset 0xf0, type 28, symbol liro_create_entry
- .rel.init.text -> .init.text offset 0x438, type 28, symbol memcpy
- .rel.init.text -> .init.text offset 0x770, type 28, symbol liro_proc_init
- .rel__ksymtab -> __ksymtab offset 0x358, type 2, symbol udif_liro
- .rel__ksymtab -> __ksymtab offset 0x208, type 2, symbol liro_malloc
- .rel__ksymtab -> __ksymtab offset 0x1f8, type 2, symbol liro_create_entry
- .rel__ksymtab -> __ksymtab offset 0x200, type 2, symbol liro_free
- .rel__ksymtab -> __ksymtab offset 0x210, type 2, symbol liro_remove_entry
- .rel__param -> __param offset 0x3c, type 2, symbol liro_debug
- .rel.data -> .data offset 0xc0, type 2, symbol udif_liro
- .rel.data -> .data offset 0xc4, type 2, symbol udif_liro
- .rel.data -> .data offset 0xd0, type 2, symbol liro_init
- .rel.data -> .data offset 0xd4, type 2, symbol liro_exit
- .rel.data -> .data offset 0xe0, type 2, symbol liro_suspend
- .rel.data -> .data offset 0xe4, type 2, symbol liro_resume
- .rel.data -> .data offset 0xe8, type 2, symbol liro_suspend
- .rel.init.data -> .init.data offset 0x188, type 2, symbol liro_malloc
- .rel.init.data -> .init.data offset 0x18c, type 2, symbol liro_free
- .rel.init.data -> .init.data offset 0x1bc, type 2, symbol liro_osal_rcv_msg_tmo
- .rel.init.data -> .init.data offset 0x2c8, type 2, symbol memcpy
- .rel.gnu.linkonce.this_module -> .gnu.linkonce.this_module offset 0xbc, type 2, symbol init_module
- .rel.gnu.linkonce.this_module -> .gnu.linkonce.this_module offset 0x124, type 2, symbol cleanup_module

## A7 II

### im.elf (nflasha15_unpacked_unpacked/bin/im.elf)

- Size: 23,168 bytes; SHA-256 33d629a30d02d5d3cc93ccd7efdabb6e68f39cda494d6f5765d043aa1ef295ff.
- ELF type: 2; machine: 40; entry: 0x91e9.
- Sections: 27; symbol tables: .dynsym=72
- Relocations: 60; interesting named relocations: 3.

#### Relevant strings

- 0x865 __gmon_start__
- 0xb69 __libc_start_main
- 0xbb1 __bss_start
- 0xbbd __bss_start__
- 0x40f4 /proc/udm/upm_bootmode
- 0x4293 /proc
- 0x44e7 fn=/system/av-cam.bin load=1 debug=1
- 0x450c %s adr=0x%x %s %s

#### Relevant symbols

- __gmon_start__ value 0x0, size 0, type 0, bind 2, section 0
- __libc_start_main value 0x8f2c, size 0, type 2, bind 1, section 0
- __bss_start__ value 0x154c0, size 0, type 0, bind 1, section 65521
- __bss_start value 0x154c0, size 0, type 0, bind 1, section 65521

#### Relevant relocations

- .rel.dyn ->  offset 0x15244, type 21, symbol __gmon_start__
- .rel.plt -> .plt offset 0x15164, type 22, symbol __libc_start_main
- .rel.plt -> .plt offset 0x15174, type 22, symbol __gmon_start__

### liro.ko (nflasha15_unpacked_unpacked/kmod/liro.ko)

- Size: 64,632 bytes; SHA-256 901b1e9186680ca3660bb23863de85db073852fd0873b70b4cd4f3e34bb210c6.
- ELF type: 1; machine: 40; entry: 0x0.
- Sections: 30; symbol tables: .symtab=338
- Relocations: 1401; interesting named relocations: 50.

#### Relevant strings

- 0x8df4 liro_resume_async
- 0x8e22 load
- 0x8e73 parmtype=liro_resume_async:int
- 0x8ee2 parmtype=load:int
- 0x8f07 parmtype=adr:uint
- 0x8f5c [LIRO]: liro resume
- 0x8f71 LIRO resume start
- 0x8f83 [LIRO]: liro resume (WBI)
- 0x8fda [LIRO]: liro resume error ft:%p cp:%p
- 0x9001 cache maint start
- 0x9023 [LIRO]: entry_resume:%p(%d)
- 0x9041 liroapp resume start
- 0x9056 LIRO: resume error(kthread_suspend)
- 0x907b [LIRO]: bind task_resume to cpu%d
- 0x909e wait for liroapp resume
- 0x90b6 liroapp resume end
- 0x90c9 [LIRO]: liro resume complete
- 0x90e7 LIRO resume end
- 0x90f7 [LIRO]: entry_suspend:%p(%d)
- 0x9115 liro-RESUME
- 0x9121 LIRO: suspend error(kthread_create)
- 0x9146 [LIRO]: liro suspend (WBI)
- 0x9162 [LIRO]: liro suspend error!
- 0x917f [LIRO]: liro suspend complete!
- 0x919f liro thread_resume start
- 0x91b8 liro thread_resume end
- 0x91cf liro start
- 0x920b LIRO (%s) rev:%s
- 0x921d liro
- 0x925e liro_init_start
- 0x926e Address not set, firmware will no be loaded!
- 0x92ae liro-%s
- 0x92d4 liro_init_end
- 0x92e2 Error creating /proc/susres!
- 0x9311 start
- 0x9317 Error creating /proc/liro/start!
- 0x9339 LIRO Waiting for writing /proc/liro/start
- 0x9364 LIRO start
- 0x9370 start entry_main(%p)
- 0x9386 entry_main start
- 0x93bd liro_entry
- 0x93dc Load firmware %s to %x
- 0x9560 start entry_pre(%p)
- 0x95ac /home/jp10239/git-work/build/151H/151H.DSLR.IC2.reco.LATEST.diadem.set/Etools-LIRO_131H/driver/os/os.c
- 0x9619 liro
- 0x9635 liro
- 0x9640 liro
- 0x9675 kliro_%d
- 0x9696 udif_liro
- 0x96b2 liro_remove_entry
- 0x96c4 liro_create_entry
- 0x96d6 liro_free
- 0x96e0 liro_malloc
- 0x9b54 liro
- 0x9fb8 liro
- 0xa607 .rel.gnu.linkonce.this_module
- 0xc025 get_cp_start
- 0xc055 liro_resume
- 0xc061 liro_suspend
- 0xc09a liro_exit
- 0xc0a4 liro_init
- 0xc0da liro_osal_rcv_msg_tmo
- 0xc1ca udif_liro
- 0xc225 liro_enable_hook
- 0xc252 liro_proc_dir
- 0xc2ff __this_module
- 0xc3be liro_proc_init
- 0xc3f6 cleanup_module
- 0xc434 memcpy
- 0xc591 init_module
- 0xc755 liro_proc_exit
- 0xc83e liro_free
- 0xc986 liro_remove_entry
- 0xc9f4 liro_debug
- 0xce23 liro_create_entry
- 0xce3f liro_malloc
- 0xcf3a liro_disable_hook

#### Relevant symbols

- get_cp_start value 0x30, size 36, type 2, bind 0, section 1
- liro_resume value 0xe8, size 608, type 2, bind 0, section 1
- liro_suspend value 0x348, size 452, type 2, bind 0, section 1
- liro_exit value 0x0, size 452, type 2, bind 0, section 3
- liro_init value 0x0, size 348, type 2, bind 0, section 5
- liro_osal_rcv_msg_tmo value 0x9d4, size 60, type 2, bind 0, section 1
- udif_liro value 0x6c, size 100, type 1, bind 1, section 17
- liro_enable_hook value 0x8104, size 104, type 2, bind 1, section 1
- liro_proc_dir value 0x130, size 4, type 1, bind 1, section 23
- __this_module value 0x0, size 300, type 1, bind 1, section 21
- liro_proc_init value 0x578, size 44, type 2, bind 1, section 5
- cleanup_module value 0x1f4, size 48, type 2, bind 1, section 3
- memcpy value 0x0, size 0, type 0, bind 1, section 0
- init_module value 0x538, size 48, type 2, bind 1, section 5
- liro_proc_exit value 0x234, size 32, type 2, bind 1, section 3
- liro_free value 0x7f90, size 76, type 2, bind 1, section 1
- liro_remove_entry value 0x119c, size 32, type 2, bind 1, section 1
- liro_debug value 0x24, size 4, type 1, bind 1, section 23
- liro_create_entry value 0x1178, size 36, type 2, bind 1, section 1
- liro_malloc value 0x7f38, size 88, type 2, bind 1, section 1
- liro_disable_hook value 0x8098, size 108, type 2, bind 1, section 1

#### Relevant relocations

- .rel.text -> .text offset 0x1c8, type 28, symbol memcpy
- .rel.text -> .text offset 0x1d8, type 28, symbol memcpy
- .rel.text -> .text offset 0x4b8, type 28, symbol memcpy
- .rel.text -> .text offset 0x4cc, type 28, symbol memcpy
- .rel.text -> .text offset 0x66c, type 28, symbol memcpy
- .rel.text -> .text offset 0x680, type 28, symbol memcpy
- .rel.text -> .text offset 0x760, type 28, symbol memcpy
- .rel.text -> .text offset 0x770, type 28, symbol memcpy
- .rel.text -> .text offset 0x9ec, type 28, symbol liro_disable_hook
- .rel.text -> .text offset 0xa04, type 28, symbol liro_enable_hook
- .rel.text -> .text offset 0xa44, type 28, symbol liro_create_entry
- .rel.text -> .text offset 0xa9c, type 28, symbol liro_remove_entry
- .rel.text -> .text offset 0x1418, type 2, symbol liro_debug
- .rel.text -> .text offset 0x2830, type 2, symbol liro_debug
- .rel.text -> .text offset 0x2bd0, type 2, symbol liro_debug
- .rel.text -> .text offset 0x46b0, type 28, symbol memcpy
- .rel.text -> .text offset 0x46c0, type 28, symbol memcpy
- .rel.text -> .text offset 0x4ab4, type 28, symbol memcpy
- .rel.text -> .text offset 0x4e30, type 28, symbol memcpy
- .rel.text -> .text offset 0x4e40, type 28, symbol memcpy
- .rel.text -> .text offset 0x4ecc, type 28, symbol memcpy
- .rel.text -> .text offset 0x800c, type 28, symbol liro_free
- .rel.exit.text -> .exit.text offset 0xf0, type 28, symbol get_cp_start
- .rel.exit.text -> .exit.text offset 0x15c, type 28, symbol memcpy
- .rel.exit.text -> .exit.text offset 0x160, type 28, symbol get_cp_start
- .rel.exit.text -> .exit.text offset 0x170, type 28, symbol memcpy
- .rel.exit.text -> .exit.text offset 0x180, type 28, symbol liro_remove_entry
- .rel.exit.text -> .exit.text offset 0x280, type 28, symbol liro_proc_exit
- .rel.init.text -> .init.text offset 0xf0, type 28, symbol liro_create_entry
- .rel.init.text -> .init.text offset 0x438, type 28, symbol memcpy
- .rel.init.text -> .init.text offset 0x600, type 28, symbol liro_proc_init
- .rel__ksymtab -> __ksymtab offset 0x358, type 2, symbol udif_liro
- .rel__ksymtab -> __ksymtab offset 0x208, type 2, symbol liro_malloc
- .rel__ksymtab -> __ksymtab offset 0x1f8, type 2, symbol liro_create_entry
- .rel__ksymtab -> __ksymtab offset 0x200, type 2, symbol liro_free
- .rel__ksymtab -> __ksymtab offset 0x210, type 2, symbol liro_remove_entry
- .rel__param -> __param offset 0x3c, type 2, symbol liro_debug
- .rel.data -> .data offset 0xc0, type 2, symbol udif_liro
- .rel.data -> .data offset 0xc4, type 2, symbol udif_liro
- .rel.data -> .data offset 0xd0, type 2, symbol liro_init
- .rel.data -> .data offset 0xd4, type 2, symbol liro_exit
- .rel.data -> .data offset 0xe0, type 2, symbol liro_suspend
- .rel.data -> .data offset 0xe4, type 2, symbol liro_resume
- .rel.data -> .data offset 0xe8, type 2, symbol liro_suspend
- .rel.init.data -> .init.data offset 0x188, type 2, symbol liro_malloc
- .rel.init.data -> .init.data offset 0x18c, type 2, symbol liro_free
- .rel.init.data -> .init.data offset 0x1bc, type 2, symbol liro_osal_rcv_msg_tmo
- .rel.init.data -> .init.data offset 0x2c8, type 2, symbol memcpy
- .rel.gnu.linkonce.this_module -> .gnu.linkonce.this_module offset 0xbc, type 2, symbol init_module
- .rel.gnu.linkonce.this_module -> .gnu.linkonce.this_module offset 0x124, type 2, symbol cleanup_module

## Interpretation boundary

- These reports establish file identity, ELF layout, visible symbols/strings, and relocation metadata only.
- They do not prove which loader paths execute or the address at which AV-CAM is placed at runtime.
- The next analysis should disassemble relevant loader functions and follow the address passed to LIRO, plus any relocation/fixup applied to AV-CAM.
