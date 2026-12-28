# Sony A7 targeted focus registration trace

> Read-only local ARM ELF analysis. No firmware binaries or raw data sections are written to the report.

## libObj.so (libObj)

### Post-event setter PLT entries

- PLT 0x00191078 -> _ZN14ScalarDaemonIf16setPostEventFuncEPFvP5EventE | GOT 0x013DCF70

### Focus and callback relocations

- .rel.plt 0x013DCF70 -> _ZN14ScalarDaemonIf16setPostEventFuncEPFvP5EventE (type 22) | unowned relocation; previous=_ZTI4View@0x013C9CD8; next=_ZN14UpdaterWrapper10m_osalHndlE@0x0147671C
- .rel.plt 0x013DD09C -> _ZN19EventHandlerWrapperC1Ev (type 22) | unowned relocation; previous=_ZTI4View@0x013C9CD8; next=_ZN14UpdaterWrapper10m_osalHndlE@0x0147671C
- .rel.plt 0x013DD190 -> _ZN10ScalarView11SpecialOpenEiPKcS1_S1_b (type 22) | unowned relocation; previous=_ZTI4View@0x013C9CD8; next=_ZN14UpdaterWrapper10m_osalHndlE@0x0147671C
- .rel.plt 0x013DD2F4 -> _ZN19EventHandlerWrapper9WaitEventEj (type 22) | unowned relocation; previous=_ZTI4View@0x013C9CD8; next=_ZN14UpdaterWrapper10m_osalHndlE@0x0147671C
- .rel.plt 0x013DD544 -> _ZN10ScalarView11SpecialOpenEP8ViewBaseiPKcS3_S3_b (type 22) | unowned relocation; previous=_ZTI4View@0x013C9CD8; next=_ZN14UpdaterWrapper10m_osalHndlE@0x0147671C

### Disassembly: _ZN19EventHandlerWrapperC1Ev

~~~asm
0x00C1B200: push      {r4, r5, r7, lr}
0x00C1B202: add       r7, sp, #0
0x00C1B204: ldr       r4, [pc, #0x34]
0x00C1B206: mov       r5, r0
0x00C1B208: blx       #0x19838c ; PLT -> _ZN3MWF12EventHandlerC2Ev [GOT 0x013DF2E8]
0x00C1B20C: ldr       r3, [pc, #0x30]
0x00C1B20E: add       r4, pc
0x00C1B210: ldr       r3, [r4, r3]
0x00C1B212: mov       r4, r5
0x00C1B214: adds      r3, #8
0x00C1B216: str       r3, [r4], #8
0x00C1B21A: mov       r0, r4
0x00C1B21C: blx       #0x192b28 ; PLT -> _ZN3MWF9ObjSignalC1Ev [GOT 0x013DD7AC]
0x00C1B220: mov       r0, r4
0x00C1B222: blx       #0x196a58
0x00C1B226: mov       r0, r5
0x00C1B228: pop       {r4, r5, r7, pc}
0x00C1B22A: mov       r0, r4
0x00C1B22C: blx       #0x1988c8 ; PLT -> _ZN3MWF9ObjSignalD1Ev [GOT 0x013DF480]
0x00C1B230: b         #0xc1b232
0x00C1B232: mov       r0, r5
0x00C1B234: blx       #0x1932a4 ; PLT -> _ZN3MWF12EventHandlerD2Ev [GOT 0x013DD9F4]
0x00C1B238: blx       #0x191ed8 ; PLT -> __cxa_end_cleanup [GOT 0x013DD3E4]
0x00C1B23C: asrs      r6, r2, #0x11
0x00C1B23E: lsls      r4, r7, #1
0x00C1B240: subs      r3, #8
0x00C1B242: movs      r0, r0
~~~

### Disassembly: _ZN10ScalarView11SpecialOpenEiPKcS1_S1_b

~~~asm
0x00505A4C: push.w    {r4, r5, r6, r7, r8, lr}
0x00505A50: sub       sp, #8
0x00505A52: add       r7, sp, #8
0x00505A54: mov       r8, r3
0x00505A56: mov       r5, r0
0x00505A58: ldrb      r3, [r7, #0x18]
0x00505A5A: mov       r6, r1
0x00505A5C: mov       r4, r2
0x00505A5E: cbz       r3, #0x505a64
0x00505A60: bl        #0x5059f0
0x00505A64: bl        #0x505718
0x00505A68: mov.w     r3, #-1
0x00505A6C: mov       r0, r6
0x00505A6E: str       r3, [sp, #4]
0x00505A70: mov       r1, r5
0x00505A72: movs      r2, #0
0x00505A74: mov       r3, r4
0x00505A76: str.w     r8, [sp]
0x00505A7A: bl        #0x505778
0x00505A7E: mov       sp, r7
0x00505A80: pop.w     {r4, r5, r6, r7, r8, pc}
~~~

### Disassembly: _ZN10ScalarView17TriggerTableEventEm

~~~asm
0x00506754: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x00506758: sub       sp, #0x14
0x0050675A: add       r7, sp, #8
0x0050675C: adds      r1, r7, #4
0x0050675E: mov       r4, r0
0x00506760: blx       #0x1929d0 ; PLT -> _Z21convertViewEventToABTjRj [GOT 0x013DD740]
0x00506764: cbz       r0, #0x5067ba
0x00506766: ldr       r5, [pc, #0x68]
0x00506768: mov.w     r1, #-1
0x0050676C: add       r5, pc
0x0050676E: ldr       r0, [r5]
0x00506770: blx       #0x196b84 ; PLT -> osal_wai_sem_tmo [GOT 0x013DEB7C]
0x00506774: cbnz      r0, #0x5067a6
0x00506776: ldr       r2, [r7, #4]
0x00506778: movs      r1, #1
0x0050677A: ldr.w     r8, [pc, #0x58]
0x0050677E: and       r3, r2, #0x1f
0x00506782: ldr       r6, [pc, #0x48]
0x00506784: lsls      r1, r3
0x00506786: ldr       r3, [pc, #0x50]
0x00506788: lsrs      r2, r2, #5
0x0050678A: ldr       r0, [r5]
0x0050678C: add       r3, pc
0x0050678E: ldr.w     r3, [r3, r2, lsl #2]
0x00506792: tst       r1, r3
0x00506794: ite       ne
0x00506796: movne     sb, r6
0x00506798: moveq     sb, r8
0x0050679A: blx       #0x197fbc ; PLT -> osal_sig_sem [GOT 0x013DF1B4]
0x0050679E: cmp       sb, r8
0x005067A0: beq       #0x5067ba
0x005067A2: mov       r0, r6
0x005067A4: b         #0x5067c0
0x005067A6: movw      r3, #0x489
0x005067AA: str       r3, [sp]
0x005067AC: ldr       r3, [pc, #0x2c]
0x005067AE: movs      r0, #1
0x005067B0: movs      r1, #7
0x005067B2: movs      r2, #0
0x005067B4: add       r3, pc
0x005067B6: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x005067BA: mov       r0, r4
0x005067BC: blx       #0x190d58
0x005067C0: add.w     r7, r7, #0xc
0x005067C4: mov       sp, r7
0x005067C6: pop.w     {r4, r5, r6, r7, r8, sb, pc}
0x005067CA: nop       
0x005067CC: movs      r0, #4
0x005067CE: asrs      r1, r0, #4
0x005067D0: lsrs      r4, r0, #0x17
0x005067D2: lsls      r7, r6, #3
0x005067D4: movs      r0, #5
0x005067D6: asrs      r1, r0, #4
0x005067D8: lsrs      r0, r5, #0x16
0x005067DA: lsls      r7, r6, #3
0x005067DC: movs      r4, #0x40
0x005067DE: lsls      r2, r5, #2
~~~

### Disassembly: _ZN10ScalarView12EventHandlerEP5Eventm

~~~asm
0x0050623C: and       r3, r2, #0xff000000
0x00506240: cmp.w     r3, #0x12000000
0x00506244: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x00506248: sub       sp, #0x1ec
0x0050624A: mov       r6, r0
0x0050624C: add       r7, sp, #8
0x0050624E: mov       r5, r1
0x00506250: mov       r8, r2
0x00506252: beq       #0x506290
0x00506254: ldr       r3, [pc, #0x2a8]
0x00506256: cmp       r2, r3
0x00506258: bne.w     #0x506650
0x0050625C: ldr       r0, [r0, #4]
0x0050625E: bl        #0x4de8f0
0x00506262: cmp       r0, #0
0x00506264: beq.w     #0x506650
0x00506268: b         #0x506290
0x0050626A: cmp.w     r8, #2
0x0050626E: beq       #0x506290
0x00506270: ldr       r3, [pc, #0x290]
0x00506272: cmp       r8, r3
0x00506274: bne       #0x50629a
0x00506276: mov       r0, r5
0x00506278: movs      r1, #0x1d
0x0050627A: movs      r2, #1
0x0050627C: blx       #0x195aac
0x00506280: cmp       r0, #0
0x00506282: beq.w     #0x506660
0x00506286: bl        #0x44fc00
0x0050628A: cmp       r0, #1
0x0050628C: bne.w     #0x506660
0x00506290: mov       r0, r5
0x00506292: ldr       r1, [r6, #4]
0x00506294: blx       #0x198400 ; PLT -> _ZN14ScalarDaemonIf21onSystemEventReceivedER5EventP8ViewBase [GOT 0x013DF30C]
0x00506298: b         #0x506660
0x0050629A: ldr       r3, [pc, #0x26c]
0x0050629C: cmp       r8, r3
0x0050629E: beq.w     #0x506660
0x005062A2: cmp.w     r8, #3
0x005062A6: bne       #0x5062ba
0x005062A8: mov       r0, r6
0x005062AA: bl        #0x505f0c
0x005062AE: ldr       r1, [pc, #0x264]
0x005062B0: ldr       r0, [r6, #4]
0x005062B2: add       r1, pc
0x005062B4: blx       #0x190c40
0x005062B8: b         #0x506660
0x005062BA: cmp.w     r8, #7
0x005062BE: bne       #0x5062ce
0x005062C0: ldr       r0, [r6, #4]
0x005062C2: mov       r2, r4
0x005062C4: ldr       r1, [r6, #0xc]
0x005062C6: mov       r3, r4
0x005062C8: blx       #0x18f800
0x005062CC: b         #0x506660
0x005062CE: cmp.w     r8, #4
0x005062D2: bne       #0x5062ea
0x005062D4: ldr       r3, [pc, #0x240]
0x005062D6: movs      r0, #1
0x005062D8: movs      r1, #7
0x005062DA: mov       r2, r4
0x005062DC: add       r3, pc
0x005062DE: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x005062E2: str       r4, [sp]
0x005062E4: str       r4, [sp, #4]
0x005062E6: movs      r0, #5
0x005062E8: b         #0x506304
0x005062EA: cmp.w     r8, #5
0x005062EE: bne       #0x50630c
0x005062F0: ldr       r3, [pc, #0x228]
0x005062F2: movs      r0, #1
0x005062F4: movs      r1, #7
0x005062F6: mov       r2, r4
0x005062F8: add       r3, pc
0x005062FA: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x005062FE: movs      r0, #4
0x00506300: str       r4, [sp]
0x00506302: str       r4, [sp, #4]
0x00506304: mov       r1, r4
0x00506306: mov       r2, r4
0x00506308: mov       r3, r4
0x0050630A: b         #0x506454
0x0050630C: cmp.w     r8, #6
0x00506310: bne.w     #0x506484
0x00506314: movs      r2, #0x28
0x00506316: mov       r1, r4
0x00506318: add.w     r0, r7, #0x1b4
0x0050631C: blx       #0x19320c ; PLT -> memset [GOT 0x013DD9C4]
0x00506320: mov       r0, r5
0x00506322: blx       #0x18ff98
0x00506326: mov       r1, r4
0x00506328: mov       r5, r0
0x0050632A: bl        #0x44fc08
0x0050632E: movs      r1, #1
0x00506330: mov       r8, r0
0x00506332: mov       r0, r5
0x00506334: bl        #0x44fc08
0x00506338: movs      r1, #2
0x0050633A: mov       sb, r0
0x0050633C: mov       r0, r5
0x0050633E: bl        #0x465456
0x00506342: movs      r1, #3
0x00506344: mov       fp, r0
0x00506346: mov       r0, r5
0x00506348: bl        #0x465456
0x0050634C: movs      r1, #4
0x0050634E: mov       r4, r0
0x00506350: mov       r0, r5
0x00506352: bl        #0x465456
0x00506356: movs      r1, #5
0x00506358: mov       r6, r0
0x0050635A: mov       r0, r5
0x0050635C: bl        #0x44fc08
0x00506360: mov       sl, r0
0x00506362: cmp.w     r8, #0
0x00506366: beq       #0x506372
0x00506368: mov       r0, r8
0x0050636A: bl        #0x44fc00
0x0050636E: mov       r8, r0
0x00506370: b         #0x506376
0x00506372: mov.w     r8, #3
0x00506376: cmp.w     sb, #0
0x0050637A: beq       #0x506386
0x0050637C: mov       r0, sb
0x0050637E: bl        #0x44fc00
0x00506382: mov       sb, r0
0x00506384: b         #0x50638a
0x00506386: movw      sb, #0x404
0x0050638A: cmp.w     fp, #0
0x0050638E: beq       #0x50639a
0x00506390: mov       r0, fp
0x00506392: bl        #0x46544e
0x00506396: mov       r5, r0
0x00506398: b         #0x50639e
0x0050639A: ldr       r5, [pc, #0x184]
0x0050639C: add       r5, pc
0x0050639E: cbz       r4, #0x5063aa
0x005063A0: mov       r0, r4
0x005063A2: bl        #0x46544e
0x005063A6: mov       r4, r0
0x005063A8: b         #0x5063ae
0x005063AA: ldr       r4, [pc, #0x178]
0x005063AC: add       r4, pc
0x005063AE: cbz       r6, #0x5063ba
0x005063B0: mov       r0, r6
0x005063B2: bl        #0x46544e
0x005063B6: mov       r6, r0
0x005063B8: b         #0x5063be
0x005063BA: ldr       r6, [pc, #0x16c]
0x005063BC: add       r6, pc
0x005063BE: cmp.w     sl, #0
0x005063C2: beq       #0x50641e
0x005063C4: mov       r0, sl
0x005063C6: bl        #0x44fc00
0x005063CA: ldr       r3, [pc, #0x160]
0x005063CC: movs      r1, #7
0x005063CE: movs      r2, #0
0x005063D0: add       r3, pc
0x005063D2: str       r0, [sp]
0x005063D4: movs      r0, #1
0x005063D6: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x005063DA: mov       r0, sl
0x005063DC: bl        #0x44fc00
0x005063E0: add.w     r3, r7, #0x1e0
0x005063E4: cmp       r0, #0
0x005063E6: mov       r2, r0
0x005063E8: it        lt
0x005063EA: addlt.w   r2, r0, #0x1f
0x005063EE: asrs      r2, r2, #5
0x005063F0: add.w     r1, r3, r2, lsl #2
0x005063F4: ldr       r3, [pc, #0x114]
0x005063F6: and.w     r3, r0, r3
0x005063FA: cmp       r3, #0
0x005063FC: bge       #0x506406
0x005063FE: subs      r3, #1
0x00506400: orn       r3, r3, #0x1f
0x00506404: adds      r3, #1
0x00506406: movs      r0, #1
0x00506408: lsls.w    r3, r0, r3
0x0050640C: add.w     r0, r7, #0x1e0
0x00506410: add.w     r2, r0, r2, lsl #2
0x00506414: ldr       r2, [r2, #-0x2c]
0x00506418: orrs      r3, r2
0x0050641A: str       r3, [r1, #-0x2c]
0x0050641E: bl        #0x505718
0x00506422: cmp.w     r8, #0
0x00506426: beq       #0x50645a
0x00506428: cmp.w     r8, #2
0x0050642C: bne       #0x506444
0x0050642E: ldr       r0, [pc, #0x100]
0x00506430: add.w     r3, r7, #0x1b4
0x00506434: mov       r1, sb
0x00506436: str       r3, [sp, #4]
0x00506438: add       r0, pc
0x0050643A: mov       r2, r5
0x0050643C: mov       r3, r4
0x0050643E: str       r6, [sp]
0x00506440: bl        #0x5053be
0x00506444: add.w     r3, r7, #0x1b4
0x00506448: mov       r0, r8
0x0050644A: str       r3, [sp, #4]
0x0050644C: mov       r1, sb
0x0050644E: mov       r2, r5
0x00506450: mov       r3, r4
0x00506452: str       r6, [sp]
0x00506454: bl        #0x5056f4
0x00506458: b         #0x506660
0x0050645A: ldr       r3, [pc, #0xd8]
0x0050645C: movs      r0, #1
0x0050645E: movs      r1, #7
0x00506460: mov       r2, r8
0x00506462: add       r3, pc
0x00506464: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x00506468: add.w     r3, r7, #0x1b4
0x0050646C: mov       r0, r7
0x0050646E: str       r3, [sp, #4]
0x00506470: mov       r1, sb
0x00506472: mov       r2, r5
0x00506474: mov       r3, r4
0x00506476: str       r6, [sp]
0x00506478: bl        #0x5053be
0x0050647C: mov       r0, r7
0x0050647E: bl        #0x505438
0x00506482: b         #0x506660
0x00506484: cmp.w     r8, #0xc
0x00506488: bne       #0x506576
0x0050648A: ldr       r3, [pc, #0xac]
0x0050648C: movs      r1, #7
0x0050648E: movs      r0, #1
0x00506490: movs      r2, #0
0x00506492: add       r3, pc
0x00506494: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x00506498: mov       r0, r5
0x0050649A: blx       #0x18ff98
0x0050649E: movs      r1, #0
0x005064A0: bl        #0x465456
0x005064A4: cbz       r0, #0x5064ae
0x005064A6: bl        #0x46544e
0x005064AA: mov       r4, r0
0x005064AC: b         #0x5064b2
0x005064AE: ldr       r4, [pc, #0x8c]
0x005064B0: add       r4, pc
0x005064B2: mov       r0, r4
0x005064B4: blx       #0x1921f8 ; PLT -> strlen [GOT 0x013DD4D8]
0x005064B8: add.w     r1, r7, #0x1dc
0x005064BC: movs      r3, #1
0x005064BE: adds      r5, r0, #1
0x005064C0: ldr       r0, [pc, #0x4c]
0x005064C2: mov       r2, r5
0x005064C4: blx       #0x1973f8 ; PLT -> osal_valloc_msg_wait [GOT 0x013DEE14]
0x005064C8: mov       r6, r0
0x005064CA: cmp       r0, #0
0x005064CC: bne       #0x506564
0x005064CE: ldr.w     r0, [r7, #0x1dc]
0x005064D2: movs      r1, #0x83
0x005064D4: bl        #0x5053b4
0x005064D8: mov       r2, r5
0x005064DA: mov       r1, r4
0x005064DC: ldr.w     r0, [r7, #0x1dc]
0x005064E0: blx       #0x1964f8
0x005064E4: ldr       r0, [pc, #0x28]
0x005064E6: ldr.w     r1, [r7, #0x1dc]
0x005064EA: blx       #0x1992a8 ; PLT -> osal_snd_msg [GOT 0x013DF788]
0x005064EE: mov       r2, r0
0x005064F0: cbnz      r0, #0x506544
0x005064F2: ldr       r3, [pc, #0x4c]
0x005064F4: movs      r0, #1
0x005064F6: movs      r1, #7
0x005064F8: add       r3, pc
0x005064FA: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x005064FE: b         #0x506660
0x00506500: ands      r3, r1
0x00506502: asrs      r0, r0, #4
0x00506504: ands      r1, r0
0x00506506: asrs      r1, r0, #4
0x00506508: movs      r0, #1
0x0050650A: asrs      r1, r0, #4
0x0050650C: movs      r7, r3
0x0050650E: strh      r0, [r0]
0x00506510: lsls      r5, r1, #0x11
0x00506512: lsls      r0, r1, #2
0x00506514: ldrb      r2, [r1, #0x1a]
0x00506516: lsls      r5, r5, #2
0x00506518: cmp       r4, #0x60
0x0050651A: lsls      r2, r5, #2
0x0050651C: cmp       r4, #0x75
0x0050651E: lsls      r2, r5, #2
0x00506520: ldrb      r0, [r4, #0x16]
0x00506522: lsls      r5, r5, #2
0x00506524: ldrb      r0, [r2, #0x16]
0x00506526: lsls      r5, r5, #2
0x00506528: ldrb      r0, [r0, #0x16]
0x0050652A: lsls      r5, r5, #2
0x0050652C: cmp       r3, #0xca
0x0050652E: lsls      r2, r5, #2
0x00506530: lsrs      r0, r6, #0x1b
0x00506532: lsls      r7, r6, #3
0x00506534: cmp       r3, #0x5c
0x00506536: lsls      r2, r5, #2
0x00506538: cmp       r3, #0x4b
0x0050653A: lsls      r2, r5, #2
0x0050653C: push      {r1, r3, r4, r5, r6}
0x0050653E: lsls      r3, r7, #2
0x00506540: cmp       r3, #0x27
0x00506542: lsls      r2, r5, #2
0x00506544: movw      r3, #0x42b
0x00506548: str       r3, [sp]
0x0050654A: ldr       r3, [pc, #0x124]
0x0050654C: movs      r0, #1
0x0050654E: movs      r1, #7
0x00506550: mov       r2, r6
0x00506552: add       r3, pc
0x00506554: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x00506558: ldr.w     r1, [r7, #0x1dc]
0x0050655C: ldr       r0, [pc, #0x10c]
0x0050655E: blx       #0x198648 ; PLT -> osal_free_msg [GOT 0x013DF3BC]
0x00506562: b         #0x506660
0x00506564: movw      r3, #0x431
0x00506568: str       r3, [sp]
0x0050656A: ldr       r3, [pc, #0x108]
0x0050656C: movs      r0, #1
0x0050656E: movs      r1, #7
0x00506570: movs      r2, #0
0x00506572: add       r3, pc
0x00506574: b         #0x50664a
0x00506576: cmp.w     r8, #0xd
0x0050657A: bne       #0x506660
0x0050657C: ldr       r4, [pc, #0xf8]
0x0050657E: movs      r0, #1
0x00506580: ldr       r3, [pc, #0xf8]
0x00506582: movs      r1, #7
0x00506584: add       r4, pc
0x00506586: movs      r2, #0
0x00506588: add       r3, pc
0x0050658A: add.w     r5, r4, #0x184
0x0050658E: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x00506592: ldr       r3, [r4, #4]
0x00506594: movs      r0, #1
0x00506596: movs      r1, #7
0x00506598: movs      r2, #0
0x0050659A: str       r3, [sp]
0x0050659C: ldr       r3, [pc, #0xe0]
0x0050659E: add       r3, pc
0x005065A0: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x005065A4: add.w     r3, r4, #8
0x005065A8: str       r3, [sp]
0x005065AA: movs      r0, #1
0x005065AC: ldr       r3, [pc, #0xd4]
0x005065AE: movs      r1, #7
0x005065B0: movs      r2, #0
0x005065B2: add       r3, pc
0x005065B4: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x005065B8: add.w     r3, r4, #0x88
0x005065BC: str       r3, [sp]
0x005065BE: movs      r0, #1
0x005065C0: ldr       r3, [pc, #0xc4]
0x005065C2: movs      r1, #7
0x005065C4: movs      r2, #0
0x005065C6: add       r3, pc
0x005065C8: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x005065CC: add.w     r3, r4, #0x108
0x005065D0: str       r3, [sp]
0x005065D2: movs      r0, #1
0x005065D4: ldr       r3, [pc, #0xb4]
0x005065D6: movs      r1, #7
0x005065D8: movs      r2, #0
0x005065DA: add.w     r4, r4, #0x1ac
0x005065DE: add       r3, pc
0x005065E0: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x005065E4: ldr       r3, [pc, #0xa8]
0x005065E6: movs      r0, #1
0x005065E8: movs      r1, #7
0x005065EA: movs      r2, #0
0x005065EC: add       r3, pc
0x005065EE: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x005065F2: b         #0x506608
0x005065F4: ldr       r3, [r5, #4]!
0x005065F8: movs      r0, #1
0x005065FA: movs      r1, #7
0x005065FC: movs      r2, #0
0x005065FE: str       r3, [sp]
0x00506600: ldr       r3, [pc, #0x90]
0x00506602: add       r3, pc
0x00506604: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x00506608: cmp       r5, r4
0x0050660A: bne       #0x5065f4
0x0050660C: ldr       r3, [pc, #0x88]
0x0050660E: movs      r0, #1
0x00506610: movs      r1, #7
0x00506612: movs      r2, #0
0x00506614: add       r3, pc
0x00506616: movs      r4, #0
0x00506618: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x0050661C: ldr       r3, [pc, #0x7c]
0x0050661E: movs      r0, #1
0x00506620: movs      r1, #7
0x00506622: movs      r2, #0
0x00506624: add       r3, pc
0x00506626: ldr       r3, [r3, r4]
0x00506628: adds      r4, #4
0x0050662A: str       r3, [sp]
0x0050662C: ldr       r3, [pc, #0x70]
0x0050662E: add       r3, pc
0x00506630: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x00506634: cmp       r4, #0x28
0x00506636: bne       #0x50661c
0x00506638: ldr       r3, [pc, #0x68]
0x0050663A: movs      r0, #1
0x0050663C: movs      r1, #7
0x0050663E: movs      r2, #0
0x00506640: add       r3, pc
0x00506642: ldr       r3, [r3]
0x00506644: str       r3, [sp]
0x00506646: ldr       r3, [pc, #0x60]
0x00506648: add       r3, pc
0x0050664A: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x0050664E: b         #0x506660
0x00506650: mov       r0, r8
0x00506652: blx       #0x195400 ; PLT -> _Z13isEventNeededm [GOT 0x013DE434]
0x00506656: mov       r4, r0
0x00506658: cmp       r0, #0
0x0050665A: beq.w     #0x50626a
0x0050665E: b         #0x506290
0x00506660: add.w     r7, r7, #0x1e4
0x00506664: mov       sp, r7
0x00506666: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x0050666A: nop       
0x0050666C: lsls      r5, r1, #0x11
0x0050666E: lsls      r0, r1, #2
0x00506670: cmp       r2, #0xdd
0x00506672: lsls      r2, r5, #2
0x00506674: cmp       r2, #0xe7
0x00506676: lsls      r2, r5, #2
0x00506678: lsrs      r4, r4, #0x16
0x0050667A: lsls      r7, r6, #3
0x0050667C: cmp       r2, #0xfe
0x0050667E: lsls      r2, r5, #2
0x00506680: cmp       r3, #8
0x00506682: lsls      r2, r5, #2
0x00506684: cmp       r3, #0x15
0x00506686: lsls      r2, r5, #2
0x00506688: cmp       r3, #0x22
0x0050668A: lsls      r2, r5, #2
0x0050668C: cmp       r3, #0x2b
0x0050668E: lsls      r2, r5, #2
0x00506690: cmp       r3, #0x3e
0x00506692: lsls      r2, r5, #2
0x00506694: cmp       r3, #0x44
0x00506696: lsls      r2, r5, #2
0x00506698: cmp       r3, #0x53
0x0050669A: lsls      r2, r5, #2
0x0050669C: lsrs      r0, r2, #0x1c
0x0050669E: lsls      r7, r6, #3
0x005066A0: cmp       r3, #0x18
0x005066A2: lsls      r2, r5, #2
0x005066A4: lsrs      r4, r3, #0x1c
0x005066A6: lsls      r7, r6, #3
0x005066A8: cmp       r3, #0x3b
0x005066AA: lsls      r2, r5, #2
~~~

### Disassembly: _ZN10ScalarView11SpecialOpenEP8ViewBaseiPKcS3_S3_b

~~~asm
0x00505A84: push      {r4, r7, lr}
0x00505A86: add       r7, sp, #0
0x00505A88: ldrb      r0, [r7, #0x10]
0x00505A8A: ldr       r4, [r7, #0xc]
0x00505A8C: str       r0, [r7, #0xc]
0x00505A8E: mov       r0, r1
0x00505A90: mov       r1, r2
0x00505A92: mov       r2, r3
0x00505A94: mov       r3, r4
0x00505A96: pop.w     {r4, r7, lr}
0x00505A9A: b.w       #0x191760
~~~

### Disassembly: _ZN10ScalarView6CreateEP8ViewBaseiPKcPKti

~~~asm
0x00505EA0: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x00505EA4: mov       sb, r3
0x00505EA6: sub       sp, #0xc
0x00505EA8: ldr       r3, [pc, #0x54]
0x00505EAA: mov       r6, r0
0x00505EAC: add       r3, pc
0x00505EAE: ldr       r3, [r3]
0x00505EB0: add       r7, sp, #8
0x00505EB2: mov       r5, r1
0x00505EB4: mov       r8, r2
0x00505EB6: cbnz      r3, #0x505edc
0x00505EB8: movs      r0, #0x10
0x00505EBA: blx       #0x190454
0x00505EBE: ldr       r3, [r7, #0x20]
0x00505EC0: mov       r1, r6
0x00505EC2: mov       r2, r5
0x00505EC4: str.w     sb, [sp]
0x00505EC8: str       r3, [sp, #4]
0x00505ECA: mov       r3, r8
0x00505ECC: mov       r4, r0
0x00505ECE: bl        #0x505bd0
0x00505ED2: ldr       r3, [pc, #0x30]
0x00505ED4: mov       r0, r4
0x00505ED6: add       r3, pc
0x00505ED8: str       r4, [r3]
0x00505EDA: b         #0x505eec
0x00505EDC: ldr       r3, [pc, #0x28]
0x00505EDE: movs      r0, #1
0x00505EE0: movs      r1, #7
0x00505EE2: movs      r2, #0
0x00505EE4: add       r3, pc
0x00505EE6: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x00505EEA: movs      r0, #0
0x00505EEC: add.w     r7, r7, #4
0x00505EF0: mov       sp, r7
0x00505EF2: pop.w     {r4, r5, r6, r7, r8, sb, pc}
0x00505EF6: mov       r0, r4
0x00505EF8: blx       #0x192040 ; PLT -> _ZdlPv [GOT 0x013DD450]
0x00505EFC: blx       #0x191ed8 ; PLT -> __cxa_end_cleanup [GOT 0x013DD3E4]
0x00505F00: asrs      r4, r5, #0x11
0x00505F02: lsls      r7, r6, #3
0x00505F04: asrs      r2, r0, #0x11
0x00505F06: lsls      r7, r6, #3
0x00505F08: adds      r0, #0x2b
0x00505F0A: lsls      r2, r5, #2
~~~

## libScalarDaemon.so (libScalarDaemon)

### Post-event setter PLT entries

- PLT 0x000CB4CC -> _ZN12SCALARDAEMON23SystemEventIssuerCommon16setPostEventFuncEPFvP5EventE | GOT 0x001C51F0
- PLT 0x000D1098 -> _ZN12SCALARDAEMON12ScalarDaemon16setPostEventFuncEPFvP5EventE | GOT 0x001C6FA8

### Data objects around focus registration metadata

- _ZN12SCALARDAEMON25AudioEventLowCutEventListE | 0x001D1F28 | size 8 | .data
- _ZN12SCALARDAEMON34CameraEventAutoCameraGainParamListE | 0x001D1F30 | size 8 | .data
- _ZN12SCALARDAEMON32CameraEventAutoApscModeEventListE | 0x001D1F38 | size 8 | .data
- _ZN12SCALARDAEMON32CameraEventZoomPositionEventListE | 0x001D1F40 | size 24 | .data
- _ZN12SCALARDAEMON35CameraEventSteadyShotMovieParamListE | 0x001D1F58 | size 8 | .data
- _ZN12SCALARDAEMON34CameraEventLongExposureNRParamListE | 0x001D1F60 | size 8 | .data
- _ZN12SCALARDAEMON32CameraEventAutoApscModeParamListE | 0x001D1F68 | size 8 | .data
- _ZN12SCALARDAEMON37CameraEventMaxDigitalZoomMagEventListE | 0x001D1F70 | size 8 | .data
- _ZN12SCALARDAEMON39CameraEventProperExposureLevelEventListE | 0x001D1F78 | size 8 | .data
- _ZN12SCALARDAEMON34CameraEventPrvwMagChangedEventListE | 0x001D1F80 | size 12 | .data
- _ZN12SCALARDAEMON33CameraEventMeteringRangeParamListE | 0x001D1F8C | size 8 | .data
- _ZN12SCALARDAEMON32CameraEventAutoEmissionEventListE | 0x001D1F94 | size 8 | .data
- _ZN12SCALARDAEMON31CameraEventFlashChargeParamListE | 0x001D1F9C | size 8 | .data
- _ZN12SCALARDAEMON29CameraEventFocusModeEventListE | 0x001D1FA4 | size 8 | .data
- _ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE | 0x001D1FAC | size 8 | .data
- _ZN12SCALARDAEMON35CameraEventPreviewDetectedEventListE | 0x001D1FB4 | size 8 | .data
- _ZN12SCALARDAEMON29CameraEventDriveModeParamListE | 0x001D1FBC | size 8 | .data
- _ZN12SCALARDAEMON29CameraEventFlashTypeParamListE | 0x001D1FC4 | size 8 | .data
- _ZN12SCALARDAEMON34CameraEventAutoReviewInfoEventListE | 0x001D1FCC | size 12 | .data
- _ZN12SCALARDAEMON39CameraEventRedEyeReductionModeParamListE | 0x001D1FD8 | size 8 | .data
- _ZN12SCALARDAEMON30CameraEventCameraGainParamListE | 0x001D1FE0 | size 8 | .data
- _ZN12SCALARDAEMON32CameraEventAutoEmissionParamListE | 0x001D1FE8 | size 8 | .data
- _ZN12SCALARDAEMON34CameraEventAutoCameraGainEventListE | 0x001D1FF0 | size 8 | .data
- _ZN12SCALARDAEMON30CameraEventColorSpaceParamListE | 0x001D1FF8 | size 8 | .data
- _ZN12SCALARDAEMON29CameraEventPowerZoomParamListE | 0x001D2000 | size 8 | .data
- _ZN12SCALARDAEMON29CameraEventFocusDoneEventListE | 0x001D2008 | size 12 | .data
- _ZN12SCALARDAEMON34CameraEventIsoSensitivityEventListE | 0x001D2014 | size 8 | .data
- _ZN12SCALARDAEMON40CameraEventDirectShutterStoppedEventListE | 0x001D201C | size 8 | .data
- _ZN12SCALARDAEMON38CameraEventAutoISOSensitivityParamListE | 0x001D2024 | size 8 | .data
- _ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE | 0x001D202C | size 44 | .data
- _ZN12SCALARDAEMON30CameraEventCinemaToneParamListE | 0x001D2058 | size 8 | .data
- _ZN12SCALARDAEMON29CameraEventFlashModeParamListE | 0x001D2060 | size 16 | .data
- _ZN12SCALARDAEMON32CameraEventPreviewStartEventListE | 0x001D2070 | size 12 | .data
- _ZN12SCALARDAEMON29CameraEventSceneModeParamListE | 0x001D207C | size 8 | .data
- _ZN12SCALARDAEMON34CameraEventSoftSkinEffectParamListE | 0x001D2084 | size 8 | .data
- _ZN12SCALARDAEMON31CameraEventPrvwMagInfoEventListE | 0x001D208C | size 8 | .data
- _ZN12SCALARDAEMON34CameraEventIsoSensitivityParamListE | 0x001D2094 | size 8 | .data
- _ZN12SCALARDAEMON32CameraEventProgramShiftEventListE | 0x001D209C | size 12 | .data
- _ZN12SCALARDAEMON35CameraEventCustomWbCaptureEventListE | 0x001D20A8 | size 8 | .data
- _ZN12SCALARDAEMON31CameraEventFocalLengthEventListE | 0x001D20B0 | size 12 | .data
- _ZN12SCALARDAEMON29CameraEventEquipmentEventListE | 0x001D20BC | size 8 | .data
- _ZN12SCALARDAEMON32CameraEventShutterSpeedEventListE | 0x001D20C4 | size 12 | .data
- _ZN12SCALARDAEMON27CameraEventAeRangeEventListE | 0x001D20D0 | size 12 | .data
- _ZN12SCALARDAEMON28CameraEventApertureEventListE | 0x001D20DC | size 12 | .data
- _ZN12SCALARDAEMON27CameraEventShutterEventListE | 0x001D20E8 | size 12 | .data
- _ZN12SCALARDAEMON31CameraEventFlashChargeEventListE | 0x001D20F4 | size 8 | .data
- _ZN12SCALARDAEMON25CameraEventFocusParamListE | 0x001D20FC | size 12 | .data
- _ZN12SCALARDAEMON32CameraEventEvDifferenceEventListE | 0x001D2108 | size 12 | .data
- _ZN12SCALARDAEMON29CameraEventSelfTimerParamListE | 0x001D2114 | size 8 | .data
- _ZN12SCALARDAEMON37CameraEventFaceDetectionModeParamListE | 0x001D211C | size 8 | .data
- _ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE | 0x001D2124 | size 12 | .data
- _ZN12SCALARDAEMON26CameraEventAeLockParamListE | 0x001D2130 | size 8 | .data
- _ZN12SCALARDAEMON29CameraEventEquipmentParamListE | 0x001D2138 | size 36 | .data
- _ZN12SCALARDAEMON33CameraEventAutoSceneModeEventListE | 0x001D215C | size 8 | .data
- _ZN12SCALARDAEMON35CameraEventCompressedImageEventListE | 0x001D2164 | size 8 | .data
- _ZN12SCALARDAEMON29CameraEventPowerZoomEventListE | 0x001D216C | size 8 | .data
- _ZN12SCALARDAEMON32CameraEventMeteringModeParamListE | 0x001D2174 | size 8 | .data
- _ZN12SCALARDAEMON35CameraEventAutoReviewStartParamListE | 0x001D217C | size 8 | .data
- _ZN12SCALARDAEMON32CameraEventFaceDetectedEventListE | 0x001D2184 | size 8 | .data
- _ZN12SCALARDAEMON35CameraEventSteadyShotStillParamListE | 0x001D218C | size 8 | .data
- _ZN12SCALARDAEMON38CameraEventAutoISOSensitivityEventListE | 0x001D2194 | size 8 | .data
- _ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE | 0x001D219C | size 12 | .data
- _ZN12SCALARDAEMON33CameraEventAutoSceneModeParamListE | 0x001D21A8 | size 8 | .data
- _ZN12SCALARDAEMON33CameraEventMeteringRangeEventListE | 0x001D21B0 | size 8 | .data
- _ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE | 0x001D21B8 | size 12 | .data
- _ZN12SCALARDAEMON34CameraEventRecordingMediaEventListE | 0x001D21C4 | size 8 | .data
- _ZN12SCALARDAEMON30CameraEventFocusStartParamListE | 0x001D21CC | size 12 | .data
- _ZN12SCALARDAEMON33CameraEventTouchFlexSpotEventListE | 0x001D21D8 | size 12 | .data
- _ZN12SCALARDAEMON37CameraEventRemoteControlModeParamListE | 0x001D21E4 | size 8 | .data
- _ZN12SCALARDAEMON38CameraSequenceEventRawCaptureEventListE | 0x001D21EC | size 8 | .data
- _ZN12SCALARDAEMON43CameraSequenceEventPreviewSaNotifyEventListE | 0x001D21F4 | size 8 | .data
- _ZN12SCALARDAEMON40CameraSequenceEventPreviewErrorEventListE | 0x001D21FC | size 8 | .data
- _ZN12SCALARDAEMON22CautionUpdateEventListE | 0x001D2204 | size 8 | .data
- _ZN12SCALARDAEMON32CautionEventTemperatureEventListE | 0x001D220C | size 12 | .data
- _ZN12SCALARDAEMON21DisplayEventParamListE | 0x001D2218 | size 44 | .data
- _ZN12SCALARDAEMON25DisplayOSDStatusParamListE | 0x001D2244 | size 8 | .data
- _ZN12SCALARDAEMON17GridLineEventListE | 0x001D225C | size 20 | .data
- _ZN12SCALARDAEMON21g_sdComEventGroupListE | 0x001D2270 | size 24 | .data
- _ZN12SCALARDAEMON16g_sdComEventListE | 0x001D25C8 | size 1512 | .data

### Focus and callback relocations

- .rel.dyn 0x001D2274 ->  (type 23) | contains: _ZN12SCALARDAEMON21g_sdComEventGroupListE
- .rel.dyn 0x001D227C ->  (type 23) | contains: _ZN12SCALARDAEMON21g_sdComEventGroupListE
- .rel.dyn 0x001D2288 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D22A8 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D22C8 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D22E8 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2308 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2328 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2348 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2368 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2388 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D23A8 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D23C8 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D23E8 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2408 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2428 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2448 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2468 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2488 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D24A8 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D24C8 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D24E8 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2508 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2528 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2548 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2588 ->  (type 23) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001BFCCC -> _ZTIN12SCALARDAEMON22SDComEventGroupElementE (type 2) | contains: _ZTVN12SCALARDAEMON22SDComEventGroupElementE
- .rel.dyn 0x001BFCE8 -> _ZTIN12SCALARDAEMON22SDComEventGroupElementE (type 2) | contains: _ZTVN12SCALARDAEMON22SDComEventGroupElementE
- .rel.dyn 0x001BFCD0 -> _ZN12SCALARDAEMON22SDComEventGroupElementD1Ev (type 2) | contains: _ZTVN12SCALARDAEMON22SDComEventGroupElementE
- .rel.dyn 0x001BFCD4 -> _ZN12SCALARDAEMON22SDComEventGroupElementD0Ev (type 2) | contains: _ZTVN12SCALARDAEMON22SDComEventGroupElementE
- .rel.dyn 0x001BFCD8 -> _ZN12SCALARDAEMON22SDComEventGroupElement11notifyEventENS_11SD_EVENT_IDEPK9ParamList (type 2) | contains: _ZTVN12SCALARDAEMON22SDComEventGroupElementE
- .rel.dyn 0x001BFCDC -> _ZN12SCALARDAEMON22SDComEventGroupElement6notifyEPNS_14ParameterEntryE (type 2) | contains: _ZTVN12SCALARDAEMON22SDComEventGroupElementE
- .rel.dyn 0x001BFCE0 -> _ZN12SCALARDAEMON22SDComEventGroupElement11notifyEventENS_11SD_EVENT_IDEjPK9ParamList (type 2) | contains: _ZTVN12SCALARDAEMON22SDComEventGroupElementE
- .rel.dyn 0x001BFCEC -> _ZThn4_N12SCALARDAEMON22SDComEventGroupElementD1Ev (type 2) | contains: _ZTVN12SCALARDAEMON22SDComEventGroupElementE
- .rel.dyn 0x001BFCF0 -> _ZThn4_N12SCALARDAEMON22SDComEventGroupElementD0Ev (type 2) | contains: _ZTVN12SCALARDAEMON22SDComEventGroupElementE
- .rel.dyn 0x001BFCF4 -> _ZThn4_N12SCALARDAEMON22SDComEventGroupElement6notifyEPNS_14ParameterEntryE (type 2) | contains: _ZTVN12SCALARDAEMON22SDComEventGroupElementE
- .rel.dyn 0x001BFCFC -> _ZTSN12SCALARDAEMON22SDComEventGroupElementE (type 2) | contains: _ZTIN12SCALARDAEMON22SDComEventGroupElementE
- .rel.dyn 0x001BFD00 -> _ZTIN12SCALARDAEMON10SDComEventE (type 2) | contains: _ZTIN12SCALARDAEMON22SDComEventGroupElementE
- .rel.dyn 0x001BFD0C -> _ZTIN12SCALARDAEMON10SDComEventE (type 2) | contains: _ZTVN12SCALARDAEMON10SDComEventE
- .rel.dyn 0x001BFD28 -> _ZTIN12SCALARDAEMON10SDComEventE (type 2) | contains: _ZTVN12SCALARDAEMON10SDComEventE
- .rel.dyn 0x001BFD10 -> _ZN12SCALARDAEMON10SDComEventD1Ev (type 2) | contains: _ZTVN12SCALARDAEMON10SDComEventE
- .rel.dyn 0x001BFD14 -> _ZN12SCALARDAEMON10SDComEventD0Ev (type 2) | contains: _ZTVN12SCALARDAEMON10SDComEventE
- .rel.dyn 0x001BFD18 -> _ZN12SCALARDAEMON10SDComEvent11notifyEventENS_11SD_EVENT_IDEPK9ParamList (type 2) | contains: _ZTVN12SCALARDAEMON10SDComEventE
- .rel.dyn 0x001BFD1C -> _ZN12SCALARDAEMON10SDComEvent6notifyEPNS_14ParameterEntryE (type 2) | contains: _ZTVN12SCALARDAEMON10SDComEventE
- .rel.dyn 0x001BFD20 -> _ZN12SCALARDAEMON10SDComEvent11notifyEventENS_11SD_EVENT_IDEjPK9ParamList (type 2) | contains: _ZTVN12SCALARDAEMON10SDComEventE
- .rel.dyn 0x001BFD2C -> _ZThn4_N12SCALARDAEMON10SDComEventD1Ev (type 2) | contains: _ZTVN12SCALARDAEMON10SDComEventE
- .rel.dyn 0x001BFD30 -> _ZThn4_N12SCALARDAEMON10SDComEventD0Ev (type 2) | contains: _ZTVN12SCALARDAEMON10SDComEventE
- .rel.dyn 0x001BFD34 -> _ZThn4_N12SCALARDAEMON10SDComEvent6notifyEPNS_14ParameterEntryE (type 2) | contains: _ZTVN12SCALARDAEMON10SDComEventE
- .rel.dyn 0x001BFD3C -> _ZTSN12SCALARDAEMON10SDComEventE (type 2) | contains: _ZTIN12SCALARDAEMON10SDComEventE
- .rel.dyn 0x001C8078 -> _ZTVN12SCALARDAEMON22SDComEventGroupElementE (type 21) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.dyn 0x001C80C8 -> _ZTVN12SCALARDAEMON10SDComEventE (type 21) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.dyn 0x001D2290 -> _ZN12SCALARDAEMON34CameraEventFaceDetectionModeInitCbEv (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D229C -> _ZN12SCALARDAEMON37CameraEventFaceDetectionModeParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D22A0 -> _ZN12SCALARDAEMON35CameraEventFaceDetectionModeParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D22B0 -> _ZN12SCALARDAEMON26CameraEventFocusModeInitCbEv (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D22B4 -> _ZN12SCALARDAEMON29CameraEventFocusModeEventListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D22B8 -> _ZN12SCALARDAEMON27CameraEventFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D22D0 -> _ZN12SCALARDAEMON30CameraEventAutoFocusModeInitCbEv (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D22D4 -> _ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D22D8 -> _ZN12SCALARDAEMON31CameraEventAutoFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D22FC -> _ZN12SCALARDAEMON29CameraEventFlashTypeParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2300 -> _ZN12SCALARDAEMON27CameraEventFlashTypeParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D231C -> _ZN12SCALARDAEMON26CameraEventAeLockParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2320 -> _ZN12SCALARDAEMON24CameraEventAeLockParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D233C -> _ZN12SCALARDAEMON32CameraEventMeteringModeParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2340 -> _ZN12SCALARDAEMON30CameraEventMeteringModeParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2354 -> _ZN12SCALARDAEMON34CameraEventIsoSensitivityEventListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2358 -> _ZN12SCALARDAEMON32CameraEventIsoSensitivityEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D235C -> _ZN12SCALARDAEMON34CameraEventIsoSensitivityParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2360 -> _ZN12SCALARDAEMON32CameraEventIsoSensitivityParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D237C -> _ZN12SCALARDAEMON29CameraEventSceneModeParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2380 -> _ZN12SCALARDAEMON27CameraEventSceneModeParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D239C -> _ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D23A0 -> _ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D23B0 -> _ZN12SCALARDAEMON26CameraEventFlashModeInitCbEv (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D23BC -> _ZN12SCALARDAEMON29CameraEventFlashModeParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D23C0 -> _ZN12SCALARDAEMON27CameraEventFlashModeParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D23D0 -> _ZN12SCALARDAEMON26CameraEventDriveModeInitCbEv (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D23DC -> _ZN12SCALARDAEMON29CameraEventDriveModeParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D23E0 -> _ZN12SCALARDAEMON27CameraEventDriveModeParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D23F0 -> _ZN12SCALARDAEMON34CameraEventRemoteControlModeInitCbEv (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D23FC -> _ZN12SCALARDAEMON37CameraEventRemoteControlModeParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2400 -> _ZN12SCALARDAEMON35CameraEventRemoteControlModeParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2410 -> _ZN12SCALARDAEMON26CameraEventSelfTimerInitCbEv (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D241C -> _ZN12SCALARDAEMON29CameraEventSelfTimerParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2420 -> _ZN12SCALARDAEMON27CameraEventSelfTimerParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2430 -> _ZN12SCALARDAEMON36CameraEventRedEyeReductionModeInitCbEv (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D243C -> _ZN12SCALARDAEMON39CameraEventRedEyeReductionModeParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2440 -> _ZN12SCALARDAEMON37CameraEventRedEyeReductionModeParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2450 -> _ZN12SCALARDAEMON34CameraEventMaxDigitalZoomMagInitCbEv (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2454 -> _ZN12SCALARDAEMON37CameraEventMaxDigitalZoomMagEventListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2458 -> _ZN12SCALARDAEMON35CameraEventMaxDigitalZoomMagEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2470 -> _ZN12SCALARDAEMON30CameraEventTouchFlexSpotInitCbEv (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2474 -> _ZN12SCALARDAEMON33CameraEventTouchFlexSpotEventListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2478 -> _ZN12SCALARDAEMON31CameraEventTouchFlexSpotEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D249C -> _ZN12SCALARDAEMON34CameraEventSoftSkinEffectParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D24A0 -> _ZN12SCALARDAEMON32CameraEventSoftSkinEffectParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D24BC -> _ZN12SCALARDAEMON30CameraEventColorSpaceParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D24C0 -> _ZN12SCALARDAEMON28CameraEventColorSpaceParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D24DC -> _ZN12SCALARDAEMON30CameraEventCameraGainParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D24E0 -> _ZN12SCALARDAEMON28CameraEventCameraGainParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D24FC -> _ZN12SCALARDAEMON35CameraEventSteadyShotMovieParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2500 -> _ZN12SCALARDAEMON33CameraEventSteadyShotMovieParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D251C -> _ZN12SCALARDAEMON30CameraEventCinemaToneParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2520 -> _ZN12SCALARDAEMON28CameraEventCinemaToneParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D253C -> _ZN12SCALARDAEMON34CameraEventLongExposureNRParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2540 -> _ZN12SCALARDAEMON32CameraEventLongExposureNRParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D255C -> _ZN12SCALARDAEMON35CameraEventSteadyShotStillParamListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2560 -> _ZN12SCALARDAEMON33CameraEventSteadyShotStillParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2590 -> _ZN12SCALARDAEMON22AudioEventLowCutInitCbEv (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2594 -> _ZN12SCALARDAEMON25AudioEventLowCutEventListE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2598 -> _ZN12SCALARDAEMON23AudioEventLowCutEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2) | unowned relocation; previous=_ZN12SCALARDAEMON21g_sdComEventGroupListE@0x001D2270; next=_ZN12SCALARDAEMON16g_sdComEventListE@0x001D25C8
- .rel.dyn 0x001D2610 -> _ZN12SCALARDAEMON25CameraEventFocusParamListE (type 2) | contains: _ZN12SCALARDAEMON16g_sdComEventListE
- .rel.dyn 0x001D2614 -> _ZN12SCALARDAEMON23CameraEventFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | contains: _ZN12SCALARDAEMON16g_sdComEventListE
- .rel.dyn 0x001D270C -> _ZN12SCALARDAEMON30CameraEventFocusStartParamListE (type 2) | contains: _ZN12SCALARDAEMON16g_sdComEventListE
- .rel.dyn 0x001D2710 -> _ZN12SCALARDAEMON28CameraEventFocusStartParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | contains: _ZN12SCALARDAEMON16g_sdComEventListE
- .rel.dyn 0x001D2720 -> _ZN12SCALARDAEMON29CameraEventFocusDoneEventListE (type 2) | contains: _ZN12SCALARDAEMON16g_sdComEventListE
- .rel.dyn 0x001D2724 -> _ZN12SCALARDAEMON27CameraEventFocusDoneEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2) | contains: _ZN12SCALARDAEMON16g_sdComEventListE
- .rel.dyn 0x001D28FC -> _ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE (type 2) | contains: _ZN12SCALARDAEMON16g_sdComEventListE
- .rel.dyn 0x001D2900 -> _ZN12SCALARDAEMON32CameraEventAutoFocusLightEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2) | contains: _ZN12SCALARDAEMON16g_sdComEventListE
- .rel.dyn 0x001D2AA0 -> _ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE (type 2) | contains: _ZN12SCALARDAEMON16g_sdComEventListE
- .rel.dyn 0x001D2AA4 -> _ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2) | contains: _ZN12SCALARDAEMON16g_sdComEventListE
- .rel.dyn 0x001D2AA8 -> _ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE (type 2) | contains: _ZN12SCALARDAEMON16g_sdComEventListE
- .rel.dyn 0x001D2AAC -> _ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2) | contains: _ZN12SCALARDAEMON16g_sdComEventListE
- .rel.plt 0x001C47DC -> _ZN9__gnu_cxx13new_allocatorISt10_List_nodeIPN12SCALARDAEMON10SDComEventEEE8allocateEjPKv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4864 -> _ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE12_Vector_implC1Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C487C -> _ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EE7_M_initEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C48B4 -> _ZN12SCALARDAEMON15SDComEventGroup4lockEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C48B8 -> _ZNSt20_List_const_iteratorIPN12SCALARDAEMON15SDComEventGroupEEC1ERKSt14_List_iteratorIS2_E (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C48C0 -> _ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE13_M_insert_auxEN9__gnu_cxx17__normal_iteratorIPS2_S4_EERKS2_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4994 -> _ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE3endEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C499C -> _ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EED2Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C49C4 -> _ZN9__gnu_cxx13new_allocatorIPN12SCALARDAEMON22SDComEventGroupElementEE8allocateEjPKv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4A44 -> _ZN12SCALARDAEMON15SDComEventGroup19registerParameterIdEN15ScalarDaemonMsg12MSG_PARAM_IDE (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4A74 -> _ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE5eraseESt14_List_iteratorIS2_E (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4A9C -> _ZN12SCALARDAEMON15EventDispatcher16createSDComEventEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4AA8 -> _ZSt23__copy_move_backward_a2ILb0EPPN12SCALARDAEMON22SDComEventGroupElementES3_ET1_T0_S5_S4_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4AF8 -> _ZNSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEC1EPSt15_List_node_base (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4B40 -> _ZNKSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE5beginEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4B48 -> _ZNKSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEdeEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4C3C -> _ZNK9__gnu_cxx17__normal_iteratorIPPN12SCALARDAEMON22SDComEventGroupElementESt6vectorIS3_SaIS3_EEE4baseEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4C68 -> _ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE19_M_get_Tp_allocatorEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4C74 -> _ZN12SCALARDAEMON22SDComEventGroupElementC1EPNS_15SDComEventGroupEPKcRKNS_10SDComEvent17InstanceParameterE (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4CD4 -> _ZNKSt20_List_const_iteratorIPN12SCALARDAEMON15SDComEventGroupEEneERKS3_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4CE0 -> _ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EE8_M_clearEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4E24 -> _ZNK9__gnu_cxx17__normal_iteratorIPPN12SCALARDAEMON22SDComEventGroupElementESt6vectorIS3_SaIS3_EEEdeEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4E38 -> _ZN12SCALARDAEMON15EventDispatcher21createSDComEventGroupEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4EA0 -> _ZSt14__copy_move_a2ILb0EPPN12SCALARDAEMON22SDComEventGroupElementES3_ET1_T0_S5_S4_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4EC8 -> _ZNSt14_List_iteratorIPN12SCALARDAEMON15SDComEventGroupEEppEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4F28 -> _ZN9__gnu_cxx17__normal_iteratorIPPN12SCALARDAEMON22SDComEventGroupElementESt6vectorIS3_SaIS3_EEEC1ERKS4_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C4F2C -> _ZN12SCALARDAEMON15SDComEventGroup14clearParamListEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5030 -> _ZNK12SCALARDAEMON10SDComEvent9showStateEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5124 -> _ZNKSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE12_M_check_lenEjPKc (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C512C -> _ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EEC1Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C514C -> _ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE5eraseESt14_List_iteratorIS2_E (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C51F0 -> _ZN12SCALARDAEMON23SystemEventIssuerCommon16setPostEventFuncEPFvP5EventE (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5370 -> _ZN12SCALARDAEMON15SDComEventGroup9sendEventERKSt4listIP13SDComMsgParamSaIS3_EE (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C53AC -> _ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EE10_List_implC1Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C53C4 -> _ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE14_M_create_nodeERKS2_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C53C8 -> _ZNK12SCALARDAEMON15SDComEventGroup13getEventMsgIdEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C53E8 -> _ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE7_M_initEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C53FC -> _ZN9__gnu_cxx13new_allocatorIPN12SCALARDAEMON22SDComEventGroupElementEE10deallocateEPS3_j (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C542C -> _ZN12SCALARDAEMON15SDComEventGroupC1EN15ScalarDaemonMsg10MESSAGE_IDE (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5538 -> _ZN12SCALARDAEMON15SDComEventGroup13notifyUpdatedERKSt4listIP13SDComMsgParamSaIS3_EE (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C55A0 -> _ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE5beginEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C55CC -> _ZN9__gnu_cxx13new_allocatorISt10_List_nodeIPN12SCALARDAEMON10SDComEventEEE10deallocateEPS5_j (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5644 -> _ZNKSt14_List_iteratorIPN12SCALARDAEMON15SDComEventGroupEEdeEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5800 -> _ZSt13__copy_move_aILb0EPPN12SCALARDAEMON22SDComEventGroupElementES3_ET1_T0_S5_S4_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5834 -> _ZN12SCALARDAEMON10SDComEvent14registerClientEj (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5870 -> _ZN12SCALARDAEMON15SDComEventGroup6unlockEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5910 -> _ZNSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEppEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C595C -> _ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EE11_M_get_nodeEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5978 -> _ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE5beginEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C599C -> _ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE11_M_allocateEj (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C59CC -> _ZN12SCALARDAEMON15SDComEventGroupD1Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C59F0 -> _ZSt4copyIPPN12SCALARDAEMON22SDComEventGroupElementES3_ET0_T_S5_S4_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5A2C -> _ZN12SCALARDAEMON15SDComEventGroup13startGroupingEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5A5C -> _ZN12SCALARDAEMON15SDComEventGroup16unregisterClientEj (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5AFC -> _ZSt13copy_backwardIPPN12SCALARDAEMON22SDComEventGroupElementES3_ET0_T_S5_S4_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5B74 -> _ZNKSt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEdeEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5C54 -> _ZN12SCALARDAEMON10SDComEvent4lockEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5C78 -> _ZN12SCALARDAEMON10SDComEvent9sendEventEjRKSt4listIP13SDComMsgParamSaIS3_EE (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5CC8 -> _ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EED1Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5CFC -> _ZNSt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEC1Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5D9C -> _ZNKSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE4sizeEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5DA0 -> _ZN12SCALARDAEMON15EventDispatcher20initializeSDComEventEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5DF8 -> _ZN9__gnu_cxxmiIPPN12SCALARDAEMON22SDComEventGroupElementESt6vectorIS3_SaIS3_EEEENS_17__normal_iteratorIT_T0_E15difference_typeERKSB_SE_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5EAC -> _ZNSt20_List_const_iteratorIPN12SCALARDAEMON15SDComEventGroupEEppEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5F30 -> _ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EEC2Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5F84 -> _ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE8_M_eraseESt14_List_iteratorIS2_E (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5FBC -> _ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EEC2Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C5FF8 -> _ZNKSt14_List_iteratorIPN12SCALARDAEMON15SDComEventGroupEEneERKS3_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C601C -> _ZN9__gnu_cxx13new_allocatorIPN12SCALARDAEMON10SDComEventEE9constructEPS3_RKS3_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6030 -> _ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE11_M_get_nodeEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6064 -> _ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EEC2Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6148 -> _ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EEC1Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C61BC -> _ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE14_M_create_nodeERKS2_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C61E8 -> _ZNSt11__copy_moveILb0ELb1ESt26random_access_iterator_tagE8__copy_mIPN12SCALARDAEMON22SDComEventGroupElementEEEPT_PKS6_S9_S7_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6214 -> _ZSt18uninitialized_copyIPPN12SCALARDAEMON22SDComEventGroupElementES3_ET0_T_S5_S4_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6278 -> _ZN12SCALARDAEMON10SDComEvent10initializeEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C632C -> _ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EE11_M_put_nodeEPSt10_List_nodeIS2_E (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6348 -> _ZN12SCALARDAEMON15EventDispatcher21deleteSDComEventGroupEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C635C -> _ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C63D4 -> _ZN12SCALARDAEMON15SDComEventGroup10addElementEPNS_22SDComEventGroupElementE (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6428 -> _ZNKSt20_List_const_iteratorIPN12SCALARDAEMON15SDComEventGroupEEdeEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6478 -> _ZSt22__copy_move_backward_aILb0EPPN12SCALARDAEMON22SDComEventGroupElementES3_ET1_T0_S5_S4_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C64C4 -> _ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE8_M_eraseESt14_List_iteratorIS2_E (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C64D0 -> _ZSt22__uninitialized_move_aIPPN12SCALARDAEMON22SDComEventGroupElementES3_SaIS2_EET0_T_S6_S5_RT1_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C658C -> _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C65BC -> _ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EED1Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C65F4 -> _ZNSt20__uninitialized_copyILb1EE18uninitialized_copyIPPN12SCALARDAEMON22SDComEventGroupElementES5_EET0_T_S7_S6_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6770 -> _ZN12SCALARDAEMON10SDComEvent13freeParamListERSt4listIP13SDComMsgParamSaIS3_EE (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6868 -> _ZNKSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE4sizeEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C68F8 -> _ZN12SCALARDAEMON15EventDispatcher16deleteSDComEventEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C69BC -> _ZN12SCALARDAEMON10SDComEventC1ERKNS0_17InstanceParameterE (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C69C4 -> _ZN12SCALARDAEMON15SDComEventGroup5flushEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C69D4 -> _ZN9__gnu_cxx13new_allocatorISt10_List_nodeIPN12SCALARDAEMON15SDComEventGroupEEE10deallocateEPS5_j (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6A24 -> _ZNSt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEppEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6A48 -> _ZN12SCALARDAEMON15SDComEventGroup21unregisterParameterIdEN15ScalarDaemonMsg12MSG_PARAM_IDE (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6A50 -> _ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE10_List_implC1Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6A58 -> _ZN12SCALARDAEMON10SDComEvent5clearEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6A78 -> _ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE13_M_deallocateEPS2_j (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6AD4 -> _ZNSt20_List_const_iteratorIPN12SCALARDAEMON15SDComEventGroupEEC1Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6B18 -> _ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE8_M_clearEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6BE8 -> _ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE9push_backERKS2_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6C08 -> _ZN9__gnu_cxx13new_allocatorIPN12SCALARDAEMON15SDComEventGroupEE9constructEPS3_RKS3_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6D8C -> _ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE5beginEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6EAC -> _ZN12SCALARDAEMON15SDComEventGroup14registerClientEj (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6EC0 -> _ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE9_M_insertESt14_List_iteratorIS2_ERKS2_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6F54 -> _ZN12SCALARDAEMON22SDComEventGroupElementD1Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6F84 -> _ZN12SCALARDAEMON11SystemModel19registerModelEventsEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6FA8 -> _ZN12SCALARDAEMON12ScalarDaemon16setPostEventFuncEPFvP5EventE (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C6FC0 -> _ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EEC1Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C7018 -> _ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EED1Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C7038 -> _ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EED2Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C7078 -> _ZSt8distanceISt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEENSt15iterator_traitsIT_E15difference_typeES6_S6_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C7120 -> _ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE9_M_insertESt14_List_iteratorIS2_ERKS2_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C7134 -> _ZNSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEC1Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C71C0 -> _ZN12SCALARDAEMON10SDComEventD2Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C71C8 -> _ZN9__gnu_cxx13new_allocatorIPN12SCALARDAEMON22SDComEventGroupElementEE9constructEPS3_RKS3_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C71FC -> _ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE11_M_put_nodeEPSt10_List_nodeIS2_E (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C7204 -> _ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE9push_backERKS2_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C7284 -> _ZN12SCALARDAEMON10SDComEvent16unregisterClientEj (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C7314 -> _ZNSt14_List_iteratorIPN12SCALARDAEMON15SDComEventGroupEEC1Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C7358 -> _ZNK12SCALARDAEMON15EventDispatcher19showSDComEventStateEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C73B8 -> _ZNKSt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEneERKS3_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C73D0 -> _ZNSt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEC1EPKSt15_List_node_base (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C74F4 -> _ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE3endEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C7514 -> _ZN12SCALARDAEMON10SDComEvent6unlockEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C7578 -> _ZN9__gnu_cxx13new_allocatorISt10_List_nodeIPN12SCALARDAEMON15SDComEventGroupEEE8allocateEjPKv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C75C0 -> _ZN12SCALARDAEMON10SDComEvent9sendEventERKSt4listIP13SDComMsgParamSaIS3_EE (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C7684 -> _ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEjPK9ParamList (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C76CC -> _ZSt10__distanceISt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEENSt15iterator_traitsIT_E15difference_typeES6_S6_St18input_iterator_tag (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C76E0 -> _ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE3endEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C772C -> _ZSt22__uninitialized_copy_aIPPN12SCALARDAEMON22SDComEventGroupElementES3_S2_ET0_T_S5_S4_RSaIT1_E (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C7744 -> _ZNKSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE3endEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C77C8 -> _ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE9push_backERKS2_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C782C -> _ZNSt14_List_iteratorIPN12SCALARDAEMON15SDComEventGroupEEC1EPSt15_List_node_base (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C7838 -> _ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EED2Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C7850 -> _ZN12SCALARDAEMON10SDComEventD1Ev (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C78A4 -> _ZNSt20__copy_move_backwardILb0ELb1ESt26random_access_iterator_tagE13__copy_move_bIPN12SCALARDAEMON22SDComEventGroupElementEEEPT_PKS6_S9_S7_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C797C -> _ZNK12SCALARDAEMON10SDComEvent13getEventMsgIdEv (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C79BC -> _ZNKSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEneERKS3_ (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464
- .rel.plt 0x001C7A50 -> _ZN12SCALARDAEMON10SDComEventC2ERKNS0_17InstanceParameterE (type 22) | unowned relocation; previous=_ZTIN12SCALARDAEMON34CommandProcessorAudioSetParameters13SyncProcessorE@0x001C4690; next=_ZN12SCALARDAEMON22g_backupParamEntryListE@0x001C8464

### Disassembly: _ZN12SCALARDAEMON10SDComEventC2ERKNS0_17InstanceParameterE

~~~asm
0x000F7A90: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000F7A94: mov       r4, r0
0x000F7A96: sub       sp, #0x1c
0x000F7A98: add.w     fp, r4, #4
0x000F7A9C: add       r7, sp, #8
0x000F7A9E: mov       r5, r1
0x000F7AA0: ldr       r6, [pc, #0x150]
0x000F7AA2: blx       #0xca4d8 ; PLT -> _ZN12SCALARDAEMON15SDEventObserverC2Ev [GOT 0x001C4CC4]
0x000F7AA6: mov       r0, fp
0x000F7AA8: blx       #0xcd724
0x000F7AAC: ldr       r3, [pc, #0x148]
0x000F7AAE: add       r6, pc
0x000F7AB0: add.w     sl, r4, #0x24
0x000F7AB4: add.w     sb, r4, #0x2c
0x000F7AB8: ldr       r3, [r6, r3]
0x000F7ABA: add.w     r2, r3, #8
0x000F7ABE: adds      r3, #0x24
0x000F7AC0: str       r3, [r4, #4]
0x000F7AC2: ldr       r3, [r5, #4]
0x000F7AC4: str       r2, [r4]
0x000F7AC6: str       r3, [r4, #8]
0x000F7AC8: ldr       r3, [r5, #0xc]
0x000F7ACA: str       r3, [r4, #0xc]
0x000F7ACC: ldr       r3, [r5, #0x14]
0x000F7ACE: str       r3, [r4, #0x10]
0x000F7AD0: ldr       r3, [r5]
0x000F7AD2: str       r3, [r4, #0x14]
0x000F7AD4: ldrb      r3, [r5, #0x18]
0x000F7AD6: strb      r3, [r4, #0x18]
0x000F7AD8: add.w     r3, r4, #0x1c
0x000F7ADC: mov       r0, r3
0x000F7ADE: str       r3, [r7, #4]
0x000F7AE0: blx       #0xcae30 ; PLT -> _ZNSt4listIjSaIjEEC1Ev [GOT 0x001C4FC8]
0x000F7AE4: mov       r0, sl
0x000F7AE6: blx       #0xcaf24 ; PLT -> _ZNSt4listIN12SCALARDAEMON11SD_EVENT_IDESaIS1_EEC1Ev [GOT 0x001C5018]
0x000F7AEA: mov       r0, sb
0x000F7AEC: blx       #0xd1538 ; PLT -> _ZNSt4listIN12SCALARDAEMON12PARAMETER_IDESaIS1_EEC1Ev [GOT 0x001C7128]
0x000F7AF0: add.w     r0, r4, #0x34
0x000F7AF4: movs      r1, #0
0x000F7AF6: blx       #0xc9960 ; PLT -> pthread_mutex_init [GOT 0x001C4904]
0x000F7AFA: mov       r0, r4
0x000F7AFC: blx       #0xce7f8 ; PLT -> _ZN12SCALARDAEMON10SDComEvent10initializeEv [GOT 0x001C6278]
0x000F7B00: blx       #0xd3224
0x000F7B04: mov       r8, r0
0x000F7B06: blx       #0xd0ec4 ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv [GOT 0x001C6F10]
0x000F7B0A: mov       r1, r0
0x000F7B0C: cbz       r0, #0xf7b16
0x000F7B0E: blx       #0xd1840 ; PLT -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv [GOT 0x001C7220]
0x000F7B12: mov       r6, r0
0x000F7B14: b         #0xf7b26
0x000F7B16: ldr       r3, [pc, #0xe4]
0x000F7B18: mov.w     r0, #0x154
0x000F7B1C: movs      r2, #1
0x000F7B1E: add       r3, pc
0x000F7B20: bl        #0xf6f3c
0x000F7B24: movs      r6, #0
0x000F7B26: mov       r0, r8
0x000F7B28: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000F7B2C: str       r0, [r7]
0x000F7B2E: cbz       r6, #0xf7b60
0x000F7B30: ldr       r3, [r5, #8]
0x000F7B32: cbz       r3, #0xf7b70
0x000F7B34: mov.w     r8, #0
0x000F7B38: b         #0xf7b52
0x000F7B3A: mov       r0, r6
0x000F7B3C: mov       r2, r4
0x000F7B3E: str       r1, [r7, #0xc]
0x000F7B40: blx       #0xcc368 ; PLT -> _ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001C56A8]
0x000F7B44: mov       r0, sl
0x000F7B46: add.w     r1, r7, #0xc
0x000F7B4A: blx       #0xcbad8 ; PLT -> _ZNSt4listIN12SCALARDAEMON11SD_EVENT_IDESaIS1_EE9push_backERKS1_ [GOT 0x001C53E4]
0x000F7B4E: add.w     r8, r8, #4
0x000F7B52: ldr       r3, [r5, #8]
0x000F7B54: ldr.w     r1, [r3, r8]
0x000F7B58: cmp.w     r1, #-1
0x000F7B5C: bne       #0xf7b3a
0x000F7B5E: b         #0xf7b70
0x000F7B60: ldr       r3, [pc, #0x9c]
0x000F7B62: mov.w     r0, #0x154
0x000F7B66: mov       r1, r6
0x000F7B68: movs      r2, #1
0x000F7B6A: add       r3, pc
0x000F7B6C: bl        #0xf6f3c
0x000F7B70: ldr       r3, [r5, #0x10]
0x000F7B72: cbz       r3, #0xf7bae
0x000F7B74: movs      r6, #0
0x000F7B76: b         #0xf7ba6
0x000F7B78: ldr       r0, [r7]
0x000F7B7A: str       r1, [r7, #8]
0x000F7B7C: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000F7B80: mov       r1, r0
0x000F7B82: cbz       r0, #0xf7b96
0x000F7B84: mov       r1, fp
0x000F7B86: blx       #0xca310 ; PLT -> _ZN12SCALARDAEMON14ParameterEntry16registerObserverEPNS_22ParameterEntryObserverE [GOT 0x001C4C30]
0x000F7B8A: mov       r0, sb
0x000F7B8C: add.w     r1, r7, #8
0x000F7B90: blx       #0xd2a40
0x000F7B94: b         #0xf7ba4
0x000F7B96: ldr       r3, [pc, #0x6c]
0x000F7B98: mov.w     r0, #0x154
0x000F7B9C: movs      r2, #1
0x000F7B9E: add       r3, pc
0x000F7BA0: bl        #0xf6f3c
0x000F7BA4: adds      r6, #4
0x000F7BA6: ldr       r3, [r5, #0x10]
0x000F7BA8: ldr       r1, [r3, r6]
0x000F7BAA: cmp       r1, #0
0x000F7BAC: bne       #0xf7b78
0x000F7BAE: ldr       r0, [r4, #0x14]
0x000F7BB0: blx       #0xca570 ; PLT -> _ZN12SCALARDAEMON9getStringEN15ScalarDaemonMsg10MESSAGE_IDE [GOT 0x001C4CF4]
0x000F7BB4: ldr       r3, [pc, #0x50]
0x000F7BB6: movs      r1, #0
0x000F7BB8: movs      r2, #3
0x000F7BBA: add       r3, pc
0x000F7BBC: str       r0, [sp]
0x000F7BBE: mov.w     r0, #0x154
0x000F7BC2: bl        #0xf6f3c
0x000F7BC6: mov       r0, r4
0x000F7BC8: add.w     r7, r7, #0x14
0x000F7BCC: mov       sp, r7
0x000F7BCE: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000F7BD2: mov       r0, sb
0x000F7BD4: blx       #0xcc1d8 ; PLT -> _ZNSt4listIN12SCALARDAEMON12PARAMETER_IDESaIS1_EED1Ev [GOT 0x001C5628]
0x000F7BD8: mov       r0, sl
0x000F7BDA: blx       #0xd17b8 ; PLT -> _ZNSt4listIN12SCALARDAEMON11SD_EVENT_IDESaIS1_EED1Ev [GOT 0x001C71F4]
0x000F7BDE: ldr       r0, [r7, #4]
0x000F7BE0: blx       #0xcccbc
0x000F7BE4: adds      r0, r4, #4
0x000F7BE6: blx       #0xcae24 ; PLT -> _ZN12SCALARDAEMON22ParameterEntryObserverD2Ev [GOT 0x001C4FC4]
0x000F7BEA: mov       r0, r4
0x000F7BEC: blx       #0xcc480 ; PLT -> _ZN12SCALARDAEMON15SDEventObserverD2Ev [GOT 0x001C5704]
0x000F7BF0: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000F7BF4: ldm       r5!, {r1, r3}
0x000F7BF6: movs      r4, r1
0x000F7BF8: subs      r1, #0xc
0x000F7BFA: movs      r0, r0
0x000F7BFC: add       r2, sp, #0x1c0
0x000F7BFE: movs      r6, r0
0x000F7C00: add       r2, sp, #0x18c
0x000F7C02: movs      r6, r0
0x000F7C04: add       r2, sp, #0x1b4
0x000F7C06: movs      r6, r0
0x000F7C08: add       r2, sp, #0x22c
0x000F7C0A: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON22SDComEventGroupElementC2EPNS_15SDComEventGroupEPKcRKNS_10SDComEvent17InstanceParameterE

~~~asm
0x000F5378: push.w    {r4, r5, r6, r7, r8, lr}
0x000F537C: sub       sp, #8
0x000F537E: mov       r6, r1
0x000F5380: add       r7, sp, #8
0x000F5382: mov       r1, r3
0x000F5384: ldr       r5, [pc, #0x44]
0x000F5386: mov       r4, r0
0x000F5388: mov       r8, r2
0x000F538A: blx       #0xd3198
0x000F538E: ldr       r3, [pc, #0x40]
0x000F5390: add       r5, pc
0x000F5392: mov.w     r0, #0x154
0x000F5396: movs      r1, #0
0x000F5398: ldr       r3, [r5, r3]
0x000F539A: str       r6, [r4, #0x4c]
0x000F539C: add.w     r2, r3, #8
0x000F53A0: adds      r3, #0x24
0x000F53A2: str       r3, [r4, #4]
0x000F53A4: ldr       r3, [pc, #0x2c]
0x000F53A6: str       r2, [r4]
0x000F53A8: movs      r2, #3
0x000F53AA: str.w     r8, [r4, #0x50]
0x000F53AE: add       r3, pc
0x000F53B0: str.w     r8, [sp]
0x000F53B4: bl        #0xf52bc
0x000F53B8: mov       r0, r4
0x000F53BA: mov       sp, r7
0x000F53BC: pop.w     {r4, r5, r6, r7, r8, pc}
0x000F53C0: mov       r0, r4
0x000F53C2: blx       #0xd1714 ; PLT -> _ZN12SCALARDAEMON10SDComEventD2Ev [GOT 0x001C71C0]
0x000F53C6: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000F53CA: nop       
0x000F53CC: bic       r0, r8, #0x8c0000
0x000F53D0: subs      r0, #0xbc
0x000F53D2: movs      r0, r0
0x000F53D4: stm       r0!, {r0, r1, r4}
0x000F53D6: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON11SystemModel19registerModelEventsEv

~~~asm
0x000EBF58: push      {r4, r5, r7, lr}
0x000EBF5A: sub       sp, #0x10
0x000EBF5C: add       r7, sp, #8
0x000EBF5E: mov       r4, r0
0x000EBF60: blx       #0xd0114 ; PLT -> _ZNK12SCALARDAEMON11SystemModel12getModelNameEv [GOT 0x001C6A9C]
0x000EBF64: ldr       r3, [pc, #0x90]
0x000EBF66: movs      r1, #0
0x000EBF68: movs      r2, #4
0x000EBF6A: add       r3, pc
0x000EBF6C: str       r0, [sp]
0x000EBF6E: mov       r5, r0
0x000EBF70: mov.w     r0, #0x154
0x000EBF74: bl        #0xebc6c
0x000EBF78: blx       #0xd3224
0x000EBF7C: blx       #0xd0ec4 ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv [GOT 0x001C6F10]
0x000EBF80: blx       #0xd1840 ; PLT -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv [GOT 0x001C7220]
0x000EBF84: mov       r1, r0
0x000EBF86: cbz       r0, #0xebf96
0x000EBF88: str       r4, [sp]
0x000EBF8A: mov       r1, r5
0x000EBF8C: ldr       r2, [r4, #8]
0x000EBF8E: ldr       r3, [r4, #0xc]
0x000EBF90: blx       #0xcf78c ; PLT -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001C6784]
0x000EBF94: b         #0xebfa4
0x000EBF96: ldr       r3, [pc, #0x64]
0x000EBF98: mov.w     r0, #0x154
0x000EBF9C: movs      r2, #1
0x000EBF9E: add       r3, pc
0x000EBFA0: bl        #0xebc6c
0x000EBFA4: adds      r0, r7, #4
0x000EBFA6: adds      r4, #0x10
0x000EBFA8: blx       #0xcf768 ; PLT -> _ZNSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEC1Ev [GOT 0x001C6778]
0x000EBFAC: mov       r0, r4
0x000EBFAE: blx       #0xca2e8 ; PLT -> _ZNSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE5beginEv [GOT 0x001C4C24]
0x000EBFB2: str       r0, [r7, #4]
0x000EBFB4: b         #0xebfc8
0x000EBFB6: adds      r0, r7, #4
0x000EBFB8: blx       #0xd1dec ; PLT -> _ZNKSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEptEv [GOT 0x001C73F8]
0x000EBFBC: ldr       r0, [r0, #4]
0x000EBFBE: blx       #0xcb8a8 ; PLT -> _ZN12SCALARDAEMON15SystemModelInfo13registerEventEv [GOT 0x001C5330]
0x000EBFC2: adds      r0, r7, #4
0x000EBFC4: blx       #0xcee80 ; PLT -> _ZNSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEppEv [GOT 0x001C6494]
0x000EBFC8: mov       r0, r4
0x000EBFCA: blx       #0xceb4c ; PLT -> _ZNSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE3endEv [GOT 0x001C638C]
0x000EBFCE: mov       r1, r7
0x000EBFD0: str       r0, [r7]
0x000EBFD2: adds      r0, r7, #4
0x000EBFD4: blx       #0xcfd60 ; PLT -> _ZNKSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEneERKS6_ [GOT 0x001C6968]
0x000EBFD8: mov       r1, r0
0x000EBFDA: cmp       r0, #0
0x000EBFDC: bne       #0xebfb6
0x000EBFDE: ldr       r3, [pc, #0x20]
0x000EBFE0: mov.w     r0, #0x154
0x000EBFE4: movs      r2, #3
0x000EBFE6: str       r5, [sp]
0x000EBFE8: add       r3, pc
0x000EBFEA: bl        #0xebc6c
0x000EBFEE: add.w     r7, r7, #8
0x000EBFF2: mov       sp, r7
0x000EBFF4: pop       {r4, r5, r7, pc}
0x000EBFF6: nop       
~~~

### Disassembly: _ZN14ScalarDaemonIf16setPostEventFuncEPFvP5EventE

~~~asm
0x000D3558: push      {r4, r5, r7, lr}
0x000D355A: add       r7, sp, #0
0x000D355C: mov       r4, r0
0x000D355E: blx       #0xcd32c
0x000D3562: cbz       r0, #0xd3572
0x000D3564: blx       #0xd3224
0x000D3568: mov       r1, r4
0x000D356A: pop.w     {r4, r5, r7, lr}
0x000D356E: b.w       #0xd1094
0x000D3572: pop       {r4, r5, r7, pc}
~~~

### Disassembly: _ZN12SCALARDAEMON30CameraEventAutoFocusModeInitCbEv

~~~asm
0x000EE350: ldr       r3, [pc, #0xc]
0x000EE352: mov.w     r2, #-1
0x000EE356: push      {r7, lr}
0x000EE358: add       r3, pc
0x000EE35A: add       r7, sp, #0
0x000EE35C: str       r2, [r3]
0x000EE35E: pop       {r7, pc}
0x000EE360: ldr       r7, [pc, #0xc0]
0x000EE362: movs      r6, r1
~~~

### Disassembly: _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv

~~~asm
0x000EA290: ldr       r3, [pc, #0xd8]
0x000EA292: movs      r1, #0
0x000EA294: push      {r4, r5, r7, lr}
0x000EA296: sub       sp, #0x10
0x000EA298: movs      r2, #4
0x000EA29A: add       r3, pc
0x000EA29C: mov       r5, r0
0x000EA29E: add       r7, sp, #8
0x000EA2A0: mov.w     r0, #0x154
0x000EA2A4: bl        #0xe9e04
0x000EA2A8: blx       #0xd3224
0x000EA2AC: blx       #0xd0ec4 ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv [GOT 0x001C6F10]
0x000EA2B0: mov       r1, r0
0x000EA2B2: cbz       r0, #0xea2be
0x000EA2B4: blx       #0xd1840 ; PLT -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv [GOT 0x001C7220]
0x000EA2B8: mov       r4, r0
0x000EA2BA: cbnz      r0, #0xea2ce
0x000EA2BC: b         #0xea302
0x000EA2BE: ldr       r3, [pc, #0xb0]
0x000EA2C0: mov.w     r0, #0x154
0x000EA2C4: movs      r2, #1
0x000EA2C6: add       r3, pc
0x000EA2C8: bl        #0xe9e04
0x000EA2CC: b         #0xea302
0x000EA2CE: movs      r2, #0x10
0x000EA2D0: movs      r3, #0
0x000EA2D2: ldr       r1, [pc, #0x8c]
0x000EA2D4: blx       #0xce7bc ; PLT -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001C6264]
0x000EA2D8: movs      r2, #0x11
0x000EA2DA: movs      r3, #0
0x000EA2DC: mov       r0, r4
0x000EA2DE: ldr       r1, [pc, #0x84]
0x000EA2E0: blx       #0xce7bc ; PLT -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001C6264]
0x000EA2E4: movs      r2, #0x1e
0x000EA2E6: movs      r3, #0
0x000EA2E8: mov       r0, r4
0x000EA2EA: ldr       r1, [pc, #0x7c]
0x000EA2EC: blx       #0xce7bc ; PLT -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001C6264]
0x000EA2F0: movs      r3, #0
0x000EA2F2: mov       r0, r4
0x000EA2F4: str       r3, [sp]
0x000EA2F6: ldr       r1, [pc, #0x70]
0x000EA2F8: movs      r2, #1
0x000EA2FA: adds      r3, #0x1f
0x000EA2FC: blx       #0xca8ac ; PLT -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001C4DFC]
0x000EA300: b         #0xea312
0x000EA302: ldr       r3, [pc, #0x70]
0x000EA304: mov.w     r0, #0x154
0x000EA308: movs      r1, #0
0x000EA30A: movs      r2, #1
0x000EA30C: add       r3, pc
0x000EA30E: bl        #0xe9e04
0x000EA312: adds      r0, r7, #4
0x000EA314: blx       #0xce6f4 ; PLT -> _ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev [GOT 0x001C6224]
0x000EA318: mov       r0, r5
0x000EA31A: blx       #0xcd230
0x000EA31E: str       r0, [r7, #4]
0x000EA320: b         #0xea334
0x000EA322: adds      r0, r7, #4
0x000EA324: blx       #0xccd2c
0x000EA328: ldr       r0, [r0, #4]
0x000EA32A: blx       #0xd1028 ; PLT -> _ZN12SCALARDAEMON11SystemModel19registerModelEventsEv [GOT 0x001C6F84]
0x000EA32E: adds      r0, r7, #4
0x000EA330: blx       #0xd2df8
0x000EA334: mov       r0, r5
0x000EA336: blx       #0xcb754 ; PLT -> _ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv [GOT 0x001C52C0]
0x000EA33A: mov       r1, r7
0x000EA33C: str       r0, [r7]
0x000EA33E: adds      r0, r7, #4
0x000EA340: blx       #0xd2088 ; PLT -> _ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_ [GOT 0x001C74D4]
0x000EA344: mov       r1, r0
0x000EA346: cmp       r0, #0
0x000EA348: bne       #0xea322
0x000EA34A: ldr       r3, [pc, #0x2c]
0x000EA34C: mov.w     r0, #0x154
0x000EA350: movs      r2, #3
0x000EA352: add       r3, pc
0x000EA354: bl        #0xe9e04
0x000EA358: add.w     r7, r7, #8
0x000EA35C: mov       sp, r7
0x000EA35E: pop       {r4, r5, r7, pc}
0x000EA360: movs      r0, #7
0x000EA362: asrs      r1, r0, #4
0x000EA364: ands      r3, r1
0x000EA366: asrs      r0, r0, #4
0x000EA368: ands      r1, r0
0x000EA36A: asrs      r1, r0, #4
0x000EA36C: stc       p0, c0, [r8, #-0x18]
0x000EA370: ldc       p0, c0, [lr, #-0x18]
0x000EA374: stc       p0, c0, [sb, #-0x18]!
0x000EA378: ldc       p0, c0, [r2, #-0x18]!
~~~

### Disassembly: _ZN12SCALARDAEMON15EventDispatcher20initializeSDComEventEv

~~~asm
0x000D603C: push      {r4, r5, r6, r7, lr}
0x000D603E: sub       sp, #0xc
0x000D6040: mov       r4, r0
0x000D6042: add       r7, sp, #0
0x000D6044: adds      r5, r4, #4
0x000D6046: blx       #0xd01a4 ; PLT -> _ZN12SCALARDAEMON15EventDispatcher4lockEv [GOT 0x001C6ACC]
0x000D604A: adds      r0, r7, #4
0x000D604C: blx       #0xd155c ; PLT -> _ZNSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEC1Ev [GOT 0x001C7134]
0x000D6050: mov       r0, r5
0x000D6052: blx       #0xccc1c
0x000D6056: str       r0, [r7, #4]
0x000D6058: b         #0xd606c
0x000D605A: adds      r0, r7, #4
0x000D605C: blx       #0xca048 ; PLT -> _ZNKSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEdeEv [GOT 0x001C4B48]
0x000D6060: ldr       r0, [r0]
0x000D6062: blx       #0xce7f8 ; PLT -> _ZN12SCALARDAEMON10SDComEvent10initializeEv [GOT 0x001C6278]
0x000D6066: adds      r0, r7, #4
0x000D6068: blx       #0xccad8
0x000D606C: mov       r0, r5
0x000D606E: blx       #0xc9b14 ; PLT -> _ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE3endEv [GOT 0x001C4994]
0x000D6072: mov       r1, r7
0x000D6074: str       r0, [r7]
0x000D6076: adds      r0, r7, #4
0x000D6078: blx       #0xd2fcc
0x000D607C: mov       r6, r0
0x000D607E: cmp       r0, #0
0x000D6080: bne       #0xd605a
0x000D6082: mov       r0, r4
0x000D6084: blx       #0xd25a8 ; PLT -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv [GOT 0x001C7680]
0x000D6088: ldr       r3, [pc, #0x14]
0x000D608A: mov.w     r0, #0x154
0x000D608E: mov       r1, r6
0x000D6090: movs      r2, #3
0x000D6092: add       r3, pc
0x000D6094: bl        #0xd5554
0x000D6098: add.w     r7, r7, #0xc
0x000D609C: mov       sp, r7
0x000D609E: pop       {r4, r5, r6, r7, pc}
0x000D60A0: ldrsb     r1, [r3, r1]
0x000D60A2: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON10SDComEvent10initializeEv

~~~asm
0x000F6FF8: ldr       r3, [r0, #8]
0x000F6FFA: push      {r7, lr}
0x000F6FFC: add       r7, sp, #0
0x000F6FFE: cbz       r3, #0xf7002
0x000F7000: blx       r3
0x000F7002: pop       {r7, pc}
~~~

### Disassembly: _ZN12SCALARDAEMON12ScalarDaemon16setPostEventFuncEPFvP5EventE

~~~asm
0x000D37C0: push      {r4, r7, lr}
0x000D37C2: sub       sp, #0xc
0x000D37C4: ldr       r3, [pc, #0x24]
0x000D37C6: mov       r4, r1
0x000D37C8: str       r1, [sp]
0x000D37CA: add       r7, sp, #8
0x000D37CC: mov.w     r0, #0x154
0x000D37D0: movs      r1, #0
0x000D37D2: movs      r2, #4
0x000D37D4: add       r3, pc
0x000D37D6: bl        #0xd3670
0x000D37DA: mov       r0, r4
0x000D37DC: add.w     r7, r7, #4
0x000D37E0: mov       sp, r7
0x000D37E2: pop.w     {r4, r7, lr}
0x000D37E6: b.w       #0xcb4c8
0x000D37EA: nop       
0x000D37EC: strb      r4, [r5, #1]
0x000D37EE: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON10SDComEventC1ERKNS0_17InstanceParameterE

~~~asm
0x000F7A90: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000F7A94: mov       r4, r0
0x000F7A96: sub       sp, #0x1c
0x000F7A98: add.w     fp, r4, #4
0x000F7A9C: add       r7, sp, #8
0x000F7A9E: mov       r5, r1
0x000F7AA0: ldr       r6, [pc, #0x150]
0x000F7AA2: blx       #0xca4d8 ; PLT -> _ZN12SCALARDAEMON15SDEventObserverC2Ev [GOT 0x001C4CC4]
0x000F7AA6: mov       r0, fp
0x000F7AA8: blx       #0xcd724
0x000F7AAC: ldr       r3, [pc, #0x148]
0x000F7AAE: add       r6, pc
0x000F7AB0: add.w     sl, r4, #0x24
0x000F7AB4: add.w     sb, r4, #0x2c
0x000F7AB8: ldr       r3, [r6, r3]
0x000F7ABA: add.w     r2, r3, #8
0x000F7ABE: adds      r3, #0x24
0x000F7AC0: str       r3, [r4, #4]
0x000F7AC2: ldr       r3, [r5, #4]
0x000F7AC4: str       r2, [r4]
0x000F7AC6: str       r3, [r4, #8]
0x000F7AC8: ldr       r3, [r5, #0xc]
0x000F7ACA: str       r3, [r4, #0xc]
0x000F7ACC: ldr       r3, [r5, #0x14]
0x000F7ACE: str       r3, [r4, #0x10]
0x000F7AD0: ldr       r3, [r5]
0x000F7AD2: str       r3, [r4, #0x14]
0x000F7AD4: ldrb      r3, [r5, #0x18]
0x000F7AD6: strb      r3, [r4, #0x18]
0x000F7AD8: add.w     r3, r4, #0x1c
0x000F7ADC: mov       r0, r3
0x000F7ADE: str       r3, [r7, #4]
0x000F7AE0: blx       #0xcae30 ; PLT -> _ZNSt4listIjSaIjEEC1Ev [GOT 0x001C4FC8]
0x000F7AE4: mov       r0, sl
0x000F7AE6: blx       #0xcaf24 ; PLT -> _ZNSt4listIN12SCALARDAEMON11SD_EVENT_IDESaIS1_EEC1Ev [GOT 0x001C5018]
0x000F7AEA: mov       r0, sb
0x000F7AEC: blx       #0xd1538 ; PLT -> _ZNSt4listIN12SCALARDAEMON12PARAMETER_IDESaIS1_EEC1Ev [GOT 0x001C7128]
0x000F7AF0: add.w     r0, r4, #0x34
0x000F7AF4: movs      r1, #0
0x000F7AF6: blx       #0xc9960 ; PLT -> pthread_mutex_init [GOT 0x001C4904]
0x000F7AFA: mov       r0, r4
0x000F7AFC: blx       #0xce7f8 ; PLT -> _ZN12SCALARDAEMON10SDComEvent10initializeEv [GOT 0x001C6278]
0x000F7B00: blx       #0xd3224
0x000F7B04: mov       r8, r0
0x000F7B06: blx       #0xd0ec4 ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv [GOT 0x001C6F10]
0x000F7B0A: mov       r1, r0
0x000F7B0C: cbz       r0, #0xf7b16
0x000F7B0E: blx       #0xd1840 ; PLT -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv [GOT 0x001C7220]
0x000F7B12: mov       r6, r0
0x000F7B14: b         #0xf7b26
0x000F7B16: ldr       r3, [pc, #0xe4]
0x000F7B18: mov.w     r0, #0x154
0x000F7B1C: movs      r2, #1
0x000F7B1E: add       r3, pc
0x000F7B20: bl        #0xf6f3c
0x000F7B24: movs      r6, #0
0x000F7B26: mov       r0, r8
0x000F7B28: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000F7B2C: str       r0, [r7]
0x000F7B2E: cbz       r6, #0xf7b60
0x000F7B30: ldr       r3, [r5, #8]
0x000F7B32: cbz       r3, #0xf7b70
0x000F7B34: mov.w     r8, #0
0x000F7B38: b         #0xf7b52
0x000F7B3A: mov       r0, r6
0x000F7B3C: mov       r2, r4
0x000F7B3E: str       r1, [r7, #0xc]
0x000F7B40: blx       #0xcc368 ; PLT -> _ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001C56A8]
0x000F7B44: mov       r0, sl
0x000F7B46: add.w     r1, r7, #0xc
0x000F7B4A: blx       #0xcbad8 ; PLT -> _ZNSt4listIN12SCALARDAEMON11SD_EVENT_IDESaIS1_EE9push_backERKS1_ [GOT 0x001C53E4]
0x000F7B4E: add.w     r8, r8, #4
0x000F7B52: ldr       r3, [r5, #8]
0x000F7B54: ldr.w     r1, [r3, r8]
0x000F7B58: cmp.w     r1, #-1
0x000F7B5C: bne       #0xf7b3a
0x000F7B5E: b         #0xf7b70
0x000F7B60: ldr       r3, [pc, #0x9c]
0x000F7B62: mov.w     r0, #0x154
0x000F7B66: mov       r1, r6
0x000F7B68: movs      r2, #1
0x000F7B6A: add       r3, pc
0x000F7B6C: bl        #0xf6f3c
0x000F7B70: ldr       r3, [r5, #0x10]
0x000F7B72: cbz       r3, #0xf7bae
0x000F7B74: movs      r6, #0
0x000F7B76: b         #0xf7ba6
0x000F7B78: ldr       r0, [r7]
0x000F7B7A: str       r1, [r7, #8]
0x000F7B7C: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000F7B80: mov       r1, r0
0x000F7B82: cbz       r0, #0xf7b96
0x000F7B84: mov       r1, fp
0x000F7B86: blx       #0xca310 ; PLT -> _ZN12SCALARDAEMON14ParameterEntry16registerObserverEPNS_22ParameterEntryObserverE [GOT 0x001C4C30]
0x000F7B8A: mov       r0, sb
0x000F7B8C: add.w     r1, r7, #8
0x000F7B90: blx       #0xd2a40
0x000F7B94: b         #0xf7ba4
0x000F7B96: ldr       r3, [pc, #0x6c]
0x000F7B98: mov.w     r0, #0x154
0x000F7B9C: movs      r2, #1
0x000F7B9E: add       r3, pc
0x000F7BA0: bl        #0xf6f3c
0x000F7BA4: adds      r6, #4
0x000F7BA6: ldr       r3, [r5, #0x10]
0x000F7BA8: ldr       r1, [r3, r6]
0x000F7BAA: cmp       r1, #0
0x000F7BAC: bne       #0xf7b78
0x000F7BAE: ldr       r0, [r4, #0x14]
0x000F7BB0: blx       #0xca570 ; PLT -> _ZN12SCALARDAEMON9getStringEN15ScalarDaemonMsg10MESSAGE_IDE [GOT 0x001C4CF4]
0x000F7BB4: ldr       r3, [pc, #0x50]
0x000F7BB6: movs      r1, #0
0x000F7BB8: movs      r2, #3
0x000F7BBA: add       r3, pc
0x000F7BBC: str       r0, [sp]
0x000F7BBE: mov.w     r0, #0x154
0x000F7BC2: bl        #0xf6f3c
0x000F7BC6: mov       r0, r4
0x000F7BC8: add.w     r7, r7, #0x14
0x000F7BCC: mov       sp, r7
0x000F7BCE: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000F7BD2: mov       r0, sb
0x000F7BD4: blx       #0xcc1d8 ; PLT -> _ZNSt4listIN12SCALARDAEMON12PARAMETER_IDESaIS1_EED1Ev [GOT 0x001C5628]
0x000F7BD8: mov       r0, sl
0x000F7BDA: blx       #0xd17b8 ; PLT -> _ZNSt4listIN12SCALARDAEMON11SD_EVENT_IDESaIS1_EED1Ev [GOT 0x001C71F4]
0x000F7BDE: ldr       r0, [r7, #4]
0x000F7BE0: blx       #0xcccbc
0x000F7BE4: adds      r0, r4, #4
0x000F7BE6: blx       #0xcae24 ; PLT -> _ZN12SCALARDAEMON22ParameterEntryObserverD2Ev [GOT 0x001C4FC4]
0x000F7BEA: mov       r0, r4
0x000F7BEC: blx       #0xcc480 ; PLT -> _ZN12SCALARDAEMON15SDEventObserverD2Ev [GOT 0x001C5704]
0x000F7BF0: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000F7BF4: ldm       r5!, {r1, r3}
0x000F7BF6: movs      r4, r1
0x000F7BF8: subs      r1, #0xc
0x000F7BFA: movs      r0, r0
0x000F7BFC: add       r2, sp, #0x1c0
0x000F7BFE: movs      r6, r0
0x000F7C00: add       r2, sp, #0x18c
0x000F7C02: movs      r6, r0
0x000F7C04: add       r2, sp, #0x1b4
0x000F7C06: movs      r6, r0
0x000F7C08: add       r2, sp, #0x22c
0x000F7C0A: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON22SDComEventGroupElementC1EPNS_15SDComEventGroupEPKcRKNS_10SDComEvent17InstanceParameterE

~~~asm
0x000F5378: push.w    {r4, r5, r6, r7, r8, lr}
0x000F537C: sub       sp, #8
0x000F537E: mov       r6, r1
0x000F5380: add       r7, sp, #8
0x000F5382: mov       r1, r3
0x000F5384: ldr       r5, [pc, #0x44]
0x000F5386: mov       r4, r0
0x000F5388: mov       r8, r2
0x000F538A: blx       #0xd3198
0x000F538E: ldr       r3, [pc, #0x40]
0x000F5390: add       r5, pc
0x000F5392: mov.w     r0, #0x154
0x000F5396: movs      r1, #0
0x000F5398: ldr       r3, [r5, r3]
0x000F539A: str       r6, [r4, #0x4c]
0x000F539C: add.w     r2, r3, #8
0x000F53A0: adds      r3, #0x24
0x000F53A2: str       r3, [r4, #4]
0x000F53A4: ldr       r3, [pc, #0x2c]
0x000F53A6: str       r2, [r4]
0x000F53A8: movs      r2, #3
0x000F53AA: str.w     r8, [r4, #0x50]
0x000F53AE: add       r3, pc
0x000F53B0: str.w     r8, [sp]
0x000F53B4: bl        #0xf52bc
0x000F53B8: mov       r0, r4
0x000F53BA: mov       sp, r7
0x000F53BC: pop.w     {r4, r5, r6, r7, r8, pc}
0x000F53C0: mov       r0, r4
0x000F53C2: blx       #0xd1714 ; PLT -> _ZN12SCALARDAEMON10SDComEventD2Ev [GOT 0x001C71C0]
0x000F53C6: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000F53CA: nop       
0x000F53CC: bic       r0, r8, #0x8c0000
0x000F53D0: subs      r0, #0xbc
0x000F53D2: movs      r0, r0
0x000F53D4: stm       r0!, {r0, r1, r4}
0x000F53D6: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCommon16setPostEventFuncEPFvP5EventE

~~~asm
0x000E5FE0: push      {r4, r5, r7, lr}
0x000E5FE2: sub       sp, #8
0x000E5FE4: ldr       r3, [pc, #0x20]
0x000E5FE6: mov       r5, r0
0x000E5FE8: str       r0, [sp]
0x000E5FEA: add       r3, pc
0x000E5FEC: add       r7, sp, #8
0x000E5FEE: ldr       r4, [pc, #0x1c]
0x000E5FF0: mov.w     r0, #0x154
0x000E5FF4: movs      r1, #0
0x000E5FF6: movs      r2, #3
0x000E5FF8: bl        #0xe5d34
0x000E5FFC: ldr       r3, [pc, #0x10]
0x000E5FFE: add       r4, pc
0x000E6000: ldr       r3, [r4, r3]
0x000E6002: str       r5, [r3]
0x000E6004: mov       sp, r7
0x000E6006: pop       {r4, r5, r7, pc}
0x000E6008: adds      r7, r0, r3
0x000E600A: movs      r7, r0
0x000E600C: b         #0xe5f84
0x000E600E: movs      r5, r1
0x000E6010: adds      r7, #0x8c
0x000E6012: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON26CameraEventFocusModeInitCbEv

~~~asm
0x000EE33C: ldr       r3, [pc, #0xc]
0x000EE33E: mov.w     r2, #-1
0x000EE342: push      {r7, lr}
0x000EE344: add       r3, pc
0x000EE346: add       r7, sp, #0
0x000EE348: str       r2, [r3]
0x000EE34A: pop       {r7, pc}
0x000EE34C: ldr       r7, [pc, #0xd0]
0x000EE34E: movs      r6, r1
~~~
