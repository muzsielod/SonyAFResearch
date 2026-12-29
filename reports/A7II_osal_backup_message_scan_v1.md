# A7 / A7 II OSAL backup-message provider/reference scan

Read-only scan of ELF symbols and exact little-endian message-ID bytes.
No firmware files are modified, copied, or included; only metadata, hashes, paths, and offsets are reported.

Message ID: 0x003e014d (little-endian bytes 4d013e00).
Tool SHA-256: 665590bf17a5c9f240811eb6f5b964910ad16f522cea0eab67ef687a8f2d4d3b.

## A7

- ELF files scanned: 644.
- Parse errors: 0.
- Files with matching symbols or message-ID bytes: 165.

### nflasha15_unpacked_unpacked\bin\adjstctl.elf

- Size: 82944 bytes; SHA-256: aa4c2198e8bde5484f5b367bee51c69bf07f268d9d757e601408f4cbb926e747.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6, libtestcmd.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8a94; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8b30; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\bk.elf

- Size: 10060 bytes; SHA-256: c1f0bde241ef66bd5e73adc698f5b7e38cee3ebaf2c067608ca704752c34533b.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libosal_utm.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8a00; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8968; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\bootin.elf

- Size: 13448 bytes; SHA-256: 0e199ce4edb46b984a2fd19eeae19d2f00839c8fda6c9e4803c16a5caa339368.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libosal_utm.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8da8; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8cac; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8db4; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\chk_bkfile.elf

- Size: 8696 bytes; SHA-256: 2a73b5d6ef22a783c474171d2d14a05fad40fd91260e32d3f695ea51e70848f8.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8a0c; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8950; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8a00; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\im.elf

- Size: 23108 bytes; SHA-256: 1878e474c04fea3599657e60e67b12ac529195d74244a50884d7f6a5ff179a7d.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libIMDB.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libosal_utm.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x9100; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8f98; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x910c; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\netblog.elf

- Size: 7032 bytes; SHA-256: a7beaf28f788d1c7dc778b0d44b7d3d2be9de2cd1c3f9f498bde79fd8939fd42.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x87e4; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x876c; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x87d8; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\rcvcmd.elf

- Size: 5940 bytes; SHA-256: 1714faa99b8448c937f35d5592a3ded4d1b0ca744fb043cd7f69db0dd8629b22.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6, libtestcmd.so.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8938; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x88c0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\scenario.elf

- Size: 5948 bytes; SHA-256: b8434ce780a53b6c7694a62d7a9507b3ed28336f08a5e6479c051525e7d88862.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6, libtestcmd.so.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x89fc; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8984; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\sen.elf

- Size: 22608 bytes; SHA-256: 51222849dbea50138a80c259fd4ecbd42a29dcfa0853a41f36e352ecee8f7263.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x95d8; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x95fc; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x93f8; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\ud_send_lsi.elf

- Size: 4276 bytes; SHA-256: d4d6da76aff2d3d54163f904514e2dbedd72e075a358c7d1584c82bd31b6ae3f.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libosal_utm.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x86a8; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x866c; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\udtrbody.bin_unpacked\bin\bksb.elf

- Size: 11428 bytes; SHA-256: ba3073daa3fac3b9bca90478c9effb3fb92399c9e0ce1039a3dd1e8e3192a1db.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x89c4; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8914; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x89b8; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\ujlog.elf

- Size: 7100 bytes; SHA-256: 9972ce3846421985d4c70f2ce77c08e33b4c15a29db11d1cfa2178dd3fe19d6c.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x87e4; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8778; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x87d8; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\ulogio.elf

- Size: 19128 bytes; SHA-256: 64cc0da3beb33bfa71fc4aa155d01747b2cf1a15da2a6cfc3d2053f4c0d86b8e.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libosal_utm.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8c50; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8b78; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8c5c; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\WS_SubProcess.elf

- Size: 252216 bytes; SHA-256: 447fb94c9aa0c5dc00e670fd72effe09140cb779283ac97477c1b4d71e08d841.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0xd7dc; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0xda94; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0xda7c; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\kmod\accel.ko

- Size: 14384 bytes; SHA-256: 278f39f60ce8e4dee2a39aaea4a05b58f2e10a7a9f34a8b4597cd9df597dd6fc.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\backup.ko

- Size: 94336 bytes; SHA-256: 01250b1f9f651979220fa7ce7ebd8a804f9e754842e608bbca42b5c098cdcf6e.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Exact message-ID byte occurrences:
  - section .text, section offset 0x2be8, file offset 0x2c1c, virtual address n/a, executable=True.
  - section .text, section offset 0x6098, file offset 0x60cc, virtual address n/a, executable=True.
  - section .text, section offset 0x619c, file offset 0x61d0, virtual address n/a, executable=True.

### nflasha15_unpacked_unpacked\kmod\cec.ko

- Size: 79196 bytes; SHA-256: 80c8b43917417a75a367565155814ba5872f298e0904498c68e5790e902eefea.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\compass.ko

- Size: 5396 bytes; SHA-256: 5c679b4b6d69b7a9c0d29495d835d925a42702b846ad6b97c3a892167a815308.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\dmm.ko

- Size: 166404 bytes; SHA-256: b89757070972dc5df002692eebf7b996073806d5b1142dda152936d138f6a85e.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\grm_gles.ko

- Size: 14720 bytes; SHA-256: 7783ce07e69cdb14e963fa26d29a2dbd2c55e61f84ee274cc3b4c969f60cd9d8.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\grm_ma.ko

- Size: 27500 bytes; SHA-256: 8f75c854827e88871595023bd7d73b944b29fe7c6f818d5d11719c1969cc96a8.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\hdmi.ko

- Size: 172080 bytes; SHA-256: b1b98a902d0540c6b7a537e4b66325fbca9142046f07e7bd4563438312b30790.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\i2c.ko

- Size: 17912 bytes; SHA-256: aa60e08bbb4c568db2bce660960ee2f7ad26fb0444243908aa13f2651898371b.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\indctr.ko

- Size: 12932 bytes; SHA-256: 7307b7afd1ff7146aa4ee19563798dc0d3a08ebe83e4978dd8b61147faea9004.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\input.ko

- Size: 28604 bytes; SHA-256: 68c22d684f7d2a7442a39383062265ae892aaa4859bc6f01d9176d85d0f8b413.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\kikilog.ko

- Size: 44608 bytes; SHA-256: 5b739342788c81a4bfae4f8d7fe93292d0b4218d140ec968dc6e7f14b2aab8bb.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\liro.ko

- Size: 65160 bytes; SHA-256: 7846c11c02d81397284abe6822d00749c45797a3abbb04369004a4b041016a1d.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\mag.ko

- Size: 12396 bytes; SHA-256: 8c0a2db8857182c6ab1e423be31af3994c4e02db84ce2d158787ef6ae0cf68a0.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\mcmn_drv.ko

- Size: 92016 bytes; SHA-256: 6067617cf938721716337056b222036ae715732dc6a409e2f2fc149981ce02a3.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\mmc_drv.ko

- Size: 110700 bytes; SHA-256: 521d07c72bd07346a3b041e420c6cbf19f2bd766fd47b323268172bef181c7ed.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\mmcioWrapper.ko

- Size: 6752 bytes; SHA-256: 4e7c0f8c3325303708d53353e41658d34a284d2a0e45ce93946f3e3cd8b2016a.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\ms_drv.ko

- Size: 222292 bytes; SHA-256: 5c8eaabd98c2b7a12f54713d98bc1a0f9b3e312927ac1fc87e97317d7e5e1126.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\nfc.ko

- Size: 14872 bytes; SHA-256: dfa8362585775817d49a9fe1e3c30d68db9c0c3e6339d6085109997e7dc0d99f.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\osal_uipc.ko

- Size: 37260 bytes; SHA-256: b754722b81760ec8ace5f337f9df06c634ff0d86422a5b5d3333b61ea954ef2c.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=True; section=.text; value=0x3bc0; size=28; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=True; section=.text; value=0x3440; size=252; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=True; section=.text; value=0x353c; size=240; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\kmod\osal_ulogio.ko

- Size: 38776 bytes; SHA-256: c7d6e2087e0d148f71a8bd8ab61eba3af17a6199b2159b334faa16039671162a.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\sircs.ko

- Size: 13888 bytes; SHA-256: be847041df7f4de32a7876b136e6eb8536f35dcb092407759f08a3cb889f6592.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\sprop.ko

- Size: 15648 bytes; SHA-256: 9229a2ca29ea320532ea8b8676b4c2c3d594a054f17bef1b57fb6d8a9a976bf7.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\udate.ko

- Size: 14880 bytes; SHA-256: 87d5064f9defc47b104f3cb62a5b51c7c3844120fa6a14940d8430029049ea14.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\upm.ko

- Size: 125724 bytes; SHA-256: b66a5863d02ae5733f94c6897ce5290f2eeb3b67a856eace0fd5736a9ca9665c.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\usb_portMonitor.ko

- Size: 16808 bytes; SHA-256: 7d04c94a95ec0a7aff3050279a339cd147ac3621503b9edb130a1da53b522b05.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\usbg_buspower.ko

- Size: 14024 bytes; SHA-256: 6d5dd3a2173d64139ca06fd6028fe86dc7c7a7229441531d2d7bfaa639533aff.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\usbg_cmn.ko

- Size: 4120 bytes; SHA-256: ceac9716ca0f471c346e60720df8ddd9a0f465839f161691d98fbede2d6562f8.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\usbg_sen.ko

- Size: 30972 bytes; SHA-256: b62b90f3bb986900d1aa8d49d93a6db02dfd73197e36d8595634e9a5df835866.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\usbg_stillimage.ko

- Size: 27400 bytes; SHA-256: e65bf6d91d66c83794bcb7e899b2b74c0c77be84c0d806a6d81bce2cb639f6f4.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\usbg_storage.ko

- Size: 64752 bytes; SHA-256: d3e6089ca012c99500ba052281c3fc226d29776a8734bd191bb4250039b325d8.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\utimer.ko

- Size: 19876 bytes; SHA-256: c90ce41911de46557a22579fa7075c7cfbbf8038ab4870a27804669340466f6c.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\arbiter.so

- Size: 18396 bytes; SHA-256: 8c879364fa75fe70c8a00dd85c4a7190e6cb54606a49f1dfe2bc7fa50e36290b.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\CameraOnDemandSaver.so

- Size: 20084 bytes; SHA-256: 8a76f53ca7b98d329d74d46842330731afc2fb479a8cc0ed5251e3250114b0e2.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\dataflowInfraFramework.so

- Size: 139096 bytes; SHA-256: 05c0dbb49c9a9519cda65a911a1b5837bb772383a9a181e96468f7b75f5b687b.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libbackup.so

- Size: 11180 bytes; SHA-256: 029f6e15a0716f5bd065c1bd3bc5e742664120a4a367babee1918fe0d9c55f45.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Exact message-ID byte occurrences:
  - section .text, section offset 0x394, file offset 0x11f8, virtual address 0x11f8, executable=True.
  - section .text, section offset 0x62c, file offset 0x1490, virtual address 0x1490, executable=True.
  - section .text, section offset 0x65c, file offset 0x14c0, virtual address 0x14c0, executable=True.
  - section .text, section offset 0x68c, file offset 0x14f0, virtual address 0x14f0, executable=True.
  - section .text, section offset 0x6bc, file offset 0x1520, virtual address 0x1520, executable=True.
  - section .text, section offset 0x6ec, file offset 0x1550, virtual address 0x1550, executable=True.
  - section .text, section offset 0x71c, file offset 0x1580, virtual address 0x1580, executable=True.
  - section .text, section offset 0x74c, file offset 0x15b0, virtual address 0x15b0, executable=True.
  - section .text, section offset 0x810, file offset 0x1674, virtual address 0x1674, executable=True.
  - section .text, section offset 0x840, file offset 0x16a4, virtual address 0x16a4, executable=True.
  - section .text, section offset 0x870, file offset 0x16d4, virtual address 0x16d4, executable=True.
  - section .text, section offset 0x8a0, file offset 0x1704, virtual address 0x1704, executable=True.
  - section .text, section offset 0x9a4, file offset 0x1808, virtual address 0x1808, executable=True.
  - section .text, section offset 0x9cc, file offset 0x1830, virtual address 0x1830, executable=True.
  - section .text, section offset 0x9fc, file offset 0x1860, virtual address 0x1860, executable=True.
  - section .text, section offset 0xa2c, file offset 0x1890, virtual address 0x1890, executable=True.
  - section .text, section offset 0xa5c, file offset 0x18c0, virtual address 0x18c0, executable=True.
  - section .text, section offset 0xa98, file offset 0x18fc, virtual address 0x18fc, executable=True.
  - section .text, section offset 0xac4, file offset 0x1928, virtual address 0x1928, executable=True.
  - section .text, section offset 0xaf4, file offset 0x1958, virtual address 0x1958, executable=True.
  - section .text, section offset 0xb24, file offset 0x1988, virtual address 0x1988, executable=True.
  - section .text, section offset 0xb54, file offset 0x19b8, virtual address 0x19b8, executable=True.
  - section .text, section offset 0xb84, file offset 0x19e8, virtual address 0x19e8, executable=True.
  - section .text, section offset 0xbb4, file offset 0x1a18, virtual address 0x1a18, executable=True.

### nflasha15_unpacked_unpacked\lib\libBizFw.so

- Size: 332552 bytes; SHA-256: 71e7abef47463434ce6763539decfac8db6306754d1371867f1061700acac6c8.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libMWF.so, libSysDef.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libosal_utm.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libBizFw2.so

- Size: 249076 bytes; SHA-256: bc4a431f9c4d238719fd84dcaf50633ba7288c39a066dbb87baf314c67d7b417.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libdig_level.so

- Size: 27412 bytes; SHA-256: ab4fee52e3da3b27f7dfba08081b904bcc0b6ceefab53db61dbf67babd9c5b51.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libExternalCommand.so

- Size: 5832 bytes; SHA-256: ffb83421a5cc2b916353800297797ddf48ce6980ee6a6ab8607b8e4d4d9a340d.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libGOConnectionManager.so

- Size: 105576 bytes; SHA-256: 2b7569fd8eaf9b2ccee602648527cda6a288c3dae7aa481aa00b2fd1a7dc4c17.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libNetCommon.so, libUsbControl.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libgps_rsrc.so

- Size: 109384 bytes; SHA-256: d281bbec14e52b47054022408445b19d17899c7a76d0ec5f88e159d0d29001a8.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libInfraFsys.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6, libutil_date.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libHapiLib.so

- Size: 89628 bytes; SHA-256: b5672e191c8d5adaa3bbdb667b7b1a2efc43f9c061c56545cdc34aded2560d7f.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libStm.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraAirplaneMode.so

- Size: 14052 bytes; SHA-256: 32121847b2b21a86bde9a3c4db1549eab2eb3dfd5986bdcce08a2bf6dadc11d5.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraCacheMgr.so

- Size: 156468 bytes; SHA-256: f4937bf3900df3ca434e1940bb499da3dea41c98d4fe0003751acedeb3b16d14.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraCameraProfile.so

- Size: 44028 bytes; SHA-256: 0713e38b401d8f36f01f5627caef38d90cdfd425f9299bdf65cebc8ca3a363fc.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraDevInfoSender.so

- Size: 13152 bytes; SHA-256: 2b2fa24ae6c4f4f2d5f6a0235138a53dc4df2df1ee76e18599d410a041de33a1.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraDlnaControl.so

- Size: 511776 bytes; SHA-256: eb48e4d72a7a756638eea8133e298cd98122644689a1d4b0f99c817ea71ed2ae.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libNetContUtil.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libmintx.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraExtBackupCommunicator.so

- Size: 14200 bytes; SHA-256: e21fbe44519752d00c232278c38ce798296a30aaaa0c5183f7d8a4bae04595a1.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraExtCmdSvc.so

- Size: 16148 bytes; SHA-256: 8893d7b992f6d7d5fd32c1c78331af46c3cd4e6b0fc3a7ffc47955446b16fefc.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libUsbControl.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraFuFsys.so

- Size: 39640 bytes; SHA-256: 31bb596987b919ea14dc7fb35ecb1db9cb8451e233cd2c39ca0453a628ae47d7.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libfuse.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraHdmi.so

- Size: 355104 bytes; SHA-256: 909bd06ece176649fd19c4b71a76789548389bafd1ae13dfcc0a5b4153239825.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libMWF.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraKikiLogGenerator.so

- Size: 8576 bytes; SHA-256: c8c565a5e5b115f71d113e928458c501f7a58baa47b65cd11bf3541e5830ca3e.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraKikiLogSender.so

- Size: 8856 bytes; SHA-256: 68805f3edbb037ca3fd33d5dea5c9a156c3b2530762e0d469a8a6a9e0286e015.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraLensCommunicator.so

- Size: 8152 bytes; SHA-256: 9adb8847edc436d960a875aa94e3a427313ca2e08593a45383d871a34fe6d03e.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraMDnsControl.so

- Size: 142532 bytes; SHA-256: cf0e575e55f1a0935de58d03bd0e3b96fa6e71307c3bc843ae12790bf44eddd7.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libNetContUtil.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraMediaCommon.so

- Size: 220404 bytes; SHA-256: 389bc883bfd452b66d11744ebcfd4620a2c7f9cad24ad21b3cc1c2bf45efd820.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraMediaDetect.so

- Size: 78372 bytes; SHA-256: 647716841f6e3703ef02de654b9d956afd372d0803544d7de6477d540c3371c0.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libInfraMediaCommon.so, libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraMscServer.so

- Size: 45256 bytes; SHA-256: 03cd263b5f57915aa4213e8a1884569db2de07498878bdec004b8b0c47047f9c.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libUsbControl.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6, libusb.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraMtpServer.so

- Size: 158780 bytes; SHA-256: 787fd2eaf874a0ff17ee85305c714f3a6ed48e594711f5ab4894b9f37eb7a18a.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libUsbControl.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, libptp.so, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraNetConnectionManager.so

- Size: 45484 bytes; SHA-256: 59e9db748a37815215c1541c23b440373a10dab84e8636e4650b2c1f4ecb41d6.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libNetCommon.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraNetDeviceInfo.so

- Size: 12128 bytes; SHA-256: b68608b7acbcde3fe64f9abbdd8d16ea5f5cc95adcfc8f2aeb2abb4ffd453db2.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraNetFunctionManager.so

- Size: 53176 bytes; SHA-256: 2540e2e3a17796e5fa003cc3de7b6b4b62554fe1e155a30a91e74e1f024b439e.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libNetCommon.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraNfc.so

- Size: 28156 bytes; SHA-256: 8619447b1dd273a0d50406ef3794f0cb7540d45ae131c357d3bbb27ace2ad7a8.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraPtpControl.so

- Size: 30948 bytes; SHA-256: 8b9c77a835593d5a963c0b56dc59ebd202648bd4e361524f48f4f2849631b81c.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraPtpExtCmd.so

- Size: 34020 bytes; SHA-256: 96bf308ef88a187a22c4acf7d87498255575730e59ba1d0cc1839037966536a1.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libUsbControl.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraRemote.so

- Size: 85904 bytes; SHA-256: 61c4b54ec0771f970bfa14dd8b046e3e16129101864262eab62d79d5ceaa066e.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libUsbControl.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, libptp.so, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraRemoteControlNet.so

- Size: 104612 bytes; SHA-256: 0c1c5ecfa36fa2745027b1bc805f8872af5566188f0765ba76b2c82a82608846.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libNetCommon.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraScalarExtCmdPlugIn.so

- Size: 11824 bytes; SHA-256: d5a039fa31c23403d496f95dfc92c4f14ed6ecbe13f5bea00f0df35d7319ca71.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraScalarMpr.so

- Size: 216672 bytes; SHA-256: 976e9016e5cd79ba0e220eec06c04de133dbbd334c3dba9d1b4de6fe4d587023.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraStreamingServer.so

- Size: 124476 bytes; SHA-256: 20e9a5825840f5ff3e5180ce06cbbd74fdc0376c5765fa36ac798ae9554211f9.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libNetCommon.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libmintx.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraUsbHostStorage.so

- Size: 19084 bytes; SHA-256: 980e3b5f6b58a199798c66aec7bb9719655eb17db3343cccb142e3fbb666e406.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libUsbControl.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraWebApi.so

- Size: 179640 bytes; SHA-256: 9726d0dd2cd1f6661c2b7146f6f811661e61649a40f9ef045770b3e02d47def1.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libNetContUtil.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInputServant.so

- Size: 16432 bytes; SHA-256: 4fd15fc65e726e46052322b449cddc5adf00f69fb44a2791e61aab7739b7c290.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libJiritsu.so

- Size: 61736 bytes; SHA-256: f030f93ed4b41116d66c17f2dba544615cb9e1ae84430d58942c2f78b0a0a8ed.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libmintx.so

- Size: 1502248 bytes; SHA-256: a988cd8ae5276ee1c848f040263c452515c04623908f65e6f5c1a23988cdff53.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libexpat.so.1, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libmpr.so

- Size: 8250756 bytes; SHA-256: b4541408fd109baf62a567dab023338ff214dab3ea3e62ed234c2a859ac5c265.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libInfraFsys.so, libInfraMediaDetect.so, libInfraMediaMount.so, libc.so.6, libclema.so, libgcc_s.so.1, libpthread.so.0, libstdc++.so.6.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libmprctrl.so

- Size: 217548 bytes; SHA-256: 7d9aff51839eee6d724e0506365f3d47dd35d3355975bcf2e8faea7f7a45c9b2.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libInfraFsys.so, libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libmpr.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libMWF.so

- Size: 241376 bytes; SHA-256: 2907c664e78faef6157fd8c3285b83ae54d5b0236dc7c835c81ebf89e4af80f8.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libSysDef.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libNetCommon.so

- Size: 120008 bytes; SHA-256: faea1ce721c560f86bbe676d9f4985f4ede60a3f25648034f80b0e36f26e808a.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libmintx.so, libmprctrl.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libNetContUtil.so

- Size: 93224 bytes; SHA-256: 99836e0713b204121e7b67aa533dca91e0da866fe7948d19b8d8b0ed4a93e6f7.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libNetService.so

- Size: 856740 bytes; SHA-256: 327582ee2af783fc9c845a5257fccaf0d9a49b5ee5e47400299090de54cac5c1.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libNetCommon.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libObj.so

- Size: 21420748 bytes; SHA-256: 292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: CautionConfig.so, libBizFw.so, libBizFw2.so, libGOConnectionManager.so, libInfraFsys.so, libInfraMediaCommon.so, libMWF.so, libNetCommon.so, libNetContUtil.so, libUsbControl.so, libbackup.so, libc.so.6, libcompassutil.so, libgcc_s.so.1, libmpr.so, libmprctrl.so, libsencore.so, libutil_date.so.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libOnDemandLoader.so

- Size: 38212 bytes; SHA-256: 4d1c6674070be9d144070f6a2955c1cbcc18f31c0ba93d0becc643f601ac4c08.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libosal_uipc.so

- Size: 26636 bytes; SHA-256: 7bdca384b40216ce7aba00944013856e2c522b59f2fc053d353c367ca017e1cb.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=True; section=.text; value=0x4215; size=16; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=True; section=.text; value=0x3d21; size=172; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=True; section=.text; value=0x3c85; size=156; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libosal_ulogio.so

- Size: 31112 bytes; SHA-256: 7b3c85ce2959da93f33f122dff63c16a7cecb3b0669141898c8a7e59cdd4cb47.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libosal_utm.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libptp.so

- Size: 142304 bytes; SHA-256: 3f1545bce28d724620885ecd250f8ef8f1175ae58503aa1b212074b22e223113.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libRsrcHotshoe.so

- Size: 25500 bytes; SHA-256: 06886f9e49f517874b08a99bb6813ea1e427ebe37d1671f3847be99362a051cd.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libScalarDaemon.so

- Size: 1881396 bytes; SHA-256: 58f28b1f0012a2b444e1d46a2f697412653e6388c66a17b4f5a9077cd29dd09f.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libsdcom.so, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libsdcom.so

- Size: 81976 bytes; SHA-256: 2db1f3b764eb855bbbee3772306ab2b8c12016a3500c868d2f953799a881a9c4.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libsencore.so

- Size: 290596 bytes; SHA-256: f1e96cae232319d973f1ca3c479a3717592b6a05c62764bb51413c9bc065e3db.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libcrypto.so.0.9.8, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpro00.so, libpthread.so.0, librt.so.1, libssl.so.0.9.8, libstdc++.so.6, libtestcmd.so, libusb.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libStm.so

- Size: 24104 bytes; SHA-256: 0232560c2cfc04d7ed0309e1046e2d4954a56dc1eeac8899d6666699d35825bd.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libSyncAndroid.so

- Size: 19344 bytes; SHA-256: 0358eed0e89d673402f8081f4ab8e3a602927494279a65372414bf402cbceab2.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libSysDef.so

- Size: 593388 bytes; SHA-256: 9795a78645ae7a431e0f3fa4984b35b8e8f1ec90d113b483d50107f8434a1f4b.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libtestcmd.so

- Size: 11864 bytes; SHA-256: 4591ca1aea912f59c3b52e974223c82eb2436cc38e5348cb5d86b02a1623e21d.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libtestcmd_scn.so

- Size: 6236 bytes; SHA-256: f510ee27db304b33ce404585ad9f98a3af17d09a18fbeb38b743480b20b30826.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libupdaterufp.so

- Size: 16308 bytes; SHA-256: d6914b7f4f01eefa9636f3fed1fb2a5b3a47e9bae0853135006f0227d3b3db83.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6, libupdatertalk.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libusb.so

- Size: 80964 bytes; SHA-256: 92be1b58f041baf13b5711ac07a5d3302a7e696f9d0d1143f760cf6e4cd6da5f.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libUsbAppDlSvr.so

- Size: 100580 bytes; SHA-256: 53dd8c92d3073e48590f361d9a38bda8991b1a3590147d1ce8d3e2da546fc5ef.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libUsbControl.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, libptp.so, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libUsbBusPower.so

- Size: 20696 bytes; SHA-256: 8a61098ab5106f75747daea597bb08528528723f6e69ba538f830746dea1b3a3.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libUsbControl.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libusbcmd.so

- Size: 15948 bytes; SHA-256: 6ddb91e5395b694099bcb74a900ff0a6b8a63890f307aa3a75da06b3a165cf3d.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libUsbControl.so

- Size: 98264 bytes; SHA-256: e0efeb69d7c076d53fa4252907f749c223698872e6ce226998f6d02f5967fbd2.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6, libusb.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libWlanAdjust.so

- Size: 60492 bytes; SHA-256: 37b5b3f95bde4a36c1d9aad13cf1e2b719b22a16caa47adf317bc0533b550183.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libExternalCommand.so, libInfraFsys.so, libWlanControlCommon.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libWlanControlCommon.so

- Size: 23840 bytes; SHA-256: 599939f677713abb9676d21ec5a0f60edce423e7f490129420b0c340d4fb326c.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libWlanResource.so

- Size: 63656 bytes; SHA-256: 2042f912cdc792189c9f857c35dcce7b42bc168950d664f28ffebbaf559ad0f8.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: iw.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\viewUnified4.so

- Size: 1645452 bytes; SHA-256: 58e4fa4db56333f901b42505ace04a53be4400652a325bb440eca88511ea4033.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libgcc_s.so.1.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\viewUnified6.so

- Size: 370656 bytes; SHA-256: d35008b6164af051ee92cbdc2832ee76b5059895295b834a7fe01cd109c9bfd2.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libgcc_s.so.1.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\viewUnified8.so

- Size: 230024 bytes; SHA-256: e63875a4b6451e366fdc0d4011d35ecc01038b0d5dbf1d10b9aaf514a4dfdb03.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libgcc_s.so.1.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_AUDIO.so

- Size: 11999 bytes; SHA-256: 306f1da3f327924058d3fef5aff969e1aa33e717d4a62ab26894015184a28d94.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_HDMI.so

- Size: 21526 bytes; SHA-256: ef98b196e18e1ce5f615c68a69c3151bf1c32d4a68bd9cd28f2c9048efeb32c0.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_HDMI_INPUT.so

- Size: 20784 bytes; SHA-256: b5e6ec449398fea3c3197aad8eba4a1a18676ad9ef1e58339b94f8a51dc8206f.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_HDMI_INPUT_SUB.so

- Size: 20509 bytes; SHA-256: 40b80c5c3c536acd4d011cf16c321f0f8744ac9157546eda069dc52be8898c73.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_HDMI_SUB.so

- Size: 16391 bytes; SHA-256: 2377e1d664e0b79a2148a27c0c8584d473a18922a7cc7071ead01ea9bdeec5cc.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_MIC.so

- Size: 13589 bytes; SHA-256: aec7c81e24937122fe790bcfa349ba7626ca98cf95288d73cac2e68da4d6b1c6.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_MICSENSE.so

- Size: 11886 bytes; SHA-256: c31544ed9cc3f140c8a44509f8a91b28444681c7b346c157095be75721984164.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_PANELEVF.so

- Size: 15714 bytes; SHA-256: 829766f0fd4603500b7d19fdffe4b9e271e048eabdf83984f08aa416062ee653.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_VIDEO.so

- Size: 12492 bytes; SHA-256: 31f3387d01f6237068070343fd6478e9ba0cd31af67fe9cc0af20b0945c73821.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_STOP_AUDIO.so

- Size: 13410 bytes; SHA-256: cf02a18ff0998664178fc1fc5b7a04081fd9619f436fe00c61a5368ceafa1abe.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_STOP_HDMI.so

- Size: 15941 bytes; SHA-256: 16b10da859393bac8f1eb61d7e68a004ce81f9427dbfe369b514260e4d895a0b.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_STOP_HDMI_INPUT.so

- Size: 23028 bytes; SHA-256: b45d9e7d5110ad18db5864761411d7399b653b377a18ce207519a68491e3af35.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_STOP_MIC.so

- Size: 13390 bytes; SHA-256: 5934793b699ea17498e8bd8860c902752375d39c663fc38981d8f7b0f36af870.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_STOP_MICSENSE.so

- Size: 11881 bytes; SHA-256: 79b44f76afad2e72a672b9ce51264f6bc0470a718141c575ad5065b52583722b.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_STOP_PANELEVF.so

- Size: 13059 bytes; SHA-256: 85ce42725144316b4efcd02f5da23f605dbb5c8075ed560d386d2771b06c7695.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_STOP_VIDEO.so

- Size: 12333 bytes; SHA-256: 425b221ecb7236e0b55fb3671c7e6bcfd238f228c75596ea4acc90ef8c8c9e46.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\CAMERA_SCN_EE_SET_PRM.so

- Size: 11413 bytes; SHA-256: 8a624a127cffb0b4cef7f6dfdfb7d66daa36a794543e1410e5ee79419faf3f4d.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\CAMERA_SCN_EE_SETUP_START_STOP.so

- Size: 21079 bytes; SHA-256: b4c4d98f73ca7123566c00d8cb81e034c68158f605f8914270f835439e751d82.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\CAMERA_SCN_EE_START_STOP.so

- Size: 25714 bytes; SHA-256: 144dd5a3bd9f2c7b8ff6e59571b42f18577b373b9adafbfa70d2b73962672583.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\CAMERA_SCN_EXTERNAL_RAW_RECORD.so

- Size: 8954 bytes; SHA-256: 978b4d0b2bd0fe57a310bb3749a6a16ea5e791442825655508d6e5ffdf370dc5.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\CAMERA_SCN_FACE_REC_DATA.so

- Size: 8361 bytes; SHA-256: fde6419bc508050b7bf1f05f833b12ec25448efe2d916e8866820697ee23a7a4.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\CAMERA_SCN_MOVIE_REC_START.so

- Size: 8809 bytes; SHA-256: c0cb04f1f6747c95146e150472eef610b14aaf32091fcdd08d56f7a1cf0c0f49.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\CAMERA_SCN_SET_ZOOM_DRV.so

- Size: 7390 bytes; SHA-256: 9bb7c0281b156496190c693b4e32ee7efb43c9b06d62e4104554bcbcd538a319.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\CAMERA_SCN_VIDEOLIGHT_SW.so

- Size: 7453 bytes; SHA-256: dc2d48723919ee11dbbf4eda207617bc90bef2498db60439dd7106f2624e11f7.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\MPR_SCN_FORMAT.so

- Size: 19719 bytes; SHA-256: 8d76024a68a60e384e29cd945b90c452a9352c7ce64ecf1105a32a5f141be178.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libmpr.so, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\MPR_SCN_GET_CONTENT_COUNT.so

- Size: 16518 bytes; SHA-256: 625750f72e2094f906d348850393a7c4775af6e81c9b9ef97c29834dea2cc6bb.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libmpr.so, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\MPR_SCN_INSTALL_MAP_DEMOMOVIE.so

- Size: 124904 bytes; SHA-256: ecf40c79bfe9e17838e2267c8f94a7263afd774e4808d1d8a24555eb686bcff2.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\hw\gralloc.diadem.so

- Size: 63836 bytes; SHA-256: 10c3f4ba3a4df418a2784fec75905b6e3d27c7961744f4740834a7351e96589d.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so, libcutils.so, libdihal.so, liblog.so, libm.so, libosal_uipc.so, libstdc++.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libandroid_servers.so

- Size: 104244 bytes; SHA-256: 6a604ab68346c0ec7ebc214fe823ce099b54d512abbd578e4dafdc67975ca99b.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libarbiter_proxy.so, libc.so, libcutils.so, libhardware.so, libhardware_legacy.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libsdcom.so, libstdc++.so, libstlport.so, libsurfaceflinger_client.so, libsystem_server.so, libui.so, libutils.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libarbiter_proxy.so

- Size: 9480 bytes; SHA-256: d360a17eb66dd5b53df97cb6c128afa04c8c2f4c5a355b737914be4682397a99.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so, libm.so, libosal_uipc.so, libstdc++.so.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libavindex.so

- Size: 282572 bytes; SHA-256: ca55ec092d09a26869a46eb6f92585119fac629d6cc2704d9d0c23d0ee4419db.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libc.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libsdcom.so, libstdc++.so, libstlport.so.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libdihal.so

- Size: 21932 bytes; SHA-256: 66b68200eaa45b62bba848a800e34daf5bf9cf3df80d7590bd283caf406a14d9.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so, libcutils.so, liblog.so, libm.so, libma.so, libosal_uipc.so, libstdc++.so, libutils.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libgpejni.so

- Size: 5368 bytes; SHA-256: 2680b6109e7aeab9b143fa1e4083315f8b8b44686dc575f3217c8105cbf3f2d3.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libc.so, libcutils.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libstdc++.so, libstlport.so, libutils.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libhardware_legacy.so

- Size: 38596 bytes; SHA-256: f2a3c20776f18390f89cf45dd98140c0164f30234e5c2c1a5f516785b2aa799c.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libbinder.so, libc.so, libcutils.so, libdl.so, liblog.so, libm.so, libnetutils.so, libosal_uipc.so, libstdc++.so, libutils.so, libwpa_client.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libkikilogjni.so

- Size: 5384 bytes; SHA-256: e84d096f34c29df136728788d40d8e3d34d353cd9a3450c936db526d7faf8b04.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libc.so, libcutils.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libstdc++.so, libstlport.so, libsurfaceflinger_client.so, libutils.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libma.so

- Size: 22220 bytes; SHA-256: 42c50f6df116b3f3aef8eff945697e95f900fb819d0641994b0e83ce6633ed79.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so, libcutils.so, liblog.so, libm.so, libosal_uipc.so, libstdc++.so, libstlport.so, libutils.so.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libosal_uipc.so

- Size: 30200 bytes; SHA-256: 1d30886ff047c2fbc4e9f468fba8746da36693e2b875b23a26471d4c5f793c0d.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so, libm.so, libstdc++.so.
- Symbol osal_free_msg: table=.dynsym; defined=True; section=.text; value=0x1bb0; size=380; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=True; section=.text; value=0x2fd4; size=208; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=True; section=.text; value=0x3f54; size=12; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libscalar_displaymanager_jni.so

- Size: 22232 bytes; SHA-256: 129e2cab0e1578ab08aafd899e91d97dc5cbceb6efe446b2f4dee27aa797bf60.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libc.so, libcutils.so, libdl.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libscalar_displaymanager.so, libstdc++.so, libstlport.so, libutils.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libscalar_input_jni.so

- Size: 5412 bytes; SHA-256: eb727c2f811be58370952ed150125c30a50db6e24b8ee9c155a585437da5aaf7.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libc.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libstdc++.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libscalar_property.so

- Size: 13916 bytes; SHA-256: 2a92082fd5cc510c346c94b298060c3c209aa9718d57c91720961bf0effdc76d.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libc.so, libcutils.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libsdcom.so, libstdc++.so, libstlport.so, libutils.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libscalar_wifi_info.so

- Size: 5368 bytes; SHA-256: 42d67ee3c28a88135736fd01ff6fff498abe60601c39ea4cfa8c1e8639b0d3e0.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libc.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libstdc++.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libsdcom.so

- Size: 50992 bytes; SHA-256: c601faa2fa174aca064b4e7725f9e1d20cf426e42a8722ffcaa543044f99144c.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so, libcutils.so, liblog.so, libm.so, libosal_uipc.so, libstdc++.so, libstlport.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libusbappdl.so

- Size: 17800 bytes; SHA-256: ba2c6c1c8e612d085fd20e31c0a322ac455c8db0df422397e36ca47dc8baa953.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so, liblog.so, libm.so, libosal_uipc.so, libstdc++.so.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

## A7 II

- ELF files scanned: 731.
- Parse errors: 0.
- Files with matching symbols or message-ID bytes: 167.

### nflasha15_unpacked_unpacked\bin\bootin.elf

- Size: 13568 bytes; SHA-256: fac48252a343da61877fe5c2ebd16d3f5cdbb5a6ecb88378fa224877f86625be.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libosal_utm.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8da8; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8cac; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8db4; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\chk_bkfile.elf

- Size: 7016 bytes; SHA-256: 5df42ef8f2eebe2d0e42a55a8554405923c055aedeb635d6dc7c4ff7e17a87a5.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8900; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8868; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x88f4; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\im.elf

- Size: 23168 bytes; SHA-256: 33d629a30d02d5d3cc93ccd7efdabb6e68f39cda494d6f5765d043aa1ef295ff.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libIMDB.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libjemalloc_ds.so.1, libm.so.6, libosal_uipc.so, libosal_utm.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x91d0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x91dc; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x905c; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\netblog.elf

- Size: 7080 bytes; SHA-256: 6e857af7d37a939f48f05537f69931452b2b06caaeb7cb3d17535692f1410d1b.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x87e4; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x876c; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x87d8; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\sen.elf

- Size: 19208 bytes; SHA-256: 2b0ab37b6913032099492d5d6eb2648c64699d64bc0b799d121cc6adf25f6d4b.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x95ac; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x95d0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x93cc; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\ud_send_lsi.elf

- Size: 4324 bytes; SHA-256: cdc385e00ecae86fd5f0abfcc2fee3246448c64be1413ecef1abc77322b50985.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libosal_utm.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x86a8; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x866c; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\udtrbody.bin_unpacked\bin\bksb.elf

- Size: 12160 bytes; SHA-256: 33706d1e877cafea3c829befa4941450a2694c4f374ba0a6f5fe28bcb0098952.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x89c4; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8914; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x89b8; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\udtrbody.bin_unpacked\bodylib\libupdaterbody.so

- Size: 106984 bytes; SHA-256: 5864491f2e2f2c84dcb6bc4370fc9a25fb67a73447ff89ffabd21173f26131b7.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libInfraFsys.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6, libul_xml.so, libupdatercommon.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\bin\ujlog.elf

- Size: 7148 bytes; SHA-256: 427df98c490cec87032520ac1364a8745ea319bae39be4cb5ae53669c3a71c65.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x87e4; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8778; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x87d8; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\ulogio.elf

- Size: 19176 bytes; SHA-256: 1dadf76d00dfcc6b034a36f59693125a7449c37a5de230d8a33b11bc5654bac7.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libosal_utm.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8c50; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8b78; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x8c5c; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\bin\WS_SubProcess.elf

- Size: 250136 bytes; SHA-256: d3a63d07f4fdee0253660f690cf1b2465d56b26f7e2a3b09cf9dcc9e9895b7e8.
- ELF: class=32, machine=EM_ARM, type=ET_EXEC.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0xd82c; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0xdae4; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0xdacc; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\kmod\accel.ko

- Size: 12812 bytes; SHA-256: 866f66d6dd52970923f4115c73db7ca8e9d467f7b56b37ad8eb5b3729868c964.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\backup.ko

- Size: 73156 bytes; SHA-256: 6b55b55bf9de5e47c9cc2fc0ba9bfa340c9f7775817c1c2837ea6dbd71136a7c.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Exact message-ID byte occurrences:
  - section .text, section offset 0x23e0, file offset 0x2414, virtual address n/a, executable=True.
  - section .text, section offset 0x5000, file offset 0x5034, virtual address n/a, executable=True.
  - section .text, section offset 0x50a4, file offset 0x50d8, virtual address n/a, executable=True.

### nflasha15_unpacked_unpacked\kmod\cec.ko

- Size: 79196 bytes; SHA-256: 6f0a3c2a2a1e31f2e080ca6dd26df4b828e8b928b6a06e79ecf77c1a3d84e5ec.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\compass.ko

- Size: 5396 bytes; SHA-256: 842dfa7f66704ebf7cac4de654eea03dcdac391605755965aa7e3824d4cffdfc.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\dmm.ko

- Size: 158660 bytes; SHA-256: 093d32bbe077d5a8c31800ffb99da98153eb20e7aa449c3c7aff82d221b79d23.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\grm_gles.ko

- Size: 15208 bytes; SHA-256: 6edfcd8126b4e258ca56c2f08a3d23a621063f60aea4b6f06df1777690e898f0.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\grm_ma.ko

- Size: 23832 bytes; SHA-256: 75cc877e8b0e704be344d38bd23e59007c8adaa651dbedc0fa560fce7d1da2e9.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\hdmi.ko

- Size: 177916 bytes; SHA-256: 155e65c1379cb5ba390dfc8e67a8c6ede667a868973e3fba4d46e78023b8c030.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\i2c.ko

- Size: 12052 bytes; SHA-256: 145f284d261eaf1c558b9817241c32c041f3e171c88003a1f264a4a367786791.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\indctr.ko

- Size: 12932 bytes; SHA-256: 48ca676e8dadc179aa71e6619af8214d72e4229111b88d02d24f550640f81e0f.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\input.ko

- Size: 29364 bytes; SHA-256: 70c43632f4de6449e2b9c83ff19db9599a77f847f9ebdfb45b4a1783eb2645ab.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\kikilog.ko

- Size: 33824 bytes; SHA-256: bffd45870b150ce02a9514038fd7540a867190830329f3a2f6d063b50c47b93c.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\liro.ko

- Size: 64632 bytes; SHA-256: 901b1e9186680ca3660bb23863de85db073852fd0873b70b4cd4f3e34bb210c6.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\mag.ko

- Size: 10484 bytes; SHA-256: 7a96341d29de62cc20cd2c8277a24c4ddb328623f44c7d66ee5fac432a6ecb68.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\mcmn_drv.ko

- Size: 65680 bytes; SHA-256: ae416eaff5097290d79152c69ed1c9bf7a8d648cb31e3b6d59f88522f3b3d867.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\mmc_drv.ko

- Size: 112220 bytes; SHA-256: 0f17795ec0736fbb5fe474313a9d38f1fa7e0f98b8ed8b311dd9ec4373421bce.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\mmcioWrapper.ko

- Size: 8080 bytes; SHA-256: 5ee5c7ef854872410fca46ad1b99de1a6f6bd5c8b88b630529bc8fffd322055f.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\ms_drv.ko

- Size: 222324 bytes; SHA-256: 3ceb0e8d750ed21276ff0721337648863eed3caf9aa80c508d82f6a08ae28d3a.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\nfc.ko

- Size: 14872 bytes; SHA-256: f2f5cb1d48cc01563939e757a0d29592efa3b7cd55febc3757654f8b12b42e2e.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\osal_uipc.ko

- Size: 38236 bytes; SHA-256: 9705e06f4a97bde56a93d27ae34a739d531f3020ed90cc8dcddcfb48ca9da3b9.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=True; section=.text; value=0x3b8c; size=28; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=True; section=.text; value=0x340c; size=252; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=True; section=.text; value=0x3508; size=240; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\kmod\osal_ulogio.ko

- Size: 38776 bytes; SHA-256: af6d0af530d101c74704ec1d5210f4d74049a7c6485c624b2ed045200cc1c925.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\sircs.ko

- Size: 13888 bytes; SHA-256: b163a3cb61c82c9ea800c991f7c02111232f873aa92f14b8c7227740da2cb83b.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\udate.ko

- Size: 14880 bytes; SHA-256: 5871a2b544609914cce7a85dc5008dadef837e3f21391d236f9f438576dd231e.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\upm.ko

- Size: 134848 bytes; SHA-256: 6ad7f6c045285309b1a772674f3512b4ec7c659bea4da60e766586d438b6fe2a.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\usb_portMonitor.ko

- Size: 17280 bytes; SHA-256: ab39a6b462561de5e58a775d415f23859fa5874072129009e7593514db028b85.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\usbg_buspower.ko

- Size: 14052 bytes; SHA-256: 7a98268c28444a9eb618061ab15a142def23380b800745e16aed2968b41b02b8.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\usbg_cmn.ko

- Size: 4120 bytes; SHA-256: e8e23217b9d64711bf744a7cd95d68499d5ece09cebc4d6ddd14bfbf762ad59c.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\usbg_sen.ko

- Size: 30964 bytes; SHA-256: 239570681bed2e63eeff77d8bc519e9c63be81596f7ec827affc3a1fc4ad393c.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\usbg_stillimage.ko

- Size: 27400 bytes; SHA-256: c56bdbbda0e84e278f5e0f89fd972b4a67f8f6f31cd03d13565799a7c5d6ef3a.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\usbg_storage.ko

- Size: 64752 bytes; SHA-256: 4631f1aad1747184884d2ce12b2011ffc94225480a16b6968acaf63bdd28a6b9.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\kmod\utimer.ko

- Size: 19876 bytes; SHA-256: 9c228bc458f14a275917a95b4eecdf1f5e5120dfd6b0661cb8e68dcb7d90d9be.
- ELF: class=32, machine=EM_ARM, type=ET_REL.
- DT_NEEDED: (none recorded).
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\arbiter.so

- Size: 16524 bytes; SHA-256: d568d4b3edc7bbaff2022df81379ed90352cdbdb965a12c7e9fe5c546dc54200.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\CameraOnDemandSaver.so

- Size: 14244 bytes; SHA-256: 369b99acd4486e37c2b207f82d5c4b580e7789d78ce40d975ff089ef47c07929.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\dataflowInfraFramework.so

- Size: 139560 bytes; SHA-256: be0cbbfd36a7f72596f97c0e315a15e7803a934d6895182f8a092aa9e89358e5.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libbackup.so

- Size: 9160 bytes; SHA-256: f3d6bfb2580ff31780cc5a25d107ce7601ad18354166b9379b33bf49cc848724.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Exact message-ID byte occurrences:
  - section .text, section offset 0x220, file offset 0xfec, virtual address 0xfec, executable=True.
  - section .text, section offset 0x37c, file offset 0x1148, virtual address 0x1148, executable=True.
  - section .text, section offset 0x3ac, file offset 0x1178, virtual address 0x1178, executable=True.
  - section .text, section offset 0x3dc, file offset 0x11a8, virtual address 0x11a8, executable=True.
  - section .text, section offset 0x40c, file offset 0x11d8, virtual address 0x11d8, executable=True.
  - section .text, section offset 0x43c, file offset 0x1208, virtual address 0x1208, executable=True.
  - section .text, section offset 0x46c, file offset 0x1238, virtual address 0x1238, executable=True.
  - section .text, section offset 0x49c, file offset 0x1268, virtual address 0x1268, executable=True.
  - section .text, section offset 0x560, file offset 0x132c, virtual address 0x132c, executable=True.
  - section .text, section offset 0x590, file offset 0x135c, virtual address 0x135c, executable=True.
  - section .text, section offset 0x5c0, file offset 0x138c, virtual address 0x138c, executable=True.
  - section .text, section offset 0x5f0, file offset 0x13bc, virtual address 0x13bc, executable=True.
  - section .text, section offset 0x6f4, file offset 0x14c0, virtual address 0x14c0, executable=True.
  - section .text, section offset 0x71c, file offset 0x14e8, virtual address 0x14e8, executable=True.
  - section .text, section offset 0x74c, file offset 0x1518, virtual address 0x1518, executable=True.
  - section .text, section offset 0x77c, file offset 0x1548, virtual address 0x1548, executable=True.
  - section .text, section offset 0x7ac, file offset 0x1578, virtual address 0x1578, executable=True.
  - section .text, section offset 0x7e8, file offset 0x15b4, virtual address 0x15b4, executable=True.
  - section .text, section offset 0x814, file offset 0x15e0, virtual address 0x15e0, executable=True.
  - section .text, section offset 0x844, file offset 0x1610, virtual address 0x1610, executable=True.
  - section .text, section offset 0x874, file offset 0x1640, virtual address 0x1640, executable=True.
  - section .text, section offset 0x8a4, file offset 0x1670, virtual address 0x1670, executable=True.
  - section .text, section offset 0x8d4, file offset 0x16a0, virtual address 0x16a0, executable=True.
  - section .text, section offset 0x904, file offset 0x16d0, virtual address 0x16d0, executable=True.

### nflasha15_unpacked_unpacked\lib\libBizFw.so

- Size: 320520 bytes; SHA-256: 2b9be45afa9399df82c016438c62e78d17d305f3398f85515b7e3df6f4665c45.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libMWF.so, libSysDef.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libosal_utm.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libBizFw2.so

- Size: 216596 bytes; SHA-256: 8560c7b5251242911a2e6cc3f661d835975cc1656fc79452ad780672459b35fb.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libdig_level.so

- Size: 26732 bytes; SHA-256: 9b5715212a9055b7cabf756336f50723f625710a396dfe26ff250e7aec8dc151.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libGOConnectionManager.so

- Size: 64580 bytes; SHA-256: 920684178a944381cf55643cee3eaaa5c93313447eec0ad5cc17affd84f08433.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libNetCommon.so, libUsbControl.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libgps_rsrc.so

- Size: 88944 bytes; SHA-256: 6e2bef417d48a883af1117c51f02d16bd6b2370fb21d8b36816ee067ddc54769.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libInfraFsys.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6, libutil_date.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libHapiLib.so

- Size: 77384 bytes; SHA-256: 414e6ba8b8286aceb4549816cb2d8553440b3c41f2a385a3ced1fd7478a0f780.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libStm.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraAirplaneMode.so

- Size: 7912 bytes; SHA-256: b2afb8a42cae7749457f3342813f8ccd3c2e1a465ff1c4e67333bc6675941feb.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraBGMMeta.so

- Size: 144112 bytes; SHA-256: 6b16acae2e2fe8df3d899d9e9c8b51da9666c3822972ae16fc28b70d3b09d71a.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraCacheMgr.so

- Size: 158432 bytes; SHA-256: c99e00a449ad7a639d5746298fcc2862c762c766d8b4bf9481f9e77295adaf08.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraCameraProfile.so

- Size: 51880 bytes; SHA-256: f072fd63afa7d5ca3db447b64d2dfea44b868057b7ff59ea397c293e702397c3.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraDevInfoSender.so

- Size: 13200 bytes; SHA-256: e5a227923637a03a894fc528bf02a09058bf31d7ad47e85318667b3cda147d1b.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraDlnaControl.so

- Size: 360556 bytes; SHA-256: 8eeb83804a02bee773992ddb1d12f36dc58aecbfb9893ce93aa66affede85249.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libNetContUtil.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libmintx.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraExtBackupCommunicator.so

- Size: 14244 bytes; SHA-256: c8d7f52b83f2973eae0d9cf8a20003ab81603f3342c3e984eb43a69068f1032d.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraExtCmdSvc.so

- Size: 16196 bytes; SHA-256: a6f29d71f813783bae539d0b5069b52ab9223520474d77377622c35b35eae3bb.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libUsbControl.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraFuFsys.so

- Size: 32044 bytes; SHA-256: 55855fe01908e4cae6a916de4c090b9799e31a2c8e87c89388320afe41698259.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libfuse.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraHdmi.so

- Size: 363056 bytes; SHA-256: b1b1283551c0923bcedac6c0dbe752d5cfffe02c3f8ee6a4eecf3f03fc29297a.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libMWF.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraHighlight.so

- Size: 185920 bytes; SHA-256: 3a1ae39a327ec3b417872c2be32561827f8858ab84fbbbdced24791aa38515a6.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraKikiLogGenerator.so

- Size: 5892 bytes; SHA-256: f47fb678c77cb69d5f8f28193d2f4b5a0dc4a156d2957c72d175c1c21d188016.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraKikiLogSender.so

- Size: 6732 bytes; SHA-256: cc892216ae54676da9686d089d8b6f91a823b148f8d3edcd429d5e093d204ef8.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraLensCommunicator.so

- Size: 8196 bytes; SHA-256: 60c2f40db5c7c2ba4e7a5e627be546a82b110fb0b8ac1d8d4ee2b35e05905a61.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraMakeScenario.so

- Size: 252092 bytes; SHA-256: 41627fe24bf0de9eaed6b0f61ee401f70c311409a538f273d4216521e1c3aae2.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraMDnsControl.so

- Size: 132376 bytes; SHA-256: 1beb982521b9ff9108749a32ded1792b1fc7cb68c3eb362e7987488133b16b7d.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libNetContUtil.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraMediaCommon.so

- Size: 246716 bytes; SHA-256: d108e95a124cc12a9b122ad9b48dc9bc0a379da0d816e7e1abeed0c8b594da95.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraMediaDetect.so

- Size: 78236 bytes; SHA-256: 696d496046a8cecd42d824b6aaacfb5e5dd5cbb00d522d0d3534ecfe51e0a7df.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libInfraMediaCommon.so, libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraMetaSupplier.so

- Size: 11164 bytes; SHA-256: 9a9c53976679b79d73cbbf6845fc6c3d844fc5abbab4c9188373504cf946c0d2.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraMscServer.so

- Size: 45300 bytes; SHA-256: e0ca9401ffe80291b3a7e35c150d4de0eeb17dc76b66676a09012d19fe8ed037.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libUsbControl.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6, libusb.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraMtpServer.so

- Size: 159492 bytes; SHA-256: 7631776552e152feb3fde7cf3d083331de11ab15bc7044d1f06dd1b128d96b9d.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libUsbControl.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, libptp.so, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraNetConnectionManager.so

- Size: 23860 bytes; SHA-256: d1f7bc466e79ebc66afab6072caf04f79f9cce202defe9131e9e0ed68321a432.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libNetCommon.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraNetDeviceInfo.so

- Size: 7828 bytes; SHA-256: 988c720e56c2a0525fea54243c571f050911d7769ce778a47c98b26db80e6053.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraNetFunctionManager.so

- Size: 34612 bytes; SHA-256: 600c55ccfc14207b6eda1335561d0df12212e12a8ee1d78e6adfa188954d2dc4.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libNetCommon.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraNetworkServiceInfo.so

- Size: 32332 bytes; SHA-256: f64f47c016119f6daea691e07113f0b9e173f08e460ca97bd1ba288fc5cc70bb.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraNfc.so

- Size: 22816 bytes; SHA-256: d23bee5a39a06d52bf3c95e9bc8e52e492fe50ce867fb6e83de196deae6d7ea8.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraPtpControl.so

- Size: 30996 bytes; SHA-256: 45085cc5db458294e13d3e9740cb1f796507110ec150bc62af654288e73b11cc.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraPtpExtCmd.so

- Size: 34064 bytes; SHA-256: 72d29395f530de6501d9e18b9c98b7ed23601e4d6f09b275fcc0a59745b47929.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libUsbControl.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraRemote.so

- Size: 87680 bytes; SHA-256: 3431311e52dbac66d334e627839918b7676b9c13a61d877bffbff6ba544f4b61.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libUsbControl.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, libptp.so, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraRemoteControlNet.so

- Size: 59964 bytes; SHA-256: d8b831f90769c316d0f52506cab6576c3cc13d7ed5f9a47fef7ceab2eb42586b.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libNetCommon.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraScalarExtCmdPlugIn.so

- Size: 8908 bytes; SHA-256: c61d63a85048fc74c63abe8d8fa3aae6d9ea3d52a2a655aa41cb0b96a5424923.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraScalarMpr.so

- Size: 241492 bytes; SHA-256: d5f4e3d004e91be5a0fc68c403cde3292fe5e56ffd7fe3c395bba649ea8003c5.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libInfraStreamingServer.so

- Size: 76944 bytes; SHA-256: 5f3f8f4134647d3f759e5c472b48e41d9bc0003669e5606c445b14543f31cadf.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libNetCommon.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libmintx.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraUsbHostStorage.so

- Size: 19128 bytes; SHA-256: b31d55cd82d8de151441b64387cad931dd1909020cd3085ccd5e3af4b29c2948.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libUsbControl.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInfraWebApi.so

- Size: 116672 bytes; SHA-256: c03b6e00ea5762215608f5aaa0a7000f4d66b3ed78e4e06c0f51c3f6392f8cbe.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libNetContUtil.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libInputServant.so

- Size: 14728 bytes; SHA-256: b451be36aeacb3b8604c11d2abc5f421a43f52bf23e02aa32b2c7bf6dc56b32e.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libJiritsu.so

- Size: 138484 bytes; SHA-256: b6fdbc5915b522d9826c485846df88519f6ec639016e9d6e7e00adde9f063e33.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libmintx.so

- Size: 1495120 bytes; SHA-256: 66a7b5abe2843f19fc46d514ba077caa9029039987064927c3af418e00a1db12.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libexpat.so.1, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libmpr.so

- Size: 10888652 bytes; SHA-256: f75e488ecde6423be0767f46b57ecb38d05156fb3a7d2b688b43cdbae52d37cf.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libInfraFsys.so, libInfraMediaDetect.so, libInfraMediaMount.so, libc.so.6, libclema.so, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libmprctrl.so

- Size: 224580 bytes; SHA-256: e7efbc8f9ca37484c46119df25565e0b64aa477ec4fcd8915482a2ae9202562d.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libInfraFsys.so, libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libmpr.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libMWF.so

- Size: 238040 bytes; SHA-256: cfb48b8f8f4cdaaef759f58723a607f6d9ff507272943d30e62b1547bb9374aa.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libSysDef.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libNetCommon.so

- Size: 126420 bytes; SHA-256: 228f0ce421e8eead36f7dbe48a546ac7fcabbde96100efe4c066876c31f011c2.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libmintx.so, libmprctrl.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libNetContUtil.so

- Size: 68304 bytes; SHA-256: 33d52705aa99488b3fc9233394dcd1d1a772d6d8b93d0902adb89ff5f174acf0.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libNetService.so

- Size: 783444 bytes; SHA-256: 40dc98239246a9777db687d43c03336b0b0f8750d600b87190ea3afaa900eba5.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libNetCommon.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libObj.so

- Size: 16454084 bytes; SHA-256: 76186e16acd2ae0e124f0e5f448120cceae1a1ce881551bc9ba150d776b1f380.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libBizFw.so, libBizFw2.so, libGOConnectionManager.so, libInfraFsys.so, libInfraMediaCommon.so, libMWF.so, libNetCommon.so, libNetContUtil.so, libUsbControl.so, libbackup.so, libc.so.6, libcompassutil.so, libgcc_s.so.1, libmpr.so, libmprctrl.so, libsencore.so, libutil_date.so.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libOnDemandLoader.so

- Size: 38028 bytes; SHA-256: f35395ff56f1fa79db0b5916621c6c50bd9a0df6b69339806b671ba544580eaa.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libosal_uipc.so

- Size: 26688 bytes; SHA-256: 2db67c75a42f89d40112e0e38c1dadd7d1e5e546ea4eac78624b3193d8861140.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=True; section=.text; value=0x4241; size=16; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=True; section=.text; value=0x3d4d; size=172; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=True; section=.text; value=0x3cb1; size=156; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libosal_ulogio.so

- Size: 31160 bytes; SHA-256: 989d77d7c1fe2e842237adda7cb6e8f9f0e6c4d4ed52581787dd10d3d4838258.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libosal_utm.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libptp.so

- Size: 142348 bytes; SHA-256: 9ef3dc020e84f888b7280fbacb23cf288ed9087d6076d4cbbdc50e9ff5257dfd.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libRsrcHotshoe.so

- Size: 12596 bytes; SHA-256: d99fc72377e323a5d9bb5b2f133d717c837f6ac4ff9c968acd0328f01258b5d8.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libScalarDaemon.so

- Size: 2029088 bytes; SHA-256: ee6e193f9cc464e546c4328c8200de7b4b9a2898557d2699071ba447255d7761.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libsdcom.so, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libsdcom.so

- Size: 78072 bytes; SHA-256: a6733b36887d8237e0905edb5e0468cd9af0d23e9194cec744fff7687e585610.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libsencore.so

- Size: 278364 bytes; SHA-256: 03e2305613af2c41a7ba16ead94703e8f4cae438cfee63846893967e6e9e0796.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libcrypto.so.0.9.8, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpro00.so, libpthread.so.0, librt.so.1, libssl.so.0.9.8, libstdc++.so.6, libtestcmd.so, libusb.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libStm.so

- Size: 22652 bytes; SHA-256: 3efeae0f4d19de583cada3896d1302e98c2aa771f601d2964875fec3d4098b87.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libSyncAndroid.so

- Size: 16264 bytes; SHA-256: 26d1318f497fec88e04c68339bcd01640adac1837e36ca2f315362b5f6795e74.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libtestcmd.so

- Size: 10056 bytes; SHA-256: 7f6ff90d0a7de143e67824e1adbc3d36d6230ed2d91094b709f26afc40afb095.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libtestcmd_scn.so

- Size: 5044 bytes; SHA-256: 43f79be5b94904a0852d80b18022f64b9fba19ae07d7ee005ca55aac30a318c9.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libupdaterufp.so

- Size: 10152 bytes; SHA-256: a6d59db2c92282136ae0edf6897b6932b69495d53c1e34330ab2a78fec0e2571.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6, libupdatertalk.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libusb.so

- Size: 81640 bytes; SHA-256: cfd880430085bdd8287b6675250de552946ac0ad8cfbb5fd0e901928c60f1663.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libUsbAppDlSvr.so

- Size: 68384 bytes; SHA-256: dfabafea9a73370e88894db984b641073424a19b551d7fdd939888b25bbcd306.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libUsbControl.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, libptp.so, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libUsbBusPower.so

- Size: 21592 bytes; SHA-256: fbb24287a143e7495da75286f35d882664470904a51ef949ccb15ddea6383593.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libUsbControl.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libusbcmd.so

- Size: 15996 bytes; SHA-256: 60de36d172592645ddd077b023c51da9a969fbe14450083aae69da2aa814985e.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\libUsbControl.so

- Size: 94212 bytes; SHA-256: c93f95740724a8d076503e4aeb3c17c0e56c296d759b94af8cb0f10733849150.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6, libusb.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libWlanAdjust.so

- Size: 50268 bytes; SHA-256: d1057476d2829a1670325dd993e52052c2faf7db1762257717b94e1d8fe92278.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libExternalCommand.so, libInfraFsys.so, libWlanControlCommon.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libWlanControlCommon.so

- Size: 14784 bytes; SHA-256: f2db71502e4a3d3b5f790f8af17405896a107f18a4ce2eb088e44a221558b2de.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\libWlanResource.so

- Size: 33116 bytes; SHA-256: 0a41bb9ab10451079b95797540fc16e12450bcb772efa2249970d0a7dfecfeb0.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: iw.so, libbackup.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\lib\viewUnified2.so

- Size: 5317568 bytes; SHA-256: 43a17541e62af580def91aa8392be1fce17e1bc1cb8d0403cb8897d2086216c5.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: CautionConfig.so, libc.so.6, libgcc_s.so.1.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\viewUnified3.so

- Size: 422612 bytes; SHA-256: 81974c890aa2e30462502ba7fb0cab090d6b665fd6560bcf6377a0200cc5f3b4.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libgcc_s.so.1.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\viewUnified4.so

- Size: 1841764 bytes; SHA-256: bec058bc1b33eb45bc601a016a3cfe39c6e8596a57160a1670f0456c928bfc44.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libgcc_s.so.1.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\viewUnified6.so

- Size: 422508 bytes; SHA-256: 7315ece86914ddd283cd7ee8f413c65208eb169b3b8bc874e2bf58f0b1b771db.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libgcc_s.so.1.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\lib\viewUnified8.so

- Size: 232804 bytes; SHA-256: 32bf3179aef6f66cc5f127118820cf88de1ff992fb5b8d7f48b37e19fddea920.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libgcc_s.so.1.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_NOTYPE.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_AUDIO.so

- Size: 10546 bytes; SHA-256: c3cb88c1ee5c00b6e622cf1a79bf9759b7d8a7ddbe727e335973a157e1615a39.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_HDMI.so

- Size: 18781 bytes; SHA-256: 09b0851b2b7df23011d8b1aab48bfc27973a26d6915823a8f29ca001a627ab4d.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_HDMI_INPUT.so

- Size: 17363 bytes; SHA-256: 98cb2c7a3f4677af04112eceb345bad0af815db4503eb2cf19271dec799f31ff.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_HDMI_INPUT_SUB.so

- Size: 17196 bytes; SHA-256: 3ec662128cb6a1735761b67dbd26b59255cc9431014ba9d5d9cfde201d9b3375.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_HDMI_SUB.so

- Size: 14318 bytes; SHA-256: 0595fe8cbc0fc1ddbe34fd25ca642c131bf28f020c9e30bd396b931faf1bb81d.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_MIC.so

- Size: 12092 bytes; SHA-256: d7713fd0cdde51408b322f6e7daec3b7300b4525e29290f7d8868f751f5db9c4.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_MICSENSE.so

- Size: 10485 bytes; SHA-256: b2908e8834145280d26319cc388ed88c7888bac15126a1d49e9cb6935d4bfc8a.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_PANELEVF.so

- Size: 13065 bytes; SHA-256: d556fbee88977d7ab36f352cdbc58c141807d9e81bdebb59c70e78091b430753.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_START_VIDEO.so

- Size: 10631 bytes; SHA-256: a27da740e6267c6a43a21af1b2ac8c57a5e5e051d9cfbe43a5814c602dd60e8c.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_STOP_AUDIO.so

- Size: 11845 bytes; SHA-256: 4fe169da0ff7617c6e886b930dae64f6bb3cb59451afb79d047a3b6cbc43925a.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_STOP_HDMI.so

- Size: 13892 bytes; SHA-256: e378ee933f96ec79bbc4968e575e60f1fd2e7eaac70a9500107fb54eb2b3f276.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_STOP_HDMI_INPUT.so

- Size: 18927 bytes; SHA-256: 8cad675e233f049237010e6516fc8e4478f30c2a14274d7e52feeadff8383926.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_STOP_MIC.so

- Size: 11833 bytes; SHA-256: e46c3196dc27f2a8a791fd2202a7747393693fa2013a1efb74d70f559ad21a9b.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_STOP_MICSENSE.so

- Size: 10480 bytes; SHA-256: e0bcbbef1985e034a817eee4d303cf12e2e3f6c17417ab6de1662147b5317031.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_STOP_PANELEVF.so

- Size: 10802 bytes; SHA-256: bb282b9fe53692f522841a6050ef4dc9ead8b6e35e5d518a53d3d93ffc1fb573.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\AVBB_SCN_STOP_VIDEO.so

- Size: 10388 bytes; SHA-256: 8b9add0ce6aa4495c9eb67bfdb8e767b8b3fc991e907cd9d458543c79263df68.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\CAMERA_SCN_EE_SET_PRM.so

- Size: 8964 bytes; SHA-256: 90358cc963a3d17762f6d816078bfea7dae43cf76f6fdd7cdcabaa64ce1e8718.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\CAMERA_SCN_EE_SETUP_START_STOP.so

- Size: 16846 bytes; SHA-256: e05ebeb8860adc68766922a81f66069062ae0e41f1cade05ff10c4d9af9aa9aa.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\CAMERA_SCN_EE_START_STOP.so

- Size: 18221 bytes; SHA-256: 467cb4f714b14bae675b8f77fd11f9e66b70f57f7a2be8d87e46946cc1dec689.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: dataflowInfraFramework.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\CAMERA_SCN_EXTERNAL_RAW_RECORD.so

- Size: 7793 bytes; SHA-256: 4427b77d8120c27905df52e6e26b6512e0d8d05ac5b4ec9ba4659bf2731db88b.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\CAMERA_SCN_FACE_REC_DATA.so

- Size: 7552 bytes; SHA-256: 5a50ee98c6b8c27f0db25313935dfde2c9709c84f648874b5652e22056cc35a8.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\CAMERA_SCN_MOVIE_REC_START.so

- Size: 7096 bytes; SHA-256: 1995afd73706876f9b00a2969f20adf4905ddf86259f737fb4addb318e5706d9.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\CAMERA_SCN_SET_ZOOM_DRV.so

- Size: 6453 bytes; SHA-256: d69546ff89d1d244b9b6d6880a6f429b727f3ffb4d10740b45de182be1e60dc2.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\CAMERA_SCN_VIDEOLIGHT_SW.so

- Size: 6604 bytes; SHA-256: 6bf8abd741e75bb22dd9e2265a4db0c59df90e513ffafd60281daa1ea53e34e1.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\MPR_SCN_FORMAT.so

- Size: 19855 bytes; SHA-256: 0eba05314b3289dee186038f3989e78c826eb9410462f68448262cc58021c6a8.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libmpr.so, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\MPR_SCN_GET_CONTENT_COUNT.so

- Size: 16350 bytes; SHA-256: e74f208e7278aed9044397f7376d75f286c5fb6a7eaae70bad4f76d1162da04e.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libMWF.so, libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libmpr.so, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha15_unpacked_unpacked\scenario\MPR_SCN_INSTALL_MAP_DEMOMOVIE.so

- Size: 118844 bytes; SHA-256: a1fd06ccb1bbcdc265e3519867b71b05eb2f9362e582f2d23a9d1d1189d608ad.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so.6, libdl.so.2, libgcc_s.so.1, libm.so.6, libosal_uipc.so, libpthread.so.0, librt.so.1, libstdc++.so.6.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.symtab; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\hw\gralloc.diadem.so

- Size: 58840 bytes; SHA-256: 99836b251addd5c98907622ae04a22d0b19dba20f10696fbc4b07d890d6e9403.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so, libcutils.so, libdihal.so, liblog.so, libm.so, libosal_uipc.so, libstdc++.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libandroid_servers.so

- Size: 117864 bytes; SHA-256: f91da2eaa1d1e973e4225463f738c12303c3ca9d52b8f872b1b7b6df1b21fb66.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libandroidfw.so, libarbiter_proxy.so, libc.so, libcutils.so, libgui.so, libhardware.so, libhardware_legacy.so, libinput.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libsdcom.so, libskia.so, libstdc++.so, libstlport.so, libsuspend.so, libsystem_server.so, libui.so, libusbhost.so, libutils.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libarbiter_proxy.so

- Size: 9300 bytes; SHA-256: 0515e14a5380bd66801607cbd53ad2b2e0c8bf20f206c901396acb457625f58b.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so, libm.so, libosal_uipc.so, libstdc++.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libavindex.so

- Size: 284452 bytes; SHA-256: 2bc8833f944f26c7914b25cb3c400606e757ba290771c2b00a826ae09c06419e.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libandroidfw.so, libc.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libsdcom.so, libstdc++.so, libstlport.so.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libdihal.so

- Size: 25768 bytes; SHA-256: c403c1726e2ce997d144de06d3d674c52fd1369950499d3bad0d378890fce166.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so, libcutils.so, liblog.so, libm.so, libma.so, libosal_uipc.so, libstdc++.so, libutils.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libgpejni.so

- Size: 5152 bytes; SHA-256: 136f99a82c9de0dd7822d220e443c1ed3d0196052b00d5408a4db56afc50afb0.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libc.so, libcutils.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libstdc++.so, libstlport.so, libutils.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libhardware_legacy.so

- Size: 50452 bytes; SHA-256: 0e4b73d004e938e184d3355ffda565845f33295533f4039a583726b6afc6b02e.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so, libcutils.so, libdl.so, liblog.so, libm.so, libnetutils.so, libosal_uipc.so, libsdcom.so, libstdc++.so, libstlport.so, libutils.so, libwpa_client.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libkikilogjni.so

- Size: 5152 bytes; SHA-256: 6216e7e386121c42e3a2e31719f8b65e391c5d643b1b1228c672188dbbcef929.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libc.so, libcutils.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libstdc++.so, libstlport.so, libutils.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libma.so

- Size: 21640 bytes; SHA-256: b15fca4e9e95955166a2f1e1b7dd5eff45818ed143bc79fb61268eb7befe163f.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so, libcutils.so, liblog.so, libm.so, libosal_uipc.so, libstdc++.so, libstlport.so, libutils.so.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libosal_uipc.so

- Size: 29872 bytes; SHA-256: 9e2089483dfc0f0df1ee71c62a24f080d9f9feca573e9e729cf6770e0346d6ec.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so, libm.so, libstdc++.so.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=True; section=.text; value=0x2adc; size=12; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=True; section=.text; value=0x2cf0; size=232; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=True; section=.text; value=0x2dd8; size=268; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libscalar_displaymanager_jni.so

- Size: 26036 bytes; SHA-256: 328af015cd127af5fcee0d995e546b116a7e8f093e9e2e3a6d3210a879791aa6.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libc.so, libcutils.so, libdl.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libscalar_displaymanager.so, libstdc++.so, libstlport.so, libutils.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libscalar_input_jni.so

- Size: 5224 bytes; SHA-256: 78230ffe2ec0556d1fc53ab07f792345512e07555fbd3b3097b0ecb43dffd81b.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libc.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libstdc++.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libscalar_property.so

- Size: 17492 bytes; SHA-256: 1c04b5041e1af10ae1d367122851c03a2f5d870894a0fd80aff1a2eb63fa121b.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libc.so, libcutils.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libsdcom.so, libstdc++.so, libstlport.so, libutils.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libscalar_property_jni.so

- Size: 9380 bytes; SHA-256: 916f0b30a2c644d971d2c5b22966535b8934d5cd82fcc9f927669271f225935f.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libc.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libscalar_property.so, libstdc++.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libscalar_wifi_info.so

- Size: 5152 bytes; SHA-256: 7ed9d4d0d0937401b0362a93654ad90a020932fc3425a4c3147f0e36d2267199.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libandroid_runtime.so, libc.so, liblog.so, libm.so, libnativehelper.so, libosal_uipc.so, libstdc++.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libsdcom.so

- Size: 46216 bytes; SHA-256: aabe2383d7130b31289d6a37c2e659ad61eab8d3505f22bc2c21684c0bd2b0de.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so, libcutils.so, liblog.so, libm.so, libosal_uipc.so, libstdc++.so, libstlport.so.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

### nflasha16_unpacked_unpacked\lib\libusbappdl.so

- Size: 17540 bytes; SHA-256: 1099efdf8c8f888cb58f7be5cdf7b97d4e97a2eb639ad78e32a52778060336b2.
- ELF: class=32, machine=EM_ARM, type=ET_DYN.
- DT_NEEDED: libc.so, liblog.so, libm.so, libosal_uipc.so, libstdc++.so.
- Symbol osal_free_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_valloc_msg_wait: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.
- Symbol osal_snd_sync_msg: table=.dynsym; defined=False; section=SHN_UNDEF; value=0x0; size=0; binding=STB_GLOBAL; type=STT_FUNC.

## Interpretation limits

- Defined symbols are candidate providers; runtime loader scope and symbol interposition still need consideration.
- Exact byte occurrences locate the encoded message ID but do not alone prove executable use or receiver logic.
- Stripped files may contain the message ID without useful function symbols; code/data context needs a separate trace.
- This scan does not identify a runtime task, queue, message consumer, or autofocus effect.
