# Sony A7 autofocus control-path trace

> Read-only local ARM ELF analysis. No firmware binaries or raw data sections are written.

This report follows UI focus-area and phase-detection interfaces, AF command processors,
system-event issuance, and lens-communication symbols. Symbol names and API references do
not prove that a function implements the image-analysis AF algorithm.

## libObj.so

- Defined ARM functions: 2335
- Selected functions disassembled: 23

### Address-to-symbol resolution

- 0x00505BD0: no containing function symbol
- 0x00506294: _ZN10ScalarView12EventHandlerEP5Eventm (0x0050623C, size 1136)

### Relevant imported functions

- PLT 0x0018F390 -> _ZN13ACT_IconFocus4castEPN2ux6wgtsys6WidgetE | GOT 0x013DC674
- PLT 0x0018F3B4 -> _ZN12CmnViewFocus20getCenterPointAspectEPiS0_i | GOT 0x013DC680
- PLT 0x0018F6E8 -> _ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct | GOT 0x013DC780
- PLT 0x00191078 -> _ZN14ScalarDaemonIf16setPostEventFuncEPFvP5EventE | GOT 0x013DCF70
- PLT 0x00191510 -> _ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib | GOT 0x013DD0D8
- PLT 0x00191CB0 -> _ZN14UpdaterWrapper14getLensVersionEv | GOT 0x013DD338
- PLT 0x00191E3C -> _ZN16WrapperFocusArea12getFocusAreaEP15ViewBaseProductPNS_18WRAPPER_FOCUS_AREAES2_ | GOT 0x013DD3B4
- PLT 0x001920F4 -> _ZN16WrapperFocusAreaD1Ev | GOT 0x013DD488
- PLT 0x0019210C -> _ZN12CmnViewFocus12doCompBorderEPiS0_ | GOT 0x013DD490
- PLT 0x00192174 -> _ZN14ACT_FocusRange4castEPN2ux6wgtsys6WidgetE | GOT 0x013DD4B0
- PLT 0x00192748 -> _ZN15ACT_BarFocus_MF4castEPN2ux6wgtsys6WidgetE | GOT 0x013DD674
- PLT 0x00192A88 -> _ZN38CmnViewFocusMagnificationCoordinateMgr17calcCoordYuvToOsdEiiPiS0_ | GOT 0x013DD778
- PLT 0x0019314C -> _ZN12CmnViewFocus12doCompCenterEPiS0_ | GOT 0x013DD98C
- PLT 0x00193184 -> _ZN13ACT_IconFocusC1Ev | GOT 0x013DD99C
- PLT 0x0019337C -> _ZN5MprIf17ClearContentFocusEmm | GOT 0x013DDA38
- PLT 0x00193830 -> _ZN5MprIf23GetLastFocusContentTypeEmPN3MPR16EntryContentTypeE | GOT 0x013DDBB0
- PLT 0x00193A50 -> _ZN15PAS_ExpandFocus4castEPN2ux6wgtsys6WidgetE | GOT 0x013DDC58
- PLT 0x00193AB4 -> _ZN16WrapperFocusModeC1Ev | GOT 0x013DDC78
- PLT 0x00193D24 -> _ZN12CmnViewFocusD1Ev | GOT 0x013DDD3C
- PLT 0x00193D94 -> _ZN15PAS_BarFocus_MF4castEPN2ux6wgtsys6WidgetE | GOT 0x013DDD5C
- PLT 0x00193EC0 -> _ZN16WrapperFocusModeD1Ev | GOT 0x013DDDB8
- PLT 0x001942A4 -> _ZN16WrapperFocusArea7isInhOnEP15ViewBaseProductNS_18WRAPPER_FOCUS_AREAE | GOT 0x013DDEE8
- PLT 0x00194444 -> _ZN5MprIf15GetContentFocusEmN3MPR14EntryConditionENS0_7EntryIdENS0_16EntryContentTypeEPbPS3_PS2_PNS0_8RSMPointE | GOT 0x013DDF68
- PLT 0x001944C0 -> _ZN16WrapperFocusAreaC1Ev | GOT 0x013DDF90
- PLT 0x001949BC -> _ZN26CmnViewModelWrpCameraFocus18getAutoFocusSetValEv | GOT 0x013DE114
- PLT 0x00194B98 -> _ZN12CmnViewFocus22doConvertCoordYuvToOsdEPiS0_ | GOT 0x013DE1A4
- PLT 0x00194CA8 -> _ZN12CmnViewFocus25handleFlexSwitchingPointsEiiii | GOT 0x013DE1F8
- PLT 0x001950CC -> _ZN40CmnViewModelWrpCameraFocusCheckExpansion22setFocusCheckExpansionEi | GOT 0x013DE33C
- PLT 0x00196BD8 -> _ZN40CmnViewModelWrpCameraFocusCheckExpansion22getFocusExpansionLevelEv | GOT 0x013DEB98
- PLT 0x00196DA4 -> _ZN16WrapperFocusMode12getFocusModeEP15ViewBaseProductPNS_18WRAPPER_FOCUS_MODEES2_ | GOT 0x013DEC28
- PLT 0x00197144 -> _ZN12CmnViewFocus27doSetFlexibleSpotFromBackupEPiS0_ | GOT 0x013DED44
- PLT 0x00197190 -> _ZN40CmnViewModelWrpCameraFocusCheckExpansion25getFocusCheckExpStartStopEv | GOT 0x013DED5C
- PLT 0x00197250 -> _ZN18WrapperSettingUtil15isPhaseDetectAFEv | GOT 0x013DED98
- PLT 0x00197744 -> _ZN16WrapperFocusArea12setFocusAreaEP15ViewBaseProductNS_18WRAPPER_FOCUS_AREAE | GOT 0x013DEF18
- PLT 0x00198204 -> _ZN15PAS_FocusWindow4castEPN2ux6wgtsys6WidgetE | GOT 0x013DF26C
- PLT 0x001983A8 -> _ZN17OBJAVBBCBASECLASS5VdfCh18drawFocusLockFrameERKN3VDF27VDF_PRM_DISP_SET_HDMI_INPUTE | GOT 0x013DF2F0
- PLT 0x00198468 -> _ZN27CmnViewModelWrpCameraLensId13getNoLensInfoEv | GOT 0x013DF32C
- PLT 0x001985D0 -> _ZN21ACT_FocusDistanceIcon4castEPN2ux6wgtsys6WidgetE | GOT 0x013DF398
- PLT 0x00198680 -> _ZN17ACT_FocusDistance4castEPN2ux6wgtsys6WidgetE | GOT 0x013DF3CC
- PLT 0x001986C0 -> _ZN5MprIf15SetContentFocusEmN3MPR14EntryConditionENS0_7EntryIdE | GOT 0x013DF3E0
- PLT 0x00198E88 -> _ZN5MprIf19GetLastFocusedMediaEPmPN3MPR16EntryContentTypeE | GOT 0x013DF648
- PLT 0x00199078 -> _ZN16WrapperFocusMode12setFocusModeEP15ViewBaseProductNS_18WRAPPER_FOCUS_MODEE | GOT 0x013DF6DC
- PLT 0x001992B4 -> _ZN5MprIf20GetContentFocusPointEmN3MPR14EntryConditionENS0_7EntryIdEm | GOT 0x013DF78C
- PLT 0x001992E4 -> _ZN12CmnViewFocus22doSetTouchPointInRangeEPiS0_ | GOT 0x013DF79C
- PLT 0x001992FC -> _ZN22CmnViewMgrFocusControl19bkWriteFocusControlEi | GOT 0x013DF7A4
- PLT 0x00199370 -> _ZN12PAS_BarFocus4castEPN2ux6wgtsys6WidgetE | GOT 0x013DF7C8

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

### Disassembly: _ZN38CmnViewFocusMagnificationCoordinateMgr17calcCoordYuvToOsdEiiPiS0_

~~~asm
0x00839632: push.w    {r4, r5, r6, r7, r8, lr}
0x00839636: add       r7, sp, #0
0x00839638: mov       r4, r0
0x0083963A: mov       r6, r2
0x0083963C: ldr       r5, [r7, #0x18]
0x0083963E: mov       r8, r3
0x00839640: cbz       r3, #0x839670
0x00839642: cbz       r5, #0x839676
0x00839644: ldr       r0, [r0, #0x20]
0x00839646: muls      r0, r1, r0
0x00839648: mov.w     r1, #0x280
0x0083964C: bl        #0xe9d108
0x00839650: ldr       r3, [r4, #0x28]
0x00839652: mov.w     r1, #0x1e0
0x00839656: adds      r3, r0, r3
0x00839658: str.w     r3, [r8]
0x0083965C: ldr       r0, [r4, #0x24]
0x0083965E: muls      r0, r6, r0
0x00839660: bl        #0xe9d108
0x00839664: ldr       r3, [r4, #0x2c]
0x00839666: adds      r3, r0, r3
0x00839668: movs      r0, #1
0x0083966A: str       r3, [r5]
0x0083966C: pop.w     {r4, r5, r6, r7, r8, pc}
0x00839670: mov       r0, r3
0x00839672: pop.w     {r4, r5, r6, r7, r8, pc}
0x00839676: mov       r0, r5
0x00839678: pop.w     {r4, r5, r6, r7, r8, pc}
~~~

### Disassembly: _ZN38CmnViewFocusMagnificationCoordinateMgrC1Eii

~~~asm
0x008397FC: push      {r3, r4, r7, lr}
0x008397FE: mov       r4, r0
0x00839800: movs      r3, #0
0x00839802: add       r7, sp, #0
0x00839804: str       r3, [r0, #0x18]
0x00839806: str       r3, [r0, #0x1c]
0x00839808: str       r3, [r0, #8]
0x0083980A: str       r3, [r0, #0xc]
0x0083980C: stm.w     r0, {r1, r2}
0x00839810: bl        #0x8396c8
0x00839814: mov       r0, r4
0x00839816: ldm.w     r4, {r1, r2}
0x0083981A: bl        #0x83977c
0x0083981E: ldr       r3, [r4, #8]
0x00839820: mov       r0, r4
0x00839822: subs      r3, #1
0x00839824: add.w     r3, r3, r3, lsr #31
0x00839828: asrs      r3, r3, #1
0x0083982A: str       r3, [r4, #0x10]
0x0083982C: ldr       r3, [r4, #0xc]
0x0083982E: subs      r3, #1
0x00839830: add.w     r3, r3, r3, lsr #31
0x00839834: asrs      r3, r3, #1
0x00839836: str       r3, [r4, #0x14]
0x00839838: pop       {r3, r4, r7, pc}
~~~

### Disassembly: _ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct

~~~asm
0x00868D00: push      {r7, lr}
0x00868D02: sub       sp, #8
0x00868D04: add       r7, sp, #0
0x00868D06: adds      r2, r7, #7
0x00868D08: bl        #0x868ce0
0x00868D0C: ldrsb.w   r0, [r7, #7]
0x00868D10: rsbs.w    r0, r0, #1
0x00868D14: it        lo
0x00868D16: movlo     r0, #0
0x00868D18: add.w     r7, r7, #8
0x00868D1C: mov       sp, r7
0x00868D1E: pop       {r7, pc}
~~~

### Disassembly: _ZN18WrapperSettingUtil15isPhaseDetectAFEv

~~~asm
0x008693EC: push      {r4, r7, lr}
0x008693EE: sub       sp, #0xc
0x008693F0: add       r7, sp, #0
0x008693F2: mov       r0, r7
0x008693F4: blx       #0x194da4 ; PLT -> _ZN9ParamListC1Ev [GOT 0x013DE244]
0x008693F8: ldr       r0, [pc, #0x48]
0x008693FA: movs      r1, #0x66
0x008693FC: mov       r2, r7
0x008693FE: add       r0, pc
0x00869400: movs      r3, #0
0x00869402: blx       #0x198174 ; PLT -> _ZN13viewManagerIf12getModelInfoEPKciP9ParamListPKS2_ [GOT 0x013DF240]
0x00869406: cbz       r0, #0x869426
0x00869408: mov       r0, r7
0x0086940A: movw      r1, #0x2da
0x0086940E: bl        #0x44fc08
0x00869412: mov       r4, r0
0x00869414: cbz       r0, #0x869428
0x00869416: bl        #0x44fc00
0x0086941A: sub.w     r0, r0, #1
0x0086941E: rsbs      r4, r0, #0
0x00869420: adc.w     r4, r4, r0
0x00869424: b         #0x869428
0x00869426: mov       r4, r0
0x00869428: mov       r0, r7
0x0086942A: blx       #0x195980
0x0086942E: mov       r0, r4
0x00869430: add.w     r7, r7, #0xc
0x00869434: mov       sp, r7
0x00869436: pop       {r4, r7, pc}
0x00869438: mov       r0, r7
0x0086943A: blx       #0x195980
0x0086943E: blx       #0x191ed8 ; PLT -> __cxa_end_cleanup [GOT 0x013DD3E4]
0x00869442: nop       
0x00869444: stm       r0!, {r2, r4, r5, r7}
0x00869446: lsls      r2, r6, #1
~~~

### Disassembly: _ZN12CmnViewFocusD1Ev

~~~asm
0x0086AD0C: push      {r3, r4, r7, lr}
0x0086AD0E: mov       r4, r0
0x0086AD10: movs      r3, #0
0x0086AD12: add       r7, sp, #0
0x0086AD14: str       r3, [r0], #8
0x0086AD18: blx       #0x1983e8 ; PLT -> _ZN17CmnViewMgrSetSaveD1Ev [GOT 0x013DF304]
0x0086AD1C: mov       r0, r4
0x0086AD1E: pop       {r3, r4, r7, pc}
~~~

### Disassembly: _ZN12CmnViewFocus20getCenterPointAspectEPiS0_i

~~~asm
0x0086B080: push.w    {r4, r5, r6, r7, r8, lr}
0x0086B084: mov       r5, r2
0x0086B086: ldr       r4, [pc, #0x44]
0x0086B088: add       r7, sp, #0
0x0086B08A: mov       r8, r1
0x0086B08C: add       r4, pc
0x0086B08E: cbz       r1, #0x86b0c8
0x0086B090: cbz       r2, #0x86b0c8
0x0086B092: cmp       r3, #3
0x0086B094: bhi       #0x86b0a0
0x0086B096: ldr       r2, [pc, #0x38]
0x0086B098: add       r2, pc
0x0086B09A: ldr.w     r6, [r2, r3, lsl #2]
0x0086B09E: b         #0x86b0a2
0x0086B0A0: movs      r6, #0
0x0086B0A2: mov       r2, r6
0x0086B0A4: mov       r1, r3
0x0086B0A6: bl        #0x86b044
0x0086B0AA: ldr       r3, [pc, #0x28]
0x0086B0AC: mov.w     r2, #0x1b0
0x0086B0B0: ldr       r3, [r4, r3]
0x0086B0B2: ldr       r3, [r3]
0x0086B0B4: mla       r3, r2, r0, r3
0x0086B0B8: movs      r2, #0x30
0x0086B0BA: mla       r6, r2, r6, r3
0x0086B0BE: ldr       r3, [r6, #8]
0x0086B0C0: str.w     r3, [r8]
0x0086B0C4: ldr       r3, [r6, #0xc]
0x0086B0C6: str       r3, [r5]
0x0086B0C8: pop.w     {r4, r5, r6, r7, r8, pc}
0x0086B0CC: asrs      r0, r3, #0x17
0x0086B0CE: lsls      r7, r6, #2
0x0086B0D0: add       r3, sp, #0xd0
0x0086B0D2: lsls      r5, r7, #1
0x0086B0D4: add       r7, sp, #0x1c0
0x0086B0D6: movs      r0, r0
~~~

### Disassembly: _ZN12CmnViewFocusC1EP15ViewBaseProduct

~~~asm
0x0086B2B8: push      {r3, r4, r5, r6, r7, lr}
0x0086B2BA: mov       r5, r0
0x0086B2BC: add.w     r4, r0, #8
0x0086B2C0: add       r7, sp, #0
0x0086B2C2: mov       r0, r4
0x0086B2C4: mov       r6, r1
0x0086B2C6: blx       #0x18f580 ; PLT -> _ZN17CmnViewMgrSetSaveC1Ev [GOT 0x013DC710]
0x0086B2CA: str       r6, [r5]
0x0086B2CC: mov       r0, r5
0x0086B2CE: bl        #0x86b1c4
0x0086B2D2: mov       r0, r5
0x0086B2D4: pop       {r3, r4, r5, r6, r7, pc}
0x0086B2D6: mov       r0, r4
0x0086B2D8: blx       #0x1983e8 ; PLT -> _ZN17CmnViewMgrSetSaveD1Ev [GOT 0x013DF304]
0x0086B2DC: blx       #0x191ed8 ; PLT -> __cxa_end_cleanup [GOT 0x013DD3E4]
~~~

### Disassembly: _ZN12CmnViewFocus20getModelInfoFlexSpotEv

~~~asm
0x0086B2E0: push      {r4, r7, lr}
0x0086B2E2: sub       sp, #0x14
0x0086B2E4: add       r7, sp, #8
0x0086B2E6: mov       r4, r0
0x0086B2E8: mov       r0, r7
0x0086B2EA: blx       #0x194da4 ; PLT -> _ZN9ParamListC1Ev [GOT 0x013DE244]
0x0086B2EE: ldr       r1, [pc, #0x58]
0x0086B2F0: movs      r3, #0
0x0086B2F2: movs      r2, #0x18
0x0086B2F4: str       r3, [sp]
0x0086B2F6: add       r1, pc
0x0086B2F8: ldr       r0, [r4]
0x0086B2FA: mov       r3, r7
0x0086B2FC: blx       #0x198334 ; PLT -> _ZN8ViewBase12getModelInfoEPKciP9ParamListPKS2_ [GOT 0x013DF2CC]
0x0086B300: cbz       r0, #0x86b32a
0x0086B302: mov       r0, r7
0x0086B304: movw      r1, #0x155
0x0086B308: bl        #0x44fc08
0x0086B30C: cbz       r0, #0x86b32a
0x0086B30E: bl        #0x44fc00
0x0086B312: cmp       r0, #4
0x0086B314: bne       #0x86b32a
0x0086B316: mov       r0, r7
0x0086B318: movw      r1, #0x445
0x0086B31C: bl        #0x44fc08
0x0086B320: cbz       r0, #0x86b32a
0x0086B322: bl        #0x44fc00
0x0086B326: mov       r4, r0
0x0086B328: b         #0x86b32c
0x0086B32A: movs      r4, #3
0x0086B32C: mov       r0, r7
0x0086B32E: blx       #0x195980
0x0086B332: mov       r0, r4
0x0086B334: add.w     r7, r7, #0xc
0x0086B338: mov       sp, r7
0x0086B33A: pop       {r4, r7, pc}
0x0086B33C: mov       r0, r7
0x0086B33E: blx       #0x195980
0x0086B342: blx       #0x191ed8 ; PLT -> __cxa_end_cleanup [GOT 0x013DD3E4]
0x0086B346: nop       
0x0086B348: adr       r1, #0x2f0
0x0086B34A: lsls      r2, r6, #1
~~~

### Disassembly: _ZN12CmnViewFocus17doUpdateFlexArrowEjii

~~~asm
0x0086B58C: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x0086B590: add       r7, sp, #0
0x0086B592: mov       r5, r0
0x0086B594: mov       sl, r1
0x0086B596: mov       r4, r2
0x0086B598: mov       sb, r3
0x0086B59A: bl        #0x86b450
0x0086B59E: mov       r6, r0
0x0086B5A0: mov       r0, r5
0x0086B5A2: blx       #0x18fac0
0x0086B5A6: cmp       r0, #3
0x0086B5A8: mov       r8, r0
0x0086B5AA: beq       #0x86b654
0x0086B5AC: ldr       r0, [r5]
0x0086B5AE: mov       r1, sl
0x0086B5B0: blx       #0x1905a8
0x0086B5B4: blx       #0x18f7a8 ; PLT -> _Z24Check_ACT_IconAfWindow_CPN2ux6wgtsys6WidgetE [GOT 0x013DC7BC]
0x0086B5B8: mov       r5, r0
0x0086B5BA: cmp       r0, #0
0x0086B5BC: beq       #0x86b654
0x0086B5BE: ldr       r3, [pc, #0x98]
0x0086B5C0: add.w     r2, r6, r6, lsl #1
0x0086B5C4: add       r2, r8
0x0086B5C6: add       r3, pc
0x0086B5C8: add.w     r3, r3, r2, lsl #4
0x0086B5CC: ldr       r3, [r3, #8]
0x0086B5CE: cmp       sb, r3
0x0086B5D0: bgt       #0x86b5d6
0x0086B5D2: movs      r1, #2
0x0086B5D4: b         #0x86b5d8
0x0086B5D6: movs      r1, #1
0x0086B5D8: movs      r2, #0
0x0086B5DA: blx       #0x196594
0x0086B5DE: ldr       r3, [pc, #0x7c]
0x0086B5E0: add.w     r2, r6, r6, lsl #1
0x0086B5E4: add       r2, r8
0x0086B5E6: add       r3, pc
0x0086B5E8: add.w     r3, r3, r2, lsl #4
0x0086B5EC: ldr       r3, [r3, #0xc]
0x0086B5EE: cmp       sb, r3
0x0086B5F0: blt       #0x86b5fa
0x0086B5F2: mov       r0, r5
0x0086B5F4: movs      r1, #2
0x0086B5F6: movs      r2, #1
0x0086B5F8: b         #0x86b600
0x0086B5FA: movs      r1, #1
0x0086B5FC: mov       r0, r5
0x0086B5FE: mov       r2, r1
0x0086B600: blx       #0x196594
0x0086B604: ldr       r3, [pc, #0x58]
0x0086B606: add.w     r2, r6, r6, lsl #1
0x0086B60A: add       r2, r8
0x0086B60C: add       r3, pc
0x0086B60E: add.w     r3, r3, r2, lsl #4
0x0086B612: ldr       r3, [r3, #4]
0x0086B614: cmp       r4, r3
0x0086B616: blt       #0x86b620
0x0086B618: movs      r1, #2
0x0086B61A: mov       r0, r5
0x0086B61C: mov       r2, r1
0x0086B61E: b         #0x86b626
0x0086B620: mov       r0, r5
0x0086B622: movs      r1, #1
0x0086B624: movs      r2, #2
0x0086B626: add.w     r6, r6, r6, lsl #1
0x0086B62A: blx       #0x196594
0x0086B62E: add       r8, r6
0x0086B630: ldr       r3, [pc, #0x30]
0x0086B632: lsl.w     r8, r8, #4
0x0086B636: add       r3, pc
0x0086B638: ldr.w     r3, [r3, r8]
0x0086B63C: cmp       r4, r3
0x0086B63E: bgt       #0x86b646
0x0086B640: mov       r0, r5
0x0086B642: movs      r1, #2
0x0086B644: b         #0x86b64a
0x0086B646: mov       r0, r5
0x0086B648: movs      r1, #1
0x0086B64A: movs      r2, #3
0x0086B64C: pop.w     {r4, r5, r6, r7, r8, sb, sl, lr}
0x0086B650: b.w       #0x196590
0x0086B654: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
0x0086B658: adr       r6, #0x58
0x0086B65A: lsls      r5, r7, #1
0x0086B65C: adr       r5, #0x3d8
0x0086B65E: lsls      r5, r7, #1
0x0086B660: adr       r5, #0x340
0x0086B662: lsls      r5, r7, #1
0x0086B664: adr       r5, #0x298
0x0086B666: lsls      r5, r7, #1
~~~

### Disassembly: _ZN12CmnViewFocus19doShiftFlexibleSpotEiPiS0_

~~~asm
0x0086B668: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x0086B66C: sub       sp, #8
0x0086B66E: add       r7, sp, #8
0x0086B670: mov       sb, r0
0x0086B672: mov       sl, r1
0x0086B674: mov       r5, r2
0x0086B676: mov       r6, r3
0x0086B678: bl        #0x86b450
0x0086B67C: mov       r4, r0
0x0086B67E: mov       r0, sb
0x0086B680: blx       #0x18fac0
0x0086B684: cmp       r0, #3
0x0086B686: mov       r8, r0
0x0086B688: beq       #0x86b732
0x0086B68A: mov       r0, sb
0x0086B68C: mov       r1, sl
0x0086B68E: mov       r2, r4
0x0086B690: mov       r3, r5
0x0086B692: str       r6, [sp]
0x0086B694: bl        #0x86b34c
0x0086B698: cmp       r0, #0
0x0086B69A: bne       #0x86b72e
0x0086B69C: cmp.w     sl, #3
0x0086B6A0: bhi       #0x86b732
0x0086B6A2: tbb       [pc, sl]
0x0086B6A6: asrs      r2, r0, #4
0x0086B6A8: adds      r2, #0x23
0x0086B6AA: ldr       r3, [pc, #0x90]
0x0086B6AC: add.w     r4, r4, r4, lsl #1
0x0086B6B0: add       r8, r4
0x0086B6B2: ldr       r2, [r6]
0x0086B6B4: add       r3, pc
0x0086B6B6: add.w     r3, r3, r8, lsl #4
0x0086B6BA: sub.w     r1, r2, #0x13
0x0086B6BE: ldr       r3, [r3, #8]
0x0086B6C0: cmp       r1, r3
0x0086B6C2: ble       #0x86b6e2
0x0086B6C4: subs      r2, #0x14
0x0086B6C6: b         #0x86b6e8
0x0086B6C8: ldr       r3, [pc, #0x74]
0x0086B6CA: add.w     r4, r4, r4, lsl #1
0x0086B6CE: add       r8, r4
0x0086B6D0: ldr       r2, [r6]
0x0086B6D2: add       r3, pc
0x0086B6D4: add.w     r3, r3, r8, lsl #4
0x0086B6D8: add.w     r1, r2, #0x13
0x0086B6DC: ldr       r3, [r3, #0xc]
0x0086B6DE: cmp       r1, r3
0x0086B6E0: blt       #0x86b6e6
0x0086B6E2: str       r3, [r6]
0x0086B6E4: b         #0x86b72e
0x0086B6E6: adds      r2, #0x14
0x0086B6E8: str       r2, [r6]
0x0086B6EA: b         #0x86b72e
0x0086B6EC: ldr       r3, [pc, #0x54]
0x0086B6EE: add.w     r4, r4, r4, lsl #1
0x0086B6F2: add       r8, r4
0x0086B6F4: ldr       r2, [r5]
0x0086B6F6: add       r3, pc
0x0086B6F8: add.w     r3, r3, r8, lsl #4
0x0086B6FC: add.w     r1, r2, #0x1d
0x0086B700: ldr       r3, [r3, #4]
0x0086B702: cmp       r1, r3
0x0086B704: bge       #0x86b726
0x0086B706: adds      r2, #0x1e
0x0086B708: b         #0x86b72c
0x0086B70A: add.w     r4, r4, r4, lsl #1
0x0086B70E: ldr       r3, [pc, #0x38]
0x0086B710: add       r8, r4
0x0086B712: ldr       r2, [r5]
0x0086B714: add       r3, pc
0x0086B716: lsl.w     r8, r8, #4
0x0086B71A: sub.w     r1, r2, #0x1d
0x0086B71E: ldr.w     r3, [r3, r8]
0x0086B722: cmp       r1, r3
0x0086B724: bgt       #0x86b72a
0x0086B726: str       r3, [r5]
0x0086B728: b         #0x86b72e
0x0086B72A: subs      r2, #0x1e
0x0086B72C: str       r2, [r5]
0x0086B72E: movs      r0, #1
0x0086B730: b         #0x86b734
0x0086B732: movs      r0, #0
0x0086B734: mov       sp, r7
0x0086B736: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
0x0086B73A: nop       
0x0086B73C: adr       r5, #0xa0
0x0086B73E: lsls      r5, r7, #1
0x0086B740: adr       r5, #0x28
0x0086B742: lsls      r5, r7, #1
0x0086B744: adr       r4, #0x398
0x0086B746: lsls      r5, r7, #1
0x0086B748: adr       r4, #0x320
0x0086B74A: lsls      r5, r7, #1
~~~

### Disassembly: _ZN12CmnViewFocus12doCompCenterEPiS0_

~~~asm
0x0086B9CC: push.w    {r3, r4, r5, r6, r7, r8, sb, lr}
0x0086B9D0: mov       r6, r0
0x0086B9D2: ldr       r4, [pc, #0x70]
0x0086B9D4: add       r7, sp, #0
0x0086B9D6: ldrb      r3, [r0, #6]
0x0086B9D8: mov       r5, r1
0x0086B9DA: add       r4, pc
0x0086B9DC: mov       r8, r2
0x0086B9DE: cmp       r3, #0
0x0086B9E0: beq       #0x86ba3e
0x0086B9E2: movs      r1, #0
0x0086B9E4: bl        #0x86b810
0x0086B9E8: mov       sb, r0
0x0086B9EA: mov       r0, r6
0x0086B9EC: bl        #0x86af38
0x0086B9F0: ldr       r1, [pc, #0x54]
0x0086B9F2: ldr       r2, [r5]
0x0086B9F4: ldr.w     r3, [r8]
0x0086B9F8: ldr       r1, [r4, r1]
0x0086B9FA: ldr       r4, [r1]
0x0086B9FC: mov.w     r1, #0x1b0
0x0086BA00: mla       r1, r1, sb, r4
0x0086BA04: movs      r4, #0x30
0x0086BA06: mla       r1, r4, r0, r1
0x0086BA0A: ldr       r6, [r1, #8]
0x0086BA0C: ldr       r1, [r1, #0xc]
0x0086BA0E: subs      r0, r6, r2
0x0086BA10: subs      r4, r1, r3
0x0086BA12: cmp       r0, #0
0x0086BA14: it        lt
0x0086BA16: rsblt     r0, r0, #0
0x0086BA18: cmp       r4, #0
0x0086BA1A: it        lt
0x0086BA1C: rsblt     r4, r4, #0
0x0086BA1E: cmp       r0, #0x14
0x0086BA20: ite       ge
0x0086BA22: movge     r0, #0
0x0086BA24: movlt     r0, #1
0x0086BA26: it        lt
0x0086BA28: movlt     r2, r6
0x0086BA2A: cmp       r4, #0x13
0x0086BA2C: str       r2, [r5]
0x0086BA2E: it        le
0x0086BA30: movle     r3, r1
0x0086BA32: it        le
0x0086BA34: movle     r0, #1
0x0086BA36: str.w     r3, [r8]
0x0086BA3A: pop.w     {r3, r4, r5, r6, r7, r8, sb, pc}
0x0086BA3E: movs      r0, #1
0x0086BA40: pop.w     {r3, r4, r5, r6, r7, r8, sb, pc}
0x0086BA44: lsrs      r2, r1, #0x12
0x0086BA46: lsls      r7, r6, #2
0x0086BA48: add       r7, sp, #0x1c0
0x0086BA4A: movs      r0, r0
~~~

### Disassembly: _ZN12CmnViewFocus12doCompBorderEPiS0_

~~~asm
0x0086BA4C: push.w    {r3, r4, r5, r6, r7, r8, sb, lr}
0x0086BA50: mov       r5, r1
0x0086BA52: ldr       r4, [pc, #0x98]
0x0086BA54: add       r7, sp, #0
0x0086BA56: ldrb      r3, [r0, #5]
0x0086BA58: mov       r6, r2
0x0086BA5A: add       r4, pc
0x0086BA5C: cmp       r3, #0
0x0086BA5E: beq       #0x86bae4
0x0086BA60: movs      r1, #0
0x0086BA62: bl        #0x86b810
0x0086BA66: ldr       r1, [pc, #0x88]
0x0086BA68: ldr       r2, [r5]
0x0086BA6A: ldr       r3, [r6]
0x0086BA6C: ldr       r1, [r4, r1]
0x0086BA6E: movs      r4, #0x30
0x0086BA70: muls      r0, r4, r0
0x0086BA72: ldr       r4, [r1]
0x0086BA74: adds      r1, r4, r0
0x0086BA76: ldr       r0, [r4, r0]
0x0086BA78: ldr       r4, [r1, #4]
0x0086BA7A: rsb       sb, r2, r0
0x0086BA7E: ldr.w     ip, [r1, #0x10]
0x0086BA82: rsb       r8, r3, r4
0x0086BA86: cmp.w     sb, #0
0x0086BA8A: it        lt
0x0086BA8C: rsblt.w   sb, sb, #0
0x0086BA90: cmp.w     r8, #0
0x0086BA94: it        lt
0x0086BA96: rsblt.w   r8, r8, #0
0x0086BA9A: cmp.w     sb, #0xe
0x0086BA9E: ldr       r1, [r1, #0x14]
0x0086BAA0: ble       #0x86baba
0x0086BAA2: rsb       r0, r2, ip
0x0086BAA6: cmp       r0, #0
0x0086BAA8: it        lt
0x0086BAAA: rsblt     r0, r0, #0
0x0086BAAC: cmp       r0, #0xf
0x0086BAAE: ite       ge
0x0086BAB0: movge     r0, #0
0x0086BAB2: movlt     r0, #1
0x0086BAB4: it        lt
0x0086BAB6: movlt     r2, ip
0x0086BAB8: b         #0x86babe
0x0086BABA: mov       r2, r0
0x0086BABC: movs      r0, #1
0x0086BABE: cmp.w     r8, #0xe
0x0086BAC2: ble       #0x86bad8
0x0086BAC4: subs      r4, r1, r3
0x0086BAC6: cmp       r4, #0
0x0086BAC8: it        lt
0x0086BACA: rsblt     r4, r4, #0
0x0086BACC: cmp       r4, #0xe
0x0086BACE: it        le
0x0086BAD0: movle     r3, r1
0x0086BAD2: it        le
0x0086BAD4: movle     r0, #1
0x0086BAD6: b         #0x86badc
0x0086BAD8: mov       r3, r4
0x0086BADA: movs      r0, #1
0x0086BADC: str       r2, [r5]
0x0086BADE: str       r3, [r6]
0x0086BAE0: pop.w     {r3, r4, r5, r6, r7, r8, sb, pc}
0x0086BAE4: movs      r0, #1
0x0086BAE6: pop.w     {r3, r4, r5, r6, r7, r8, sb, pc}
0x0086BAEA: nop       
0x0086BAEC: lsrs      r2, r1, #0x10
0x0086BAEE: lsls      r7, r6, #2
0x0086BAF0: ldr       r2, [sp, #0x20]
0x0086BAF2: movs      r0, r0
~~~

### Disassembly: _ZN12CmnViewFocus22doConvertCoordYuvToOsdEPiS0_

~~~asm
0x0086BAF8: push      {r4, r5, r6, r7, lr}
0x0086BAFA: sub       sp, #0xc
0x0086BAFC: add       r7, sp, #0
0x0086BAFE: mov       r5, r1
0x0086BB00: add.w     r1, r7, #8
0x0086BB04: movs      r3, #3
0x0086BB06: mov       r6, r2
0x0086BB08: str       r3, [r1, #-0x4]!
0x0086BB0C: bl        #0x86b810
0x0086BB10: ldr       r4, [pc, #0x94]
0x0086BB12: ldr       r3, [pc, #0x98]
0x0086BB14: mov.w     r2, #0x120
0x0086BB18: add       r4, pc
0x0086BB1A: ldr       r1, [r7, #4]
0x0086BB1C: vldr      d7, [pc, #0x78]
0x0086BB20: vldr      s9, [r6]
0x0086BB24: ldr       r3, [r4, r3]
0x0086BB26: vcvt.f64.s32 d6, s9
0x0086BB2A: lsls      r1, r1, #5
0x0086BB2C: ldr       r3, [r3]
0x0086BB2E: mla       r3, r2, r0, r3
0x0086BB32: adds      r3, r3, r1
0x0086BB34: vldr      d5, [r3, #0x18]
0x0086BB38: vdiv.f64  d7, d5, d7
0x0086BB3C: vldr      d3, [r3, #0x10]
0x0086BB40: vmul.f64  d7, d6, d7
0x0086BB44: vmov.f64  d6, #1.000000e+01
0x0086BB48: vdiv.f64  d5, d7, d6
0x0086BB4C: vldr      d7, [r3, #8]
0x0086BB50: vadd.f64  d5, d5, d7
0x0086BB54: vldr      s15, [r5]
0x0086BB58: vcvt.f64.s32 d4, s15
0x0086BB5C: vldr      d7, [pc, #0x40]
0x0086BB60: vdiv.f64  d7, d3, d7
0x0086BB64: vmul.f64  d7, d4, d7
0x0086BB68: vdiv.f64  d6, d7, d6
0x0086BB6C: vldr      d7, [r3]
0x0086BB70: vadd.f64  d6, d6, d7
0x0086BB74: vmov.f64  d7, #5.000000e-01
0x0086BB78: vadd.f64  d6, d6, d7
0x0086BB7C: vadd.f64  d7, d5, d7
0x0086BB80: vcvt.s32.f64 s9, d6
0x0086BB84: vcvt.s32.f64 s13, d7
0x0086BB88: vstr      s9, [r5]
0x0086BB8C: vstr      s13, [r6]
0x0086BB90: add.w     r7, r7, #0xc
0x0086BB94: mov       sp, r7
0x0086BB96: pop       {r4, r5, r6, r7, pc}
0x0086BB98: movs      r0, r0
0x0086BB9A: movs      r0, r0
0x0086BB9C: movs      r0, r0
0x0086BB9E: eors      r6, r7
0x0086BBA0: movs      r0, r0
0x0086BBA2: movs      r0, r0
0x0086BBA4: movs      r0, r0
0x0086BBA6: lsls      r4, r0
0x0086BBA8: lsrs      r4, r1, #0xd
0x0086BBAA: lsls      r7, r6, #2
0x0086BBAC: adr       r6, #0x3b0
0x0086BBAE: movs      r0, r0
~~~

### Disassembly: _ZN12CmnViewFocus20getFlexibleSpotPointEPiS0_

~~~asm
0x0086BBB0: push      {r4, r5, r6, r7, lr}
0x0086BBB2: sub       sp, #0xc
0x0086BBB4: add       r7, sp, #0
0x0086BBB6: mov       r6, r0
0x0086BBB8: mov       r5, r1
0x0086BBBA: mov       r4, r2
0x0086BBBC: ldr       r1, [pc, #0x30]
0x0086BBBE: adds      r2, r7, #6
0x0086BBC0: movs      r3, #0
0x0086BBC2: strh      r3, [r7, #6]
0x0086BBC4: strh      r3, [r7, #4]
0x0086BBC6: bl        #0x86b0f6
0x0086BBCA: adds      r2, r7, #4
0x0086BBCC: mov       r0, r6
0x0086BBCE: ldr       r1, [pc, #0x24]
0x0086BBD0: bl        #0x86b0f6
0x0086BBD4: ldrh      r3, [r7, #6]
0x0086BBD6: mov       r0, r6
0x0086BBD8: mov       r1, r5
0x0086BBDA: mov       r2, r4
0x0086BBDC: str       r3, [r5]
0x0086BBDE: ldrh      r3, [r7, #4]
0x0086BBE0: str       r3, [r4]
0x0086BBE2: blx       #0x194b98 ; PLT -> _ZN12CmnViewFocus22doConvertCoordYuvToOsdEPiS0_ [GOT 0x013DE1A4]
0x0086BBE6: movs      r0, #1
0x0086BBE8: add.w     r7, r7, #0xc
0x0086BBEC: mov       sp, r7
0x0086BBEE: pop       {r4, r5, r6, r7, pc}
0x0086BBF0: lsrs      r0, r1, #0x13
0x0086BBF2: lsls      r7, r0, #4
0x0086BBF4: lsrs      r1, r1, #0x13
0x0086BBF6: lsls      r7, r0, #4
~~~

### Disassembly: _ZN12CmnViewFocus22doSetTouchPointInRangeEPiS0_

~~~asm
0x0086BCC4: push      {r3, r4, r5, r6, r7, lr}
0x0086BCC6: mov       r5, r1
0x0086BCC8: add       r7, sp, #0
0x0086BCCA: movs      r1, #0
0x0086BCCC: mov       r6, r2
0x0086BCCE: bl        #0x86b810
0x0086BCD2: ldr       r4, [pc, #0x60]
0x0086BCD4: movs      r2, #0x30
0x0086BCD6: ldr       r3, [pc, #0x60]
0x0086BCD8: add       r4, pc
0x0086BCDA: ldr       r1, [r5]
0x0086BCDC: ldr       r3, [r4, r3]
0x0086BCDE: muls      r2, r0, r2
0x0086BCE0: ldr       r0, [r3]
0x0086BCE2: adds      r3, r0, r2
0x0086BCE4: ldr       r4, [r3, #0x20]
0x0086BCE6: cmp       r4, r1
0x0086BCE8: bgt       #0x86bd2c
0x0086BCEA: ldr       r4, [r3, #0x28]
0x0086BCEC: cmp       r1, r4
0x0086BCEE: bgt       #0x86bd2c
0x0086BCF0: ldr       r4, [r6]
0x0086BCF2: ldr.w     ip, [r3, #0x24]
0x0086BCF6: cmp       ip, r4
0x0086BCF8: bgt       #0x86bd2c
0x0086BCFA: ldr.w     ip, [r3, #0x2c]
0x0086BCFE: cmp       r4, ip
0x0086BD00: bgt       #0x86bd2c
0x0086BD02: ldr       r4, [r0, r2]
0x0086BD04: ldr       r0, [r3, #4]
0x0086BD06: cmp       r1, r4
0x0086BD08: ldr       r2, [r3, #0x10]
0x0086BD0A: ldr       r3, [r3, #0x14]
0x0086BD0C: bge       #0x86bd12
0x0086BD0E: str       r4, [r5]
0x0086BD10: b         #0x86bd18
0x0086BD12: cmp       r2, r1
0x0086BD14: it        lt
0x0086BD16: strlt     r2, [r5]
0x0086BD18: ldr       r2, [r6]
0x0086BD1A: cmp       r2, r0
0x0086BD1C: bge       #0x86bd22
0x0086BD1E: str       r0, [r6]
0x0086BD20: b         #0x86bd28
0x0086BD22: cmp       r3, r2
0x0086BD24: bge       #0x86bd30
0x0086BD26: str       r3, [r6]
0x0086BD28: movs      r0, #1
0x0086BD2A: pop       {r3, r4, r5, r6, r7, pc}
0x0086BD2C: movs      r0, #0
0x0086BD2E: pop       {r3, r4, r5, r6, r7, pc}
0x0086BD30: movs      r0, #1
0x0086BD32: pop       {r3, r4, r5, r6, r7, pc}
0x0086BD34: lsrs      r4, r1, #6
0x0086BD36: lsls      r7, r6, #2
0x0086BD38: ldr       r2, [sp, #0x20]
0x0086BD3A: movs      r0, r0
~~~

### Disassembly: _ZN12CmnViewFocus19resetOnlyFlexPointsEv

~~~asm
0x0086BDD4: push.w    {r4, r5, r6, r7, r8, lr}
0x0086BDD8: sub       sp, #8
0x0086BDDA: add       r7, sp, #0
0x0086BDDC: mov       r4, r0
0x0086BDDE: bl        #0x86b450
0x0086BDE2: ldr       r3, [pc, #0x94]
0x0086BDE4: add       r3, pc
0x0086BDE6: ldr.w     r2, [r3, r0, lsl #3]
0x0086BDEA: add.w     r3, r3, r0, lsl #3
0x0086BDEE: mov       r0, r4
0x0086BDF0: ldr       r6, [r3, #4]
0x0086BDF2: str       r2, [r7, #4]
0x0086BDF4: bl        #0x86b16c
0x0086BDF8: cmp       r0, #1
0x0086BDFA: beq       #0x86be00
0x0086BDFC: cmp       r0, #5
0x0086BDFE: bne       #0x86be10
0x0086BE00: mov       r0, r4
0x0086BE02: bl        #0x86b108
0x0086BE06: cbnz      r0, #0x86be10
0x0086BE08: mov       r0, r4
0x0086BE0A: adds      r1, r7, #4
0x0086BE0C: bl        #0x86b83c
0x0086BE10: movs      r0, #0x14
0x0086BE12: blx       #0x190454
0x0086BE16: ldr       r1, [r7, #4]
0x0086BE18: mov       r2, r6
0x0086BE1A: mov       r8, r0
0x0086BE1C: bl        #0x46cb4c
0x0086BE20: movs      r0, #8
0x0086BE22: blx       #0x190454
0x0086BE26: mov       r5, r0
0x0086BE28: blx       #0x194da4 ; PLT -> _ZN9ParamListC1Ev [GOT 0x013DE244]
0x0086BE2C: mov       r0, r5
0x0086BE2E: mov       r2, r8
0x0086BE30: mov.w     r1, #0x10e
0x0086BE34: blx       #0x1955ac
0x0086BE38: ldr       r1, [pc, #0x40]
0x0086BE3A: ldr       r0, [r4]
0x0086BE3C: movs      r2, #0x16
0x0086BE3E: mov       r3, r5
0x0086BE40: add       r1, pc
0x0086BE42: blx       #0x199010 ; PLT -> _ZN8ViewBase19requestModelExecuteEPKcmP9ParamList [GOT 0x013DF6BC]
0x0086BE46: ldr       r2, [r7, #4]
0x0086BE48: mov       r0, r4
0x0086BE4A: ldr       r1, [pc, #0x24]
0x0086BE4C: bl        #0x86b0d8
0x0086BE50: mov       r0, r4
0x0086BE52: ldr       r1, [pc, #0x20]
0x0086BE54: mov       r2, r6
0x0086BE56: bl        #0x86b0d8
0x0086BE5A: add.w     r7, r7, #8
0x0086BE5E: mov       sp, r7
0x0086BE60: pop.w     {r4, r5, r6, r7, r8, pc}
0x0086BE64: mov       r0, r5
0x0086BE66: blx       #0x192040 ; PLT -> _ZdlPv [GOT 0x013DD450]
0x0086BE6A: blx       #0x191ed8 ; PLT -> __cxa_end_cleanup [GOT 0x013DD3E4]
0x0086BE6E: nop       
0x0086BE70: lsrs      r4, r3, #3
0x0086BE72: lsls      r7, r0, #4
0x0086BE74: lsrs      r5, r3, #3
0x0086BE76: lsls      r7, r0, #4
0x0086BE78: strh      r0, [r3, #0x2c]
0x0086BE7A: lsls      r5, r7, #1
0x0086BE7C: str       r6, [sp, #0x1c8]
0x0086BE7E: lsls      r2, r6, #1
~~~

### Disassembly: _ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib

~~~asm
0x0086BF38: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x0086BF3C: sub       sp, #0x34
0x0086BF3E: mov       r4, r0
0x0086BF40: add       r7, sp, #0x10
0x0086BF42: movs      r0, #0x10
0x0086BF44: mov       r8, r2
0x0086BF46: mov       r5, r1
0x0086BF48: blx       #0x190454
0x0086BF4C: movs      r1, #4
0x0086BF4E: mov       r6, r0
0x0086BF50: bl        #0x4553d4
0x0086BF54: mov       r0, r4
0x0086BF56: str       r5, [r7, #0x18]
0x0086BF58: str.w     r8, [r7, #0x14]
0x0086BF5C: bl        #0x86b16c
0x0086BF60: cmp       r0, #1
0x0086BF62: beq       #0x86bf68
0x0086BF64: cmp       r0, #5
0x0086BF66: bne       #0x86bf7a
0x0086BF68: mov       r0, r4
0x0086BF6A: bl        #0x86b108
0x0086BF6E: cbnz      r0, #0x86bf7a
0x0086BF70: mov       r0, r4
0x0086BF72: add.w     r1, r7, #0x18
0x0086BF76: bl        #0x86b83c
0x0086BF7A: movs      r0, #0x14
0x0086BF7C: blx       #0x190454
0x0086BF80: ldr       r1, [r7, #0x18]
0x0086BF82: ldr       r2, [r7, #0x14]
0x0086BF84: mov       r8, r0
0x0086BF86: bl        #0x46cb4c
0x0086BF8A: movs      r0, #8
0x0086BF8C: blx       #0x190454
0x0086BF90: mov       r5, r0
0x0086BF92: blx       #0x194da4 ; PLT -> _ZN9ParamListC1Ev [GOT 0x013DE244]
0x0086BF96: mov       r0, r5
0x0086BF98: movw      r1, #0x153
0x0086BF9C: mov       r2, r6
0x0086BF9E: blx       #0x1955ac
0x0086BFA2: mov.w     r1, #0x10e
0x0086BFA6: mov       r0, r5
0x0086BFA8: mov       r2, r8
0x0086BFAA: blx       #0x1955ac
0x0086BFAE: adds      r0, r7, #4
0x0086BFB0: blx       #0x19173c ; PLT -> _ZN14CmnViewExpModeC1Ev [GOT 0x013DD184]
0x0086BFB4: adds      r0, r7, #4
0x0086BFB6: ldr       r1, [r4]
0x0086BFB8: blx       #0x18f884
0x0086BFBC: cbz       r0, #0x86c008
0x0086BFBE: add.w     r6, r4, #8
0x0086BFC2: movs      r1, #0x31
0x0086BFC4: mov       r0, r6
0x0086BFC6: blx       #0x195ff4
0x0086BFCA: mov       r8, r0
0x0086BFCC: movs      r0, #0x10
0x0086BFCE: blx       #0x190454
0x0086BFD2: mov       sb, r0
0x0086BFD4: mov       r1, r8
0x0086BFD6: bl        #0x4553d4
0x0086BFDA: mov       r0, r5
0x0086BFDC: movw      r1, #0x443
0x0086BFE0: mov       r2, sb
0x0086BFE2: blx       #0x1955ac
0x0086BFE6: mov       r0, r6
0x0086BFE8: movs      r1, #0x2f
0x0086BFEA: blx       #0x195ff4
0x0086BFEE: mov       r6, r0
0x0086BFF0: movs      r0, #0x10
0x0086BFF2: blx       #0x190454
0x0086BFF6: mov       r8, r0
0x0086BFF8: mov       r1, r6
0x0086BFFA: bl        #0x4553d4
0x0086BFFE: mov       r0, r5
0x0086C000: mov.w     r1, #0x2f4
0x0086C004: mov       r2, r8
0x0086C006: b         #0x86c05a
0x0086C008: add.w     r2, r7, #0x20
0x0086C00C: ldr       r1, [pc, #0x120]
0x0086C00E: strh      r0, [r2, #-0x2]!
0x0086C012: mov       r0, r4
0x0086C014: bl        #0x86b0f6
0x0086C018: movs      r0, #0x10
0x0086C01A: blx       #0x190454
0x0086C01E: mov       r6, r0
0x0086C020: ldrh      r1, [r7, #0x1e]
0x0086C022: bl        #0x4553d4
0x0086C026: mov       r0, r5
0x0086C028: movw      r1, #0x443
0x0086C02C: mov       r2, r6
0x0086C02E: blx       #0x1955ac
0x0086C032: add.w     r2, r7, #0x20
0x0086C036: movs      r3, #0
0x0086C038: mov       r0, r4
0x0086C03A: ldr       r1, [pc, #0xf8]
0x0086C03C: strh      r3, [r2, #-0x4]!
0x0086C040: bl        #0x86b0f6
0x0086C044: movs      r0, #0x10
0x0086C046: blx       #0x190454
0x0086C04A: mov       r6, r0
0x0086C04C: ldrh      r1, [r7, #0x1c]
0x0086C04E: bl        #0x4553d4
0x0086C052: mov       r0, r5
0x0086C054: mov.w     r1, #0x2f4
0x0086C058: mov       r2, r6
0x0086C05A: blx       #0x1955ac
0x0086C05E: ldr       r1, [pc, #0xe4]
0x0086C060: movs      r2, #0x16
0x0086C062: ldr       r0, [r4]
0x0086C064: mov       r3, r5
0x0086C066: add       r1, pc
0x0086C068: blx       #0x199010 ; PLT -> _ZN8ViewBase19requestModelExecuteEPKcmP9ParamList [GOT 0x013DF6BC]
0x0086C06C: ldr       r3, [pc, #0xd8]
0x0086C06E: movs      r0, #1
0x0086C070: movs      r1, #7
0x0086C072: movs      r2, #0
0x0086C074: add       r3, pc
0x0086C076: str       r3, [sp]
0x0086C078: ldr       r3, [r7, #0x18]
0x0086C07A: str       r3, [sp, #4]
0x0086C07C: ldr       r3, [r7, #0x14]
0x0086C07E: str       r3, [sp, #8]
0x0086C080: ldr       r3, [pc, #0xc8]
0x0086C082: add       r3, pc
0x0086C084: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x0086C088: mov       r0, r4
0x0086C08A: add.w     r1, r7, #0x18
0x0086C08E: add.w     r2, r7, #0x14
0x0086C092: bl        #0x86be80
0x0086C096: ldr       r3, [pc, #0xb8]
0x0086C098: movs      r0, #1
0x0086C09A: movs      r1, #7
0x0086C09C: movs      r2, #0
0x0086C09E: add       r3, pc
0x0086C0A0: str       r3, [sp]
0x0086C0A2: ldr       r3, [r7, #0x18]
0x0086C0A4: str       r3, [sp, #4]
0x0086C0A6: ldr       r3, [r7, #0x14]
0x0086C0A8: str       r3, [sp, #8]
0x0086C0AA: ldr       r3, [pc, #0xa8]
0x0086C0AC: add       r3, pc
0x0086C0AE: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x0086C0B2: mov       r0, r4
0x0086C0B4: ldr       r1, [pc, #0x80]
0x0086C0B6: ldr       r2, [r7, #0x18]
0x0086C0B8: bl        #0x86b0d8
0x0086C0BC: mov       r0, r4
0x0086C0BE: ldr       r1, [pc, #0x7c]
0x0086C0C0: ldr       r2, [r7, #0x14]
0x0086C0C2: bl        #0x86b0d8
0x0086C0C6: adds      r0, r7, #4
0x0086C0C8: ldr       r1, [r4]
0x0086C0CA: blx       #0x18f884
0x0086C0CE: cbz       r0, #0x86c10e
0x0086C0D0: movs      r1, #0xa
0x0086C0D2: ldr       r0, [r7, #0x18]
0x0086C0D4: bl        #0xe9d108
0x0086C0D8: movs      r1, #0xa
0x0086C0DA: uxth      r4, r0
0x0086C0DC: ldr       r0, [r7, #0x14]
0x0086C0DE: strh      r4, [r7, #0x10]
0x0086C0E0: bl        #0xe9d108
0x0086C0E4: ldr       r3, [pc, #0x70]
0x0086C0E6: movs      r1, #7
0x0086C0E8: movs      r2, #0
0x0086C0EA: sxth      r4, r4
0x0086C0EC: add       r3, pc
0x0086C0EE: str       r3, [sp]
0x0086C0F0: ldr       r3, [pc, #0x68]
0x0086C0F2: str       r4, [sp, #4]
0x0086C0F4: add       r3, pc
0x0086C0F6: uxth      r0, r0
0x0086C0F8: strh      r0, [r7, #0x12]
0x0086C0FA: sxth      r0, r0
0x0086C0FC: str       r0, [sp, #8]
0x0086C0FE: movs      r0, #1
0x0086C100: blx       #0x1911b8 ; PLT -> testmode_debugPrint [GOT 0x013DCFD0]
0x0086C104: ldr       r0, [pc, #0x38]
0x0086C106: add.w     r1, r7, #0x10
0x0086C10A: blx       #0x1922ec ; PLT -> _ZN13BackupManager10Bkup_WriteEiPKv [GOT 0x013DD520]
0x0086C10E: adds      r0, r7, #4
0x0086C110: blx       #0x196e40 ; PLT -> _ZN14CmnViewExpModeD1Ev [GOT 0x013DEC58]
0x0086C114: add.w     r7, r7, #0x24
0x0086C118: mov       sp, r7
0x0086C11A: pop.w     {r4, r5, r6, r7, r8, sb, pc}
0x0086C11E: mov       r0, r5
0x0086C120: blx       #0x192040 ; PLT -> _ZdlPv [GOT 0x013DD450]
0x0086C124: b         #0x86c12c
0x0086C126: adds      r0, r7, #4
0x0086C128: blx       #0x196e40 ; PLT -> _ZN14CmnViewExpModeD1Ev [GOT 0x013DEC58]
0x0086C12C: blx       #0x191ed8 ; PLT -> __cxa_end_cleanup [GOT 0x013DD3E4]
0x0086C130: lsrs      r5, r5, #0x11
0x0086C132: lsls      r7, r0, #4
0x0086C134: lsrs      r4, r5, #1
0x0086C136: lsls      r7, r0, #4
0x0086C138: lsrs      r0, r1, #0x13
0x0086C13A: lsls      r7, r0, #4
0x0086C13C: lsrs      r1, r1, #0x13
0x0086C13E: lsls      r7, r0, #4
0x0086C140: lsrs      r2, r2, #3
0x0086C142: lsls      r7, r0, #4
0x0086C144: str       r4, [sp, #0x130]
0x0086C146: lsls      r2, r6, #1
0x0086C148: ldrh      r0, [r1, #0x1a]
0x0086C14A: lsls      r5, r7, #1
0x0086C14C: ldrh      r2, [r2, #0x28]
0x0086C14E: lsls      r5, r7, #1
0x0086C150: ldrh      r6, [r3, #0x18]
0x0086C152: lsls      r5, r7, #1
0x0086C154: ldrh      r7, [r1, #0x28]
0x0086C156: lsls      r5, r7, #1
0x0086C158: ldrh      r0, [r2, #0x16]
0x0086C15A: lsls      r5, r7, #1
0x0086C15C: ldrh      r3, [r0, #0x28]
0x0086C15E: lsls      r5, r7, #1
~~~

### Disassembly: _ZN12CmnViewFocus15resetFlexPointsEv

~~~asm
0x0086C160: push      {r4, r5, r7, lr}
0x0086C162: add       r7, sp, #0
0x0086C164: mov       r4, r0
0x0086C166: bl        #0x86b450
0x0086C16A: ldr       r2, [pc, #0x1c]
0x0086C16C: add       r2, pc
0x0086C16E: add.w     r3, r2, r0, lsl #3
0x0086C172: mov       r1, r0
0x0086C174: mov       r0, r4
0x0086C176: ldr.w     r1, [r2, r1, lsl #3]
0x0086C17A: ldr       r2, [r3, #4]
0x0086C17C: movs      r3, #1
0x0086C17E: pop.w     {r4, r5, r7, lr}
0x0086C182: b.w       #0x19150c
0x0086C186: nop       
0x0086C188: strh      r0, [r2, #0x10]
0x0086C18A: lsls      r5, r7, #1
~~~

### Disassembly: _ZN12CmnViewFocus25handleFlexSwitchingPointsEiiii

~~~asm
0x0086C18C: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x0086C190: add       r7, sp, #0
0x0086C192: mov       r6, r1
0x0086C194: mov       sb, r3
0x0086C196: mov       r5, r2
0x0086C198: mov       r4, r0
0x0086C19A: ldr.w     r8, [r7, #0x20]
0x0086C19E: bl        #0x86b450
0x0086C1A2: ldr       r3, [pc, #0xf0]
0x0086C1A4: add       r3, pc
0x0086C1A6: add.w     r2, r0, r0, lsl #1
0x0086C1AA: add.w     r1, r2, sb
0x0086C1AE: lsls      r1, r1, #4
0x0086C1B0: add.w     ip, r3, r1
0x0086C1B4: ldr       r1, [r3, r1]
0x0086C1B6: cmp       r1, r6
0x0086C1B8: bne       #0x86c1c2
0x0086C1BA: add       r2, r8
0x0086C1BC: lsls      r2, r2, #4
0x0086C1BE: ldr       r6, [r3, r2]
0x0086C1C0: b         #0x86c1d2
0x0086C1C2: ldr.w     r1, [ip, #4]
0x0086C1C6: cmp       r1, r6
0x0086C1C8: bne       #0x86c1d6
0x0086C1CA: add       r2, r8
0x0086C1CC: add.w     r3, r3, r2, lsl #4
0x0086C1D0: ldr       r6, [r3, #4]
0x0086C1D2: movs      r3, #1
0x0086C1D4: b         #0x86c1d8
0x0086C1D6: movs      r3, #0
0x0086C1D8: ldr       r2, [pc, #0xbc]
0x0086C1DA: add.w     r1, r0, r0, lsl #1
0x0086C1DE: add.w     ip, r1, sb
0x0086C1E2: add       r2, pc
0x0086C1E4: add.w     ip, r2, ip, lsl #4
0x0086C1E8: ldr.w     sl, [ip, #8]
0x0086C1EC: cmp       sl, r5
0x0086C1EE: bne       #0x86c1fa
0x0086C1F0: add       r1, r8
0x0086C1F2: add.w     r2, r2, r1, lsl #4
0x0086C1F6: ldr       r5, [r2, #8]
0x0086C1F8: b         #0x86c20a
0x0086C1FA: ldr.w     ip, [ip, #0xc]
0x0086C1FE: cmp       ip, r5
0x0086C200: bne       #0x86c20c
0x0086C202: add       r1, r8
0x0086C204: add.w     r2, r2, r1, lsl #4
0x0086C208: ldr       r5, [r2, #0xc]
0x0086C20A: movs      r3, #1
0x0086C20C: add.w     r2, sb, #2
0x0086C210: cmp       r8, r2
0x0086C212: bne       #0x86c27e
0x0086C214: add.w     sb, sb, #1
0x0086C218: add.w     r1, r0, r0, lsl #1
0x0086C21C: ldr       r2, [pc, #0x7c]
0x0086C21E: add.w     ip, r1, sb
0x0086C222: add       r2, pc
0x0086C224: lsl.w     ip, ip, #4
0x0086C228: add.w     sl, r2, ip
0x0086C22C: ldr.w     ip, [r2, ip]
0x0086C230: cmp       ip, r6
0x0086C232: bne       #0x86c23c
0x0086C234: add       r1, r8
0x0086C236: lsls      r1, r1, #4
0x0086C238: ldr       r6, [r2, r1]
0x0086C23A: b         #0x86c24c
0x0086C23C: ldr.w     ip, [sl, #4]
0x0086C240: cmp       ip, r6
0x0086C242: bne       #0x86c24e
0x0086C244: add       r1, r8
0x0086C246: add.w     r2, r2, r1, lsl #4
0x0086C24A: ldr       r6, [r2, #4]
0x0086C24C: movs      r3, #1
0x0086C24E: ldr       r2, [pc, #0x50]
0x0086C250: add.w     r0, r0, r0, lsl #1
0x0086C254: add       sb, r0
0x0086C256: add       r2, pc
0x0086C258: add.w     r1, r2, sb, lsl #4
0x0086C25C: ldr.w     ip, [r1, #8]
0x0086C260: cmp       ip, r5
0x0086C262: bne       #0x86c26e
0x0086C264: add       r0, r8
0x0086C266: add.w     r2, r2, r0, lsl #4
0x0086C26A: ldr       r5, [r2, #8]
0x0086C26C: b         #0x86c280
0x0086C26E: ldr       r1, [r1, #0xc]
0x0086C270: cmp       r1, r5
0x0086C272: bne       #0x86c27e
0x0086C274: add       r0, r8
0x0086C276: add.w     r2, r2, r0, lsl #4
0x0086C27A: ldr       r5, [r2, #0xc]
0x0086C27C: b         #0x86c280
0x0086C27E: cbz       r3, #0x86c290
0x0086C280: mov       r0, r4
0x0086C282: mov       r1, r6
0x0086C284: mov       r2, r5
0x0086C286: movs      r3, #1
0x0086C288: pop.w     {r4, r5, r6, r7, r8, sb, sl, lr}
0x0086C28C: b.w       #0x19150c
0x0086C290: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
0x0086C294: ldr       r2, [sp, #0xe0]
0x0086C296: lsls      r5, r7, #1
0x0086C298: ldr       r1, [sp, #0x3e8]
0x0086C29A: lsls      r5, r7, #1
0x0086C29C: ldr       r1, [sp, #0x2e8]
0x0086C29E: lsls      r5, r7, #1
0x0086C2A0: ldr       r1, [sp, #0x218]
0x0086C2A2: lsls      r5, r7, #1
~~~

### Disassembly: _ZN12CmnViewFocus27doSetFlexibleSpotFromBackupEPiS0_

~~~asm
0x0086C2A4: push.w    {r4, r5, r6, r7, r8, lr}
0x0086C2A8: sub       sp, #8
0x0086C2AA: add       r7, sp, #0
0x0086C2AC: mov       r6, r0
0x0086C2AE: mov       r5, r1
0x0086C2B0: mov       r4, r2
0x0086C2B2: ldr       r1, [pc, #0x64]
0x0086C2B4: adds      r2, r7, #4
0x0086C2B6: mov.w     r8, #0
0x0086C2BA: str.w     r8, [r7, #4]
0x0086C2BE: str.w     r8, [r7]
0x0086C2C2: bl        #0x86b0f6
0x0086C2C6: mov       r2, r7
0x0086C2C8: mov       r0, r6
0x0086C2CA: ldr       r1, [pc, #0x50]
0x0086C2CC: bl        #0x86b0f6
0x0086C2D0: ldr       r3, [r7, #4]
0x0086C2D2: mov       r0, r6
0x0086C2D4: mov       r1, r5
0x0086C2D6: mov       r2, r4
0x0086C2D8: str       r3, [r5]
0x0086C2DA: ldr       r3, [r7]
0x0086C2DC: str       r3, [r4]
0x0086C2DE: bl        #0x86b86c
0x0086C2E2: mov       r1, r5
0x0086C2E4: mov       r2, r4
0x0086C2E6: mov       r0, r6
0x0086C2E8: blx       #0x1992e4 ; PLT -> _ZN12CmnViewFocus22doSetTouchPointInRangeEPiS0_ [GOT 0x013DF79C]
0x0086C2EC: mov       r1, r5
0x0086C2EE: mov       r2, r4
0x0086C2F0: mov       r0, r6
0x0086C2F2: blx       #0x19210c ; PLT -> _ZN12CmnViewFocus12doCompBorderEPiS0_ [GOT 0x013DD490]
0x0086C2F6: mov       r1, r5
0x0086C2F8: mov       r2, r4
0x0086C2FA: mov       r0, r6
0x0086C2FC: blx       #0x19314c ; PLT -> _ZN12CmnViewFocus12doCompCenterEPiS0_ [GOT 0x013DD98C]
0x0086C300: mov       r0, r6
0x0086C302: ldr       r1, [r5]
0x0086C304: mov       r3, r8
0x0086C306: ldr       r2, [r4]
0x0086C308: blx       #0x191510 ; PLT -> _ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib [GOT 0x013DD0D8]
0x0086C30C: add.w     r7, r7, #8
0x0086C310: mov       sp, r7
0x0086C312: pop.w     {r4, r5, r6, r7, r8, pc}
0x0086C316: nop       
0x0086C318: lsrs      r4, r3, #3
0x0086C31A: lsls      r7, r0, #4
0x0086C31C: lsrs      r5, r3, #3
0x0086C31E: lsls      r7, r0, #4
~~~

### Disassembly: _ZN26CmnViewModelWrpCameraFocus18getAutoFocusSetValEv

~~~asm
0x0086E490: push      {r4, r7, lr}
0x0086E492: sub       sp, #0xc
0x0086E494: add       r7, sp, #0
0x0086E496: mov       r0, r7
0x0086E498: blx       #0x194da4 ; PLT -> _ZN9ParamListC1Ev [GOT 0x013DE244]
0x0086E49C: ldr       r0, [pc, #0x3c]
0x0086E49E: movs      r1, #0xe
0x0086E4A0: mov       r2, r7
0x0086E4A2: add       r0, pc
0x0086E4A4: movs      r3, #0
0x0086E4A6: blx       #0x19716c ; PLT -> _ZN21CmnViewModelIfWrapper12getModelInfoEPKciP9ParamListPKS2_ [GOT 0x013DED50]
0x0086E4AA: cbz       r0, #0x86e4be
0x0086E4AC: mov       r0, r7
0x0086E4AE: mov.w     r1, #0x128
0x0086E4B2: bl        #0x44fc08
0x0086E4B6: mov       r4, r0
0x0086E4B8: cbz       r0, #0x86e4c0
0x0086E4BA: bl        #0x44fc00
0x0086E4BE: mov       r4, r0
0x0086E4C0: mov       r0, r7
0x0086E4C2: blx       #0x195980
0x0086E4C6: mov       r0, r4
0x0086E4C8: add.w     r7, r7, #0xc
0x0086E4CC: mov       sp, r7
0x0086E4CE: pop       {r4, r7, pc}
0x0086E4D0: mov       r0, r7
0x0086E4D2: blx       #0x195980
0x0086E4D6: blx       #0x191ed8 ; PLT -> __cxa_end_cleanup [GOT 0x013DD3E4]
0x0086E4DA: nop       
0x0086E4DC: strb      r0, [r2]
0x0086E4DE: lsls      r2, r6, #1
~~~

### Disassembly: _ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv

~~~asm
0x0086E5D0: push      {r4, r7, lr}
0x0086E5D2: sub       sp, #0xc
0x0086E5D4: add       r7, sp, #0
0x0086E5D6: mov       r0, r7
0x0086E5D8: blx       #0x194da4 ; PLT -> _ZN9ParamListC1Ev [GOT 0x013DE244]
0x0086E5DC: ldr       r0, [pc, #0x48]
0x0086E5DE: movs      r1, #0x66
0x0086E5E0: mov       r2, r7
0x0086E5E2: add       r0, pc
0x0086E5E4: movs      r3, #0
0x0086E5E6: blx       #0x19716c ; PLT -> _ZN21CmnViewModelIfWrapper12getModelInfoEPKciP9ParamListPKS2_ [GOT 0x013DED50]
0x0086E5EA: cbz       r0, #0x86e60a
0x0086E5EC: mov       r0, r7
0x0086E5EE: movw      r1, #0x2da
0x0086E5F2: bl        #0x44fc08
0x0086E5F6: mov       r4, r0
0x0086E5F8: cbz       r0, #0x86e60c
0x0086E5FA: bl        #0x44fc00
0x0086E5FE: sub.w     r3, r0, #1
0x0086E602: rsbs      r4, r3, #0
0x0086E604: adc.w     r4, r4, r3
0x0086E608: b         #0x86e60c
0x0086E60A: mov       r4, r0
0x0086E60C: mov       r0, r7
0x0086E60E: blx       #0x195980
0x0086E612: mov       r0, r4
0x0086E614: add.w     r7, r7, #0xc
0x0086E618: mov       sp, r7
0x0086E61A: pop       {r4, r7, pc}
0x0086E61C: mov       r0, r7
0x0086E61E: blx       #0x195980
0x0086E622: blx       #0x191ed8 ; PLT -> __cxa_end_cleanup [GOT 0x013DD3E4]
0x0086E626: nop       
0x0086E628: ldr       r0, [r2, #0x6c]
0x0086E62A: lsls      r2, r6, #1
~~~

## libScalarDaemon.so

- Defined ARM functions: 5600
- Selected functions disassembled: 120

### Address-to-symbol resolution

- 0x000D1094: no containing function symbol
- 0x000CB4C8: no containing function symbol
- 0x000D3224: no containing function symbol
- 0x000CD32C: no containing function symbol

### Relevant imported functions

- PLT 0x000C9590 -> _ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE | GOT 0x001C47CC
- PLT 0x000C98C8 -> _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter18setAutoFocusAdjustEii | GOT 0x001C48D4
- PLT 0x000C9930 -> _ZNSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEC1Ev | GOT 0x001C48F4
- PLT 0x000C9B20 -> _ZN12SCALARDAEMON17FocusAreaPosition22getYUVCoordinateSystemERSt4pairIiiES3_ | GOT 0x001C4998
- PLT 0x000C9B9C -> _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusD1Ev | GOT 0x001C49C0
- PLT 0x000C9D48 -> _ZN12SCALARDAEMON43CommandProcessorCameraSetLensManualApertureD1Ev | GOT 0x001C4A4C
- PLT 0x000C9E50 -> _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter44setManualLensCorrectionDistortionMiddleLevelEi | GOT 0x001C4AA4
- PLT 0x000C9E84 -> _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorC1EPS0_ | GOT 0x001C4AB4
- PLT 0x000C9E90 -> _ZN12SCALARDAEMON33CommandProcessorCameraGetLensInfo14AsyncProcessorD1Ev | GOT 0x001C4AB8
- PLT 0x000CA078 -> _ZNSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEppEv | GOT 0x001C4B58
- PLT 0x000CA11C -> _ZN12SCALARDAEMON23SystemEventIssuerCamera22setFocusCheckExpansionEi | GOT 0x001C4B8C
- PLT 0x000CA5EC -> _ZN12SCALARDAEMON23SystemEventIssuerCamera18focusStartForMovieEv | GOT 0x001C4D1C
- PLT 0x000CA604 -> _ZN12SCALARDAEMON28SystemEventIssuerImageFilter15filterSoftFocusEiii | GOT 0x001C4D24
- PLT 0x000CA7C0 -> _ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE4sizeEv | GOT 0x001C4DB0
- PLT 0x000CA934 -> _ZN12SCALARDAEMON43CommandProcessorCameraSetLensManualAperture14AsyncProcessor23getContFromApertureRingEv | GOT 0x001C4E28
- PLT 0x000CAAEC -> _ZN12SCALARDAEMON23SystemEventIssuerCamera22setFocusCheckExpansionEiSt4pairIiiE | GOT 0x001C4EB8
- PLT 0x000CAB58 -> _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter12setFocusModeEii | GOT 0x001C4EDC
- PLT 0x000CAE94 -> _ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemERSt4pairIiiES3_ | GOT 0x001C4FE8
- PLT 0x000CB0F4 -> _ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9_M_insertESt14_List_iteratorIS2_ERKS2_ | GOT 0x001C50AC
- PLT 0x000CB10C -> _ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC2Ev | GOT 0x001C50B4
- PLT 0x000CB414 -> _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition14AsyncProcessorD1Ev | GOT 0x001C51B4
- PLT 0x000CB4CC -> _ZN12SCALARDAEMON23SystemEventIssuerCommon16setPostEventFuncEPFvP5EventE | GOT 0x001C51F0
- PLT 0x000CB59C -> _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition14AsyncProcessorC1EPS0_ | GOT 0x001C5234
- PLT 0x000CB6E4 -> _ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5beginEv | GOT 0x001C529C
- PLT 0x000CB808 -> _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessorC1EPS0_ | GOT 0x001C52FC
- PLT 0x000CB994 -> _ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EED2Ev | GOT 0x001C537C
- PLT 0x000CB9D4 -> _ZN9__gnu_cxx13new_allocatorISt10_List_nodeIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEE10deallocateEPS5_j | GOT 0x001C5390
- PLT 0x000CBA34 -> _ZN12SCALARDAEMON17FocusAreaPosition12getYUVLayoutENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOE | GOT 0x001C53B0
- PLT 0x000CBA8C -> _ZN9__gnu_cxx13new_allocatorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEE9constructEPS3_RKS3_ | GOT 0x001C53CC
- PLT 0x000CBC74 -> _ZN12SCALARDAEMON33CommandProcessorCameraGetLensInfo11getLensInfoEv | GOT 0x001C5464
- PLT 0x000CBE9C -> _ZN12SCALARDAEMON35CommandProcessorCameraGetParameters35getSDComParamValueIdOfAutoFocusModeERii | GOT 0x001C5518
- PLT 0x000CBED8 -> _ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE3endEv | GOT 0x001C552C
- PLT 0x000CBF9C -> _ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE10_List_implC1Ev | GOT 0x001C556C
- PLT 0x000CC08C -> _ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo13SyncProcessorC1EPS0_ | GOT 0x001C55BC
- PLT 0x000CC2C8 -> _ZN12SCALARDAEMON43CommandProcessorCameraSetLensManualAperture13SyncProcessorD1Ev | GOT 0x001C5674
- PLT 0x000CC6F4 -> _ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE11_M_put_nodeEPSt10_List_nodeIS2_E | GOT 0x001C57D0
- PLT 0x000CE19C -> _ZN12SCALARDAEMON17FocusAreaPosition19getFlexibleSpotSizeENS0_7ZOOMINGENS0_12AF_AREA_TYPEE | GOT 0x001C6068
- PLT 0x000CE248 -> _ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfoD1Ev | GOT 0x001C60A0
- PLT 0x000CE3C0 -> _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocusC1Ev | GOT 0x001C611C
- PLT 0x000CE400 -> _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setPictureEffectSoftFocusEi | GOT 0x001C6130
- PLT 0x000CE434 -> _ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE8_M_clearEv | GOT 0x001C6140
- PLT 0x000CE4C8 -> _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE | GOT 0x001C6170
- PLT 0x000CE6B0 -> _ZNKSt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEneERKS3_ | GOT 0x001C6210
- PLT 0x000CE9B0 -> _ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9push_backERKS2_ | GOT 0x001C6308
- PLT 0x000CEA84 -> _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter44setManualLensCorrectionColorShadingBlueLevelEi | GOT 0x001C634C
- PLT 0x000CEBCC -> _ZNKSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEneERKS3_ | GOT 0x001C63B4
- PLT 0x000CEC90 -> _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter27setManualLensCorrectionModeEi | GOT 0x001C63F4
- PLT 0x000CEDA0 -> _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPositionD1Ev | GOT 0x001C644C
- PLT 0x000CEE00 -> _ZN12SCALARDAEMON17FocusAreaPosition20getImagerAspectRatioEv | GOT 0x001C646C
- PLT 0x000CEEBC -> _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter35setManualLensCorrectionShadingLevelEi | GOT 0x001C64A8
- PLT 0x000CEEEC -> _ZN12SCALARDAEMON23SystemEventIssuerCamera18focusStartForStillEv | GOT 0x001C64B8
- PLT 0x000CF070 -> _ZN9__gnu_cxx13new_allocatorISt10_List_nodeIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEE8allocateEjPKv | GOT 0x001C6534
- PLT 0x000CF094 -> _ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo13SyncProcessorD1Ev | GOT 0x001C6540
- PLT 0x000CF0EC -> _ZN12SCALARDAEMON17FocusAreaPosition23getMovieSteadyShotStateENS0_8REC_MODEE | GOT 0x001C655C
- PLT 0x000CF134 -> _ZSt8distanceISt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEENSt15iterator_traitsIT_E15difference_typeES6_S6_ | GOT 0x001C6574
- PLT 0x000CF1A0 -> _ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE14_M_create_nodeERKS2_ | GOT 0x001C6598
- PLT 0x000CF224 -> _ZN12SCALARDAEMON17FocusAreaPosition19getCurrentYUVLayoutEv | GOT 0x001C65C4
- PLT 0x000CF398 -> _ZNSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEC1EPSt15_List_node_base | GOT 0x001C663C
- PLT 0x000CF680 -> _ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5beginEv | GOT 0x001C672C
- PLT 0x000CF7C0 -> _ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE3endEv | GOT 0x001C6794
- PLT 0x000CF7D0 -> _ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE7_M_initEv | GOT 0x001C6798
- PLT 0x000CF830 -> _ZN12SCALARDAEMON17FocusAreaPosition23convertToOsdCoordinatesERKSt4pairIiiE | GOT 0x001C67B8
- PLT 0x000CF8CC -> _ZN12SCALARDAEMON43CommandProcessorCameraSetLensManualAperture14AsyncProcessorD1Ev | GOT 0x001C67EC
- PLT 0x000CFA5C -> _ZN12SCALARDAEMON43CommandProcessorCameraSetLensManualAperture13SyncProcessorC1EPS0_ | GOT 0x001C6870
- PLT 0x000CFC78 -> _ZNSt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEppEv | GOT 0x001C691C
- PLT 0x000CFDB4 -> _ZN12SCALARDAEMON33CommandProcessorCameraGetLensInfo14AsyncProcessorC1EPS0_ | GOT 0x001C6984
- PLT 0x000CFDE4 -> _ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfoC1Ev | GOT 0x001C6994
- PLT 0x000CFEF8 -> _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessorC1EPS0_ | GOT 0x001C69EC
- PLT 0x000D02CC -> _ZN12SCALARDAEMON23SystemEventIssuerCamera17focusStopForMovieEv | GOT 0x001C6B2C
- PLT 0x000D04EC -> _ZN12SCALARDAEMON43CommandProcessorCameraSetLensManualApertureC1Ev | GOT 0x001C6BDC
- PLT 0x000D06D4 -> _ZN12SCALARDAEMON32CommandProcessorImgFilterExecute16executeSoftFocusEv | GOT 0x001C6C78
- PLT 0x000D0720 -> _ZN12SCALARDAEMON23SystemEventIssuerCamera17focusStopForStillEv | GOT 0x001C6C90
- PLT 0x000D0F54 -> _ZNSt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEC1EPKSt15_List_node_base | GOT 0x001C6F40
- PLT 0x000D0FEC -> _ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEERSt4listINS0_12AF_AREA_RECTESaIS6_EE | GOT 0x001C6F70
- PLT 0x000D1040 -> _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessorD1Ev | GOT 0x001C6F8C
- PLT 0x000D1098 -> _ZN12SCALARDAEMON12ScalarDaemon16setPostEventFuncEPFvP5EventE | GOT 0x001C6FA8
- PLT 0x000D14FC -> _ZN12SCALARDAEMON17FocusAreaPosition24getCurrentAspectRatioActEv | GOT 0x001C7114
- PLT 0x000D15A8 -> _ZN12SCALARDAEMON17FocusAreaPosition16getModelCategoryEv | GOT 0x001C714C
- PLT 0x000D177C -> _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter47setManualLensCorrectionChromaAberrationRedLevelEi | GOT 0x001C71E0
- PLT 0x000D1828 -> _ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC1Ev | GOT 0x001C7218
- PLT 0x000D1B68 -> _ZN12SCALARDAEMON43CommandProcessorCameraSetLensManualAperture14AsyncProcessorC1EPS0_ | GOT 0x001C7328
- PLT 0x000D1C0C -> _ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemENS0_12DISPLAY_TYPEENS0_10WIDE_IMAGEENS0_12ASPECT_RATIOERSt4pairIiiES6_ | GOT 0x001C735C
- PLT 0x000D1CD0 -> _ZN12SCALARDAEMON33CommandProcessorCameraGetLensInfo13SyncProcessorC1EPS0_ | GOT 0x001C739C
- PLT 0x000D1EA4 -> _ZN12SCALARDAEMON33CommandProcessorCameraGetLensInfo13SyncProcessorD1Ev | GOT 0x001C7434
- PLT 0x000D1EC8 -> _ZN12SCALARDAEMON17FocusAreaPosition20getDisplayTypeDetailENS0_12DISPLAY_TYPEE | GOT 0x001C7440
- PLT 0x000D1F40 -> _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorD1Ev | GOT 0x001C7468
- PLT 0x000D2118 -> _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessorD1Ev | GOT 0x001C7504
- PLT 0x000D25FC -> _ZN12SCALARDAEMON17FocusAreaPosition26convertToScalarCoordinatesERKSt4pairIiiE | GOT 0x001C769C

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

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera14exposureCancelEv

~~~asm
0x000E1B72: push      {r7, lr}
0x000E1B74: movs      r0, #3
0x000E1B76: add       r7, sp, #0
0x000E1B78: movs      r1, #0x56
0x000E1B7A: movs      r2, #0
0x000E1B7C: pop.w     {r7, lr}
0x000E1B80: b.w       #0xce4c4
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera18focusStartForMovieEv

~~~asm
0x000E1B84: push      {r7, lr}
0x000E1B86: movs      r0, #0x15
0x000E1B88: add       r7, sp, #0
0x000E1B8A: movs      r1, #3
0x000E1B8C: movs      r2, #0
0x000E1B8E: pop.w     {r7, lr}
0x000E1B92: b.w       #0xce4c4
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera17focusStopForMovieEv

~~~asm
0x000E1B96: push      {r7, lr}
0x000E1B98: movs      r0, #0x15
0x000E1B9A: add       r7, sp, #0
0x000E1B9C: movs      r1, #4
0x000E1B9E: movs      r2, #0
0x000E1BA0: pop.w     {r7, lr}
0x000E1BA4: b.w       #0xce4c4
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera17resetProgramShiftEv

~~~asm
0x000E1BA8: push      {r7, lr}
0x000E1BAA: movs      r0, #2
0x000E1BAC: add       r7, sp, #0
0x000E1BAE: movs      r1, #0x53
0x000E1BB0: movs      r2, #0
0x000E1BB2: pop.w     {r7, lr}
0x000E1BB6: b.w       #0xce4c4
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera9aviewStopEv

~~~asm
0x000E1BBA: push      {r7, lr}
0x000E1BBC: movs      r0, #3
0x000E1BBE: add       r7, sp, #0
0x000E1BC0: movs      r1, #9
0x000E1BC2: movs      r2, #0
0x000E1BC4: pop.w     {r7, lr}
0x000E1BC8: b.w       #0xce4c4
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera13resetEzoomMagEv

~~~asm
0x000E1BCC: push      {r7, lr}
0x000E1BCE: movs      r0, #2
0x000E1BD0: add       r7, sp, #0
0x000E1BD2: movs      r1, #0x7c
0x000E1BD4: movs      r2, #0
0x000E1BD6: pop.w     {r7, lr}
0x000E1BDA: b.w       #0xce4c4
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera17getDummyMediaTypeEPi

~~~asm
0x000E1BE0: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E1BE4: sub       sp, #0x20
0x000E1BE6: add       r7, sp, #8
0x000E1BE8: mov       sl, r0
0x000E1BEA: add.w     r0, r7, #0x10
0x000E1BEE: blx       #0xca958 ; PLT -> _ZN9ParamListC1Ev [GOT 0x001C4E34]
0x000E1BF2: movs      r0, #0xa
0x000E1BF4: movs      r1, #0x43
0x000E1BF6: add.w     r2, r7, #0x10
0x000E1BFA: movs      r3, #0
0x000E1BFC: blx       #0xd1070 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelInfoENS_9SYS_MODELEiP9ParamListPKS2_ [GOT 0x001C6F9C]
0x000E1C00: mov       r6, r0
0x000E1C02: cbz       r0, #0xe1c1c
0x000E1C04: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000E1C08: ldr       r3, [pc, #0x190]
0x000E1C0A: movs      r1, #0
0x000E1C0C: movs      r2, #1
0x000E1C0E: add       r3, pc
0x000E1C10: str       r0, [sp]
0x000E1C12: mov.w     r0, #0x154
0x000E1C16: bl        #0xe1a14
0x000E1C1A: b         #0xe1d64
0x000E1C1C: add.w     r0, r7, #0x10
0x000E1C20: movs      r1, #0x43
0x000E1C22: blx       #0xd1894 ; PLT -> _ZN13PrmNumberList3GETEPK9ParamListm [GOT 0x001C723C]
0x000E1C26: mov       r8, r0
0x000E1C28: cbnz      r0, #0xe1c3c
0x000E1C2A: ldr       r3, [pc, #0x174]
0x000E1C2C: mov.w     r0, #0x154
0x000E1C30: mov       r1, r8
0x000E1C32: movs      r2, #1
0x000E1C34: add       r3, pc
0x000E1C36: bl        #0xe1a14
0x000E1C3A: b         #0xe1d62
0x000E1C3C: blx       #0xd20f4 ; PLT -> _ZN13PrmNumberList9getLengthEv [GOT 0x001C74F8]
0x000E1C40: ldr       r3, [pc, #0x160]
0x000E1C42: mov       sb, r0
0x000E1C44: str       r0, [sp]
0x000E1C46: movs      r1, #0
0x000E1C48: mov.w     r0, #0x154
0x000E1C4C: movs      r2, #4
0x000E1C4E: add       r3, pc
0x000E1C50: bl        #0xe1a14
0x000E1C54: movs      r5, #0
0x000E1C56: b         #0xe1d4a
0x000E1C58: mov       r0, r8
0x000E1C5A: mov       r1, r5
0x000E1C5C: blx       #0xccd78
0x000E1C60: mov       r4, r0
0x000E1C62: add.w     r0, r7, #8
0x000E1C66: blx       #0xca958 ; PLT -> _ZN9ParamListC1Ev [GOT 0x001C4E34]
0x000E1C6A: mov       r0, r7
0x000E1C6C: blx       #0xca958 ; PLT -> _ZN9ParamListC1Ev [GOT 0x001C4E34]
0x000E1C70: movs      r0, #0x10
0x000E1C72: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E1C76: mov       r6, r0
0x000E1C78: mov       r1, r4
0x000E1C7A: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E1C7E: add.w     r0, r7, #8
0x000E1C82: ldr       r1, [pc, #0x114]
0x000E1C84: mov       r2, r6
0x000E1C86: blx       #0xd2244 ; PLT -> _ZN9ParamList3addEmP9ParamBase [GOT 0x001C7564]
0x000E1C8A: movs      r0, #0xa
0x000E1C8C: movs      r1, #0x4c
0x000E1C8E: mov       r2, r7
0x000E1C90: add.w     r3, r7, #8
0x000E1C94: blx       #0xd1070 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelInfoENS_9SYS_MODELEiP9ParamListPKS2_ [GOT 0x001C6F9C]
0x000E1C98: mov       r6, r0
0x000E1C9A: cbz       r0, #0xe1cb4
0x000E1C9C: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000E1CA0: ldr       r3, [pc, #0x104]
0x000E1CA2: movs      r1, #0
0x000E1CA4: movs      r2, #1
0x000E1CA6: add       r3, pc
0x000E1CA8: str       r0, [sp]
0x000E1CAA: mov.w     r0, #0x154
0x000E1CAE: bl        #0xe1a14
0x000E1CB2: b         #0xe1d2c
0x000E1CB4: mov       r0, r7
0x000E1CB6: movs      r1, #0x50
0x000E1CB8: blx       #0xd10bc ; PLT -> _ZN9PrmNumber3GETEPK9ParamListm [GOT 0x001C6FB4]
0x000E1CBC: blx       #0xd1e8c ; PLT -> _ZNK9PrmNumber9getNumberEv [GOT 0x001C742C]
0x000E1CC0: cmp       r0, #7
0x000E1CC2: bne       #0xe1d24
0x000E1CC4: cbz       r4, #0xe1ce4
0x000E1CC6: cmp       r4, #1
0x000E1CC8: beq       #0xe1cea
0x000E1CCA: cmp       r4, #2
0x000E1CCC: beq       #0xe1cf0
0x000E1CCE: cmp       r4, #3
0x000E1CD0: beq       #0xe1cf6
0x000E1CD2: cmp       r4, #4
0x000E1CD4: beq       #0xe1cfc
0x000E1CD6: cmp       r4, #5
0x000E1CD8: beq       #0xe1d02
0x000E1CDA: cmp       r4, #6
0x000E1CDC: bne       #0xe1d08
0x000E1CDE: ldr       r3, [pc, #0xcc]
0x000E1CE0: add       r3, pc
0x000E1CE2: b         #0xe1d0c
0x000E1CE4: ldr       r3, [pc, #0xc8]
0x000E1CE6: add       r3, pc
0x000E1CE8: b         #0xe1d0c
0x000E1CEA: ldr       r3, [pc, #0xc8]
0x000E1CEC: add       r3, pc
0x000E1CEE: b         #0xe1d0c
0x000E1CF0: ldr       r3, [pc, #0xc4]
0x000E1CF2: add       r3, pc
0x000E1CF4: b         #0xe1d0c
0x000E1CF6: ldr       r3, [pc, #0xc4]
0x000E1CF8: add       r3, pc
0x000E1CFA: b         #0xe1d0c
0x000E1CFC: ldr       r3, [pc, #0xc0]
0x000E1CFE: add       r3, pc
0x000E1D00: b         #0xe1d0c
0x000E1D02: ldr       r3, [pc, #0xc0]
0x000E1D04: add       r3, pc
0x000E1D06: b         #0xe1d0c
0x000E1D08: ldr       r3, [pc, #0xbc]
0x000E1D0A: add       r3, pc
0x000E1D0C: str       r3, [sp]
0x000E1D0E: mov.w     r0, #0x154
0x000E1D12: ldr       r3, [pc, #0xb8]
0x000E1D14: movs      r1, #0
0x000E1D16: movs      r2, #3
0x000E1D18: add       r3, pc
0x000E1D1A: bl        #0xe1a14
0x000E1D1E: str.w     r4, [sl]
0x000E1D22: b         #0xe1d2c
0x000E1D24: mov       r0, r7
0x000E1D26: blx       #0xcd804
0x000E1D2A: b         #0xe1d34
0x000E1D2C: mov       r0, r7
0x000E1D2E: blx       #0xcd804
0x000E1D32: b         #0xe1d3e
0x000E1D34: add.w     r0, r7, #8
0x000E1D38: blx       #0xcd804
0x000E1D3C: b         #0xe1d48
0x000E1D3E: add.w     r0, r7, #8
0x000E1D42: blx       #0xcd804
0x000E1D46: b         #0xe1d64
0x000E1D48: adds      r5, #1
0x000E1D4A: cmp       r5, sb
0x000E1D4C: blt       #0xe1c58
0x000E1D4E: ldr       r3, [pc, #0x80]
0x000E1D50: mov.w     r0, #0x154
0x000E1D54: movs      r1, #0
0x000E1D56: movs      r2, #1
0x000E1D58: add       r3, pc
0x000E1D5A: bl        #0xe1a14
0x000E1D5E: movs      r6, #1
0x000E1D60: b         #0xe1d64
0x000E1D62: movs      r6, #2
0x000E1D64: add.w     r0, r7, #0x10
0x000E1D68: blx       #0xcd804
0x000E1D6C: mov       r0, r6
0x000E1D6E: add.w     r7, r7, #0x18
0x000E1D72: mov       sp, r7
0x000E1D74: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
0x000E1D78: mov       r0, r7
0x000E1D7A: blx       #0xcd804
0x000E1D7E: b         #0xe1d80
0x000E1D80: add.w     r0, r7, #8
0x000E1D84: blx       #0xcd804
0x000E1D88: b         #0xe1d8a
0x000E1D8A: add.w     r0, r7, #0x10
0x000E1D8E: blx       #0xcd804
0x000E1D92: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E1D96: nop       
0x000E1D98: movs      r1, r0
0x000E1D9A: asrs      r0, r0, #8
0x000E1D9C: str       r2, [r5, r3]
0x000E1D9E: movs      r7, r0
0x000E1DA0: str       r3, [r6, r4]
0x000E1DA2: movs      r7, r0
0x000E1DA4: str       r4, [r6, r5]
0x000E1DA6: movs      r7, r0
0x000E1DA8: str       r7, [r5, r5]
0x000E1DAA: movs      r7, r0
0x000E1DAC: str       r0, [r2, r0]
0x000E1DAE: movs      r7, r0
0x000E1DB0: add       r6, sp, #0x31c
0x000E1DB2: movs      r2, r1
0x000E1DB4: ldr       r7, [pc, #0x330]
0x000E1DB6: movs      r7, r0
0x000E1DB8: ldr       r7, [pc, #0x344]
0x000E1DBA: movs      r7, r0
0x000E1DBC: ldr       r7, [pc, #0x358]
0x000E1DBE: movs      r7, r0
0x000E1DC0: ldr       r7, [pc, #0x36c]
0x000E1DC2: movs      r7, r0
0x000E1DC4: ldr       r7, [pc, #0x374]
0x000E1DC6: movs      r7, r0
0x000E1DC8: ldr       r7, [pc, #0x37c]
0x000E1DCA: movs      r7, r0
0x000E1DCC: str       r7, [r4, r5]
0x000E1DCE: movs      r7, r0
0x000E1DD0: str       r7, [r2, r5]
0x000E1DD2: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera18setInitCameraPatchEv

~~~asm
0x000E1DD4: push      {r4, r5, r6, r7, lr}
0x000E1DD6: movs      r4, #0
0x000E1DD8: sub       sp, #0x1c
0x000E1DDA: movs      r0, #1
0x000E1DDC: mov       r1, r4
0x000E1DDE: add       r7, sp, #0x18
0x000E1DE0: mov       r2, r4
0x000E1DE2: mov       r3, r4
0x000E1DE4: str       r4, [sp]
0x000E1DE6: str       r4, [sp, #4]
0x000E1DE8: str       r4, [sp, #8]
0x000E1DEA: str       r4, [sp, #0xc]
0x000E1DEC: str       r4, [sp, #0x10]
0x000E1DEE: str       r4, [sp, #0x14]
0x000E1DF0: blx       #0xd02fc ; PLT -> _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter12setRgbMatrixEiiiiiiiiii [GOT 0x001C6B3C]
0x000E1DF4: mov       r5, r0
0x000E1DF6: cbz       r0, #0xe1e0c
0x000E1DF8: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000E1DFC: ldr       r3, [pc, #0x7c]
0x000E1DFE: mov       r1, r4
0x000E1E00: movs      r2, #1
0x000E1E02: add       r3, pc
0x000E1E04: str       r0, [sp]
0x000E1E06: mov.w     r0, #0x154
0x000E1E0A: b         #0xe1e6e
0x000E1E0C: mov       r1, r0
0x000E1E0E: mov       r2, r0
0x000E1E10: mov       r3, r0
0x000E1E12: str       r0, [sp]
0x000E1E14: mov       r6, r0
0x000E1E16: str       r0, [sp, #4]
0x000E1E18: blx       #0xccfa0
0x000E1E1C: mov       r5, r0
0x000E1E1E: cbz       r0, #0xe1e34
0x000E1E20: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000E1E24: ldr       r3, [pc, #0x58]
0x000E1E26: mov       r1, r4
0x000E1E28: movs      r2, #1
0x000E1E2A: add       r3, pc
0x000E1E2C: str       r0, [sp]
0x000E1E2E: mov.w     r0, #0x154
0x000E1E32: b         #0xe1e6e
0x000E1E34: blx       #0xd1ed4 ; PLT -> _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter24setPictureControlEvShiftEi [GOT 0x001C7444]
0x000E1E38: mov       r5, r0
0x000E1E3A: cbz       r0, #0xe1e50
0x000E1E3C: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000E1E40: ldr       r3, [pc, #0x40]
0x000E1E42: mov       r1, r6
0x000E1E44: movs      r2, #1
0x000E1E46: add       r3, pc
0x000E1E48: str       r0, [sp]
0x000E1E4A: mov.w     r0, #0x154
0x000E1E4E: b         #0xe1e6e
0x000E1E50: mov       r1, r5
0x000E1E52: movs      r0, #1
0x000E1E54: blx       #0xcdd54
0x000E1E58: mov       r5, r0
0x000E1E5A: cbz       r0, #0xe1e72
0x000E1E5C: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000E1E60: ldr       r3, [pc, #0x24]
0x000E1E62: mov       r1, r4
0x000E1E64: movs      r2, #1
0x000E1E66: add       r3, pc
0x000E1E68: str       r0, [sp]
0x000E1E6A: mov.w     r0, #0x154
0x000E1E6E: bl        #0xe1a14
0x000E1E72: mov       r0, r5
0x000E1E74: add.w     r7, r7, #4
0x000E1E78: mov       sp, r7
0x000E1E7A: pop       {r4, r5, r6, r7, pc}
0x000E1E7C: str       r6, [r0, r4]
0x000E1E7E: movs      r7, r0
0x000E1E80: str       r2, [r7, r4]
0x000E1E82: movs      r7, r0
0x000E1E84: str       r3, [r7, r5]
0x000E1E86: movs      r7, r0
0x000E1E88: str       r3, [r0, r7]
0x000E1E8A: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera21setExtendedGammaTableEiibb

~~~asm
0x000E1EB6: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E1EBA: mov       r5, r0
0x000E1EBC: add       r7, sp, #0
0x000E1EBE: movs      r0, #0x10
0x000E1EC0: mov       r6, r1
0x000E1EC2: mov       r8, r2
0x000E1EC4: mov       sb, r3
0x000E1EC6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E1ECA: mov       r4, r0
0x000E1ECC: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E1ED0: movs      r0, #0x10
0x000E1ED2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E1ED6: mov       r1, r5
0x000E1ED8: mov       sl, r0
0x000E1EDA: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E1EDE: mov       r2, sl
0x000E1EE0: mov       r0, r4
0x000E1EE2: movw      r1, #0x101
0x000E1EE6: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E1EEA: movs      r0, #0x10
0x000E1EEC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E1EF0: mov       r1, r6
0x000E1EF2: mov       r5, r0
0x000E1EF4: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E1EF8: mov       r2, r5
0x000E1EFA: mov       r0, r4
0x000E1EFC: movw      r1, #0x251
0x000E1F00: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E1F04: movs      r0, #0x10
0x000E1F06: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E1F0A: cmp.w     r8, #0
0x000E1F0E: ite       eq
0x000E1F10: moveq     r1, #1
0x000E1F12: movne     r1, #2
0x000E1F14: mov       r5, r0
0x000E1F16: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E1F1A: mov       r2, r5
0x000E1F1C: mov       r0, r4
0x000E1F1E: movw      r1, #0x252
0x000E1F22: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E1F26: movs      r0, #0x10
0x000E1F28: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E1F2C: cmp.w     sb, #0
0x000E1F30: ite       eq
0x000E1F32: moveq     r1, #1
0x000E1F34: movne     r1, #2
0x000E1F36: mov       r5, r0
0x000E1F38: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E1F3C: mov       r0, r4
0x000E1F3E: mov       r2, r5
0x000E1F40: movw      r1, #0x253
0x000E1F44: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E1F48: movs      r0, #0x13
0x000E1F4A: movs      r1, #0x14
0x000E1F4C: mov       r2, r4
0x000E1F4E: pop.w     {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E1F52: b.w       #0xce4c4
0x000E1F56: mov       r0, r4
0x000E1F58: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E1F5C: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera22getProperExposureLevelEi

~~~asm
0x000E1F60: push.w    {r4, r5, r6, r7, r8, lr}
0x000E1F64: mov       r5, r0
0x000E1F66: add       r7, sp, #0
0x000E1F68: movs      r0, #0x10
0x000E1F6A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E1F6E: mov       r4, r0
0x000E1F70: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E1F74: movs      r0, #0x10
0x000E1F76: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E1F7A: mov       r1, r5
0x000E1F7C: mov       r6, r0
0x000E1F7E: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E1F82: mov       r0, r4
0x000E1F84: mov       r2, r6
0x000E1F86: movw      r1, #0x101
0x000E1F8A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E1F8E: movs      r0, #0x13
0x000E1F90: movs      r1, #0xe
0x000E1F92: mov       r2, r4
0x000E1F94: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E1F98: b.w       #0xce4c4
0x000E1F9C: mov       r0, r4
0x000E1F9E: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E1FA2: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera21setForceExposureLevelEii

~~~asm
0x000E1FA6: push.w    {r4, r5, r6, r7, r8, lr}
0x000E1FAA: mov       r5, r0
0x000E1FAC: add       r7, sp, #0
0x000E1FAE: movs      r0, #0x10
0x000E1FB0: mov       r6, r1
0x000E1FB2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E1FB6: mov       r4, r0
0x000E1FB8: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E1FBC: movs      r0, #0x10
0x000E1FBE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E1FC2: mov       r1, r5
0x000E1FC4: mov       r8, r0
0x000E1FC6: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E1FCA: mov       r2, r8
0x000E1FCC: mov       r0, r4
0x000E1FCE: movw      r1, #0x101
0x000E1FD2: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E1FD6: movs      r0, #0x10
0x000E1FD8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E1FDC: mov       r1, r6
0x000E1FDE: mov       r5, r0
0x000E1FE0: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E1FE4: mov       r0, r4
0x000E1FE6: mov       r2, r5
0x000E1FE8: movw      r1, #0x216
0x000E1FEC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E1FF0: movs      r0, #0x13
0x000E1FF2: movs      r1, #0xf
0x000E1FF4: mov       r2, r4
0x000E1FF6: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E1FFA: b.w       #0xce4c4
0x000E1FFE: mov       r0, r4
0x000E2000: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E2004: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera27setForceExposureControlModeEii

~~~asm
0x000E2008: push.w    {r4, r5, r6, r7, r8, lr}
0x000E200C: mov       r5, r0
0x000E200E: add       r7, sp, #0
0x000E2010: movs      r0, #0x10
0x000E2012: mov       r6, r1
0x000E2014: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2018: mov       r4, r0
0x000E201A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E201E: movs      r0, #0x10
0x000E2020: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2024: mov       r1, r5
0x000E2026: mov       r8, r0
0x000E2028: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E202C: mov       r2, r8
0x000E202E: mov       r0, r4
0x000E2030: movw      r1, #0x101
0x000E2034: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2038: movs      r0, #0x10
0x000E203A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E203E: mov       r1, r6
0x000E2040: mov       r5, r0
0x000E2042: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2046: mov       r0, r4
0x000E2048: mov       r2, r5
0x000E204A: movw      r1, #0x215
0x000E204E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2052: movs      r0, #0x13
0x000E2054: movs      r1, #0xd
0x000E2056: mov       r2, r4
0x000E2058: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E205C: b.w       #0xce4c4
0x000E2060: mov       r0, r4
0x000E2062: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E2066: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera11setApscModeEi

~~~asm
0x000E206A: push.w    {r4, r5, r6, r7, r8, lr}
0x000E206E: mov       r5, r0
0x000E2070: add       r7, sp, #0
0x000E2072: movs      r0, #0x10
0x000E2074: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2078: mov       r4, r0
0x000E207A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E207E: movs      r0, #0x10
0x000E2080: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2084: mov       r1, r5
0x000E2086: mov       r6, r0
0x000E2088: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E208C: mov       r0, r4
0x000E208E: mov       r2, r6
0x000E2090: movw      r1, #0x3ea
0x000E2094: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2098: movs      r0, #2
0x000E209A: movs      r1, #0x86
0x000E209C: mov       r2, r4
0x000E209E: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E20A2: b.w       #0xce4c4
0x000E20A6: mov       r0, r4
0x000E20A8: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E20AC: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera27setEzoomSuperResolutionModeEi

~~~asm
0x000E20B0: push.w    {r4, r5, r6, r7, r8, lr}
0x000E20B4: mov       r5, r0
0x000E20B6: add       r7, sp, #0
0x000E20B8: movs      r0, #0x10
0x000E20BA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E20BE: mov       r4, r0
0x000E20C0: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E20C4: movs      r0, #0x10
0x000E20C6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E20CA: mov       r1, r5
0x000E20CC: mov       r6, r0
0x000E20CE: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E20D2: mov       r0, r4
0x000E20D4: mov       r2, r6
0x000E20D6: movw      r1, #0x2df
0x000E20DA: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E20DE: movs      r0, #2
0x000E20E0: movs      r1, #0x62
0x000E20E2: mov       r2, r4
0x000E20E4: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E20E8: b.w       #0xce4c4
0x000E20EC: mov       r0, r4
0x000E20EE: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E20F2: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera12setEzoomModeEi

~~~asm
0x000E20F6: push.w    {r4, r5, r6, r7, r8, lr}
0x000E20FA: mov       r5, r0
0x000E20FC: add       r7, sp, #0
0x000E20FE: movs      r0, #0x10
0x000E2100: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2104: mov       r4, r0
0x000E2106: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E210A: movs      r0, #0x10
0x000E210C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2110: mov       r1, r5
0x000E2112: mov       r6, r0
0x000E2114: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2118: mov       r0, r4
0x000E211A: mov       r2, r6
0x000E211C: movw      r1, #0x133
0x000E2120: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2124: movs      r0, #2
0x000E2126: movs      r1, #9
0x000E2128: mov       r2, r4
0x000E212A: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E212E: b.w       #0xce4c4
0x000E2132: mov       r0, r4
0x000E2134: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E2138: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera18setZoomDriveAssignEi

~~~asm
0x000E213C: push.w    {r4, r5, r6, r7, r8, lr}
0x000E2140: mov       r5, r0
0x000E2142: add       r7, sp, #0
0x000E2144: movs      r0, #0x10
0x000E2146: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E214A: mov       r4, r0
0x000E214C: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E2150: movs      r0, #0x10
0x000E2152: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2156: mov       r1, r5
0x000E2158: mov       r6, r0
0x000E215A: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E215E: mov       r0, r4
0x000E2160: mov       r2, r6
0x000E2162: movw      r1, #0x405
0x000E2166: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E216A: movs      r0, #2
0x000E216C: movs      r1, #0x8d
0x000E216E: mov       r2, r4
0x000E2170: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E2174: b.w       #0xce4c4
0x000E2178: mov       r0, r4
0x000E217A: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E217E: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera13exeDirectZoomEi

~~~asm
0x000E2182: push.w    {r4, r5, r6, r7, r8, lr}
0x000E2186: mov       r5, r0
0x000E2188: add       r7, sp, #0
0x000E218A: movs      r0, #0x10
0x000E218C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2190: mov       r4, r0
0x000E2192: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E2196: movs      r0, #0x10
0x000E2198: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E219C: mov       r1, r5
0x000E219E: mov       r6, r0
0x000E21A0: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E21A4: mov       r0, r4
0x000E21A6: mov       r2, r6
0x000E21A8: movw      r1, #0x357
0x000E21AC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E21B0: movs      r0, #2
0x000E21B2: movs      r1, #0x75
0x000E21B4: mov       r2, r4
0x000E21B6: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E21BA: b.w       #0xce4c4
0x000E21BE: mov       r0, r4
0x000E21C0: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E21C4: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera12exeZoomDriveEiii

~~~asm
0x000E21C8: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E21CC: mov       r6, r0
0x000E21CE: add       r7, sp, #0
0x000E21D0: movs      r0, #0x10
0x000E21D2: mov       r5, r1
0x000E21D4: mov       r8, r2
0x000E21D6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E21DA: mov       r4, r0
0x000E21DC: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E21E0: movs      r0, #0x10
0x000E21E2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E21E6: mov       r1, r6
0x000E21E8: mov       sb, r0
0x000E21EA: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E21EE: mov       r2, sb
0x000E21F0: movw      r1, #0x402
0x000E21F4: mov       r0, r4
0x000E21F6: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E21FA: movs      r0, #0x10
0x000E21FC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2200: mov       r1, r5
0x000E2202: mov       r6, r0
0x000E2204: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2208: mov       r0, r4
0x000E220A: movw      r1, #0x111
0x000E220E: mov       r2, r6
0x000E2210: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2214: cbz       r5, #0xe2230
0x000E2216: movs      r0, #0x10
0x000E2218: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E221C: mov       r1, r8
0x000E221E: mov       r5, r0
0x000E2220: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2224: mov       r0, r4
0x000E2226: movw      r1, #0x115
0x000E222A: mov       r2, r5
0x000E222C: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2230: movs      r0, #2
0x000E2232: movs      r1, #7
0x000E2234: mov       r2, r4
0x000E2236: pop.w     {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E223A: b.w       #0xce4c4
0x000E223E: mov       r0, r4
0x000E2240: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E2244: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera22setFocusCheckExpansionEiSt4pairIiiE

~~~asm
0x000E2248: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x000E224C: sub       sp, #0x14
0x000E224E: add       r7, sp, #8
0x000E2250: add.w     r3, r7, #8
0x000E2254: mov       r8, r0
0x000E2256: mov.w     r0, #0x154
0x000E225A: stmdb     r3, {r1, r2}
0x000E225E: movs      r1, #0
0x000E2260: ldm.w     r7, {r5, r6}
0x000E2264: movs      r2, #3
0x000E2266: ldr       r3, [pc, #0x84]
0x000E2268: add       r3, pc
0x000E226A: stm.w     sp, {r5, r6}
0x000E226E: bl        #0xe1a14
0x000E2272: movs      r0, #0x10
0x000E2274: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2278: mov       r4, r0
0x000E227A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E227E: movs      r0, #0x10
0x000E2280: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2284: mov       r1, r8
0x000E2286: mov       sb, r0
0x000E2288: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E228C: movs      r0, #0x10
0x000E228E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2292: mov       r1, r5
0x000E2294: mov       r8, r0
0x000E2296: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E229A: movs      r0, #0x10
0x000E229C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E22A0: mov       r1, r6
0x000E22A2: mov       r5, r0
0x000E22A4: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E22A8: mov       r0, r4
0x000E22AA: mov       r2, sb
0x000E22AC: movw      r1, #0x2fa
0x000E22B0: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E22B4: mov       r0, r4
0x000E22B6: mov       r2, r8
0x000E22B8: movw      r1, #0x2fd
0x000E22BC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E22C0: mov       r0, r4
0x000E22C2: mov       r2, r5
0x000E22C4: mov.w     r1, #0x300
0x000E22C8: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E22CC: movs      r0, #2
0x000E22CE: movs      r1, #0x67
0x000E22D0: mov       r2, r4
0x000E22D2: add.w     r7, r7, #0xc
0x000E22D6: mov       sp, r7
0x000E22D8: pop.w     {r4, r5, r6, r7, r8, sb, lr}
0x000E22DC: b.w       #0xce4c4
0x000E22E0: mov       r0, r4
0x000E22E2: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E22E6: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E22EA: nop       
0x000E22EC: ldr       r6, [pc, #0x84]
0x000E22EE: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera22setFocusCheckExpansionEi

~~~asm
0x000E22F0: ldr       r3, [pc, #0x54]
0x000E22F2: movs      r1, #0
0x000E22F4: push.w    {r4, r5, r6, r7, r8, lr}
0x000E22F8: movs      r2, #3
0x000E22FA: add       r7, sp, #0
0x000E22FC: add       r3, pc
0x000E22FE: mov       r5, r0
0x000E2300: mov.w     r0, #0x154
0x000E2304: bl        #0xe1a14
0x000E2308: movs      r0, #0x10
0x000E230A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E230E: mov       r4, r0
0x000E2310: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E2314: movs      r0, #0x10
0x000E2316: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E231A: mov       r1, r5
0x000E231C: mov       r6, r0
0x000E231E: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2322: mov       r0, r4
0x000E2324: mov       r2, r6
0x000E2326: movw      r1, #0x2fa
0x000E232A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E232E: movs      r0, #2
0x000E2330: movs      r1, #0x67
0x000E2332: mov       r2, r4
0x000E2334: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E2338: b.w       #0xce4c4
0x000E233C: mov       r0, r4
0x000E233E: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E2342: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E2346: nop       
0x000E2348: ldr       r5, [pc, #0x2f4]
0x000E234A: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera9setStrobeEi

~~~asm
0x000E234C: push.w    {r4, r5, r6, r7, r8, lr}
0x000E2350: mov       r5, r0
0x000E2352: add       r7, sp, #0
0x000E2354: movs      r0, #0x10
0x000E2356: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E235A: mov       r4, r0
0x000E235C: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E2360: movs      r0, #0x10
0x000E2362: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2366: mov       r1, r5
0x000E2368: mov       r6, r0
0x000E236A: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E236E: mov       r0, r4
0x000E2370: mov       r2, r6
0x000E2372: movw      r1, #0x229
0x000E2376: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E237A: movs      r0, #3
0x000E237C: movs      r1, #0x4a
0x000E237E: mov       r2, r4
0x000E2380: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E2384: b.w       #0xce4c4
0x000E2388: mov       r0, r4
0x000E238A: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E238E: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera18afmfChangeForMovieEi

~~~asm
0x000E2392: push.w    {r4, r5, r6, r7, r8, lr}
0x000E2396: mov       r5, r0
0x000E2398: add       r7, sp, #0
0x000E239A: movs      r0, #0x10
0x000E239C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E23A0: mov       r4, r0
0x000E23A2: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E23A6: movs      r0, #0x10
0x000E23A8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E23AC: mov       r1, r5
0x000E23AE: mov       r6, r0
0x000E23B0: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E23B4: mov       r0, r4
0x000E23B6: mov       r2, r6
0x000E23B8: movw      r1, #0x205
0x000E23BC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E23C0: movs      r0, #0x15
0x000E23C2: movs      r1, #6
0x000E23C4: mov       r2, r4
0x000E23C6: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E23CA: b.w       #0xce4c4
0x000E23CE: mov       r0, r4
0x000E23D0: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E23D4: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera18afmfChangeForStillEi

~~~asm
0x000E23D8: push.w    {r4, r5, r6, r7, r8, lr}
0x000E23DC: mov       r5, r0
0x000E23DE: add       r7, sp, #0
0x000E23E0: movs      r0, #0x10
0x000E23E2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E23E6: mov       r4, r0
0x000E23E8: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E23EC: movs      r0, #0x10
0x000E23EE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E23F2: mov       r1, r5
0x000E23F4: mov       r6, r0
0x000E23F6: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E23FA: mov       r0, r4
0x000E23FC: mov       r2, r6
0x000E23FE: mov.w     r1, #0x244
0x000E2402: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2406: movs      r0, #3
0x000E2408: movs      r1, #0x50
0x000E240A: mov       r2, r4
0x000E240C: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E2410: b.w       #0xce4c4
0x000E2414: mov       r0, r4
0x000E2416: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E241A: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForMovieEii

~~~asm
0x000E241E: push.w    {r4, r5, r6, r7, r8, lr}
0x000E2422: mov       r5, r0
0x000E2424: add       r7, sp, #0
0x000E2426: movs      r0, #0x10
0x000E2428: mov       r6, r1
0x000E242A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E242E: mov       r4, r0
0x000E2430: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E2434: movs      r0, #0x10
0x000E2436: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E243A: mov       r1, r5
0x000E243C: mov       r8, r0
0x000E243E: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2442: movs      r0, #0x10
0x000E2444: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2448: mov       r1, r6
0x000E244A: mov       r5, r0
0x000E244C: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2450: mov       r0, r4
0x000E2452: mov       r2, r8
0x000E2454: movw      r1, #0x203
0x000E2458: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E245C: mov       r0, r4
0x000E245E: mov       r2, r5
0x000E2460: mov.w     r1, #0x204
0x000E2464: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2468: movs      r0, #0x15
0x000E246A: movs      r1, #5
0x000E246C: mov       r2, r4
0x000E246E: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E2472: b.w       #0xce4c4
0x000E2476: mov       r0, r4
0x000E2478: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E247C: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForStillEii

~~~asm
0x000E2480: push.w    {r4, r5, r6, r7, r8, lr}
0x000E2484: mov       r5, r0
0x000E2486: add       r7, sp, #0
0x000E2488: movs      r0, #0x10
0x000E248A: mov       r6, r1
0x000E248C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2490: mov       r4, r0
0x000E2492: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E2496: movs      r0, #0x10
0x000E2498: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E249C: mov       r1, r5
0x000E249E: mov       r8, r0
0x000E24A0: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E24A4: movs      r0, #0x10
0x000E24A6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E24AA: mov       r1, r6
0x000E24AC: mov       r5, r0
0x000E24AE: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E24B2: mov       r0, r4
0x000E24B4: mov       r2, r8
0x000E24B6: movw      r1, #0x242
0x000E24BA: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E24BE: mov       r0, r4
0x000E24C0: mov       r2, r5
0x000E24C2: movw      r1, #0x243
0x000E24C6: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E24CA: movs      r0, #3
0x000E24CC: movs      r1, #0x4f
0x000E24CE: mov       r2, r4
0x000E24D0: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E24D4: b.w       #0xce4c4
0x000E24D8: mov       r0, r4
0x000E24DA: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E24DE: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera16setContentTargetEii

~~~asm
0x000E24E4: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E24E8: mov       r5, r0
0x000E24EA: add       r7, sp, #0
0x000E24EC: movs      r0, #0x10
0x000E24EE: mov       r6, r1
0x000E24F0: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E24F4: mov       r4, r0
0x000E24F6: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E24FA: movs      r0, #0x10
0x000E24FC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2500: mov       r1, r5
0x000E2502: mov       sb, r0
0x000E2504: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2508: movs      r0, #0x10
0x000E250A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E250E: mov       r1, r6
0x000E2510: mov       r8, r0
0x000E2512: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2516: mov       r0, r4
0x000E2518: ldr       r1, [pc, #0x78]
0x000E251A: mov       r2, sb
0x000E251C: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2520: mov       r0, r4
0x000E2522: ldr       r1, [pc, #0x74]
0x000E2524: mov       r2, r8
0x000E2526: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E252A: cmp       r5, #1
0x000E252C: bne       #0xe257a
0x000E252E: blx       #0xd3224
0x000E2532: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000E2536: movw      r1, #0x5055
0x000E253A: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000E253E: mov       r6, r0
0x000E2540: cbz       r0, #0xe257a
0x000E2542: movs      r0, #0x10
0x000E2544: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2548: mov       r1, r5
0x000E254A: mov       r8, r0
0x000E254C: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2550: mov       r2, r8
0x000E2552: ldr       r1, [pc, #0x48]
0x000E2554: mov       r0, r4
0x000E2556: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E255A: mov       r0, r6
0x000E255C: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000E2560: mov       r6, r0
0x000E2562: movs      r0, #0x10
0x000E2564: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2568: mov       r1, r6
0x000E256A: mov       r5, r0
0x000E256C: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2570: mov       r0, r4
0x000E2572: ldr       r1, [pc, #0x2c]
0x000E2574: mov       r2, r5
0x000E2576: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E257A: movs      r0, #3
0x000E257C: mov.w     r1, #0xf00
0x000E2580: mov       r2, r4
0x000E2582: pop.w     {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E2586: b.w       #0xce4c4
0x000E258A: mov       r0, r4
0x000E258C: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E2590: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E2594: movs      r1, r0
0x000E2596: asrs      r0, r0, #8
0x000E2598: movs      r2, r0
0x000E259A: asrs      r0, r0, #8
0x000E259C: movs      r3, r1
0x000E259E: asrs      r0, r0, #8
0x000E25A0: movs      r4, r1
0x000E25A2: asrs      r0, r0, #8
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera24selfTimerCountDownCancelEb

~~~asm
0x000E25A4: push.w    {r4, r5, r6, r7, r8, lr}
0x000E25A8: mov       r5, r0
0x000E25AA: add       r7, sp, #0
0x000E25AC: movs      r0, #0x10
0x000E25AE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E25B2: mov       r4, r0
0x000E25B4: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E25B8: movs      r0, #0x10
0x000E25BA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E25BE: movs      r1, #0
0x000E25C0: mov       r8, r0
0x000E25C2: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E25C6: cbz       r5, #0xe25d4
0x000E25C8: movs      r0, #0x10
0x000E25CA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E25CE: movs      r1, #1
0x000E25D0: mov       r6, r0
0x000E25D2: b         #0xe25de
0x000E25D4: movs      r0, #0x10
0x000E25D6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E25DA: mov       r1, r5
0x000E25DC: mov       r6, r0
0x000E25DE: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E25E2: mov       r0, r4
0x000E25E4: mov       r2, r8
0x000E25E6: mov.w     r1, #0x228
0x000E25EA: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E25EE: mov       r0, r4
0x000E25F0: mov       r2, r6
0x000E25F2: movw      r1, #0x267
0x000E25F6: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E25FA: movs      r0, #3
0x000E25FC: movs      r1, #0x44
0x000E25FE: mov       r2, r4
0x000E2600: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E2604: b.w       #0xce4c4
0x000E2608: mov       r0, r4
0x000E260A: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E260E: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera16setSelfTimerModeEiibb

~~~asm
0x000E2612: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E2616: sub       sp, #4
0x000E2618: mov       r6, r0
0x000E261A: add       r7, sp, #0
0x000E261C: movs      r0, #0x10
0x000E261E: mov       r8, r1
0x000E2620: mov       r5, r2
0x000E2622: mov       fp, r3
0x000E2624: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2628: mov       r4, r0
0x000E262A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E262E: movs      r0, #0x10
0x000E2630: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2634: mov       r1, r6
0x000E2636: mov       sl, r0
0x000E2638: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E263C: movs      r0, #0x10
0x000E263E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2642: mov       r1, r8
0x000E2644: mov       sb, r0
0x000E2646: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E264A: cbz       r5, #0xe2658
0x000E264C: movs      r0, #0x10
0x000E264E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2652: movs      r1, #1
0x000E2654: mov       r6, r0
0x000E2656: b         #0xe2662
0x000E2658: movs      r0, #0x10
0x000E265A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E265E: mov       r1, r5
0x000E2660: mov       r6, r0
0x000E2662: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2666: cmp.w     fp, #0
0x000E266A: beq       #0xe2678
0x000E266C: movs      r0, #0x10
0x000E266E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2672: movs      r1, #0
0x000E2674: mov       r5, r0
0x000E2676: b         #0xe2682
0x000E2678: movs      r0, #0x10
0x000E267A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E267E: movs      r1, #0xa
0x000E2680: mov       r5, r0
0x000E2682: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2686: mov       r0, r4
0x000E2688: mov       r2, sl
0x000E268A: movw      r1, #0x149
0x000E268E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2692: mov       r0, r4
0x000E2694: mov       r2, sb
0x000E2696: mov.w     r1, #0x14a
0x000E269A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E269E: mov       r0, r4
0x000E26A0: mov       r2, r6
0x000E26A2: movw      r1, #0x20d
0x000E26A6: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E26AA: mov       r0, r4
0x000E26AC: mov       r2, r5
0x000E26AE: movw      r1, #0x26a
0x000E26B2: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E26B6: movs      r0, #3
0x000E26B8: movs      r1, #0x10
0x000E26BA: mov       r2, r4
0x000E26BC: add.w     r7, r7, #4
0x000E26C0: mov       sp, r7
0x000E26C2: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E26C6: b.w       #0xce4c4
0x000E26CA: mov       r0, r4
0x000E26CC: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E26D0: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera22setExposureBracketModeEiiii

~~~asm
0x000E26D4: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E26D8: mov       sl, r3
0x000E26DA: subs      r3, r0, #2
0x000E26DC: sub       sp, #0xac
0x000E26DE: cmp       r3, #2
0x000E26E0: mov       r5, r0
0x000E26E2: add       r7, sp, #8
0x000E26E4: mov       r8, r1
0x000E26E6: mov       sb, r2
0x000E26E8: bhi       #0xe26fe
0x000E26EA: ldr       r3, [pc, #0x108]
0x000E26EC: movs      r1, #0
0x000E26EE: str       r0, [sp]
0x000E26F0: movs      r2, #1
0x000E26F2: mov.w     r0, #0x154
0x000E26F6: add       r3, pc
0x000E26F8: bl        #0xe1a14
0x000E26FC: b         #0xe27dc
0x000E26FE: movs      r0, #0x10
0x000E2700: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2704: mov       r4, r0
0x000E2706: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E270A: movs      r0, #0x10
0x000E270C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2710: mov       r1, r5
0x000E2712: mov       r6, r0
0x000E2714: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2718: mov       r0, r4
0x000E271A: mov.w     r1, #0x130
0x000E271E: mov       r2, r6
0x000E2720: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2724: cmp       r5, #5
0x000E2726: beq       #0xe27c8
0x000E2728: ldr       r1, [pc, #0xcc]
0x000E272A: adds      r0, r7, #4
0x000E272C: movs      r2, #0x9c
0x000E272E: add       r1, pc
0x000E2730: blx       #0xd0a44 ; PLT -> memcpy [GOT 0x001C6D98]
0x000E2734: movs      r3, #0
0x000E2736: mov       fp, r3
0x000E2738: b         #0xe276a
0x000E273A: cmp       r2, r8
0x000E273C: bne       #0xe2764
0x000E273E: adds      r1, r1, r3
0x000E2740: ldr       r2, [r1, #4]
0x000E2742: cmp       r2, sb
0x000E2744: bne       #0xe2764
0x000E2746: movs      r0, #0x10
0x000E2748: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E274C: movs      r3, #0xc
0x000E274E: add.w     r2, r7, #0xa0
0x000E2752: mla       r3, r3, fp, r2
0x000E2756: ldr       r1, [r3, #-0x94]
0x000E275A: mov       r5, r0
0x000E275C: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2760: cbnz      r5, #0xe27a2
0x000E2762: b         #0xe2774
0x000E2764: add.w     fp, fp, #1
0x000E2768: adds      r3, #0xc
0x000E276A: adds      r1, r7, #4
0x000E276C: ldr       r2, [r1, r3]
0x000E276E: cmp.w     r2, #-1
0x000E2772: bne       #0xe273a
0x000E2774: ldr       r3, [pc, #0x84]
0x000E2776: mov.w     r0, #0x154
0x000E277A: movs      r1, #0
0x000E277C: movs      r2, #1
0x000E277E: add       r3, pc
0x000E2780: stm.w     sp, {r8, sb}
0x000E2784: bl        #0xe1a14
0x000E2788: cbz       r6, #0xe2792
0x000E278A: ldr       r3, [r6]
0x000E278C: mov       r0, r6
0x000E278E: ldr       r3, [r3, #8]
0x000E2790: blx       r3
0x000E2792: cbz       r4, #0xe27dc
0x000E2794: mov       r0, r4
0x000E2796: blx       #0xccff8
0x000E279A: mov       r0, r4
0x000E279C: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E27A0: b         #0xe27dc
0x000E27A2: mov       r2, r5
0x000E27A4: movw      r1, #0x131
0x000E27A8: mov       r0, r4
0x000E27AA: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E27AE: movs      r0, #0x10
0x000E27B0: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E27B4: mov       r1, sl
0x000E27B6: mov       r5, r0
0x000E27B8: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E27BC: mov       r0, r4
0x000E27BE: movw      r1, #0x133
0x000E27C2: mov       r2, r5
0x000E27C4: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E27C8: movs      r0, #3
0x000E27CA: movs      r1, #0x16
0x000E27CC: mov       r2, r4
0x000E27CE: add.w     r7, r7, #0xa4
0x000E27D2: mov       sp, r7
0x000E27D4: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E27D8: b.w       #0xce4c4
0x000E27DC: movs      r0, #2
0x000E27DE: add.w     r7, r7, #0xa4
0x000E27E2: mov       sp, r7
0x000E27E4: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000E27E8: mov       r0, r4
0x000E27EA: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E27EE: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E27F2: nop       
0x000E27F4: ldr       r1, [pc, #0x3ac]
0x000E27F6: movs      r7, r0
0x000E27F8: add       lr, sp, lr
0x000E27FA: movs      r7, r0
0x000E27FC: ldr       r1, [pc, #0x2e4]
0x000E27FE: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera14setBracketModeEiii

~~~asm
0x000E2800: cmp       r0, #1
0x000E2802: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x000E2806: sub       sp, #0xc
0x000E2808: mov       r4, r0
0x000E280A: add       r7, sp, #8
0x000E280C: mov       r8, r1
0x000E280E: mov       r6, r2
0x000E2810: bhi       #0xe2830
0x000E2812: ldr       r3, [pc, #0xa0]
0x000E2814: movs      r1, #0
0x000E2816: str       r0, [sp]
0x000E2818: movs      r2, #1
0x000E281A: mov.w     r0, #0x154
0x000E281E: add       r3, pc
0x000E2820: bl        #0xe1a14
0x000E2824: movs      r0, #2
0x000E2826: add.w     r7, r7, #4
0x000E282A: mov       sp, r7
0x000E282C: pop.w     {r4, r5, r6, r7, r8, sb, pc}
0x000E2830: movs      r0, #0x10
0x000E2832: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2836: mov       r5, r0
0x000E2838: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E283C: movs      r0, #0x10
0x000E283E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2842: mov       r1, r4
0x000E2844: mov       sb, r0
0x000E2846: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E284A: mov       r0, r5
0x000E284C: mov.w     r1, #0x130
0x000E2850: mov       r2, sb
0x000E2852: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2856: cmp       r4, #2
0x000E2858: bne       #0xe2876
0x000E285A: movs      r0, #0x10
0x000E285C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2860: mov       r1, r6
0x000E2862: mov       r4, r0
0x000E2864: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2868: mov       r0, r5
0x000E286A: movw      r1, #0x133
0x000E286E: mov       r2, r4
0x000E2870: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2874: b         #0xe287a
0x000E2876: cmp       r4, #5
0x000E2878: beq       #0xe2894
0x000E287A: movs      r0, #0x10
0x000E287C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2880: mov       r1, r8
0x000E2882: mov       r4, r0
0x000E2884: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2888: mov       r0, r5
0x000E288A: mov.w     r1, #0x132
0x000E288E: mov       r2, r4
0x000E2890: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2894: movs      r0, #3
0x000E2896: movs      r1, #0x16
0x000E2898: mov       r2, r5
0x000E289A: add.w     r7, r7, #4
0x000E289E: mov       sp, r7
0x000E28A0: pop.w     {r4, r5, r6, r7, r8, sb, lr}
0x000E28A4: b.w       #0xce4c4
0x000E28A8: mov       r0, r5
0x000E28AA: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E28AE: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E28B2: nop       
0x000E28B4: ldr       r1, [pc, #0x1e0]
0x000E28B6: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera12setDriveModeEibiii

~~~asm
0x000E28B8: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E28BC: sub       sp, #0xc
0x000E28BE: add       r7, sp, #0
0x000E28C0: mov       r5, r0
0x000E28C2: movs      r0, #0x10
0x000E28C4: str       r3, [r7, #4]
0x000E28C6: mov       r6, r1
0x000E28C8: ldr       r3, [r7, #0x30]
0x000E28CA: mov       fp, r2
0x000E28CC: str       r3, [r7]
0x000E28CE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E28D2: mov       r4, r0
0x000E28D4: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E28D8: movs      r0, #0x10
0x000E28DA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E28DE: mov       r1, r5
0x000E28E0: mov       sl, r0
0x000E28E2: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E28E6: cbz       r6, #0xe28f4
0x000E28E8: movs      r0, #0x10
0x000E28EA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E28EE: movs      r1, #1
0x000E28F0: mov       r8, r0
0x000E28F2: b         #0xe28fe
0x000E28F4: movs      r0, #0x10
0x000E28F6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E28FA: mov       r1, r6
0x000E28FC: mov       r8, r0
0x000E28FE: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2902: movs      r0, #0x10
0x000E2904: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2908: mov       r1, fp
0x000E290A: mov       sb, r0
0x000E290C: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2910: movs      r0, #0x10
0x000E2912: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2916: ldr       r1, [r7]
0x000E2918: mov       r6, r0
0x000E291A: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E291E: mov       r0, r4
0x000E2920: mov.w     r1, #0x12c
0x000E2924: mov       r2, sl
0x000E2926: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E292A: mov       r0, r4
0x000E292C: movw      r1, #0x202
0x000E2930: mov       r2, r8
0x000E2932: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2936: mov       r0, r4
0x000E2938: movw      r1, #0x12d
0x000E293C: mov       r2, sb
0x000E293E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2942: mov       r0, r4
0x000E2944: movw      r1, #0x12f
0x000E2948: mov       r2, r6
0x000E294A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E294E: cmp       r5, #4
0x000E2950: beq       #0xe2970
0x000E2952: cmp       r5, #9
0x000E2954: beq       #0xe2970
0x000E2956: movs      r0, #0x10
0x000E2958: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E295C: ldr       r1, [r7, #4]
0x000E295E: mov       r5, r0
0x000E2960: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2964: mov       r0, r4
0x000E2966: mov.w     r1, #0x12e
0x000E296A: mov       r2, r5
0x000E296C: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2970: movs      r0, #3
0x000E2972: movs      r1, #0x15
0x000E2974: mov       r2, r4
0x000E2976: add.w     r7, r7, #0xc
0x000E297A: mov       sp, r7
0x000E297C: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E2980: b.w       #0xce4c4
0x000E2984: mov       r0, r4
0x000E2986: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E298A: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera12saveCustomWBEi

~~~asm
0x000E2990: cmp       r0, #2
0x000E2992: push      {r4, r5, r6, r7, lr}
0x000E2994: sub       sp, #0xc
0x000E2996: add       r7, sp, #8
0x000E2998: beq       #0xe29be
0x000E299A: cmp       r0, #3
0x000E299C: beq       #0xe29a4
0x000E299E: cmp       r0, #1
0x000E29A0: bne       #0xe29a8
0x000E29A2: b         #0xe29ba
0x000E29A4: movs      r4, #0xd
0x000E29A6: b         #0xe29c0
0x000E29A8: ldr       r3, [pc, #0x58]
0x000E29AA: movs      r1, #0
0x000E29AC: str       r0, [sp]
0x000E29AE: movs      r2, #1
0x000E29B0: mov.w     r0, #0x154
0x000E29B4: add       r3, pc
0x000E29B6: bl        #0xe1a14
0x000E29BA: movs      r4, #0xb
0x000E29BC: b         #0xe29c0
0x000E29BE: movs      r4, #0xc
0x000E29C0: movs      r0, #0x10
0x000E29C2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E29C6: mov       r5, r0
0x000E29C8: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E29CC: movs      r0, #0x10
0x000E29CE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E29D2: mov       r1, r4
0x000E29D4: mov       r6, r0
0x000E29D6: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E29DA: mov       r0, r5
0x000E29DC: mov       r2, r6
0x000E29DE: movw      r1, #0x14d
0x000E29E2: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E29E6: movs      r0, #2
0x000E29E8: movs      r1, #0x15
0x000E29EA: mov       r2, r5
0x000E29EC: add.w     r7, r7, #4
0x000E29F0: mov       sp, r7
0x000E29F2: pop.w     {r4, r5, r6, r7, lr}
0x000E29F6: b.w       #0xce4c4
0x000E29FA: mov       r0, r5
0x000E29FC: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E2A00: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E2A04: ldr       r0, [pc, #0xc0]
0x000E2A06: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera15captureCustomWBEbb

~~~asm
0x000E2A08: push.w    {r4, r5, r6, r7, r8, lr}
0x000E2A0C: mov       r5, r0
0x000E2A0E: add       r7, sp, #0
0x000E2A10: movs      r0, #0x10
0x000E2A12: mov       r6, r1
0x000E2A14: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2A18: mov       r4, r0
0x000E2A1A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E2A1E: movs      r0, #0x10
0x000E2A20: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2A24: mov       r1, r5
0x000E2A26: mov       r8, r0
0x000E2A28: blx       #0xcd04c
0x000E2A2C: movs      r0, #0x10
0x000E2A2E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2A32: mov       r1, r6
0x000E2A34: mov       r5, r0
0x000E2A36: blx       #0xcd04c
0x000E2A3A: mov       r0, r4
0x000E2A3C: mov       r2, r8
0x000E2A3E: movw      r1, #0x14b
0x000E2A42: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2A46: mov       r0, r4
0x000E2A48: mov       r2, r5
0x000E2A4A: mov.w     r1, #0x14c
0x000E2A4E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2A52: movs      r0, #2
0x000E2A54: movs      r1, #0x14
0x000E2A56: mov       r2, r4
0x000E2A58: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E2A5C: b.w       #0xce4c4
0x000E2A60: mov       r0, r4
0x000E2A62: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E2A66: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera14customWBStanbyEb

~~~asm
0x000E2A6A: push.w    {r4, r5, r6, r7, r8, lr}
0x000E2A6E: mov       r5, r0
0x000E2A70: add       r7, sp, #0
0x000E2A72: movs      r0, #0x10
0x000E2A74: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2A78: mov       r4, r0
0x000E2A7A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E2A7E: cbz       r5, #0xe2a8c
0x000E2A80: movs      r0, #0x10
0x000E2A82: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2A86: movs      r1, #1
0x000E2A88: mov       r6, r0
0x000E2A8A: b         #0xe2a96
0x000E2A8C: movs      r0, #0x10
0x000E2A8E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2A92: mov       r1, r5
0x000E2A94: mov       r6, r0
0x000E2A96: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2A9A: mov       r0, r4
0x000E2A9C: mov       r2, r6
0x000E2A9E: movw      r1, #0x2de
0x000E2AA2: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2AA6: movs      r0, #2
0x000E2AA8: movs      r1, #0x61
0x000E2AAA: mov       r2, r4
0x000E2AAC: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E2AB0: b.w       #0xce4c4
0x000E2AB4: mov       r0, r4
0x000E2AB6: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E2ABA: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera9bracketAFEii

~~~asm
0x000E2ABE: push.w    {r4, r5, r6, r7, r8, lr}
0x000E2AC2: mov       r5, r0
0x000E2AC4: add       r7, sp, #0
0x000E2AC6: movs      r0, #0x10
0x000E2AC8: mov       r6, r1
0x000E2ACA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2ACE: mov       r4, r0
0x000E2AD0: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E2AD4: movs      r0, #0x10
0x000E2AD6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2ADA: mov       r1, r5
0x000E2ADC: mov       r8, r0
0x000E2ADE: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2AE2: movs      r0, #0x10
0x000E2AE4: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2AE8: mov       r1, r6
0x000E2AEA: mov       r5, r0
0x000E2AEC: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2AF0: mov       r0, r4
0x000E2AF2: mov       r2, r8
0x000E2AF4: movw      r1, #0x101
0x000E2AF8: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2AFC: mov       r0, r4
0x000E2AFE: mov       r2, r5
0x000E2B00: mov.w     r1, #0x204
0x000E2B04: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2B08: movs      r0, #0x13
0x000E2B0A: movs      r1, #4
0x000E2B0C: mov       r2, r4
0x000E2B0E: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E2B12: b.w       #0xce4c4
0x000E2B16: mov       r0, r4
0x000E2B18: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E2B1C: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera12shiftProgramEi

~~~asm
0x000E2B20: push.w    {r4, r5, r6, r7, r8, lr}
0x000E2B24: mov       r5, r0
0x000E2B26: add       r7, sp, #0
0x000E2B28: movs      r0, #0x10
0x000E2B2A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2B2E: mov       r4, r0
0x000E2B30: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E2B34: movs      r0, #0x10
0x000E2B36: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2B3A: mov       r1, r5
0x000E2B3C: mov       r6, r0
0x000E2B3E: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2B42: movs      r0, #0x10
0x000E2B44: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2B48: movs      r1, #0
0x000E2B4A: mov       r5, r0
0x000E2B4C: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2B50: mov       r0, r4
0x000E2B52: mov       r2, r6
0x000E2B54: movw      r1, #0x1b3
0x000E2B58: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2B5C: mov       r0, r4
0x000E2B5E: mov       r2, r5
0x000E2B60: mov.w     r1, #0x1b4
0x000E2B64: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2B68: movs      r0, #2
0x000E2B6A: movs      r1, #0x2f
0x000E2B6C: mov       r2, r4
0x000E2B6E: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E2B72: b.w       #0xce4c4
0x000E2B76: mov       r0, r4
0x000E2B78: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E2B7C: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera17shiftShutterSpeedEi

~~~asm
0x000E2B80: push.w    {r4, r5, r6, r7, r8, lr}
0x000E2B84: mov       r5, r0
0x000E2B86: add       r7, sp, #0
0x000E2B88: movs      r0, #0x10
0x000E2B8A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2B8E: mov       r4, r0
0x000E2B90: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E2B94: movs      r0, #0x10
0x000E2B96: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2B9A: mov       r1, r5
0x000E2B9C: mov       r6, r0
0x000E2B9E: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2BA2: mov       r0, r4
0x000E2BA4: mov       r2, r6
0x000E2BA6: mov.w     r1, #0x1a8
0x000E2BAA: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2BAE: movs      r0, #2
0x000E2BB0: movs      r1, #0x2c
0x000E2BB2: mov       r2, r4
0x000E2BB4: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E2BB8: b.w       #0xce4c4
0x000E2BBC: mov       r0, r4
0x000E2BBE: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E2BC2: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera11setApertureEiiii

~~~asm
0x000E2BC6: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E2BCA: sub       sp, #4
0x000E2BCC: mov       r5, r0
0x000E2BCE: add       r7, sp, #0
0x000E2BD0: movs      r0, #0x10
0x000E2BD2: mov       r6, r1
0x000E2BD4: mov       r8, r2
0x000E2BD6: mov       fp, r3
0x000E2BD8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2BDC: mov       r4, r0
0x000E2BDE: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E2BE2: movs      r0, #0x10
0x000E2BE4: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2BE8: mov       r1, r5
0x000E2BEA: mov       sl, r0
0x000E2BEC: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2BF0: movs      r0, #0x10
0x000E2BF2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2BF6: mov       r1, r6
0x000E2BF8: mov       sb, r0
0x000E2BFA: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2BFE: movs      r0, #0x10
0x000E2C00: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2C04: mov       r1, r8
0x000E2C06: mov       r5, r0
0x000E2C08: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2C0C: movs      r0, #0x10
0x000E2C0E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2C12: mov       r1, fp
0x000E2C14: mov       r6, r0
0x000E2C16: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2C1A: mov       r0, r4
0x000E2C1C: mov       r2, sl
0x000E2C1E: movw      r1, #0x464
0x000E2C22: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2C26: mov       r0, r4
0x000E2C28: mov       r2, sb
0x000E2C2A: movw      r1, #0x1a7
0x000E2C2E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2C32: mov       r0, r4
0x000E2C34: mov       r2, r5
0x000E2C36: movw      r1, #0x465
0x000E2C3A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2C3E: mov       r0, r4
0x000E2C40: mov       r2, r6
0x000E2C42: movw      r1, #0x469
0x000E2C46: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2C4A: movs      r0, #2
0x000E2C4C: movs      r1, #0x2d
0x000E2C4E: mov       r2, r4
0x000E2C50: add.w     r7, r7, #4
0x000E2C54: mov       sp, r7
0x000E2C56: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E2C5A: b.w       #0xce4c4
0x000E2C5E: mov       r0, r4
0x000E2C60: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E2C64: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera13shiftApertureEi

~~~asm
0x000E2C68: mov       r1, r0
0x000E2C6A: movs      r0, #0
0x000E2C6C: push      {r7, lr}
0x000E2C6E: mov       r2, r0
0x000E2C70: add       r7, sp, #0
0x000E2C72: mov       r3, r0
0x000E2C74: pop.w     {r7, lr}
0x000E2C78: b.w       #0xcae54
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera20setColorCorrectParamEiiiiii

~~~asm
0x000E2C7C: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E2C80: sub       sp, #0x24
0x000E2C82: add       r7, sp, #8
0x000E2C84: mov       sl, r1
0x000E2C86: mov       fp, r2
0x000E2C88: str       r3, [r7, #0x10]
0x000E2C8A: ldr       r3, [r7, #0x40]
0x000E2C8C: str       r0, [r7, #0x14]
0x000E2C8E: str       r3, [r7, #0xc]
0x000E2C90: ldr       r3, [r7, #0x44]
0x000E2C92: str       r3, [r7, #8]
0x000E2C94: blx       #0xd3224
0x000E2C98: blx       #0xd0438 ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getSystemModelGroupEv [GOT 0x001C6BA4]
0x000E2C9C: movs      r1, #2
0x000E2C9E: movs      r2, #0x8e
0x000E2CA0: blx       #0xca78c ; PLT -> _ZNK12SCALARDAEMON16SystemModelGroup18getSystemModelInfoENS_9SYS_MODELEj [GOT 0x001C4DA0]
0x000E2CA4: mov       r5, r0
0x000E2CA6: cbnz      r0, #0xe2cbc
0x000E2CA8: ldr       r3, [pc, #0x358]
0x000E2CAA: mov.w     r0, #0x154
0x000E2CAE: mov       r1, r5
0x000E2CB0: movs      r2, #1
0x000E2CB2: add       r3, pc
0x000E2CB4: bl        #0xe1a14
0x000E2CB8: movs      r0, #1
0x000E2CBA: b         #0xe2fee
0x000E2CBC: blx       #0xd0aa8 ; PLT -> _ZN12SCALARDAEMON15SystemModelInfo8validateEv [GOT 0x001C6DB8]
0x000E2CC0: movw      r1, #0x1273
0x000E2CC4: mov       r0, r5
0x000E2CC6: blx       #0xccb60
0x000E2CCA: movw      r1, #0x1275
0x000E2CCE: mov       r6, r0
0x000E2CD0: mov       r0, r5
0x000E2CD2: blx       #0xccb60
0x000E2CD6: ldr.w     r8, [r7, #0x14]
0x000E2CDA: cmp       r6, #0
0x000E2CDC: it        eq
0x000E2CDE: moveq     r6, #1
0x000E2CE0: cmp       r0, #0
0x000E2CE2: it        ne
0x000E2CE4: movne     r8, r0
0x000E2CE6: movs      r0, #0x10
0x000E2CE8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2CEC: mov       r4, r0
0x000E2CEE: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E2CF2: movs      r0, #0x10
0x000E2CF4: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2CF8: mov       r1, r6
0x000E2CFA: str       r0, [r7, #4]
0x000E2CFC: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2D00: movs      r0, #0x10
0x000E2D02: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2D06: mov       r1, r8
0x000E2D08: str       r0, [r7]
0x000E2D0A: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2D0E: movs      r0, #0x10
0x000E2D10: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2D14: mov       r1, sl
0x000E2D16: mov       sb, r0
0x000E2D18: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2D1C: movs      r0, #0x10
0x000E2D1E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2D22: mov       r1, fp
0x000E2D24: mov       r8, r0
0x000E2D26: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2D2A: movs      r0, #0x10
0x000E2D2C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2D30: ldr       r1, [r7, #0x10]
0x000E2D32: mov       r6, r0
0x000E2D34: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2D38: movs      r0, #0x10
0x000E2D3A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2D3E: ldr       r1, [r7, #0xc]
0x000E2D40: mov       sl, r0
0x000E2D42: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2D46: movs      r0, #0x10
0x000E2D48: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2D4C: ldr       r1, [r7, #8]
0x000E2D4E: mov       fp, r0
0x000E2D50: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2D54: mov       r0, r4
0x000E2D56: movw      r1, #0x3a9
0x000E2D5A: ldr       r2, [r7, #4]
0x000E2D5C: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2D60: ldr       r3, [r7]
0x000E2D62: mov       r0, r4
0x000E2D64: mov.w     r1, #0x3ac
0x000E2D68: mov       r2, r3
0x000E2D6A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2D6E: ldr       r3, [r7, #0x14]
0x000E2D70: cmp       r3, #1
0x000E2D72: bne       #0xe2e6a
0x000E2D74: mov       r2, sb
0x000E2D76: mov       r0, r4
0x000E2D78: movw      r1, #0x3af
0x000E2D7C: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2D80: mov       r2, r8
0x000E2D82: mov       r0, r4
0x000E2D84: movw      r1, #0x3b2
0x000E2D88: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2D8C: mov       r2, r6
0x000E2D8E: mov       r0, r4
0x000E2D90: movw      r1, #0x3b5
0x000E2D94: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2D98: mov       r2, sl
0x000E2D9A: mov       r0, r4
0x000E2D9C: mov.w     r1, #0x3b8
0x000E2DA0: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2DA4: mov       r2, fp
0x000E2DA6: mov       r0, r4
0x000E2DA8: movw      r1, #0x3bb
0x000E2DAC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2DB0: movw      r1, #0x1281
0x000E2DB4: mov       r0, r5
0x000E2DB6: blx       #0xccb60
0x000E2DBA: mov       r6, r0
0x000E2DBC: movs      r0, #0x10
0x000E2DBE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2DC2: mov       r1, r6
0x000E2DC4: mov       sl, r0
0x000E2DC6: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2DCA: movw      r1, #0x1283
0x000E2DCE: mov       r0, r5
0x000E2DD0: blx       #0xccb60
0x000E2DD4: mov       r6, r0
0x000E2DD6: movs      r0, #0x10
0x000E2DD8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2DDC: mov       r1, r6
0x000E2DDE: mov       sb, r0
0x000E2DE0: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2DE4: movw      r1, #0x1285
0x000E2DE8: mov       r0, r5
0x000E2DEA: blx       #0xccb60
0x000E2DEE: mov       r6, r0
0x000E2DF0: movs      r0, #0x10
0x000E2DF2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2DF6: mov       r1, r6
0x000E2DF8: mov       r8, r0
0x000E2DFA: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2DFE: movw      r1, #0x1287
0x000E2E02: mov       r0, r5
0x000E2E04: blx       #0xccb60
0x000E2E08: mov       fp, r0
0x000E2E0A: movs      r0, #0x10
0x000E2E0C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2E10: mov       r1, fp
0x000E2E12: mov       r6, r0
0x000E2E14: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2E18: movw      r1, #0x1289
0x000E2E1C: mov       r0, r5
0x000E2E1E: blx       #0xccb60
0x000E2E22: mov       fp, r0
0x000E2E24: movs      r0, #0x10
0x000E2E26: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2E2A: mov       r1, fp
0x000E2E2C: mov       r5, r0
0x000E2E2E: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2E32: mov       r0, r4
0x000E2E34: movw      r1, #0x3be
0x000E2E38: mov       r2, sl
0x000E2E3A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2E3E: mov       r0, r4
0x000E2E40: movw      r1, #0x3c1
0x000E2E44: mov       r2, sb
0x000E2E46: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2E4A: mov       r0, r4
0x000E2E4C: mov.w     r1, #0x3c4
0x000E2E50: mov       r2, r8
0x000E2E52: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2E56: mov       r0, r4
0x000E2E58: movw      r1, #0x3c7
0x000E2E5C: mov       r2, r6
0x000E2E5E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2E62: mov       r0, r4
0x000E2E64: movw      r1, #0x3ca
0x000E2E68: b         #0xe2f66
0x000E2E6A: ldr       r3, [r7, #0x14]
0x000E2E6C: cmp       r3, #2
0x000E2E6E: bne.w     #0xe2f80
0x000E2E72: mov       r2, sb
0x000E2E74: mov       r0, r4
0x000E2E76: movw      r1, #0x3be
0x000E2E7A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2E7E: mov       r2, r8
0x000E2E80: mov       r0, r4
0x000E2E82: movw      r1, #0x3c1
0x000E2E86: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2E8A: mov       r2, r6
0x000E2E8C: mov       r0, r4
0x000E2E8E: mov.w     r1, #0x3c4
0x000E2E92: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2E96: mov       r2, sl
0x000E2E98: mov       r0, r4
0x000E2E9A: movw      r1, #0x3c7
0x000E2E9E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2EA2: mov       r2, fp
0x000E2EA4: mov       r0, r4
0x000E2EA6: movw      r1, #0x3ca
0x000E2EAA: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2EAE: movw      r1, #0x1277
0x000E2EB2: mov       r0, r5
0x000E2EB4: blx       #0xccb60
0x000E2EB8: mov       r6, r0
0x000E2EBA: movs      r0, #0x10
0x000E2EBC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2EC0: mov       r1, r6
0x000E2EC2: mov       sl, r0
0x000E2EC4: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2EC8: movw      r1, #0x1279
0x000E2ECC: mov       r0, r5
0x000E2ECE: blx       #0xccb60
0x000E2ED2: mov       r6, r0
0x000E2ED4: movs      r0, #0x10
0x000E2ED6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2EDA: mov       r1, r6
0x000E2EDC: mov       sb, r0
0x000E2EDE: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2EE2: movw      r1, #0x127b
0x000E2EE6: mov       r0, r5
0x000E2EE8: blx       #0xccb60
0x000E2EEC: mov       r6, r0
0x000E2EEE: movs      r0, #0x10
0x000E2EF0: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2EF4: mov       r1, r6
0x000E2EF6: mov       r8, r0
0x000E2EF8: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2EFC: movw      r1, #0x127d
0x000E2F00: mov       r0, r5
0x000E2F02: blx       #0xccb60
0x000E2F06: mov       fp, r0
0x000E2F08: movs      r0, #0x10
0x000E2F0A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2F0E: mov       r1, fp
0x000E2F10: mov       r6, r0
0x000E2F12: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2F16: movw      r1, #0x127f
0x000E2F1A: mov       r0, r5
0x000E2F1C: blx       #0xccb60
0x000E2F20: mov       fp, r0
0x000E2F22: movs      r0, #0x10
0x000E2F24: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E2F28: mov       r1, fp
0x000E2F2A: mov       r5, r0
0x000E2F2C: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E2F30: mov       r0, r4
0x000E2F32: movw      r1, #0x3af
0x000E2F36: mov       r2, sl
0x000E2F38: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2F3C: mov       r0, r4
0x000E2F3E: movw      r1, #0x3b2
0x000E2F42: mov       r2, sb
0x000E2F44: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2F48: mov       r0, r4
0x000E2F4A: movw      r1, #0x3b5
0x000E2F4E: mov       r2, r8
0x000E2F50: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2F54: mov       r0, r4
0x000E2F56: mov.w     r1, #0x3b8
0x000E2F5A: mov       r2, r6
0x000E2F5C: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2F60: mov       r0, r4
0x000E2F62: movw      r1, #0x3bb
0x000E2F66: mov       r2, r5
0x000E2F68: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E2F6C: movs      r0, #2
0x000E2F6E: movs      r1, #0x7f
0x000E2F70: mov       r2, r4
0x000E2F72: add.w     r7, r7, #0x1c
0x000E2F76: mov       sp, r7
0x000E2F78: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E2F7C: b.w       #0xce4c4
0x000E2F80: cmp.w     sb, #0
0x000E2F84: beq       #0xe2f90
0x000E2F86: ldr.w     r3, [sb]
0x000E2F8A: mov       r0, sb
0x000E2F8C: ldr       r3, [r3, #8]
0x000E2F8E: blx       r3
0x000E2F90: cmp.w     r8, #0
0x000E2F94: beq       #0xe2fa0
0x000E2F96: ldr.w     r3, [r8]
0x000E2F9A: mov       r0, r8
0x000E2F9C: ldr       r3, [r3, #8]
0x000E2F9E: blx       r3
0x000E2FA0: cbz       r6, #0xe2faa
0x000E2FA2: ldr       r3, [r6]
0x000E2FA4: mov       r0, r6
0x000E2FA6: ldr       r3, [r3, #8]
0x000E2FA8: blx       r3
0x000E2FAA: cmp.w     sl, #0
0x000E2FAE: beq       #0xe2fba
0x000E2FB0: ldr.w     r3, [sl]
0x000E2FB4: mov       r0, sl
0x000E2FB6: ldr       r3, [r3, #8]
0x000E2FB8: blx       r3
0x000E2FBA: cmp.w     fp, #0
0x000E2FBE: beq       #0xe2fca
0x000E2FC0: ldr.w     r3, [fp]
0x000E2FC4: mov       r0, fp
0x000E2FC6: ldr       r3, [r3, #8]
0x000E2FC8: blx       r3
0x000E2FCA: cbz       r4, #0xe2fd8
0x000E2FCC: mov       r0, r4
0x000E2FCE: blx       #0xccff8
0x000E2FD2: mov       r0, r4
0x000E2FD4: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E2FD8: ldr       r3, [r7, #0x14]
0x000E2FDA: mov.w     r0, #0x154
0x000E2FDE: movs      r1, #0
0x000E2FE0: movs      r2, #1
0x000E2FE2: str       r3, [sp]
0x000E2FE4: ldr       r3, [pc, #0x20]
0x000E2FE6: add       r3, pc
0x000E2FE8: bl        #0xe1a14
0x000E2FEC: movs      r0, #2
0x000E2FEE: add.w     r7, r7, #0x1c
0x000E2FF2: mov       sp, r7
0x000E2FF4: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000E2FF8: mov       r0, r4
0x000E2FFA: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E2FFE: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E3002: nop       
0x000E3004: cmp       r7, lr
0x000E3006: movs      r7, r0
0x000E3008: cmp       r7, r2
0x000E300A: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera19setColorCorrectModeEii

~~~asm
0x000E300C: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E3010: sub       sp, #0x24
0x000E3012: add       r7, sp, #0
0x000E3014: mov       r8, r1
0x000E3016: mov       r6, r0
0x000E3018: blx       #0xd3224
0x000E301C: blx       #0xd0438 ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getSystemModelGroupEv [GOT 0x001C6BA4]
0x000E3020: movs      r1, #2
0x000E3022: movs      r2, #0x8e
0x000E3024: blx       #0xca78c ; PLT -> _ZNK12SCALARDAEMON16SystemModelGroup18getSystemModelInfoENS_9SYS_MODELEj [GOT 0x001C4DA0]
0x000E3028: mov       r5, r0
0x000E302A: cbnz      r0, #0xe3048
0x000E302C: ldr       r3, [pc, #0x200]
0x000E302E: mov.w     r0, #0x154
0x000E3032: mov       r1, r5
0x000E3034: movs      r2, #1
0x000E3036: add       r3, pc
0x000E3038: bl        #0xe1a14
0x000E303C: movs      r0, #1
0x000E303E: add.w     r7, r7, #0x24
0x000E3042: mov       sp, r7
0x000E3044: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000E3048: blx       #0xd0aa8 ; PLT -> _ZN12SCALARDAEMON15SystemModelInfo8validateEv [GOT 0x001C6DB8]
0x000E304C: movs      r0, #0x10
0x000E304E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3052: mov       r4, r0
0x000E3054: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3058: movs      r0, #0x10
0x000E305A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E305E: mov       r1, r6
0x000E3060: str       r0, [r7, #0x10]
0x000E3062: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3066: movs      r0, #0x10
0x000E3068: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E306C: mov       r1, r8
0x000E306E: str       r0, [r7, #0x1c]
0x000E3070: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3074: movw      r1, #0x1277
0x000E3078: mov       r0, r5
0x000E307A: blx       #0xccb60
0x000E307E: mov       r6, r0
0x000E3080: movs      r0, #0x10
0x000E3082: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3086: mov       r1, r6
0x000E3088: mov       sb, r0
0x000E308A: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E308E: movw      r1, #0x1281
0x000E3092: mov       r0, r5
0x000E3094: blx       #0xccb60
0x000E3098: mov       r6, r0
0x000E309A: movs      r0, #0x10
0x000E309C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E30A0: mov       r1, r6
0x000E30A2: str       r0, [r7, #0xc]
0x000E30A4: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E30A8: movw      r1, #0x1279
0x000E30AC: mov       r0, r5
0x000E30AE: blx       #0xccb60
0x000E30B2: mov       r6, r0
0x000E30B4: movs      r0, #0x10
0x000E30B6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E30BA: mov       r1, r6
0x000E30BC: mov       r8, r0
0x000E30BE: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E30C2: movw      r1, #0x1283
0x000E30C6: mov       r0, r5
0x000E30C8: blx       #0xccb60
0x000E30CC: mov       r6, r0
0x000E30CE: movs      r0, #0x10
0x000E30D0: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E30D4: mov       r1, r6
0x000E30D6: str       r0, [r7, #8]
0x000E30D8: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E30DC: movw      r1, #0x127b
0x000E30E0: mov       r0, r5
0x000E30E2: blx       #0xccb60
0x000E30E6: mov       sl, r0
0x000E30E8: movs      r0, #0x10
0x000E30EA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E30EE: mov       r1, sl
0x000E30F0: mov       r6, r0
0x000E30F2: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E30F6: movw      r1, #0x1285
0x000E30FA: mov       r0, r5
0x000E30FC: blx       #0xccb60
0x000E3100: mov       sl, r0
0x000E3102: movs      r0, #0x10
0x000E3104: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3108: mov       r1, sl
0x000E310A: str       r0, [r7, #0x18]
0x000E310C: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3110: movw      r1, #0x127d
0x000E3114: mov       r0, r5
0x000E3116: blx       #0xccb60
0x000E311A: mov       fp, r0
0x000E311C: movs      r0, #0x10
0x000E311E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3122: mov       r1, fp
0x000E3124: mov       sl, r0
0x000E3126: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E312A: movw      r1, #0x1287
0x000E312E: mov       r0, r5
0x000E3130: blx       #0xccb60
0x000E3134: mov       fp, r0
0x000E3136: movs      r0, #0x10
0x000E3138: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E313C: mov       r1, fp
0x000E313E: str       r0, [r7, #0x14]
0x000E3140: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3144: mov       r0, r5
0x000E3146: movw      r1, #0x127f
0x000E314A: blx       #0xccb60
0x000E314E: mov       r1, r0
0x000E3150: movs      r0, #0x10
0x000E3152: str       r1, [r7, #4]
0x000E3154: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3158: ldr       r1, [r7, #4]
0x000E315A: mov       fp, r0
0x000E315C: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3160: mov       r0, r5
0x000E3162: movw      r1, #0x1289
0x000E3166: blx       #0xccb60
0x000E316A: mov       r1, r0
0x000E316C: movs      r0, #0x10
0x000E316E: str       r1, [r7, #4]
0x000E3170: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3174: ldr       r1, [r7, #4]
0x000E3176: mov       r5, r0
0x000E3178: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E317C: mov       r0, r4
0x000E317E: ldr       r2, [r7, #0x10]
0x000E3180: movw      r1, #0x3a9
0x000E3184: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3188: mov       r0, r4
0x000E318A: ldr       r2, [r7, #0x1c]
0x000E318C: mov.w     r1, #0x3ac
0x000E3190: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3194: mov       r0, r4
0x000E3196: mov       r2, sb
0x000E3198: movw      r1, #0x3af
0x000E319C: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E31A0: mov       r0, r4
0x000E31A2: mov       r2, r8
0x000E31A4: movw      r1, #0x3b2
0x000E31A8: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E31AC: mov       r0, r4
0x000E31AE: mov       r2, r6
0x000E31B0: movw      r1, #0x3b5
0x000E31B4: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E31B8: mov       r0, r4
0x000E31BA: mov       r2, sl
0x000E31BC: mov.w     r1, #0x3b8
0x000E31C0: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E31C4: mov       r0, r4
0x000E31C6: mov       r2, fp
0x000E31C8: movw      r1, #0x3bb
0x000E31CC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E31D0: ldr       r3, [r7, #0xc]
0x000E31D2: mov       r0, r4
0x000E31D4: movw      r1, #0x3be
0x000E31D8: mov       r2, r3
0x000E31DA: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E31DE: ldr.w     ip, [r7, #8]
0x000E31E2: mov       r0, r4
0x000E31E4: movw      r1, #0x3c1
0x000E31E8: mov       r2, ip
0x000E31EA: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E31EE: mov       r0, r4
0x000E31F0: ldr       r2, [r7, #0x18]
0x000E31F2: mov.w     r1, #0x3c4
0x000E31F6: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E31FA: mov       r0, r4
0x000E31FC: ldr       r2, [r7, #0x14]
0x000E31FE: movw      r1, #0x3c7
0x000E3202: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3206: mov       r0, r4
0x000E3208: mov       r2, r5
0x000E320A: movw      r1, #0x3ca
0x000E320E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3212: movs      r0, #2
0x000E3214: movs      r1, #0x7f
0x000E3216: mov       r2, r4
0x000E3218: add.w     r7, r7, #0x24
0x000E321C: mov       sp, r7
0x000E321E: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E3222: b.w       #0xce4c4
0x000E3226: mov       r0, r4
0x000E3228: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E322C: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E3230: rors      r3, r6
0x000E3232: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera15setColorCorrectEiiiiiii

~~~asm
0x000E3234: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E3238: sub       sp, #0x24
0x000E323A: add       r7, sp, #8
0x000E323C: mov       sl, r3
0x000E323E: mov       r5, r0
0x000E3240: ldr       r3, [r7, #0x40]
0x000E3242: movs      r0, #0x10
0x000E3244: mov       fp, r1
0x000E3246: mov       r6, r2
0x000E3248: str       r3, [r7, #0x14]
0x000E324A: ldr       r3, [r7, #0x44]
0x000E324C: str       r3, [r7, #0x10]
0x000E324E: ldr       r3, [r7, #0x48]
0x000E3250: str       r3, [r7, #0xc]
0x000E3252: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3256: mov       r4, r0
0x000E3258: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E325C: movs      r0, #0x10
0x000E325E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3262: mov       r1, r5
0x000E3264: str       r0, [r7, #8]
0x000E3266: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E326A: movs      r0, #0x10
0x000E326C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3270: mov       r1, fp
0x000E3272: str       r0, [r7, #4]
0x000E3274: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3278: movs      r0, #0x10
0x000E327A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E327E: mov       r1, r6
0x000E3280: mov       sb, r0
0x000E3282: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3286: movs      r0, #0x10
0x000E3288: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E328C: mov       r1, sl
0x000E328E: mov       r8, r0
0x000E3290: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3294: movs      r0, #0x10
0x000E3296: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E329A: ldr       r1, [r7, #0x14]
0x000E329C: mov       r6, r0
0x000E329E: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E32A2: movs      r0, #0x10
0x000E32A4: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E32A8: ldr       r1, [r7, #0x10]
0x000E32AA: mov       r5, r0
0x000E32AC: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E32B0: movs      r0, #0x10
0x000E32B2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E32B6: ldr       r1, [r7, #0xc]
0x000E32B8: mov       sl, r0
0x000E32BA: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E32BE: mov       r0, r4
0x000E32C0: movw      r1, #0x3a9
0x000E32C4: ldr       r2, [r7, #8]
0x000E32C6: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E32CA: ldr       r3, [r7, #4]
0x000E32CC: mov       r0, r4
0x000E32CE: mov.w     r1, #0x3ac
0x000E32D2: mov       r2, r3
0x000E32D4: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E32D8: cmp.w     fp, #1
0x000E32DC: bne       #0xe3316
0x000E32DE: mov       r0, r4
0x000E32E0: movw      r1, #0x3af
0x000E32E4: mov       r2, sb
0x000E32E6: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E32EA: mov       r0, r4
0x000E32EC: movw      r1, #0x3b2
0x000E32F0: mov       r2, r8
0x000E32F2: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E32F6: mov       r0, r4
0x000E32F8: movw      r1, #0x3b5
0x000E32FC: mov       r2, r6
0x000E32FE: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3302: mov       r0, r4
0x000E3304: mov.w     r1, #0x3b8
0x000E3308: mov       r2, r5
0x000E330A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E330E: mov       r0, r4
0x000E3310: movw      r1, #0x3bb
0x000E3314: b         #0xe3352
0x000E3316: cmp.w     fp, #2
0x000E331A: bne       #0xe336c
0x000E331C: mov       r0, r4
0x000E331E: movw      r1, #0x3be
0x000E3322: mov       r2, sb
0x000E3324: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3328: mov       r0, r4
0x000E332A: movw      r1, #0x3c1
0x000E332E: mov       r2, r8
0x000E3330: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3334: mov       r0, r4
0x000E3336: mov.w     r1, #0x3c4
0x000E333A: mov       r2, r6
0x000E333C: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3340: mov       r0, r4
0x000E3342: movw      r1, #0x3c7
0x000E3346: mov       r2, r5
0x000E3348: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E334C: mov       r0, r4
0x000E334E: movw      r1, #0x3ca
0x000E3352: mov       r2, sl
0x000E3354: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3358: movs      r0, #2
0x000E335A: movs      r1, #0x7f
0x000E335C: mov       r2, r4
0x000E335E: add.w     r7, r7, #0x1c
0x000E3362: mov       sp, r7
0x000E3364: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E3368: b.w       #0xce4c4
0x000E336C: cmp.w     sb, #0
0x000E3370: beq       #0xe337c
0x000E3372: ldr.w     r3, [sb]
0x000E3376: mov       r0, sb
0x000E3378: ldr       r3, [r3, #8]
0x000E337A: blx       r3
0x000E337C: cmp.w     r8, #0
0x000E3380: beq       #0xe338c
0x000E3382: ldr.w     r3, [r8]
0x000E3386: mov       r0, r8
0x000E3388: ldr       r3, [r3, #8]
0x000E338A: blx       r3
0x000E338C: cbz       r6, #0xe3396
0x000E338E: ldr       r3, [r6]
0x000E3390: mov       r0, r6
0x000E3392: ldr       r3, [r3, #8]
0x000E3394: blx       r3
0x000E3396: cbz       r5, #0xe33a0
0x000E3398: ldr       r3, [r5]
0x000E339A: mov       r0, r5
0x000E339C: ldr       r3, [r3, #8]
0x000E339E: blx       r3
0x000E33A0: cmp.w     sl, #0
0x000E33A4: beq       #0xe33b0
0x000E33A6: ldr.w     r3, [sl]
0x000E33AA: mov       r0, sl
0x000E33AC: ldr       r3, [r3, #8]
0x000E33AE: blx       r3
0x000E33B0: cbz       r4, #0xe33be
0x000E33B2: mov       r0, r4
0x000E33B4: blx       #0xccff8
0x000E33B8: mov       r0, r4
0x000E33BA: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E33BE: ldr       r3, [pc, #0x28]
0x000E33C0: mov.w     r0, #0x154
0x000E33C4: movs      r1, #0
0x000E33C6: movs      r2, #1
0x000E33C8: add       r3, pc
0x000E33CA: str.w     fp, [sp]
0x000E33CE: bl        #0xe1a14
0x000E33D2: movs      r0, #2
0x000E33D4: add.w     r7, r7, #0x1c
0x000E33D8: mov       sp, r7
0x000E33DA: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000E33DE: mov       r0, r4
0x000E33E0: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E33E4: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E33E8: subs      r7, #0xa
0x000E33EA: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera14touchSpotColorERSt4pairIiiE

~~~asm
0x000E33EC: push.w    {r4, r5, r6, r7, r8, lr}
0x000E33F0: mov       r5, r0
0x000E33F2: add       r7, sp, #0
0x000E33F4: movs      r0, #0x10
0x000E33F6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E33FA: mov       r4, r0
0x000E33FC: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3400: movs      r0, #0x14
0x000E3402: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3406: ldm.w     r5, {r1, r2}
0x000E340A: mov       r6, r0
0x000E340C: blx       #0xce130 ; PLT -> _ZN8PrmPointC1Eii [GOT 0x001C6044]
0x000E3410: mov       r0, r4
0x000E3412: mov       r2, r6
0x000E3414: movw      r1, #0x3a2
0x000E3418: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E341C: movs      r0, #2
0x000E341E: movs      r1, #0x80
0x000E3420: mov       r2, r4
0x000E3422: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E3426: b.w       #0xce4c4
0x000E342A: mov       r0, r4
0x000E342C: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E3430: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera22setFaceDetectionNotifyEibi

~~~asm
0x000E3434: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E3438: mov       r5, r0
0x000E343A: add       r7, sp, #0
0x000E343C: movs      r0, #0x10
0x000E343E: mov       r6, r1
0x000E3440: mov       r8, r2
0x000E3442: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3446: mov       r4, r0
0x000E3448: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E344C: movs      r0, #0x10
0x000E344E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3452: mov       r1, r5
0x000E3454: mov       sl, r0
0x000E3456: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E345A: movs      r0, #0x10
0x000E345C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3460: mov       r1, r6
0x000E3462: mov       sb, r0
0x000E3464: blx       #0xcd04c
0x000E3468: movs      r0, #0x10
0x000E346A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E346E: mov       r1, r8
0x000E3470: mov       r5, r0
0x000E3472: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3476: mov       r0, r4
0x000E3478: mov       r2, sl
0x000E347A: movw      r1, #0x101
0x000E347E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3482: mov       r0, r4
0x000E3484: mov       r2, sb
0x000E3486: mov.w     r1, #0x200
0x000E348A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E348E: mov       r0, r4
0x000E3490: mov       r2, r5
0x000E3492: movw      r1, #0x201
0x000E3496: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E349A: movs      r0, #0x13
0x000E349C: movs      r1, #2
0x000E349E: mov       r2, r4
0x000E34A0: pop.w     {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E34A4: b.w       #0xce4c4
0x000E34A8: mov       r0, r4
0x000E34AA: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E34AE: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera12setAviewTimeEi

~~~asm
0x000E34B2: push.w    {r4, r5, r6, r7, r8, lr}
0x000E34B6: mov       r5, r0
0x000E34B8: add       r7, sp, #0
0x000E34BA: movs      r0, #0x10
0x000E34BC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E34C0: mov       r4, r0
0x000E34C2: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E34C6: movs      r0, #0x10
0x000E34C8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E34CC: mov       r1, r5
0x000E34CE: mov       r6, r0
0x000E34D0: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E34D4: mov       r0, r4
0x000E34D6: mov       r2, r6
0x000E34D8: movw      r1, #0x10b
0x000E34DC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E34E0: movs      r0, #3
0x000E34E2: movs      r1, #0x12
0x000E34E4: mov       r2, r4
0x000E34E6: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E34EA: b.w       #0xce4c4
0x000E34EE: mov       r0, r4
0x000E34F0: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E34F4: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera16setFileEventModeEii

~~~asm
0x000E34F8: push.w    {r4, r5, r6, r7, r8, lr}
0x000E34FC: mov       r5, r0
0x000E34FE: add       r7, sp, #0
0x000E3500: movs      r0, #0x10
0x000E3502: mov       r6, r1
0x000E3504: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3508: mov       r4, r0
0x000E350A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E350E: movs      r0, #0x10
0x000E3510: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3514: mov       r1, r5
0x000E3516: mov       r8, r0
0x000E3518: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E351C: movs      r0, #0x10
0x000E351E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3522: mov       r1, r6
0x000E3524: mov       r5, r0
0x000E3526: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E352A: mov       r0, r4
0x000E352C: mov       r2, r8
0x000E352E: movw      r1, #0x205
0x000E3532: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3536: mov       r0, r4
0x000E3538: mov       r2, r5
0x000E353A: movw      r1, #0x101
0x000E353E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3542: movs      r0, #4
0x000E3544: mov       r1, r0
0x000E3546: mov       r2, r4
0x000E3548: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E354C: b.w       #0xce4c4
0x000E3550: mov       r0, r4
0x000E3552: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E3556: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera15setSpinalReflexEib

~~~asm
0x000E355A: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E355E: mov       r6, r0
0x000E3560: add       r7, sp, #0
0x000E3562: movs      r0, #0x10
0x000E3564: mov       r5, r1
0x000E3566: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E356A: mov       r4, r0
0x000E356C: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3570: movs      r0, #0x10
0x000E3572: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3576: mov       r1, r5
0x000E3578: mov       sb, r0
0x000E357A: blx       #0xcd04c
0x000E357E: movs      r0, #0x10
0x000E3580: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3584: mov       r1, r5
0x000E3586: mov       r8, r0
0x000E3588: blx       #0xcd04c
0x000E358C: movs      r0, #0x10
0x000E358E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3592: mov       r1, r6
0x000E3594: mov       r5, r0
0x000E3596: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E359A: mov       r0, r4
0x000E359C: mov       r2, sb
0x000E359E: mov.w     r1, #0x200
0x000E35A2: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E35A6: mov       r0, r4
0x000E35A8: mov       r2, r8
0x000E35AA: movw      r1, #0x201
0x000E35AE: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E35B2: mov       r0, r4
0x000E35B4: mov       r2, r5
0x000E35B6: movw      r1, #0x101
0x000E35BA: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E35BE: movs      r0, #4
0x000E35C0: movs      r1, #2
0x000E35C2: mov       r2, r4
0x000E35C4: pop.w     {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E35C8: b.w       #0xce4c4
0x000E35CC: mov       r0, r4
0x000E35CE: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E35D2: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera17focusStopForStillEv

~~~asm
0x000E35D6: push      {r4, r5, r7, lr}
0x000E35D8: movs      r0, #0x10
0x000E35DA: add       r7, sp, #0
0x000E35DC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E35E0: mov       r4, r0
0x000E35E2: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E35E6: movs      r0, #0x10
0x000E35E8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E35EC: movs      r1, #0
0x000E35EE: mov       r5, r0
0x000E35F0: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E35F4: mov       r0, r4
0x000E35F6: mov       r2, r5
0x000E35F8: movw      r1, #0x109
0x000E35FC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3600: movs      r0, #3
0x000E3602: movs      r1, #6
0x000E3604: mov       r2, r4
0x000E3606: pop.w     {r4, r5, r7, lr}
0x000E360A: b.w       #0xce4c4
0x000E360E: mov       r0, r4
0x000E3610: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E3614: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera18focusStartForStillEv

~~~asm
0x000E3618: push      {r4, r5, r7, lr}
0x000E361A: movs      r0, #0x10
0x000E361C: add       r7, sp, #0
0x000E361E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3622: mov       r4, r0
0x000E3624: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3628: movs      r0, #0x10
0x000E362A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E362E: movs      r1, #0
0x000E3630: mov       r5, r0
0x000E3632: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3636: mov       r0, r4
0x000E3638: mov       r2, r5
0x000E363A: movw      r1, #0x109
0x000E363E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3642: movs      r0, #3
0x000E3644: movs      r1, #5
0x000E3646: mov       r2, r4
0x000E3648: pop.w     {r4, r5, r7, lr}
0x000E364C: b.w       #0xce4c4
0x000E3650: mov       r0, r4
0x000E3652: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E3656: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera11captureStopEv

~~~asm
0x000E365A: push      {r4, r5, r7, lr}
0x000E365C: movs      r0, #0x10
0x000E365E: add       r7, sp, #0
0x000E3660: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3664: mov       r4, r0
0x000E3666: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E366A: movs      r0, #0x10
0x000E366C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3670: movs      r1, #0
0x000E3672: mov       r5, r0
0x000E3674: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3678: mov       r2, r5
0x000E367A: movw      r1, #0x109
0x000E367E: mov       r0, r4
0x000E3680: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3684: blx       #0xd3224
0x000E3688: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000E368C: movw      r1, #0x12ed
0x000E3690: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000E3694: mov       r5, r0
0x000E3696: cbz       r0, #0xe36ca
0x000E3698: ldr       r3, [r0]
0x000E369A: ldr       r3, [r3, #0xc]
0x000E369C: blx       r3
0x000E369E: mov       r0, r5
0x000E36A0: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000E36A4: cbz       r0, #0xe36ca
0x000E36A6: mov       r0, r5
0x000E36A8: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000E36AC: cmp       r0, #1
0x000E36AE: bne       #0xe36ca
0x000E36B0: adds      r0, #0xf
0x000E36B2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E36B6: movs      r1, #0
0x000E36B8: mov       r5, r0
0x000E36BA: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E36BE: mov       r0, r4
0x000E36C0: movw      r1, #0x265
0x000E36C4: mov       r2, r5
0x000E36C6: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E36CA: movs      r0, #3
0x000E36CC: movs      r1, #8
0x000E36CE: mov       r2, r4
0x000E36D0: pop.w     {r4, r5, r7, lr}
0x000E36D4: b.w       #0xce4c4
0x000E36D8: mov       r0, r4
0x000E36DA: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E36DE: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera12captureStartEv

~~~asm
0x000E36E2: push      {r4, r5, r7, lr}
0x000E36E4: movs      r0, #0x10
0x000E36E6: add       r7, sp, #0
0x000E36E8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E36EC: mov       r4, r0
0x000E36EE: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E36F2: movs      r0, #0x10
0x000E36F4: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E36F8: movs      r1, #0
0x000E36FA: mov       r5, r0
0x000E36FC: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3700: mov       r2, r5
0x000E3702: movw      r1, #0x109
0x000E3706: mov       r0, r4
0x000E3708: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E370C: blx       #0xd3224
0x000E3710: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000E3714: movw      r1, #0x12ed
0x000E3718: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000E371C: mov       r5, r0
0x000E371E: cbz       r0, #0xe3752
0x000E3720: ldr       r3, [r0]
0x000E3722: ldr       r3, [r3, #0xc]
0x000E3724: blx       r3
0x000E3726: mov       r0, r5
0x000E3728: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000E372C: cbz       r0, #0xe3752
0x000E372E: mov       r0, r5
0x000E3730: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000E3734: cmp       r0, #1
0x000E3736: bne       #0xe3752
0x000E3738: adds      r0, #0xf
0x000E373A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E373E: movs      r1, #0
0x000E3740: mov       r5, r0
0x000E3742: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3746: mov       r0, r4
0x000E3748: movw      r1, #0x265
0x000E374C: mov       r2, r5
0x000E374E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3752: movs      r0, #3
0x000E3754: movs      r1, #7
0x000E3756: mov       r2, r4
0x000E3758: pop.w     {r4, r5, r7, lr}
0x000E375C: b.w       #0xce4c4
0x000E3760: mov       r0, r4
0x000E3762: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E3766: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera15setInitForMovieEv

~~~asm
0x000E376C: ldr       r3, [pc, #0x108]
0x000E376E: movs      r1, #0
0x000E3770: push      {r4, r5, r6, r7, lr}
0x000E3772: sub       sp, #0xc
0x000E3774: movs      r2, #4
0x000E3776: add       r3, pc
0x000E3778: mov.w     r0, #0x154
0x000E377C: add       r7, sp, #8
0x000E377E: bl        #0xe1a14
0x000E3782: blx       #0xd3224
0x000E3786: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000E378A: mov       r6, r0
0x000E378C: movs      r0, #0x10
0x000E378E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3792: mov       r4, r0
0x000E3794: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3798: movs      r0, #2
0x000E379A: mov       r1, r4
0x000E379C: movs      r2, #1
0x000E379E: blx       #0xcc0fc ; PLT -> _ZN12SCALARDAEMON24CameraSettingInheritance16makeSetInitParamENS_9SYS_MODELEPNS_12SysParamListEi [GOT 0x001C55E0]
0x000E37A2: mov       r5, r0
0x000E37A4: cbz       r0, #0xe37bc
0x000E37A6: movs      r0, #2
0x000E37A8: blx       #0xcb6b4 ; PLT -> _ZN12SCALARDAEMON9getStringENS_9SYS_MODELE [GOT 0x001C528C]
0x000E37AC: ldr       r3, [pc, #0xcc]
0x000E37AE: movs      r1, #0
0x000E37B0: movs      r2, #1
0x000E37B2: add       r3, pc
0x000E37B4: str       r0, [sp]
0x000E37B6: mov.w     r0, #0x154
0x000E37BA: b         #0xe3846
0x000E37BC: movw      r1, #0x5039
0x000E37C0: mov       r0, r6
0x000E37C2: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000E37C6: mov       r1, r0
0x000E37C8: cbz       r0, #0xe37f0
0x000E37CA: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000E37CE: blx       #0xd0cc8 ; PLT -> _ZN12SCALARDAEMON24CameraSettingInheritance39getMovieExposureModeFromVirtualModeDialEi [GOT 0x001C6E6C]
0x000E37D2: mov       r6, r0
0x000E37D4: movs      r0, #0x10
0x000E37D6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E37DA: mov       r1, r6
0x000E37DC: mov       r5, r0
0x000E37DE: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E37E2: mov       r0, r4
0x000E37E4: mov.w     r1, #0x12a
0x000E37E8: mov       r2, r5
0x000E37EA: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E37EE: b         #0xe37fe
0x000E37F0: ldr       r3, [pc, #0x8c]
0x000E37F2: mov.w     r0, #0x154
0x000E37F6: movs      r2, #1
0x000E37F8: add       r3, pc
0x000E37FA: bl        #0xe1a14
0x000E37FE: movs      r0, #2
0x000E3800: movw      r1, #0xf01
0x000E3804: mov       r2, r4
0x000E3806: blx       #0xce4c8 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE [GOT 0x001C6170]
0x000E380A: mov       r5, r0
0x000E380C: cmp       r0, #0
0x000E380E: bne       #0xe3860
0x000E3810: blx       #0xd27c4
0x000E3814: mov       r5, r0
0x000E3816: cbnz      r0, #0xe3860
0x000E3818: movs      r0, #0x10
0x000E381A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E381E: mov       r4, r0
0x000E3820: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3824: movs      r0, #0x16
0x000E3826: mov       r1, r4
0x000E3828: movs      r2, #1
0x000E382A: blx       #0xcc0fc ; PLT -> _ZN12SCALARDAEMON24CameraSettingInheritance16makeSetInitParamENS_9SYS_MODELEPNS_12SysParamListEi [GOT 0x001C55E0]
0x000E382E: mov       r5, r0
0x000E3830: cbz       r0, #0xe384c
0x000E3832: movs      r0, #0x16
0x000E3834: blx       #0xcb6b4 ; PLT -> _ZN12SCALARDAEMON9getStringENS_9SYS_MODELE [GOT 0x001C528C]
0x000E3838: ldr       r3, [pc, #0x48]
0x000E383A: movs      r1, #0
0x000E383C: movs      r2, #1
0x000E383E: add       r3, pc
0x000E3840: str       r0, [sp]
0x000E3842: mov.w     r0, #0x154
0x000E3846: bl        #0xe1a14
0x000E384A: b         #0xe3860
0x000E384C: movs      r0, #0x16
0x000E384E: movs      r1, #9
0x000E3850: mov       r2, r4
0x000E3852: add.w     r7, r7, #4
0x000E3856: mov       sp, r7
0x000E3858: pop.w     {r4, r5, r6, r7, lr}
0x000E385C: b.w       #0xce4c4
0x000E3860: mov       r0, r5
0x000E3862: add.w     r7, r7, #4
0x000E3866: mov       sp, r7
0x000E3868: pop       {r4, r5, r6, r7, pc}
0x000E386A: b         #0xe386c
0x000E386C: mov       r0, r4
0x000E386E: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E3872: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E3876: nop       
0x000E3878: subs      r3, #0xad
0x000E387A: movs      r7, r0
0x000E387C: subs      r3, #0xb4
0x000E387E: movs      r7, r0
0x000E3880: subs      r3, #0xca
0x000E3882: movs      r7, r0
0x000E3884: subs      r3, #0x28
0x000E3886: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCamera15setInitForStillEiib

~~~asm
0x000E3888: ldr       r3, [pc, #0x1c8]
0x000E388A: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E388E: sub       sp, #0x10
0x000E3890: mov       sb, r2
0x000E3892: mov       r8, r0
0x000E3894: mov       r6, r1
0x000E3896: add       r7, sp, #0x10
0x000E3898: mov.w     r0, #0x154
0x000E389C: movs      r1, #0
0x000E389E: movs      r2, #4
0x000E38A0: add       r3, pc
0x000E38A2: bl        #0xe1a14
0x000E38A6: cmp.w     sb, #0
0x000E38AA: beq       #0xe38b2
0x000E38AC: ldr       r3, [pc, #0x1a8]
0x000E38AE: add       r3, pc
0x000E38B0: b         #0xe38b6
0x000E38B2: ldr       r3, [pc, #0x1a8]
0x000E38B4: add       r3, pc
0x000E38B6: str       r3, [sp, #8]
0x000E38B8: movs      r1, #0
0x000E38BA: ldr       r3, [pc, #0x1a4]
0x000E38BC: movs      r2, #4
0x000E38BE: mov.w     r0, #0x154
0x000E38C2: str.w     r8, [sp]
0x000E38C6: add       r3, pc
0x000E38C8: str       r6, [sp, #4]
0x000E38CA: bl        #0xe1a14
0x000E38CE: blx       #0xd3224
0x000E38D2: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000E38D6: mov       sl, r0
0x000E38D8: movs      r0, #0x10
0x000E38DA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E38DE: mov       r4, r0
0x000E38E0: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E38E4: movs      r0, #2
0x000E38E6: mov       r1, r4
0x000E38E8: movs      r2, #0
0x000E38EA: blx       #0xcc0fc ; PLT -> _ZN12SCALARDAEMON24CameraSettingInheritance16makeSetInitParamENS_9SYS_MODELEPNS_12SysParamListEi [GOT 0x001C55E0]
0x000E38EE: mov       r5, r0
0x000E38F0: cbz       r0, #0xe3908
0x000E38F2: movs      r0, #2
0x000E38F4: blx       #0xcb6b4 ; PLT -> _ZN12SCALARDAEMON9getStringENS_9SYS_MODELE [GOT 0x001C528C]
0x000E38F8: ldr       r3, [pc, #0x168]
0x000E38FA: movs      r1, #0
0x000E38FC: movs      r2, #1
0x000E38FE: add       r3, pc
0x000E3900: str       r0, [sp]
0x000E3902: mov.w     r0, #0x154
0x000E3906: b         #0xe3998
0x000E3908: cbnz      r6, #0xe3934
0x000E390A: mov       r0, sl
0x000E390C: movw      r1, #0x5039
0x000E3910: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000E3914: cbz       r0, #0xe3922
0x000E3916: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000E391A: blx       #0xcc3e0 ; PLT -> _ZN12SCALARDAEMON24CameraSettingInheritance34getExposureModeFromVirtualModeDialEi [GOT 0x001C56D0]
0x000E391E: mov       r6, r0
0x000E3920: b         #0xe3934
0x000E3922: ldr       r3, [pc, #0x144]
0x000E3924: mov.w     r0, #0x154
0x000E3928: mov       r1, r6
0x000E392A: movs      r2, #1
0x000E392C: add       r3, pc
0x000E392E: bl        #0xe1a14
0x000E3932: b         #0xe394e
0x000E3934: movs      r0, #0x10
0x000E3936: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E393A: mov       r1, r6
0x000E393C: mov       r5, r0
0x000E393E: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3942: mov       r0, r4
0x000E3944: mov.w     r1, #0x12a
0x000E3948: mov       r2, r5
0x000E394A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E394E: movs      r0, #2
0x000E3950: movw      r1, #0xf01
0x000E3954: mov       r2, r4
0x000E3956: blx       #0xce4c8 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE [GOT 0x001C6170]
0x000E395A: mov       r5, r0
0x000E395C: cmp       r0, #0
0x000E395E: bne       #0xe3a34
0x000E3960: blx       #0xd27c4
0x000E3964: mov       r5, r0
0x000E3966: cmp       r0, #0
0x000E3968: bne       #0xe3a34
0x000E396A: movs      r0, #0x10
0x000E396C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3970: mov       r4, r0
0x000E3972: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3976: movs      r0, #3
0x000E3978: mov       r1, r4
0x000E397A: movs      r2, #0
0x000E397C: blx       #0xcc0fc ; PLT -> _ZN12SCALARDAEMON24CameraSettingInheritance16makeSetInitParamENS_9SYS_MODELEPNS_12SysParamListEi [GOT 0x001C55E0]
0x000E3980: mov       r5, r0
0x000E3982: cbz       r0, #0xe399e
0x000E3984: movs      r0, #3
0x000E3986: blx       #0xcb6b4 ; PLT -> _ZN12SCALARDAEMON9getStringENS_9SYS_MODELE [GOT 0x001C528C]
0x000E398A: ldr       r3, [pc, #0xe0]
0x000E398C: movs      r1, #0
0x000E398E: movs      r2, #1
0x000E3990: add       r3, pc
0x000E3992: str       r0, [sp]
0x000E3994: mov.w     r0, #0x154
0x000E3998: bl        #0xe1a14
0x000E399C: b         #0xe3a34
0x000E399E: movs      r0, #0x10
0x000E39A0: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E39A4: mov       r1, r8
0x000E39A6: mov       r6, r0
0x000E39A8: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E39AC: mov       r0, r4
0x000E39AE: ldr       r1, [pc, #0x98]
0x000E39B0: mov       r2, r6
0x000E39B2: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E39B6: cmp.w     sb, #0
0x000E39BA: beq       #0xe39d6
0x000E39BC: movs      r0, #0x10
0x000E39BE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E39C2: mov       r1, r5
0x000E39C4: mov       r6, r0
0x000E39C6: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E39CA: mov       r0, r4
0x000E39CC: movw      r1, #0x10b
0x000E39D0: mov       r2, r6
0x000E39D2: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E39D6: cmp.w     r8, #1
0x000E39DA: bne       #0xe3a22
0x000E39DC: mov       r0, sl
0x000E39DE: movw      r1, #0x5055
0x000E39E2: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000E39E6: mov       r5, r0
0x000E39E8: cbz       r0, #0xe3a22
0x000E39EA: movs      r0, #0x10
0x000E39EC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E39F0: mov       r1, r8
0x000E39F2: mov       r6, r0
0x000E39F4: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E39F8: mov       r2, r6
0x000E39FA: ldr       r1, [pc, #0x50]
0x000E39FC: mov       r0, r4
0x000E39FE: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3A02: mov       r0, r5
0x000E3A04: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000E3A08: mov       r6, r0
0x000E3A0A: movs      r0, #0x10
0x000E3A0C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3A10: mov       r1, r6
0x000E3A12: mov       r5, r0
0x000E3A14: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3A18: mov       r0, r4
0x000E3A1A: ldr       r1, [pc, #0x34]
0x000E3A1C: mov       r2, r5
0x000E3A1E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3A22: movs      r0, #3
0x000E3A24: movw      r1, #0xf01
0x000E3A28: mov       r2, r4
0x000E3A2A: mov       sp, r7
0x000E3A2C: pop.w     {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E3A30: b.w       #0xce4c4
0x000E3A34: mov       r0, r5
0x000E3A36: mov       sp, r7
0x000E3A38: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
0x000E3A3C: b         #0xe3a3e
0x000E3A3E: mov       r0, r4
0x000E3A40: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E3A44: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E3A48: movs      r1, r0
0x000E3A4A: asrs      r0, r0, #8
0x000E3A4C: movs      r3, r1
0x000E3A4E: asrs      r0, r0, #8
0x000E3A50: movs      r4, r1
0x000E3A52: asrs      r0, r0, #8
0x000E3A54: subs      r3, #0x78
0x000E3A56: movs      r7, r0
0x000E3A58: ldrb      r0, [r6, #1]
0x000E3A5A: movs      r5, r0
0x000E3A5C: ldr       r4, [r6, #0x38]
0x000E3A5E: movs      r7, r0
0x000E3A60: subs      r3, #0x95
0x000E3A62: movs      r7, r0
0x000E3A64: subs      r3, #0xa3
0x000E3A66: movs      r7, r0
0x000E3A68: subs      r3, #0xd1
0x000E3A6A: movs      r7, r0
0x000E3A6C: subs      r3, #0x11
0x000E3A6E: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter17setLongExposureNREi

~~~asm
0x000E3B2C: push.w    {r4, r5, r6, r7, r8, lr}
0x000E3B30: mov       r5, r0
0x000E3B32: add       r7, sp, #0
0x000E3B34: movs      r0, #0x10
0x000E3B36: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3B3A: mov       r4, r0
0x000E3B3C: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3B40: movs      r0, #0x10
0x000E3B42: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3B46: mov       r1, r5
0x000E3B48: mov       r6, r0
0x000E3B4A: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3B4E: mov       r0, r4
0x000E3B50: mov       r2, r6
0x000E3B52: movw      r1, #0x179
0x000E3B56: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3B5A: movs      r0, #3
0x000E3B5C: movs      r1, #0x1d
0x000E3B5E: mov       r2, r4
0x000E3B60: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E3B64: b.w       #0xce4c4
0x000E3B68: mov       r0, r4
0x000E3B6A: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E3B6E: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter16setSharpnessGainEii

~~~asm
0x000E3B72: push.w    {r4, r5, r6, r7, r8, lr}
0x000E3B76: mov       r5, r0
0x000E3B78: add       r7, sp, #0
0x000E3B7A: movs      r0, #0x10
0x000E3B7C: mov       r6, r1
0x000E3B7E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3B82: mov       r4, r0
0x000E3B84: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3B88: movs      r0, #0x10
0x000E3B8A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3B8E: mov       r1, r5
0x000E3B90: mov       r8, r0
0x000E3B92: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3B96: movs      r0, #0x10
0x000E3B98: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3B9C: mov       r1, r6
0x000E3B9E: mov       r5, r0
0x000E3BA0: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3BA4: mov       r0, r4
0x000E3BA6: mov       r2, r8
0x000E3BA8: movw      r1, #0x24b
0x000E3BAC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3BB0: mov       r0, r4
0x000E3BB2: mov       r2, r5
0x000E3BB4: movw      r1, #0x24e
0x000E3BB8: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3BBC: movs      r0, #0x13
0x000E3BBE: mov       r1, r0
0x000E3BC0: mov       r2, r4
0x000E3BC2: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E3BC6: b.w       #0xce4c4
0x000E3BCA: mov       r0, r4
0x000E3BCC: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E3BD0: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter24setPictureControlEvShiftEi

~~~asm
0x000E3BD4: push.w    {r4, r5, r6, r7, r8, lr}
0x000E3BD8: mov       r5, r0
0x000E3BDA: add       r7, sp, #0
0x000E3BDC: movs      r0, #0x10
0x000E3BDE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3BE2: mov       r4, r0
0x000E3BE4: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3BE8: movs      r0, #0x10
0x000E3BEA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3BEE: mov       r1, r5
0x000E3BF0: mov       r6, r0
0x000E3BF2: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3BF6: mov       r0, r4
0x000E3BF8: mov       r2, r6
0x000E3BFA: mov.w     r1, #0x248
0x000E3BFE: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3C02: movs      r0, #0x13
0x000E3C04: movs      r1, #0x12
0x000E3C06: mov       r2, r4
0x000E3C08: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E3C0C: b.w       #0xce4c4
0x000E3C10: mov       r0, r4
0x000E3C12: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E3C16: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter13setColorDepthEiiiiii

~~~asm
0x000E3C1A: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E3C1E: sub       sp, #0x14
0x000E3C20: add       r7, sp, #0
0x000E3C22: mov       r5, r0
0x000E3C24: movs      r0, #0x10
0x000E3C26: str       r3, [r7, #0xc]
0x000E3C28: mov       r6, r1
0x000E3C2A: ldr       r3, [r7, #0x38]
0x000E3C2C: mov       r8, r2
0x000E3C2E: str       r3, [r7, #8]
0x000E3C30: ldr       r3, [r7, #0x3c]
0x000E3C32: str       r3, [r7, #4]
0x000E3C34: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3C38: mov       r4, r0
0x000E3C3A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3C3E: movs      r0, #0x10
0x000E3C40: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3C44: mov       r1, r5
0x000E3C46: mov       sl, r0
0x000E3C48: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3C4C: movs      r0, #0x10
0x000E3C4E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3C52: mov       r1, r6
0x000E3C54: mov       fp, r0
0x000E3C56: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3C5A: movs      r0, #0x10
0x000E3C5C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3C60: mov       r1, r8
0x000E3C62: mov       sb, r0
0x000E3C64: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3C68: movs      r0, #0x10
0x000E3C6A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3C6E: ldr       r1, [r7, #0xc]
0x000E3C70: mov       r8, r0
0x000E3C72: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3C76: movs      r0, #0x10
0x000E3C78: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3C7C: ldr       r1, [r7, #8]
0x000E3C7E: mov       r6, r0
0x000E3C80: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3C84: movs      r0, #0x10
0x000E3C86: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3C8A: ldr       r1, [r7, #4]
0x000E3C8C: mov       r5, r0
0x000E3C8E: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3C92: mov       r0, r4
0x000E3C94: mov       r2, sl
0x000E3C96: movw      r1, #0x236
0x000E3C9A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3C9E: mov       r0, r4
0x000E3CA0: mov       r2, fp
0x000E3CA2: movw      r1, #0x237
0x000E3CA6: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3CAA: mov       r0, r4
0x000E3CAC: mov       r2, sb
0x000E3CAE: mov.w     r1, #0x238
0x000E3CB2: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3CB6: mov       r0, r4
0x000E3CB8: mov       r2, r8
0x000E3CBA: movw      r1, #0x239
0x000E3CBE: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3CC2: mov       r0, r4
0x000E3CC4: mov       r2, r6
0x000E3CC6: movw      r1, #0x23a
0x000E3CCA: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3CCE: mov       r0, r4
0x000E3CD0: mov       r2, r5
0x000E3CD2: movw      r1, #0x23b
0x000E3CD6: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3CDA: movs      r0, #0x13
0x000E3CDC: movs      r1, #0x11
0x000E3CDE: mov       r2, r4
0x000E3CE0: add.w     r7, r7, #0x14
0x000E3CE4: mov       sp, r7
0x000E3CE6: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E3CEA: b.w       #0xce4c4
0x000E3CEE: mov       r0, r4
0x000E3CF0: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E3CF4: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter12setRgbMatrixEiiiiiiiiii

~~~asm
0x000E3CF8: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E3CFC: sub       sp, #0x24
0x000E3CFE: add       r7, sp, #0
0x000E3D00: mov       sb, r3
0x000E3D02: mov       r5, r0
0x000E3D04: ldr       r3, [r7, #0x50]
0x000E3D06: movs      r0, #0x10
0x000E3D08: mov       r6, r1
0x000E3D0A: mov       r8, r2
0x000E3D0C: ldr.w     sl, [r7, #0x48]
0x000E3D10: str       r3, [r7, #0x18]
0x000E3D12: ldr       r3, [r7, #0x54]
0x000E3D14: ldr.w     fp, [r7, #0x4c]
0x000E3D18: str       r3, [r7, #0x14]
0x000E3D1A: ldr       r3, [r7, #0x58]
0x000E3D1C: str       r3, [r7, #0x10]
0x000E3D1E: ldr       r3, [r7, #0x5c]
0x000E3D20: str       r3, [r7, #0xc]
0x000E3D22: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3D26: mov       r4, r0
0x000E3D28: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3D2C: movs      r0, #0x10
0x000E3D2E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3D32: mov       r1, r5
0x000E3D34: str       r0, [r7, #8]
0x000E3D36: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3D3A: movs      r0, #0x10
0x000E3D3C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3D40: mov       r1, r6
0x000E3D42: str       r0, [r7, #0x1c]
0x000E3D44: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3D48: movs      r0, #0x10
0x000E3D4A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3D4E: mov       r1, r8
0x000E3D50: str       r0, [r7, #4]
0x000E3D52: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3D56: movs      r0, #0x10
0x000E3D58: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3D5C: mov       r1, sb
0x000E3D5E: str       r0, [r7]
0x000E3D60: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3D64: movs      r0, #0x10
0x000E3D66: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3D6A: mov       r1, sl
0x000E3D6C: mov       sb, r0
0x000E3D6E: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3D72: movs      r0, #0x10
0x000E3D74: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3D78: mov       r1, fp
0x000E3D7A: mov       r8, r0
0x000E3D7C: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3D80: movs      r0, #0x10
0x000E3D82: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3D86: ldr       r1, [r7, #0x18]
0x000E3D88: mov       r6, r0
0x000E3D8A: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3D8E: movs      r0, #0x10
0x000E3D90: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3D94: ldr       r1, [r7, #0x14]
0x000E3D96: mov       r5, r0
0x000E3D98: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3D9C: movs      r0, #0x10
0x000E3D9E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3DA2: ldr       r1, [r7, #0x10]
0x000E3DA4: mov       sl, r0
0x000E3DA6: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3DAA: movs      r0, #0x10
0x000E3DAC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3DB0: ldr       r1, [r7, #0xc]
0x000E3DB2: mov       fp, r0
0x000E3DB4: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3DB8: mov       r0, r4
0x000E3DBA: ldr       r2, [r7, #8]
0x000E3DBC: mov.w     r1, #0x218
0x000E3DC0: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3DC4: mov       r0, r4
0x000E3DC6: ldr       r2, [r7, #0x1c]
0x000E3DC8: movw      r1, #0x21b
0x000E3DCC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3DD0: ldr.w     ip, [r7, #4]
0x000E3DD4: mov       r0, r4
0x000E3DD6: mov.w     r1, #0x21c
0x000E3DDA: mov       r2, ip
0x000E3DDC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3DE0: ldr       r3, [r7]
0x000E3DE2: mov       r0, r4
0x000E3DE4: movw      r1, #0x21d
0x000E3DE8: mov       r2, r3
0x000E3DEA: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3DEE: mov       r0, r4
0x000E3DF0: mov       r2, sb
0x000E3DF2: movw      r1, #0x21e
0x000E3DF6: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3DFA: mov       r0, r4
0x000E3DFC: mov       r2, r8
0x000E3DFE: movw      r1, #0x21f
0x000E3E02: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3E06: mov       r0, r4
0x000E3E08: mov       r2, r6
0x000E3E0A: mov.w     r1, #0x220
0x000E3E0E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3E12: mov       r0, r4
0x000E3E14: mov       r2, r5
0x000E3E16: movw      r1, #0x221
0x000E3E1A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3E1E: mov       r0, r4
0x000E3E20: mov       r2, sl
0x000E3E22: movw      r1, #0x222
0x000E3E26: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3E2A: mov       r0, r4
0x000E3E2C: mov       r2, fp
0x000E3E2E: movw      r1, #0x223
0x000E3E32: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3E36: movs      r0, #0x13
0x000E3E38: movs      r1, #0x10
0x000E3E3A: mov       r2, r4
0x000E3E3C: add.w     r7, r7, #0x24
0x000E3E40: mov       sp, r7
0x000E3E42: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E3E46: b.w       #0xce4c4
0x000E3E4A: mov       r0, r4
0x000E3E4C: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E3E50: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter20setWhiteBalanceShiftEbii

~~~asm
0x000E3E54: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E3E58: mov       r5, r0
0x000E3E5A: add       r7, sp, #0
0x000E3E5C: movs      r0, #0x10
0x000E3E5E: mov       r6, r1
0x000E3E60: mov       r8, r2
0x000E3E62: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3E66: mov       r4, r0
0x000E3E68: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3E6C: movs      r0, #0x10
0x000E3E6E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3E72: mov       r1, r5
0x000E3E74: mov       sl, r0
0x000E3E76: blx       #0xcd04c
0x000E3E7A: movs      r0, #0x10
0x000E3E7C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3E80: mov       r1, r6
0x000E3E82: mov       sb, r0
0x000E3E84: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3E88: movs      r0, #0x10
0x000E3E8A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3E8E: mov       r1, r8
0x000E3E90: mov       r5, r0
0x000E3E92: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3E96: mov       r0, r4
0x000E3E98: mov       r2, sl
0x000E3E9A: mov.w     r1, #0x142
0x000E3E9E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3EA2: mov       r0, r4
0x000E3EA4: mov       r2, sb
0x000E3EA6: mov.w     r1, #0x148
0x000E3EAA: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3EAE: mov       r0, r4
0x000E3EB0: mov       r2, r5
0x000E3EB2: movw      r1, #0x145
0x000E3EB6: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3EBA: movs      r0, #2
0x000E3EBC: movs      r1, #0x13
0x000E3EBE: mov       r2, r4
0x000E3EC0: pop.w     {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E3EC4: b.w       #0xce4c4
0x000E3EC8: mov       r0, r4
0x000E3ECA: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E3ECE: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter13setCinemaToneEi

~~~asm
0x000E3ED2: push.w    {r4, r5, r6, r7, r8, lr}
0x000E3ED6: mov       r5, r0
0x000E3ED8: add       r7, sp, #0
0x000E3EDA: movs      r0, #0x10
0x000E3EDC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3EE0: mov       r4, r0
0x000E3EE2: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3EE6: movs      r0, #0x10
0x000E3EE8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3EEC: mov       r1, r5
0x000E3EEE: mov       r6, r0
0x000E3EF0: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3EF4: mov       r0, r4
0x000E3EF6: mov       r2, r6
0x000E3EF8: movw      r1, #0x21e
0x000E3EFC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3F00: movs      r0, #0x16
0x000E3F02: movs      r1, #0x12
0x000E3F04: mov       r2, r4
0x000E3F06: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E3F0A: b.w       #0xce4c4
0x000E3F0E: mov       r0, r4
0x000E3F10: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E3F14: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter18setSteadyShotMovieEi

~~~asm
0x000E3F18: push.w    {r4, r5, r6, r7, r8, lr}
0x000E3F1C: mov       r5, r0
0x000E3F1E: add       r7, sp, #0
0x000E3F20: movs      r0, #0x10
0x000E3F22: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3F26: mov       r4, r0
0x000E3F28: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3F2C: movs      r0, #0x10
0x000E3F2E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3F32: mov       r1, r5
0x000E3F34: mov       r6, r0
0x000E3F36: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3F3A: mov       r0, r4
0x000E3F3C: mov       r2, r6
0x000E3F3E: movw      r1, #0x212
0x000E3F42: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3F46: movs      r0, #0x16
0x000E3F48: movs      r1, #0xe
0x000E3F4A: mov       r2, r4
0x000E3F4C: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E3F50: b.w       #0xce4c4
0x000E3F54: mov       r0, r4
0x000E3F56: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E3F5A: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter13setCameraGainEi

~~~asm
0x000E3F5E: push.w    {r4, r5, r6, r7, r8, lr}
0x000E3F62: mov       r5, r0
0x000E3F64: add       r7, sp, #0
0x000E3F66: movs      r0, #0x10
0x000E3F68: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3F6C: mov       r4, r0
0x000E3F6E: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3F72: movs      r0, #0x10
0x000E3F74: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3F78: mov       r1, r5
0x000E3F7A: mov       r6, r0
0x000E3F7C: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3F80: mov       r0, r4
0x000E3F82: mov       r2, r6
0x000E3F84: mov.w     r1, #0x1ee
0x000E3F88: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3F8C: movs      r0, #2
0x000E3F8E: movs      r1, #0x4d
0x000E3F90: mov       r2, r4
0x000E3F92: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E3F96: b.w       #0xce4c4
0x000E3F9A: mov       r0, r4
0x000E3F9C: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E3FA0: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter20setSircsInputEnabledEb

~~~asm
0x000E3FA4: push      {r4, r5, r6, r7, lr}
0x000E3FA6: sub       sp, #0xc
0x000E3FA8: mov       r5, r0
0x000E3FAA: add       r7, sp, #8
0x000E3FAC: movs      r0, #0x10
0x000E3FAE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3FB2: mov       r4, r0
0x000E3FB4: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E3FB8: movs      r0, #0x10
0x000E3FBA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E3FBE: mov       r1, r5
0x000E3FC0: mov       r6, r0
0x000E3FC2: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E3FC6: mov       r0, r4
0x000E3FC8: movw      r1, #0x101
0x000E3FCC: mov       r2, r6
0x000E3FCE: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E3FD2: mov       r2, r4
0x000E3FD4: movs      r0, #0x17
0x000E3FD6: movs      r1, #2
0x000E3FD8: blx       #0xce4c8 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE [GOT 0x001C6170]
0x000E3FDC: mov       r4, r0
0x000E3FDE: cbz       r0, #0xe4006
0x000E3FE0: cbz       r5, #0xe3fe8
0x000E3FE2: ldr       r5, [pc, #0x38]
0x000E3FE4: add       r5, pc
0x000E3FE6: b         #0xe3fec
0x000E3FE8: ldr       r5, [pc, #0x34]
0x000E3FEA: add       r5, pc
0x000E3FEC: mov       r0, r4
0x000E3FEE: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000E3FF2: ldr       r3, [pc, #0x30]
0x000E3FF4: movs      r1, #0
0x000E3FF6: movs      r2, #1
0x000E3FF8: add       r3, pc
0x000E3FFA: str       r5, [sp]
0x000E3FFC: str       r0, [sp, #4]
0x000E3FFE: mov.w     r0, #0x154
0x000E4002: bl        #0xe3a70
0x000E4006: mov       r0, r4
0x000E4008: add.w     r7, r7, #4
0x000E400C: mov       sp, r7
0x000E400E: pop       {r4, r5, r6, r7, pc}
0x000E4010: mov       r0, r4
0x000E4012: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4016: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E401A: nop       
0x000E401C: strb      r2, [r7, #4]
0x000E401E: movs      r5, r0
0x000E4020: str       r6, [r7, #0x44]
0x000E4022: movs      r7, r0
0x000E4024: adds      r5, #0x58
0x000E4026: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter21setSircsRemoteControlEb

~~~asm
0x000E4028: push      {r4, r5, r6, r7, lr}
0x000E402A: sub       sp, #0xc
0x000E402C: mov       r5, r0
0x000E402E: add       r7, sp, #8
0x000E4030: movs      r0, #0x10
0x000E4032: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4036: mov       r4, r0
0x000E4038: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E403C: movs      r0, #0x10
0x000E403E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4042: mov       r1, r5
0x000E4044: mov       r6, r0
0x000E4046: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E404A: mov       r0, r4
0x000E404C: movw      r1, #0x449
0x000E4050: mov       r2, r6
0x000E4052: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4056: mov       r2, r4
0x000E4058: movs      r0, #2
0x000E405A: movs      r1, #0x9a
0x000E405C: blx       #0xce4c8 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE [GOT 0x001C6170]
0x000E4060: mov       r4, r0
0x000E4062: cbz       r0, #0xe408a
0x000E4064: cbz       r5, #0xe406c
0x000E4066: ldr       r5, [pc, #0x38]
0x000E4068: add       r5, pc
0x000E406A: b         #0xe4070
0x000E406C: ldr       r5, [pc, #0x34]
0x000E406E: add       r5, pc
0x000E4070: mov       r0, r4
0x000E4072: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000E4076: ldr       r3, [pc, #0x30]
0x000E4078: movs      r1, #0
0x000E407A: movs      r2, #1
0x000E407C: add       r3, pc
0x000E407E: str       r5, [sp]
0x000E4080: str       r0, [sp, #4]
0x000E4082: mov.w     r0, #0x154
0x000E4086: bl        #0xe3a70
0x000E408A: mov       r0, r4
0x000E408C: add.w     r7, r7, #4
0x000E4090: mov       sp, r7
0x000E4092: pop       {r4, r5, r6, r7, pc}
0x000E4094: mov       r0, r4
0x000E4096: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E409A: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E409E: nop       
0x000E40A0: strb      r6, [r6, #2]
0x000E40A2: movs      r5, r0
0x000E40A4: str       r2, [r7, #0x3c]
0x000E40A6: movs      r7, r0
0x000E40A8: adds      r5, #0x3b
0x000E40AA: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter13setColorSpaceEi

~~~asm
0x000E40AC: push.w    {r4, r5, r6, r7, r8, lr}
0x000E40B0: mov       r5, r0
0x000E40B2: add       r7, sp, #0
0x000E40B4: movs      r0, #0x10
0x000E40B6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E40BA: mov       r4, r0
0x000E40BC: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E40C0: movs      r0, #0x10
0x000E40C2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E40C6: mov       r1, r5
0x000E40C8: mov       r6, r0
0x000E40CA: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E40CE: mov       r0, r4
0x000E40D0: mov       r2, r6
0x000E40D2: mov.w     r1, #0x186
0x000E40D6: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E40DA: movs      r0, #3
0x000E40DC: movs      r1, #0x21
0x000E40DE: mov       r2, r4
0x000E40E0: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E40E4: b.w       #0xce4c4
0x000E40E8: mov       r0, r4
0x000E40EA: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E40EE: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter17setSoftSkinEffectEi

~~~asm
0x000E40F2: push.w    {r4, r5, r6, r7, r8, lr}
0x000E40F6: mov       r5, r0
0x000E40F8: add       r7, sp, #0
0x000E40FA: movs      r0, #0x10
0x000E40FC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4100: mov       r4, r0
0x000E4102: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4106: movs      r0, #0x10
0x000E4108: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E410C: mov       r1, r5
0x000E410E: mov       r6, r0
0x000E4110: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4114: mov       r0, r4
0x000E4116: mov       r2, r6
0x000E4118: movw      r1, #0x1b5
0x000E411C: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4120: movs      r0, #3
0x000E4122: movs      r1, #0x27
0x000E4124: mov       r2, r4
0x000E4126: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E412A: b.w       #0xce4c4
0x000E412E: mov       r0, r4
0x000E4130: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4134: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter15setMfAssistModeEi

~~~asm
0x000E4138: push.w    {r4, r5, r6, r7, r8, lr}
0x000E413C: mov       r5, r0
0x000E413E: add       r7, sp, #0
0x000E4140: movs      r0, #0x10
0x000E4142: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4146: mov       r4, r0
0x000E4148: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E414C: movs      r0, #0x10
0x000E414E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4152: mov       r1, r5
0x000E4154: mov       r6, r0
0x000E4156: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E415A: mov       r0, r4
0x000E415C: mov       r2, r6
0x000E415E: movw      r1, #0x30f
0x000E4162: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4166: movs      r0, #2
0x000E4168: movs      r1, #0x6a
0x000E416A: mov       r2, r4
0x000E416C: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4170: b.w       #0xce4c4
0x000E4174: mov       r0, r4
0x000E4176: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E417A: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter21setShootingReviewModeEi

~~~asm
0x000E417E: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4182: mov       r5, r0
0x000E4184: add       r7, sp, #0
0x000E4186: movs      r0, #0x10
0x000E4188: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E418C: mov       r4, r0
0x000E418E: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4192: movs      r0, #0x10
0x000E4194: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4198: mov       r1, r5
0x000E419A: mov       r6, r0
0x000E419C: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E41A0: mov       r0, r4
0x000E41A2: mov       r2, r6
0x000E41A4: movw      r1, #0x2f1
0x000E41A8: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E41AC: movs      r0, #2
0x000E41AE: movs      r1, #0x66
0x000E41B0: mov       r2, r4
0x000E41B2: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E41B6: b.w       #0xce4c4
0x000E41BA: mov       r0, r4
0x000E41BC: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E41C0: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter18setLiveviewDisplayEi

~~~asm
0x000E41C4: push.w    {r4, r5, r6, r7, r8, lr}
0x000E41C8: mov       r5, r0
0x000E41CA: add       r7, sp, #0
0x000E41CC: movs      r0, #0x10
0x000E41CE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E41D2: mov       r4, r0
0x000E41D4: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E41D8: movs      r0, #0x10
0x000E41DA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E41DE: mov       r1, r5
0x000E41E0: mov       r6, r0
0x000E41E2: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E41E6: mov       r0, r4
0x000E41E8: mov       r2, r6
0x000E41EA: movw      r1, #0x2db
0x000E41EE: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E41F2: movs      r0, #2
0x000E41F4: movs      r1, #0x60
0x000E41F6: mov       r2, r4
0x000E41F8: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E41FC: b.w       #0xce4c4
0x000E4200: mov       r0, r4
0x000E4202: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4206: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter18setSteadyShotStillEi

~~~asm
0x000E420A: push.w    {r4, r5, r6, r7, r8, lr}
0x000E420E: mov       r5, r0
0x000E4210: add       r7, sp, #0
0x000E4212: movs      r0, #0x10
0x000E4214: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4218: mov       r4, r0
0x000E421A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E421E: movs      r0, #0x10
0x000E4220: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4224: mov       r1, r5
0x000E4226: mov       r6, r0
0x000E4228: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E422C: mov       r0, r4
0x000E422E: mov       r2, r6
0x000E4230: mov.w     r1, #0x176
0x000E4234: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4238: movs      r0, #3
0x000E423A: movs      r1, #0x1c
0x000E423C: mov       r2, r4
0x000E423E: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4242: b.w       #0xce4c4
0x000E4246: mov       r0, r4
0x000E4248: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E424C: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter19setAutoExposureLockEi

~~~asm
0x000E4250: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4254: mov       r5, r0
0x000E4256: add       r7, sp, #0
0x000E4258: movs      r0, #0x10
0x000E425A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E425E: mov       r4, r0
0x000E4260: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4264: movs      r0, #0x10
0x000E4266: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E426A: mov       r1, r5
0x000E426C: mov       r6, r0
0x000E426E: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4272: mov       r0, r4
0x000E4274: mov       r2, r6
0x000E4276: mov.w     r1, #0x1e0
0x000E427A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E427E: movs      r0, #2
0x000E4280: movs      r1, #0x39
0x000E4282: mov       r2, r4
0x000E4284: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4288: b.w       #0xce4c4
0x000E428C: mov       r0, r4
0x000E428E: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4292: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter16setTouchFlexSpotEiii

~~~asm
0x000E4296: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E429A: mov       r5, r0
0x000E429C: add       r7, sp, #0
0x000E429E: movs      r0, #0x10
0x000E42A0: mov       r6, r1
0x000E42A2: mov       r8, r2
0x000E42A4: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E42A8: mov       r4, r0
0x000E42AA: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E42AE: movs      r0, #0x10
0x000E42B0: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E42B4: mov       r1, r5
0x000E42B6: mov       sl, r0
0x000E42B8: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E42BC: movs      r0, #0x10
0x000E42BE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E42C2: mov       r1, r6
0x000E42C4: mov       sb, r0
0x000E42C6: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E42CA: movs      r0, #0x10
0x000E42CC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E42D0: mov       r1, r8
0x000E42D2: mov       r5, r0
0x000E42D4: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E42D8: mov       r0, r4
0x000E42DA: mov       r2, sl
0x000E42DC: movw      r1, #0x31e
0x000E42E0: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E42E4: mov       r0, r4
0x000E42E6: mov       r2, sb
0x000E42E8: movw      r1, #0x321
0x000E42EC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E42F0: mov       r0, r4
0x000E42F2: mov       r2, r5
0x000E42F4: mov.w     r1, #0x324
0x000E42F8: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E42FC: movs      r0, #2
0x000E42FE: movs      r1, #0x6b
0x000E4300: mov       r2, r4
0x000E4302: pop.w     {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E4306: b.w       #0xce4c4
0x000E430A: mov       r0, r4
0x000E430C: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4310: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter18setAutoFocusAdjustEii

~~~asm
0x000E4314: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4318: mov       r5, r0
0x000E431A: add       r7, sp, #0
0x000E431C: movs      r0, #0x10
0x000E431E: mov       r6, r1
0x000E4320: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4324: mov       r4, r0
0x000E4326: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E432A: movs      r0, #0x10
0x000E432C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4330: mov       r1, r5
0x000E4332: mov       r8, r0
0x000E4334: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4338: movs      r0, #0x10
0x000E433A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E433E: mov       r1, r6
0x000E4340: mov       r5, r0
0x000E4342: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4346: mov       r0, r4
0x000E4348: mov       r2, r8
0x000E434A: movw      r1, #0x2ab
0x000E434E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4352: mov       r0, r4
0x000E4354: mov       r2, r5
0x000E4356: movw      r1, #0x2ae
0x000E435A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E435E: movs      r0, #2
0x000E4360: movs      r1, #0x5a
0x000E4362: mov       r2, r4
0x000E4364: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4368: b.w       #0xce4c4
0x000E436C: mov       r0, r4
0x000E436E: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4372: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter15setFaceScanModeEiib

~~~asm
0x000E4376: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E437A: mov       r5, r0
0x000E437C: add       r7, sp, #0
0x000E437E: movs      r0, #0x10
0x000E4380: mov       r6, r1
0x000E4382: mov       r8, r2
0x000E4384: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4388: mov       r4, r0
0x000E438A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E438E: movs      r0, #0x10
0x000E4390: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4394: mov       r1, r5
0x000E4396: mov       sl, r0
0x000E4398: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E439C: movs      r0, #0x10
0x000E439E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E43A2: mov       r1, r6
0x000E43A4: mov       sb, r0
0x000E43A6: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E43AA: movs      r0, #0x10
0x000E43AC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E43B0: mov       r1, r8
0x000E43B2: mov       r5, r0
0x000E43B4: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E43B8: mov       r0, r4
0x000E43BA: mov       r2, sl
0x000E43BC: mov.w     r1, #0x130
0x000E43C0: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E43C4: mov       r0, r4
0x000E43C6: mov       r2, sb
0x000E43C8: movw      r1, #0x367
0x000E43CC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E43D0: mov       r0, r4
0x000E43D2: mov       r2, r5
0x000E43D4: movw      r1, #0x36a
0x000E43D8: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E43DC: movs      r0, #2
0x000E43DE: movs      r1, #0x11
0x000E43E0: mov       r2, r4
0x000E43E2: pop.w     {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E43E6: b.w       #0xce4c4
0x000E43EA: mov       r0, r4
0x000E43EC: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E43F0: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter18setFaceFrameOutputEi

~~~asm
0x000E43F4: push.w    {r4, r5, r6, r7, r8, lr}
0x000E43F8: mov       r5, r0
0x000E43FA: add       r7, sp, #0
0x000E43FC: movs      r0, #0x10
0x000E43FE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4402: mov       r4, r0
0x000E4404: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4408: movs      r0, #0x10
0x000E440A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E440E: mov       r1, r5
0x000E4410: mov       r6, r0
0x000E4412: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4416: mov       r0, r4
0x000E4418: mov       r2, r6
0x000E441A: movw      r1, #0x36e
0x000E441E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4422: movs      r0, #2
0x000E4424: movs      r1, #0x78
0x000E4426: mov       r2, r4
0x000E4428: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E442C: b.w       #0xce4c4
0x000E4430: mov       r0, r4
0x000E4432: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4436: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter19setDisplayFaceFrameEb

~~~asm
0x000E443A: push.w    {r4, r5, r6, r7, r8, lr}
0x000E443E: mov       r5, r0
0x000E4440: add       r7, sp, #0
0x000E4442: movs      r0, #0x10
0x000E4444: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4448: mov       r4, r0
0x000E444A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E444E: movs      r0, #0x10
0x000E4450: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4454: movs      r1, #0
0x000E4456: mov       r6, r0
0x000E4458: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E445C: cbz       r5, #0xe446a
0x000E445E: movs      r0, #0x10
0x000E4460: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4464: movs      r1, #2
0x000E4466: mov       r5, r0
0x000E4468: b         #0xe4474
0x000E446A: movs      r0, #0x10
0x000E446C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4470: movs      r1, #1
0x000E4472: mov       r5, r0
0x000E4474: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4478: mov       r0, r4
0x000E447A: mov       r2, r5
0x000E447C: movw      r1, #0x1bf
0x000E4480: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4484: mov       r0, r4
0x000E4486: mov       r2, r6
0x000E4488: mov.w     r1, #0x1c0
0x000E448C: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4490: movs      r0, #2
0x000E4492: movs      r1, #0x30
0x000E4494: mov       r2, r4
0x000E4496: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E449A: b.w       #0xce4c4
0x000E449E: mov       r0, r4
0x000E44A0: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E44A4: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter19setWhiteBalanceLockEib

~~~asm
0x000E44A8: push.w    {r4, r5, r6, r7, r8, lr}
0x000E44AC: mov       r5, r0
0x000E44AE: add       r7, sp, #0
0x000E44B0: movs      r0, #0x10
0x000E44B2: mov       r6, r1
0x000E44B4: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E44B8: mov       r4, r0
0x000E44BA: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E44BE: movs      r0, #0x10
0x000E44C0: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E44C4: mov       r1, r5
0x000E44C6: mov       r8, r0
0x000E44C8: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E44CC: movs      r0, #0x10
0x000E44CE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E44D2: mov       r1, r6
0x000E44D4: mov       r5, r0
0x000E44D6: blx       #0xcd04c
0x000E44DA: mov       r0, r4
0x000E44DC: mov       r2, r8
0x000E44DE: movw      r1, #0x101
0x000E44E2: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E44E6: mov       r0, r4
0x000E44E8: mov       r2, r5
0x000E44EA: movw      r1, #0x203
0x000E44EE: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E44F2: movs      r0, #0x13
0x000E44F4: movs      r1, #3
0x000E44F6: mov       r2, r4
0x000E44F8: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E44FC: b.w       #0xce4c4
0x000E4500: mov       r0, r4
0x000E4502: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4506: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter23setShutterSpeedLowLimitEi

~~~asm
0x000E450A: push.w    {r4, r5, r6, r7, r8, lr}
0x000E450E: mov       r5, r0
0x000E4510: add       r7, sp, #0
0x000E4512: movs      r0, #0x10
0x000E4514: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4518: mov       r4, r0
0x000E451A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E451E: movs      r0, #0x10
0x000E4520: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4524: mov       r1, r5
0x000E4526: mov       r6, r0
0x000E4528: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E452C: mov       r0, r4
0x000E452E: mov       r2, r6
0x000E4530: movw      r1, #0x39f
0x000E4534: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4538: movs      r0, #2
0x000E453A: movs      r1, #0x7e
0x000E453C: mov       r2, r4
0x000E453E: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4542: b.w       #0xce4c4
0x000E4546: mov       r0, r4
0x000E4548: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E454C: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter15setShutterSpeedEi

~~~asm
0x000E4550: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4554: mov       r5, r0
0x000E4556: add       r7, sp, #0
0x000E4558: movs      r0, #0x10
0x000E455A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E455E: mov       r4, r0
0x000E4560: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4564: movs      r0, #0x10
0x000E4566: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E456A: mov       r1, r5
0x000E456C: mov       r6, r0
0x000E456E: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4572: mov       r0, r4
0x000E4574: mov       r2, r6
0x000E4576: mov.w     r1, #0x1a8
0x000E457A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E457E: movs      r0, #2
0x000E4580: movs      r1, #0x2c
0x000E4582: mov       r2, r4
0x000E4584: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4588: b.w       #0xce4c4
0x000E458C: mov       r0, r4
0x000E458E: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4592: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter12setIrisDriveEi

~~~asm
0x000E4596: push.w    {r4, r5, r6, r7, r8, lr}
0x000E459A: mov       r5, r0
0x000E459C: add       r7, sp, #0
0x000E459E: movs      r0, #0x10
0x000E45A0: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E45A4: mov       r4, r0
0x000E45A6: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E45AA: movs      r0, #0x10
0x000E45AC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E45B0: mov       r1, r5
0x000E45B2: mov       r6, r0
0x000E45B4: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E45B8: mov       r0, r4
0x000E45BA: mov       r2, r6
0x000E45BC: movw      r1, #0x1a7
0x000E45C0: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E45C4: movs      r0, #2
0x000E45C6: movs      r1, #0x2d
0x000E45C8: mov       r2, r4
0x000E45CA: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E45CE: b.w       #0xce4c4
0x000E45D2: mov       r0, r4
0x000E45D4: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E45D8: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter44setManualLensCorrectionDistortionMiddleLevelEi

~~~asm
0x000E45DC: push.w    {r4, r5, r6, r7, r8, lr}
0x000E45E0: mov       r5, r0
0x000E45E2: add       r7, sp, #0
0x000E45E4: movs      r0, #0x10
0x000E45E6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E45EA: mov       r4, r0
0x000E45EC: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E45F0: movs      r0, #0x10
0x000E45F2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E45F6: mov       r1, r5
0x000E45F8: mov       r6, r0
0x000E45FA: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E45FE: mov       r0, r4
0x000E4600: mov       r2, r6
0x000E4602: movw      r1, #0x399
0x000E4606: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E460A: movs      r0, #2
0x000E460C: movs      r1, #0x7d
0x000E460E: mov       r2, r4
0x000E4610: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4614: b.w       #0xce4c4
0x000E4618: mov       r0, r4
0x000E461A: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E461E: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter38setManualLensCorrectionDistortionLevelEi

~~~asm
0x000E4622: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4626: mov       r5, r0
0x000E4628: add       r7, sp, #0
0x000E462A: movs      r0, #0x10
0x000E462C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4630: mov       r4, r0
0x000E4632: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4636: movs      r0, #0x10
0x000E4638: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E463C: mov       r1, r5
0x000E463E: mov       r6, r0
0x000E4640: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4644: mov       r0, r4
0x000E4646: mov       r2, r6
0x000E4648: movw      r1, #0x396
0x000E464C: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4650: movs      r0, #2
0x000E4652: movs      r1, #0x7d
0x000E4654: mov       r2, r4
0x000E4656: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E465A: b.w       #0xce4c4
0x000E465E: mov       r0, r4
0x000E4660: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4664: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter48setManualLensCorrectionChromaAberrationBlueLevelEi

~~~asm
0x000E4668: push.w    {r4, r5, r6, r7, r8, lr}
0x000E466C: mov       r5, r0
0x000E466E: add       r7, sp, #0
0x000E4670: movs      r0, #0x10
0x000E4672: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4676: mov       r4, r0
0x000E4678: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E467C: movs      r0, #0x10
0x000E467E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4682: mov       r1, r5
0x000E4684: mov       r6, r0
0x000E4686: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E468A: mov       r0, r4
0x000E468C: mov       r2, r6
0x000E468E: movw      r1, #0x393
0x000E4692: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4696: movs      r0, #2
0x000E4698: movs      r1, #0x7d
0x000E469A: mov       r2, r4
0x000E469C: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E46A0: b.w       #0xce4c4
0x000E46A4: mov       r0, r4
0x000E46A6: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E46AA: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter47setManualLensCorrectionChromaAberrationRedLevelEi

~~~asm
0x000E46AE: push.w    {r4, r5, r6, r7, r8, lr}
0x000E46B2: mov       r5, r0
0x000E46B4: add       r7, sp, #0
0x000E46B6: movs      r0, #0x10
0x000E46B8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E46BC: mov       r4, r0
0x000E46BE: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E46C2: movs      r0, #0x10
0x000E46C4: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E46C8: mov       r1, r5
0x000E46CA: mov       r6, r0
0x000E46CC: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E46D0: mov       r0, r4
0x000E46D2: mov       r2, r6
0x000E46D4: mov.w     r1, #0x390
0x000E46D8: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E46DC: movs      r0, #2
0x000E46DE: movs      r1, #0x7d
0x000E46E0: mov       r2, r4
0x000E46E2: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E46E6: b.w       #0xce4c4
0x000E46EA: mov       r0, r4
0x000E46EC: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E46F0: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter41setManualLensCorrectionShadingMiddleLevelEi

~~~asm
0x000E46F4: push.w    {r4, r5, r6, r7, r8, lr}
0x000E46F8: mov       r5, r0
0x000E46FA: add       r7, sp, #0
0x000E46FC: movs      r0, #0x10
0x000E46FE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4702: mov       r4, r0
0x000E4704: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4708: movs      r0, #0x10
0x000E470A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E470E: mov       r1, r5
0x000E4710: mov       r6, r0
0x000E4712: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4716: mov       r0, r4
0x000E4718: mov       r2, r6
0x000E471A: movw      r1, #0x38d
0x000E471E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4722: movs      r0, #2
0x000E4724: movs      r1, #0x7d
0x000E4726: mov       r2, r4
0x000E4728: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E472C: b.w       #0xce4c4
0x000E4730: mov       r0, r4
0x000E4732: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4736: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter35setManualLensCorrectionShadingLevelEi

~~~asm
0x000E473A: push.w    {r4, r5, r6, r7, r8, lr}
0x000E473E: mov       r5, r0
0x000E4740: add       r7, sp, #0
0x000E4742: movs      r0, #0x10
0x000E4744: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4748: mov       r4, r0
0x000E474A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E474E: movs      r0, #0x10
0x000E4750: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4754: mov       r1, r5
0x000E4756: mov       r6, r0
0x000E4758: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E475C: mov       r0, r4
0x000E475E: mov       r2, r6
0x000E4760: movw      r1, #0x38a
0x000E4764: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4768: movs      r0, #2
0x000E476A: movs      r1, #0x7d
0x000E476C: mov       r2, r4
0x000E476E: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4772: b.w       #0xce4c4
0x000E4776: mov       r0, r4
0x000E4778: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E477C: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter46setManualLensCorrectionColorShadingMiddleLevelEi

~~~asm
0x000E4780: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4784: mov       r5, r0
0x000E4786: add       r7, sp, #0
0x000E4788: movs      r0, #0x10
0x000E478A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E478E: mov       r4, r0
0x000E4790: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4794: movs      r0, #0x10
0x000E4796: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E479A: mov       r1, r5
0x000E479C: mov       r6, r0
0x000E479E: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E47A2: mov       r0, r4
0x000E47A4: mov       r2, r6
0x000E47A6: movw      r1, #0x387
0x000E47AA: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E47AE: movs      r0, #2
0x000E47B0: movs      r1, #0x7d
0x000E47B2: mov       r2, r4
0x000E47B4: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E47B8: b.w       #0xce4c4
0x000E47BC: mov       r0, r4
0x000E47BE: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E47C2: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter44setManualLensCorrectionColorShadingBlueLevelEi

~~~asm
0x000E47C6: push.w    {r4, r5, r6, r7, r8, lr}
0x000E47CA: mov       r5, r0
0x000E47CC: add       r7, sp, #0
0x000E47CE: movs      r0, #0x10
0x000E47D0: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E47D4: mov       r4, r0
0x000E47D6: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E47DA: movs      r0, #0x10
0x000E47DC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E47E0: mov       r1, r5
0x000E47E2: mov       r6, r0
0x000E47E4: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E47E8: mov       r0, r4
0x000E47EA: mov       r2, r6
0x000E47EC: mov.w     r1, #0x384
0x000E47F0: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E47F4: movs      r0, #2
0x000E47F6: movs      r1, #0x7d
0x000E47F8: mov       r2, r4
0x000E47FA: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E47FE: b.w       #0xce4c4
0x000E4802: mov       r0, r4
0x000E4804: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4808: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter43setManualLensCorrectionColorShadingRedLevelEi

~~~asm
0x000E480C: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4810: mov       r5, r0
0x000E4812: add       r7, sp, #0
0x000E4814: movs      r0, #0x10
0x000E4816: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E481A: mov       r4, r0
0x000E481C: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4820: movs      r0, #0x10
0x000E4822: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4826: mov       r1, r5
0x000E4828: mov       r6, r0
0x000E482A: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E482E: mov       r0, r4
0x000E4830: mov       r2, r6
0x000E4832: movw      r1, #0x381
0x000E4836: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E483A: movs      r0, #2
0x000E483C: movs      r1, #0x7d
0x000E483E: mov       r2, r4
0x000E4840: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4844: b.w       #0xce4c4
0x000E4848: mov       r0, r4
0x000E484A: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E484E: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter27setManualLensCorrectionModeEi

~~~asm
0x000E4852: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4856: mov       r5, r0
0x000E4858: add       r7, sp, #0
0x000E485A: movs      r0, #0x10
0x000E485C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4860: mov       r4, r0
0x000E4862: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4866: movs      r0, #0x10
0x000E4868: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E486C: mov       r1, r5
0x000E486E: mov       r6, r0
0x000E4870: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4874: mov       r0, r4
0x000E4876: mov       r2, r6
0x000E4878: movw      r1, #0x37e
0x000E487C: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4880: movs      r0, #2
0x000E4882: movs      r1, #0x7d
0x000E4884: mov       r2, r4
0x000E4886: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E488A: b.w       #0xce4c4
0x000E488E: mov       r0, r4
0x000E4890: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4894: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter33setPictureEffectSoftHighKeyEffectEi

~~~asm
0x000E4898: push.w    {r4, r5, r6, r7, r8, lr}
0x000E489C: mov       r5, r0
0x000E489E: add       r7, sp, #0
0x000E48A0: movs      r0, #0x10
0x000E48A2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E48A6: mov       r4, r0
0x000E48A8: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E48AC: movs      r0, #0x10
0x000E48AE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E48B2: mov       r1, r5
0x000E48B4: mov       r6, r0
0x000E48B6: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E48BA: mov       r0, r4
0x000E48BC: mov       r2, r6
0x000E48BE: mov.w     r1, #0x39c
0x000E48C2: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E48C6: movs      r0, #2
0x000E48C8: movs      r1, #0x5b
0x000E48CA: mov       r2, r4
0x000E48CC: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E48D0: b.w       #0xce4c4
0x000E48D4: mov       r0, r4
0x000E48D6: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E48DA: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter26setPictureEffectWaterColorEi

~~~asm
0x000E48DE: push.w    {r4, r5, r6, r7, r8, lr}
0x000E48E2: mov       r5, r0
0x000E48E4: add       r7, sp, #0
0x000E48E6: movs      r0, #0x10
0x000E48E8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E48EC: mov       r4, r0
0x000E48EE: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E48F2: movs      r0, #0x10
0x000E48F4: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E48F8: mov       r1, r5
0x000E48FA: mov       r6, r0
0x000E48FC: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4900: mov       r0, r4
0x000E4902: mov       r2, r6
0x000E4904: movw      r1, #0x329
0x000E4908: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E490C: movs      r0, #2
0x000E490E: movs      r1, #0x5b
0x000E4910: mov       r2, r4
0x000E4912: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4916: b.w       #0xce4c4
0x000E491A: mov       r0, r4
0x000E491C: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4920: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter28setPictureEffectIllustrationEi

~~~asm
0x000E4924: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4928: mov       r5, r0
0x000E492A: add       r7, sp, #0
0x000E492C: movs      r0, #0x10
0x000E492E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4932: mov       r4, r0
0x000E4934: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4938: movs      r0, #0x10
0x000E493A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E493E: mov       r1, r5
0x000E4940: mov       r6, r0
0x000E4942: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4946: mov       r0, r4
0x000E4948: mov       r2, r6
0x000E494A: mov.w     r1, #0x32c
0x000E494E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4952: movs      r0, #2
0x000E4954: movs      r1, #0x5b
0x000E4956: mov       r2, r4
0x000E4958: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E495C: b.w       #0xce4c4
0x000E4960: mov       r0, r4
0x000E4962: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4966: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter29setPictureEffectMiniatureAreaEi

~~~asm
0x000E496A: push.w    {r4, r5, r6, r7, r8, lr}
0x000E496E: mov       r5, r0
0x000E4970: add       r7, sp, #0
0x000E4972: movs      r0, #0x10
0x000E4974: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4978: mov       r4, r0
0x000E497A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E497E: movs      r0, #0x10
0x000E4980: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4984: mov       r1, r5
0x000E4986: mov       r6, r0
0x000E4988: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E498C: mov       r0, r4
0x000E498E: mov       r2, r6
0x000E4990: mov.w     r1, #0x2c8
0x000E4994: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4998: movs      r0, #2
0x000E499A: movs      r1, #0x5b
0x000E499C: mov       r2, r4
0x000E499E: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E49A2: b.w       #0xce4c4
0x000E49A6: mov       r0, r4
0x000E49A8: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E49AC: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter22setPictureEffectHdrArtEi

~~~asm
0x000E49B0: push.w    {r4, r5, r6, r7, r8, lr}
0x000E49B4: mov       r5, r0
0x000E49B6: add       r7, sp, #0
0x000E49B8: movs      r0, #0x10
0x000E49BA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E49BE: mov       r4, r0
0x000E49C0: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E49C4: movs      r0, #0x10
0x000E49C6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E49CA: mov       r1, r5
0x000E49CC: mov       r6, r0
0x000E49CE: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E49D2: mov       r0, r4
0x000E49D4: mov       r2, r6
0x000E49D6: movw      r1, #0x2c5
0x000E49DA: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E49DE: movs      r0, #2
0x000E49E0: movs      r1, #0x5b
0x000E49E2: mov       r2, r4
0x000E49E4: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E49E8: b.w       #0xce4c4
0x000E49EC: mov       r0, r4
0x000E49EE: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E49F2: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setPictureEffectSoftFocusEi

~~~asm
0x000E49F6: push.w    {r4, r5, r6, r7, r8, lr}
0x000E49FA: mov       r5, r0
0x000E49FC: add       r7, sp, #0
0x000E49FE: movs      r0, #0x10
0x000E4A00: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4A04: mov       r4, r0
0x000E4A06: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4A0A: movs      r0, #0x10
0x000E4A0C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4A10: mov       r1, r5
0x000E4A12: mov       r6, r0
0x000E4A14: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4A18: mov       r0, r4
0x000E4A1A: mov       r2, r6
0x000E4A1C: movw      r1, #0x2c2
0x000E4A20: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4A24: movs      r0, #2
0x000E4A26: movs      r1, #0x5b
0x000E4A28: mov       r2, r4
0x000E4A2A: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4A2E: b.w       #0xce4c4
0x000E4A32: mov       r0, r4
0x000E4A34: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4A38: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter31setPictureEffectRoughMonochromeEi

~~~asm
0x000E4A3C: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4A40: mov       r5, r0
0x000E4A42: add       r7, sp, #0
0x000E4A44: movs      r0, #0x10
0x000E4A46: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4A4A: mov       r4, r0
0x000E4A4C: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4A50: movs      r0, #0x10
0x000E4A52: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4A56: mov       r1, r5
0x000E4A58: mov       r6, r0
0x000E4A5A: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4A5E: mov       r0, r4
0x000E4A60: mov       r2, r6
0x000E4A62: movw      r1, #0x2bf
0x000E4A66: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4A6A: movs      r0, #2
0x000E4A6C: movs      r1, #0x5b
0x000E4A6E: mov       r2, r4
0x000E4A70: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4A74: b.w       #0xce4c4
0x000E4A78: mov       r0, r4
0x000E4A7A: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4A7E: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setPictureEffectPartColorEi

~~~asm
0x000E4A82: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4A86: mov       r5, r0
0x000E4A88: add       r7, sp, #0
0x000E4A8A: movs      r0, #0x10
0x000E4A8C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4A90: mov       r4, r0
0x000E4A92: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4A96: movs      r0, #0x10
0x000E4A98: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4A9C: mov       r1, r5
0x000E4A9E: mov       r6, r0
0x000E4AA0: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4AA4: mov       r0, r4
0x000E4AA6: mov       r2, r6
0x000E4AA8: mov.w     r1, #0x2bc
0x000E4AAC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4AB0: movs      r0, #2
0x000E4AB2: movs      r1, #0x5b
0x000E4AB4: mov       r2, r4
0x000E4AB6: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4ABA: b.w       #0xce4c4
0x000E4ABE: mov       r0, r4
0x000E4AC0: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4AC4: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter29setPictureEffectPosterizationEi

~~~asm
0x000E4AC8: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4ACC: mov       r5, r0
0x000E4ACE: add       r7, sp, #0
0x000E4AD0: movs      r0, #0x10
0x000E4AD2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4AD6: mov       r4, r0
0x000E4AD8: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4ADC: movs      r0, #0x10
0x000E4ADE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4AE2: mov       r1, r5
0x000E4AE4: mov       r6, r0
0x000E4AE6: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4AEA: mov       r0, r4
0x000E4AEC: mov       r2, r6
0x000E4AEE: movw      r1, #0x2b9
0x000E4AF2: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4AF6: movs      r0, #2
0x000E4AF8: movs      r1, #0x5b
0x000E4AFA: mov       r2, r4
0x000E4AFC: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4B00: b.w       #0xce4c4
0x000E4B04: mov       r0, r4
0x000E4B06: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4B0A: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter37setPictureEffectToyCameraShadingLevelEi

~~~asm
0x000E4B0E: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4B12: mov       r5, r0
0x000E4B14: add       r7, sp, #0
0x000E4B16: movs      r0, #0x10
0x000E4B18: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4B1C: mov       r4, r0
0x000E4B1E: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4B22: movs      r0, #0x10
0x000E4B24: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4B28: mov       r1, r5
0x000E4B2A: mov       r6, r0
0x000E4B2C: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4B30: mov       r0, r4
0x000E4B32: mov       r2, r6
0x000E4B34: movw      r1, #0x3d9
0x000E4B38: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4B3C: movs      r0, #2
0x000E4B3E: movs      r1, #0x5b
0x000E4B40: mov       r2, r4
0x000E4B42: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4B46: b.w       #0xce4c4
0x000E4B4A: mov       r0, r4
0x000E4B4C: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4B50: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setPictureEffectToyCameraEi

~~~asm
0x000E4B54: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4B58: mov       r5, r0
0x000E4B5A: add       r7, sp, #0
0x000E4B5C: movs      r0, #0x10
0x000E4B5E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4B62: mov       r4, r0
0x000E4B64: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4B68: movs      r0, #0x10
0x000E4B6A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4B6E: mov       r1, r5
0x000E4B70: mov       r6, r0
0x000E4B72: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4B76: mov       r0, r4
0x000E4B78: mov       r2, r6
0x000E4B7A: movw      r1, #0x2b6
0x000E4B7E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4B82: movs      r0, #2
0x000E4B84: movs      r1, #0x5b
0x000E4B86: mov       r2, r4
0x000E4B88: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4B8C: b.w       #0xce4c4
0x000E4B90: mov       r0, r4
0x000E4B92: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4B96: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter16setPictureEffectEi

~~~asm
0x000E4B9A: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4B9E: mov       r5, r0
0x000E4BA0: add       r7, sp, #0
0x000E4BA2: movs      r0, #0x10
0x000E4BA4: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4BA8: mov       r4, r0
0x000E4BAA: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4BAE: movs      r0, #0x10
0x000E4BB0: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4BB4: mov       r1, r5
0x000E4BB6: mov       r6, r0
0x000E4BB8: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4BBC: mov       r0, r4
0x000E4BBE: mov       r2, r6
0x000E4BC0: movw      r1, #0x2b3
0x000E4BC4: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4BC8: movs      r0, #2
0x000E4BCA: movs      r1, #0x5b
0x000E4BCC: mov       r2, r4
0x000E4BCE: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4BD2: b.w       #0xce4c4
0x000E4BD6: mov       r0, r4
0x000E4BD8: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4BDC: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter22setRedEyeReductionModeEi

~~~asm
0x000E4BE0: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4BE4: mov       r5, r0
0x000E4BE6: add       r7, sp, #0
0x000E4BE8: movs      r0, #0x10
0x000E4BEA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4BEE: mov       r4, r0
0x000E4BF0: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4BF4: movs      r0, #0x10
0x000E4BF6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4BFA: mov       r1, r5
0x000E4BFC: mov       r6, r0
0x000E4BFE: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4C02: mov       r0, r4
0x000E4C04: mov       r2, r6
0x000E4C06: movw      r1, #0x17f
0x000E4C0A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4C0E: movs      r0, #3
0x000E4C10: movs      r1, #0x1b
0x000E4C12: mov       r2, r4
0x000E4C14: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4C18: b.w       #0xce4c4
0x000E4C1C: mov       r0, r4
0x000E4C1E: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4C22: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter11setHdrLevelEi

~~~asm
0x000E4C26: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4C2A: mov       r5, r0
0x000E4C2C: add       r7, sp, #0
0x000E4C2E: movs      r0, #0x10
0x000E4C30: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4C34: mov       r4, r0
0x000E4C36: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4C3A: movs      r0, #0x10
0x000E4C3C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4C40: mov       r1, r5
0x000E4C42: mov       r6, r0
0x000E4C44: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4C48: mov       r0, r4
0x000E4C4A: mov       r2, r6
0x000E4C4C: movw      r1, #0x1bb
0x000E4C50: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4C54: movs      r0, #3
0x000E4C56: movs      r1, #0x29
0x000E4C58: mov       r2, r4
0x000E4C5A: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4C5E: b.w       #0xce4c4
0x000E4C62: mov       r0, r4
0x000E4C64: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4C68: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter19setDroLevelForMovieEi

~~~asm
0x000E4C6C: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4C70: mov       r5, r0
0x000E4C72: add       r7, sp, #0
0x000E4C74: movs      r0, #0x10
0x000E4C76: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4C7A: mov       r4, r0
0x000E4C7C: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4C80: movs      r0, #0x10
0x000E4C82: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4C86: mov       r1, r5
0x000E4C88: mov       r6, r0
0x000E4C8A: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4C8E: mov       r0, r4
0x000E4C90: mov       r2, r6
0x000E4C92: mov.w     r1, #0x200
0x000E4C96: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4C9A: movs      r0, #0x15
0x000E4C9C: movs      r1, #7
0x000E4C9E: mov       r2, r4
0x000E4CA0: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4CA4: b.w       #0xce4c4
0x000E4CA8: mov       r0, r4
0x000E4CAA: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4CAE: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter19setDroLevelForStillEi

~~~asm
0x000E4CB2: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4CB6: mov       r5, r0
0x000E4CB8: add       r7, sp, #0
0x000E4CBA: movs      r0, #0x10
0x000E4CBC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4CC0: mov       r4, r0
0x000E4CC2: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4CC6: movs      r0, #0x10
0x000E4CC8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4CCC: mov       r1, r5
0x000E4CCE: mov       r6, r0
0x000E4CD0: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4CD4: mov       r0, r4
0x000E4CD6: mov       r2, r6
0x000E4CD8: mov.w     r1, #0x1b8
0x000E4CDC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4CE0: movs      r0, #3
0x000E4CE2: movs      r1, #0x28
0x000E4CE4: mov       r2, r4
0x000E4CE6: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4CEA: b.w       #0xce4c4
0x000E4CEE: mov       r0, r4
0x000E4CF0: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4CF4: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setAfAreaFlexibleSpotSizeEi

~~~asm
0x000E4CF8: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4CFC: sub       sp, #8
0x000E4CFE: mov       r5, r0
0x000E4D00: add       r7, sp, #8
0x000E4D02: movs      r0, #0x10
0x000E4D04: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4D08: mov       r4, r0
0x000E4D0A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4D0E: movs      r0, #0x10
0x000E4D10: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4D14: movs      r1, #4
0x000E4D16: mov       r6, r0
0x000E4D18: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4D1C: movs      r0, #0x10
0x000E4D1E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4D22: mov       r1, r5
0x000E4D24: mov       r8, r0
0x000E4D26: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4D2A: ldr       r3, [pc, #0x44]
0x000E4D2C: movs      r1, #0
0x000E4D2E: movs      r2, #3
0x000E4D30: mov.w     r0, #0x154
0x000E4D34: add       r3, pc
0x000E4D36: str       r5, [sp]
0x000E4D38: bl        #0xe3a70
0x000E4D3C: mov       r0, r4
0x000E4D3E: mov       r2, r6
0x000E4D40: movw      r1, #0x153
0x000E4D44: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4D48: mov       r0, r4
0x000E4D4A: mov       r2, r8
0x000E4D4C: movw      r1, #0x443
0x000E4D50: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4D54: movs      r0, #2
0x000E4D56: movs      r1, #0x16
0x000E4D58: mov       r2, r4
0x000E4D5A: mov       sp, r7
0x000E4D5C: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4D60: b.w       #0xce4c4
0x000E4D64: mov       r0, r4
0x000E4D66: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4D6A: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E4D6E: nop       
0x000E4D70: cmp       r0, #0xeb
0x000E4D72: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter18setAfAreaLocalModeEi

~~~asm
0x000E4D74: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4D78: mov       r5, r0
0x000E4D7A: add       r7, sp, #0
0x000E4D7C: movs      r0, #0x10
0x000E4D7E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4D82: mov       r4, r0
0x000E4D84: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4D88: movs      r0, #0x10
0x000E4D8A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4D8E: movs      r1, #1
0x000E4D90: mov       r8, r0
0x000E4D92: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4D96: movs      r0, #0x10
0x000E4D98: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4D9C: mov       r1, r5
0x000E4D9E: mov       r6, r0
0x000E4DA0: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4DA4: mov       r0, r4
0x000E4DA6: mov       r2, r8
0x000E4DA8: mov.w     r1, #0x2f4
0x000E4DAC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4DB0: mov       r0, r4
0x000E4DB2: mov       r2, r6
0x000E4DB4: mov.w     r1, #0x156
0x000E4DB8: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4DBC: movs      r0, #2
0x000E4DBE: movs      r1, #0x16
0x000E4DC0: mov       r2, r4
0x000E4DC2: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4DC6: b.w       #0xce4c4
0x000E4DCA: mov       r0, r4
0x000E4DCC: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4DD0: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setAfAreaFlexibleSpotModeESt4pairIiiEb

~~~asm
0x000E4DD4: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4DD8: sub       sp, #0x18
0x000E4DDA: add       r7, sp, #8
0x000E4DDC: mov       r5, r2
0x000E4DDE: stm.w     r7, {r0, r1}
0x000E4DE2: movs      r0, #0x10
0x000E4DE4: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4DE8: mov       r4, r0
0x000E4DEA: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4DEE: movs      r0, #0x10
0x000E4DF0: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4DF4: movs      r1, #4
0x000E4DF6: mov       r8, r0
0x000E4DF8: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4DFC: movs      r0, #0x14
0x000E4DFE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4E02: ldm.w     r7, {r1, r2}
0x000E4E06: mov       r6, r0
0x000E4E08: blx       #0xce130 ; PLT -> _ZN8PrmPointC1Eii [GOT 0x001C6044]
0x000E4E0C: mov       r0, r4
0x000E4E0E: movw      r1, #0x153
0x000E4E12: mov       r2, r8
0x000E4E14: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4E18: mov       r0, r4
0x000E4E1A: mov.w     r1, #0x10e
0x000E4E1E: mov       r2, r6
0x000E4E20: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4E24: cbz       r5, #0xe4e64
0x000E4E26: blx       #0xd3224
0x000E4E2A: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000E4E2E: movw      r1, #0x300d
0x000E4E32: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000E4E36: mov       r1, r7
0x000E4E38: mov       r5, r0
0x000E4E3A: add.w     r0, r7, #8
0x000E4E3E: blx       #0xd25fc ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition26convertToScalarCoordinatesERKSt4pairIiiE [GOT 0x001C769C]
0x000E4E42: mov       r0, r5
0x000E4E44: add.w     r1, r7, #8
0x000E4E48: blx       #0xc9ee8 ; PLT -> _ZN12SCALARDAEMON14ParameterEntry3setERKSt4pairIiiE [GOT 0x001C4AD4]
0x000E4E4C: ldr       r3, [r7, #8]
0x000E4E4E: mov.w     r0, #0x154
0x000E4E52: movs      r1, #0
0x000E4E54: movs      r2, #3
0x000E4E56: str       r3, [sp]
0x000E4E58: ldr       r3, [r7, #0xc]
0x000E4E5A: str       r3, [sp, #4]
0x000E4E5C: ldr       r3, [pc, #0x3c]
0x000E4E5E: add       r3, pc
0x000E4E60: bl        #0xe3a70
0x000E4E64: ldr       r3, [r7]
0x000E4E66: movs      r1, #0
0x000E4E68: movs      r2, #3
0x000E4E6A: mov.w     r0, #0x154
0x000E4E6E: str       r3, [sp]
0x000E4E70: ldr       r3, [r7, #4]
0x000E4E72: str       r3, [sp, #4]
0x000E4E74: ldr       r3, [pc, #0x28]
0x000E4E76: add       r3, pc
0x000E4E78: bl        #0xe3a70
0x000E4E7C: movs      r0, #2
0x000E4E7E: movs      r1, #0x16
0x000E4E80: mov       r2, r4
0x000E4E82: blx       #0xce4c8 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE [GOT 0x001C6170]
0x000E4E86: add.w     r7, r7, #0x10
0x000E4E8A: mov       sp, r7
0x000E4E8C: pop.w     {r4, r5, r6, r7, r8, pc}
0x000E4E90: mov       r0, r4
0x000E4E92: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4E96: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E4E9A: nop       
0x000E4E9C: movs      r7, #0xf6
0x000E4E9E: movs      r7, r0
0x000E4EA0: cmp       r0, #0x19
0x000E4EA2: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter16setAfAreaModeAltEi

~~~asm
0x000E4EA4: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4EA8: mov       r5, r0
0x000E4EAA: add       r7, sp, #0
0x000E4EAC: movs      r0, #0x10
0x000E4EAE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4EB2: mov       r4, r0
0x000E4EB4: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4EB8: movs      r0, #0x10
0x000E4EBA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4EBE: mov       r1, r5
0x000E4EC0: mov       r6, r0
0x000E4EC2: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4EC6: mov       r0, r4
0x000E4EC8: mov       r2, r6
0x000E4ECA: mov.w     r1, #0x2f4
0x000E4ECE: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4ED2: movs      r0, #2
0x000E4ED4: movs      r1, #0x16
0x000E4ED6: mov       r2, r4
0x000E4ED8: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4EDC: b.w       #0xce4c4
0x000E4EE0: mov       r0, r4
0x000E4EE2: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4EE6: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter13setAfAreaModeEi

~~~asm
0x000E4EEA: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4EEE: mov       r5, r0
0x000E4EF0: add       r7, sp, #0
0x000E4EF2: movs      r0, #0x10
0x000E4EF4: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4EF8: mov       r4, r0
0x000E4EFA: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4EFE: movs      r0, #0x10
0x000E4F00: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4F04: mov       r1, r5
0x000E4F06: mov       r6, r0
0x000E4F08: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4F0C: mov       r0, r4
0x000E4F0E: mov       r2, r6
0x000E4F10: movw      r1, #0x153
0x000E4F14: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4F18: movs      r0, #2
0x000E4F1A: movs      r1, #0x16
0x000E4F1C: mov       r2, r4
0x000E4F1E: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4F22: b.w       #0xce4c4
0x000E4F26: mov       r0, r4
0x000E4F28: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4F2C: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter14setAeMeterModeEi

~~~asm
0x000E4F30: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4F34: mov       r5, r0
0x000E4F36: add       r7, sp, #0
0x000E4F38: movs      r0, #0x10
0x000E4F3A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4F3E: mov       r4, r0
0x000E4F40: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4F44: movs      r0, #0x10
0x000E4F46: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4F4A: mov       r1, r5
0x000E4F4C: mov       r6, r0
0x000E4F4E: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4F52: mov       r0, r4
0x000E4F54: mov       r2, r6
0x000E4F56: movw      r1, #0x193
0x000E4F5A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4F5E: movs      r0, #2
0x000E4F60: movs      r1, #0x27
0x000E4F62: mov       r2, r4
0x000E4F64: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E4F68: b.w       #0xce4c4
0x000E4F6C: mov       r0, r4
0x000E4F6E: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4F72: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter15setIsoSpeedRateEiii

~~~asm
0x000E4F76: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E4F7A: mov       r5, r0
0x000E4F7C: add       r7, sp, #0
0x000E4F7E: movs      r0, #0x10
0x000E4F80: mov       r6, r1
0x000E4F82: mov       r8, r2
0x000E4F84: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4F88: mov       r4, r0
0x000E4F8A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E4F8E: movs      r0, #0x10
0x000E4F90: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4F94: mov       r1, r5
0x000E4F96: mov       sl, r0
0x000E4F98: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4F9C: movs      r0, #0x10
0x000E4F9E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4FA2: mov       r1, r6
0x000E4FA4: mov       sb, r0
0x000E4FA6: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4FAA: movs      r0, #0x10
0x000E4FAC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E4FB0: mov       r1, r8
0x000E4FB2: mov       r5, r0
0x000E4FB4: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E4FB8: mov       r0, r4
0x000E4FBA: mov       r2, sl
0x000E4FBC: mov.w     r1, #0x1ee
0x000E4FC0: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4FC4: mov       r0, r4
0x000E4FC6: mov       r2, sb
0x000E4FC8: movw      r1, #0x1ef
0x000E4FCC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4FD0: mov       r0, r4
0x000E4FD2: mov       r2, r5
0x000E4FD4: mov.w     r1, #0x1f0
0x000E4FD8: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E4FDC: movs      r0, #2
0x000E4FDE: movs      r1, #0x3f
0x000E4FE0: mov       r2, r4
0x000E4FE2: pop.w     {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E4FE6: b.w       #0xce4c4
0x000E4FEA: mov       r0, r4
0x000E4FEC: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E4FF0: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter12setFocusModeEii

~~~asm
0x000E4FF4: push.w    {r4, r5, r6, r7, r8, lr}
0x000E4FF8: mov       r5, r0
0x000E4FFA: add       r7, sp, #0
0x000E4FFC: movs      r0, #0x10
0x000E4FFE: mov       r6, r1
0x000E5000: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E5004: mov       r4, r0
0x000E5006: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E500A: movs      r0, #0x10
0x000E500C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E5010: mov       r1, r5
0x000E5012: mov       r8, r0
0x000E5014: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E5018: movs      r0, #0x10
0x000E501A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E501E: mov       r1, r6
0x000E5020: mov       r5, r0
0x000E5022: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E5026: mov       r0, r4
0x000E5028: mov       r2, r8
0x000E502A: mov.w     r1, #0x124
0x000E502E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E5032: mov       r0, r4
0x000E5034: mov       r2, r5
0x000E5036: movw      r1, #0x127
0x000E503A: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E503E: movs      r0, #2
0x000E5040: movs      r1, #0xe
0x000E5042: mov       r2, r4
0x000E5044: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E5048: b.w       #0xce4c4
0x000E504C: mov       r0, r4
0x000E504E: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E5052: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter16setStrobeEvShiftEii

~~~asm
0x000E5056: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E505A: mov       r5, r0
0x000E505C: add       r7, sp, #0
0x000E505E: movs      r0, #0x10
0x000E5060: mov       r6, r1
0x000E5062: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E5066: mov       r4, r0
0x000E5068: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E506C: movs      r0, #0x10
0x000E506E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E5072: mov       r1, r5
0x000E5074: mov       sb, r0
0x000E5076: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E507A: movs      r0, #0x10
0x000E507C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E5080: mov       r1, r6
0x000E5082: mov       r8, r0
0x000E5084: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E5088: movs      r0, #0x10
0x000E508A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E508E: movs      r1, #3
0x000E5090: mov       r5, r0
0x000E5092: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E5096: mov       r0, r4
0x000E5098: mov       r2, sb
0x000E509A: mov.w     r1, #0x1ae
0x000E509E: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E50A2: mov       r0, r4
0x000E50A4: mov       r2, r8
0x000E50A6: movw      r1, #0x1b1
0x000E50AA: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E50AE: mov       r0, r4
0x000E50B0: mov       r2, r5
0x000E50B2: movw      r1, #0x215
0x000E50B6: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E50BA: movs      r0, #3
0x000E50BC: movs      r1, #0x24
0x000E50BE: mov       r2, r4
0x000E50C0: pop.w     {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E50C4: b.w       #0xce4c4
0x000E50C8: mov       r0, r4
0x000E50CA: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E50CE: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter13setStrobeModeEi

~~~asm
0x000E50D2: push.w    {r4, r5, r6, r7, r8, lr}
0x000E50D6: mov       r5, r0
0x000E50D8: add       r7, sp, #0
0x000E50DA: movs      r0, #0x10
0x000E50DC: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E50E0: mov       r4, r0
0x000E50E2: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E50E6: movs      r0, #0x10
0x000E50E8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E50EC: mov       r1, r5
0x000E50EE: mov       r6, r0
0x000E50F0: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E50F4: mov       r0, r4
0x000E50F6: mov       r2, r6
0x000E50F8: mov.w     r1, #0x1a8
0x000E50FC: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E5100: movs      r0, #3
0x000E5102: movs      r1, #0x23
0x000E5104: mov       r2, r4
0x000E5106: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E510A: b.w       #0xce4c4
0x000E510E: mov       r0, r4
0x000E5110: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E5114: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter15setExposureBiasEii

~~~asm
0x000E5118: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E511C: mov       r5, r0
0x000E511E: add       r7, sp, #0
0x000E5120: movs      r0, #0x10
0x000E5122: mov       r6, r1
0x000E5124: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E5128: mov       r4, r0
0x000E512A: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E512E: movs      r0, #0x10
0x000E5130: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E5134: movs      r1, #2
0x000E5136: mov       sb, r0
0x000E5138: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E513C: movs      r0, #0x10
0x000E513E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E5142: mov       r1, r5
0x000E5144: mov       r8, r0
0x000E5146: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E514A: movs      r0, #0x10
0x000E514C: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E5150: mov       r1, r6
0x000E5152: mov       r5, r0
0x000E5154: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E5158: mov       r0, r4
0x000E515A: mov       r2, sb
0x000E515C: movw      r1, #0x1a9
0x000E5160: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E5164: mov       r0, r4
0x000E5166: mov       r2, r8
0x000E5168: mov.w     r1, #0x1ac
0x000E516C: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E5170: mov       r0, r4
0x000E5172: mov       r2, r5
0x000E5174: movw      r1, #0x1af
0x000E5178: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E517C: movs      r0, #2
0x000E517E: movs      r1, #0x2e
0x000E5180: mov       r2, r4
0x000E5182: pop.w     {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E5186: b.w       #0xce4c4
0x000E518A: mov       r0, r4
0x000E518C: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E5190: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

### Disassembly: _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter15setExposureModeEi

~~~asm
0x000E5194: push.w    {r4, r5, r6, r7, r8, lr}
0x000E5198: mov       r5, r0
0x000E519A: add       r7, sp, #0
0x000E519C: movs      r0, #0x10
0x000E519E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E51A2: mov       r4, r0
0x000E51A4: blx       #0xcc1cc ; PLT -> _ZN12SCALARDAEMON12SysParamListC1Ev [GOT 0x001C5624]
0x000E51A8: movs      r0, #0x10
0x000E51AA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E51AE: mov       r1, r5
0x000E51B0: mov       r6, r0
0x000E51B2: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E51B6: mov       r0, r4
0x000E51B8: mov       r2, r6
0x000E51BA: mov.w     r1, #0x12a
0x000E51BE: blx       #0xd1f68 ; PLT -> _ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase [GOT 0x001C7474]
0x000E51C2: movs      r0, #2
0x000E51C4: movs      r1, #0x10
0x000E51C6: mov       r2, r4
0x000E51C8: pop.w     {r4, r5, r6, r7, r8, lr}
0x000E51CC: b.w       #0xce4c4
0x000E51D0: mov       r0, r4
0x000E51D2: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E51D6: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
~~~

## libInfraLensCommunicator.so

- Defined ARM functions: 18
- Selected functions disassembled: 18


### Disassembly: _ZN16LensCommunicatorC1Ev

~~~asm
0x00000F7C: push      {r3, r4, r7, lr}
0x00000F7E: mov       r4, r0
0x00000F80: ldr       r3, [pc, #0x4c]
0x00000F82: movs      r2, #0
0x00000F84: ldr       r1, [pc, #0x40]
0x00000F86: add       r7, sp, #0
0x00000F88: str       r2, [r0]
0x00000F8A: add       r3, pc
0x00000F8C: str       r2, [r4, #0xc]
0x00000F8E: str       r2, [r4, #0x10]
0x00000F90: strh      r2, [r4, #0x14]
0x00000F92: ldr       r0, [pc, #0x38]
0x00000F94: ldr       r2, [pc, #0x3c]
0x00000F96: str       r1, [r4, #8]
0x00000F98: mov       r1, r4
0x00000F9A: str       r0, [r4, #4]
0x00000F9C: ldr       r2, [r3, r2]
0x00000F9E: mov       r3, r4
0x00000FA0: blx       #0xca4
0x00000FA4: cbz       r0, #0xfae
0x00000FA6: movs      r0, #2
0x00000FA8: movs      r1, #1
0x00000FAA: movs      r2, #0x8a
0x00000FAC: b         #0xfc0
0x00000FAE: mov.w     r0, #0x2000
0x00000FB2: blx       #0xd64
0x00000FB6: str       r0, [r4, #0x10]
0x00000FB8: cbnz      r0, #0xfc4
0x00000FBA: adds      r0, #2
0x00000FBC: movs      r1, #1
0x00000FBE: movs      r2, #0x92
0x00000FC0: bl        #0xed4
0x00000FC4: mov       r0, r4
0x00000FC6: pop       {r3, r4, r7, pc}
0x00000FC8: strh      r6, [r0, #0x12]
0x00000FCA: lsls      r1, r4, #3
0x00000FCC: strh      r4, [r5, #0x24]
0x00000FCE: lsls      r5, r7, #5
0x00000FD0: ldrh      r2, [r4, #0x14]
0x00000FD2: movs      r0, r0
0x00000FD4: lsls      r0, r2, #2
0x00000FD6: movs      r0, r0
~~~

### Disassembly: _ZN16LensCommunicatorC2Ev

~~~asm
0x00000F7C: push      {r3, r4, r7, lr}
0x00000F7E: mov       r4, r0
0x00000F80: ldr       r3, [pc, #0x4c]
0x00000F82: movs      r2, #0
0x00000F84: ldr       r1, [pc, #0x40]
0x00000F86: add       r7, sp, #0
0x00000F88: str       r2, [r0]
0x00000F8A: add       r3, pc
0x00000F8C: str       r2, [r4, #0xc]
0x00000F8E: str       r2, [r4, #0x10]
0x00000F90: strh      r2, [r4, #0x14]
0x00000F92: ldr       r0, [pc, #0x38]
0x00000F94: ldr       r2, [pc, #0x3c]
0x00000F96: str       r1, [r4, #8]
0x00000F98: mov       r1, r4
0x00000F9A: str       r0, [r4, #4]
0x00000F9C: ldr       r2, [r3, r2]
0x00000F9E: mov       r3, r4
0x00000FA0: blx       #0xca4
0x00000FA4: cbz       r0, #0xfae
0x00000FA6: movs      r0, #2
0x00000FA8: movs      r1, #1
0x00000FAA: movs      r2, #0x8a
0x00000FAC: b         #0xfc0
0x00000FAE: mov.w     r0, #0x2000
0x00000FB2: blx       #0xd64
0x00000FB6: str       r0, [r4, #0x10]
0x00000FB8: cbnz      r0, #0xfc4
0x00000FBA: adds      r0, #2
0x00000FBC: movs      r1, #1
0x00000FBE: movs      r2, #0x92
0x00000FC0: bl        #0xed4
0x00000FC4: mov       r0, r4
0x00000FC6: pop       {r3, r4, r7, pc}
0x00000FC8: strh      r6, [r0, #0x12]
0x00000FCA: lsls      r1, r4, #3
0x00000FCC: strh      r4, [r5, #0x24]
0x00000FCE: lsls      r5, r7, #5
0x00000FD0: ldrh      r2, [r4, #0x14]
0x00000FD2: movs      r0, r0
0x00000FD4: lsls      r0, r2, #2
0x00000FD6: movs      r0, r0
~~~

### Disassembly: _Z23LensCommunicator_CreatePN3MWF5ErrCdE

~~~asm
0x00000FD8: push      {r3, r4, r5, r6, r7, lr}
0x00000FDA: mov       r4, r0
0x00000FDC: movs      r0, #0
0x00000FDE: add       r7, sp, #0
0x00000FE0: str       r0, [r4]
0x00000FE2: movs      r1, #1
0x00000FE4: mov       r2, r0
0x00000FE6: bl        #0xed4
0x00000FEA: movs      r0, #0x18
0x00000FEC: blx       #0xd58
0x00000FF0: mov       r5, r0
0x00000FF2: mov       r6, r0
0x00000FF4: blx       #0xd3c
0x00000FF8: movs      r3, #0
0x00000FFA: str       r3, [r4]
0x00000FFC: mov       r0, r6
0x00000FFE: pop       {r3, r4, r5, r6, r7, pc}
0x00001000: mov       r6, r0
0x00001002: mov       r0, r5
0x00001004: blx       #0xc88
0x00001008: mov       r0, r6
0x0000100A: b         #0x1014
0x0000100C: blx       #0xd7c
0x00001010: blx       #0xcd4
0x00001014: blx       #0xd94
0x00001018: movs      r0, #2
0x0000101A: movs      r1, #1
0x0000101C: movs      r2, #0x4a
0x0000101E: bl        #0xed4
0x00001022: movs      r3, #1
0x00001024: str       r3, [r4]
0x00001026: blx       #0xd7c
0x0000102A: movs      r6, #0
0x0000102C: b         #0xffc
~~~

### Disassembly: _ZN16LensCommunicatorD1Ev

~~~asm
0x0000102E: push      {r3, r4, r7, lr}
0x00001030: mov       r4, r0
0x00001032: ldr       r0, [r0, #0x10]
0x00001034: add       r7, sp, #0
0x00001036: cbz       r0, #0x1040
0x00001038: blx       #0xcf0
0x0000103C: movs      r3, #0
0x0000103E: str       r3, [r4, #0x10]
0x00001040: ldr       r0, [r4, #4]
0x00001042: ldr       r1, [r4]
0x00001044: blx       #0xd24
0x00001048: cbz       r0, #0x1054
0x0000104A: movs      r0, #2
0x0000104C: movs      r1, #1
0x0000104E: movs      r2, #0xb0
0x00001050: bl        #0xed4
0x00001054: mov       r0, r4
0x00001056: pop       {r3, r4, r7, pc}
~~~

### Disassembly: _ZN16LensCommunicatorD2Ev

~~~asm
0x0000102E: push      {r3, r4, r7, lr}
0x00001030: mov       r4, r0
0x00001032: ldr       r0, [r0, #0x10]
0x00001034: add       r7, sp, #0
0x00001036: cbz       r0, #0x1040
0x00001038: blx       #0xcf0
0x0000103C: movs      r3, #0
0x0000103E: str       r3, [r4, #0x10]
0x00001040: ldr       r0, [r4, #4]
0x00001042: ldr       r1, [r4]
0x00001044: blx       #0xd24
0x00001048: cbz       r0, #0x1054
0x0000104A: movs      r0, #2
0x0000104C: movs      r1, #1
0x0000104E: movs      r2, #0xb0
0x00001050: bl        #0xed4
0x00001054: mov       r0, r4
0x00001056: pop       {r3, r4, r7, pc}
~~~

### Disassembly: _Z24LensCommunicator_DestroyPv

~~~asm
0x00001058: push      {r4, r5, r7, lr}
0x0000105A: mov       r4, r0
0x0000105C: add       r7, sp, #0
0x0000105E: cbz       r0, #0x106a
0x00001060: blx       #0xda0
0x00001064: mov       r0, r4
0x00001066: blx       #0xc88
0x0000106A: movs      r0, #0
0x0000106C: movs      r1, #2
0x0000106E: mov       r2, r0
0x00001070: pop.w     {r4, r5, r7, lr}
0x00001074: b.w       #0xed4
~~~

### Disassembly: _ZN16LensCommunicator11FinalizeCmdEP16__extcmd_svc_msg

~~~asm
0x00001078: push      {r7, lr}
0x0000107A: add       r7, sp, #0
0x0000107C: cbnz      r1, #0x1090
0x0000107E: movs      r0, #2
0x00001080: adds      r1, #1
0x00001082: movw      r2, #0x165
0x00001086: bl        #0xed4
0x0000108A: mov.w     r0, #-1
0x0000108E: pop       {r7, pc}
0x00001090: movs      r0, #0
0x00001092: str       r0, [r1, #4]
0x00001094: pop       {r7, pc}
~~~

### Disassembly: _ZN16LensCommunicator10SndSyncMsgEPvj

~~~asm
0x00001096: push      {r4, r5, r7, lr}
0x00001098: mov       r3, r0
0x0000109A: add       r7, sp, #0
0x0000109C: mov       r5, r2
0x0000109E: mov       r4, r1
0x000010A0: cbz       r1, #0x10c6
0x000010A2: mov       r0, r1
0x000010A4: ldr       r1, [r3, #4]
0x000010A6: bl        #0xe80
0x000010AA: mov       r0, r5
0x000010AC: mov       r1, r4
0x000010AE: blx       #0xdec
0x000010B2: cbz       r0, #0x10ca
0x000010B4: movs      r0, #2
0x000010B6: movs      r1, #1
0x000010B8: movw      r2, #0x227
0x000010BC: bl        #0xed4
0x000010C0: mvn       r0, #4
0x000010C4: pop       {r4, r5, r7, pc}
0x000010C6: mov.w     r0, #-1
0x000010CA: pop       {r4, r5, r7, pc}
~~~

### Disassembly: _ZN16LensCommunicator7InitCmdEP16__extcmd_svc_msg

~~~asm
0x000010CC: push.w    {r4, r5, r6, r7, r8, lr}
0x000010D0: sub       sp, #0x10
0x000010D2: mov       r4, r0
0x000010D4: add       r7, sp, #0
0x000010D6: mov       r6, r1
0x000010D8: cbnz      r1, #0x10e4
0x000010DA: movs      r0, #2
0x000010DC: movs      r1, #1
0x000010DE: movw      r2, #0x107
0x000010E2: b         #0x10fe
0x000010E4: ldr       r5, [r0, #8]
0x000010E6: add.w     r1, r7, #0xc
0x000010EA: movs      r2, #0x54
0x000010EC: movs      r3, #1
0x000010EE: mov       r0, r5
0x000010F0: blx       #0xd0c
0x000010F4: cbz       r0, #0x1108
0x000010F6: movs      r0, #2
0x000010F8: movs      r1, #1
0x000010FA: movw      r2, #0x113
0x000010FE: bl        #0xed4
0x00001102: mov.w     r8, #-1
0x00001106: b         #0x117e
0x00001108: ldr       r3, [r7, #0xc]
0x0000110A: mov       r0, r4
0x0000110C: ldr       r2, [pc, #0x7c]
0x0000110E: mov       r1, r3
0x00001110: str       r2, [r3]
0x00001112: ldr       r2, [r4, #4]
0x00001114: str       r2, [r3, #8]
0x00001116: ldr       r2, [pc, #0x78]
0x00001118: str       r2, [r3, #0x50]
0x0000111A: movs      r2, #6
0x0000111C: strh      r2, [r3, #0x10]
0x0000111E: mov.w     r2, #0x2000
0x00001122: str       r2, [r3, #0x14]
0x00001124: str       r2, [r3, #0x18]
0x00001126: mov       r2, r5
0x00001128: str       r3, [r7, #4]
0x0000112A: blx       #0xcbc
0x0000112E: ldr       r3, [r7, #4]
0x00001130: mov       r8, r0
0x00001132: cbz       r0, #0x1142
0x00001134: movs      r0, #2
0x00001136: movs      r1, #1
0x00001138: movw      r2, #0x129
0x0000113C: bl        #0xed4
0x00001140: b         #0x1164
0x00001142: ldr       r2, [r3, #4]
0x00001144: cbnz      r2, #0x114e
0x00001146: ldr       r3, [r3, #0xc]
0x00001148: str       r3, [r4, #0xc]
0x0000114A: str       r0, [r6, #4]
0x0000114C: b         #0x1164
0x0000114E: mvn       r8, #4
0x00001152: movs      r0, #2
0x00001154: movs      r1, #1
0x00001156: movw      r2, #0x13b
0x0000115A: bl        #0xed4
0x0000115E: mov.w     r3, #-1
0x00001162: str       r3, [r6, #4]
0x00001164: mov       r0, r5
0x00001166: ldr       r1, [r7, #0xc]
0x00001168: blx       #0xdf8
0x0000116C: cbz       r0, #0x117e
0x0000116E: movs      r0, #2
0x00001170: movs      r1, #1
0x00001172: mov.w     r2, #0x146
0x00001176: mvn       r8, #4
0x0000117A: bl        #0xed4
0x0000117E: mov       r0, r8
0x00001180: add.w     r7, r7, #0x10
0x00001184: mov       sp, r7
0x00001186: pop.w     {r4, r5, r6, r7, r8, pc}
0x0000118A: nop       
0x0000118C: movs      r1, r0
0x0000118E: movs      r0, #0
0x00001190: orrs      r1, r4
0x00001192: strh      r5, [r4, #0x3a]
~~~

### Disassembly: _ZN16LensCommunicator8StartEvtEP16__extcmd_svc_msg

~~~asm
0x00001194: push      {r4, r5, r7, lr}
0x00001196: sub       sp, #8
0x00001198: mov       r4, r0
0x0000119A: add       r7, sp, #0
0x0000119C: cbnz      r1, #0x11a8
0x0000119E: movs      r0, #2
0x000011A0: adds      r1, #1
0x000011A2: movw      r2, #0x24a
0x000011A6: b         #0x11c0
0x000011A8: ldr       r5, [r0, #8]
0x000011AA: adds      r1, r7, #4
0x000011AC: movs      r2, #0x54
0x000011AE: movs      r3, #1
0x000011B0: mov       r0, r5
0x000011B2: blx       #0xd0c
0x000011B6: cbz       r0, #0x11ca
0x000011B8: movs      r0, #2
0x000011BA: movs      r1, #1
0x000011BC: movw      r2, #0x256
0x000011C0: bl        #0xed4
0x000011C4: mov.w     r4, #-1
0x000011C8: b         #0x1262
0x000011CA: ldr       r3, [r7, #4]
0x000011CC: ldr       r2, [pc, #0x9c]
0x000011CE: str       r2, [r3]
0x000011D0: ldr       r2, [r4, #4]
0x000011D2: str       r2, [r3, #8]
0x000011D4: ldr       r2, [r4, #0xc]
0x000011D6: str       r2, [r3, #0xc]
0x000011D8: ldr       r2, [pc, #0x94]
0x000011DA: str       r2, [r3, #0x50]
0x000011DC: ldr       r2, [r4, #0x10]
0x000011DE: cbnz      r2, #0x120a
0x000011E0: movs      r0, #2
0x000011E2: movs      r1, #1
0x000011E4: mov.w     r2, #0x264
0x000011E8: bl        #0xed4
0x000011EC: mov       r0, r5
0x000011EE: ldr       r1, [r7, #4]
0x000011F0: blx       #0xdf8
0x000011F4: cmp       r0, #0
0x000011F6: beq       #0x125e
0x000011F8: movs      r0, #2
0x000011FA: movs      r1, #1
0x000011FC: movw      r2, #0x26b
0x00001200: mvn       r4, #9
0x00001204: bl        #0xed4
0x00001208: b         #0x1262
0x0000120A: str       r0, [r3, #0x10]
0x0000120C: movs      r1, #0xff
0x0000120E: ldr       r2, [r4, #0x10]
0x00001210: str       r0, [r3, #0x18]
0x00001212: str       r0, [r3, #0x20]
0x00001214: str       r2, [r3, #0x14]
0x00001216: mov.w     r2, #0x2000
0x0000121A: str       r0, [r3, #0x24]
0x0000121C: str       r2, [r3, #0x1c]
0x0000121E: str       r0, [r3, #0x28]
0x00001220: str       r0, [r3, #0x2c]
0x00001222: ldr       r0, [r4, #0x10]
0x00001224: blx       #0xcc8
0x00001228: mov       r0, r4
0x0000122A: ldr       r1, [r7, #4]
0x0000122C: mov       r2, r5
0x0000122E: blx       #0xcbc
0x00001232: mov       r4, r0
0x00001234: cbz       r0, #0x1242
0x00001236: movs      r0, #2
0x00001238: movs      r1, #1
0x0000123A: mov.w     r2, #0x284
0x0000123E: bl        #0xed4
0x00001242: mov       r0, r5
0x00001244: ldr       r1, [r7, #4]
0x00001246: blx       #0xdf8
0x0000124A: cbz       r0, #0x1262
0x0000124C: movs      r0, #2
0x0000124E: movs      r1, #1
0x00001250: movw      r2, #0x28b
0x00001254: mvn       r4, #4
0x00001258: bl        #0xed4
0x0000125C: b         #0x1262
0x0000125E: mvn       r4, #3
0x00001262: mov       r0, r4
0x00001264: add.w     r7, r7, #8
0x00001268: mov       sp, r7
0x0000126A: pop       {r4, r5, r7, pc}
0x0000126C: movs      r2, r0
0x0000126E: movs      r0, #0
0x00001270: ldrsb     r0, [r7, r1]
0x00001272: asrs      r4, r6, #8
~~~

### Disassembly: _ZN16LensCommunicator23GetSuopportedCommandIdsEPv

~~~asm
0x00001274: push      {r4, r5, r6, r7, lr}
0x00001276: sub       sp, #0xc
0x00001278: add       r7, sp, #0
0x0000127A: movs      r5, #0
0x0000127C: mov       r6, r0
0x0000127E: str       r5, [r7]
0x00001280: mov       r4, r1
0x00001282: cmp       r1, #0
0x00001284: beq       #0x130e
0x00001286: mov       r0, r5
0x00001288: movs      r1, #3
0x0000128A: mov       r2, r5
0x0000128C: bl        #0xed4
0x00001290: mov       r1, r5
0x00001292: mov.w     r2, #0x2000
0x00001296: mov       r0, r4
0x00001298: blx       #0xcc8
0x0000129C: add.w     r1, r7, #8
0x000012A0: movw      r3, #0x1ff0
0x000012A4: mov       r0, r4
0x000012A6: str       r3, [r1, #-0x4]!
0x000012AA: movs      r2, #4
0x000012AC: blx       #0xd18
0x000012B0: ldrh      r3, [r6, #0x14]
0x000012B2: strb      r3, [r4, #4]
0x000012B4: ldrh      r3, [r6, #0x14]
0x000012B6: strb      r5, [r4, #7]
0x000012B8: lsrs      r3, r3, #8
0x000012BA: strb      r3, [r4, #5]
0x000012BC: movs      r3, #1
0x000012BE: strb      r3, [r4, #6]
0x000012C0: adds      r3, #7
0x000012C2: movs      r2, #0
0x000012C4: strb      r2, [r4, r3]
0x000012C6: adds      r3, #1
0x000012C8: cmp       r3, #0x10
0x000012CA: bne       #0x12c2
0x000012CC: ldr       r5, [r7]
0x000012CE: ldr       r3, [pc, #0x4c]
0x000012D0: subs      r2, r5, #1
0x000012D2: add       r3, pc
0x000012D4: add.w     r3, r3, r2, lsl #1
0x000012D8: b         #0x12dc
0x000012DA: adds      r5, #1
0x000012DC: ldrh      r1, [r3, #2]!
0x000012E0: movw      r2, #0xffff
0x000012E4: cmp       r1, r2
0x000012E6: bne       #0x12da
0x000012E8: add.w     r1, r7, #8
0x000012EC: movs      r2, #4
0x000012EE: add.w     r0, r4, #0x10
0x000012F2: str       r5, [r1, #-0x8]!
0x000012F6: mov       r1, r7
0x000012F8: blx       #0xd18
0x000012FC: ldr       r1, [pc, #0x20]
0x000012FE: add.w     r0, r4, #0x14
0x00001302: lsls      r2, r5, #1
0x00001304: add       r1, pc
0x00001306: blx       #0xd18
0x0000130A: movs      r0, #0
0x0000130C: b         #0x1312
0x0000130E: mov.w     r0, #-1
0x00001312: add.w     r7, r7, #0xc
0x00001316: mov       sp, r7
0x00001318: pop       {r4, r5, r6, r7, pc}
0x0000131A: nop       
0x0000131C: strh      r6, [r7, #0x3e]
0x0000131E: movs      r0, r0
0x00001320: strh      r4, [r1, #0x3e]
0x00001322: movs      r0, r0
~~~

### Disassembly: _ZN16LensCommunicator18GetMountedLensInfoEPv

~~~asm
0x00001324: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x00001328: sub       sp, #0x14
0x0000132A: add       r7, sp, #0
0x0000132C: movs      r5, #0
0x0000132E: mov       r6, r0
0x00001330: str       r5, [r7, #8]
0x00001332: mov       r4, r1
0x00001334: str       r5, [r7, #4]
0x00001336: cmp       r1, #0
0x00001338: beq.w     #0x14fa
0x0000133C: mov       r0, r5
0x0000133E: movs      r1, #4
0x00001340: mov       r2, r5
0x00001342: bl        #0xed4
0x00001346: mov       r1, r5
0x00001348: mov.w     r2, #0x2000
0x0000134C: mov       r0, r4
0x0000134E: blx       #0xcc8
0x00001352: add.w     r1, r7, #0x10
0x00001356: movw      r3, #0x1ff0
0x0000135A: mov       r0, r4
0x0000135C: str       r3, [r1, #-0x4]!
0x00001360: movs      r2, #4
0x00001362: blx       #0xd18
0x00001366: ldrh      r3, [r6, #0x14]
0x00001368: strb      r3, [r4, #4]
0x0000136A: ldrh      r3, [r6, #0x14]
0x0000136C: strb      r5, [r4, #7]
0x0000136E: lsrs      r3, r3, #8
0x00001370: strb      r3, [r4, #5]
0x00001372: movs      r3, #1
0x00001374: strb      r3, [r4, #6]
0x00001376: adds      r3, #7
0x00001378: movs      r2, #0
0x0000137A: strb      r2, [r4, r3]
0x0000137C: adds      r3, #1
0x0000137E: cmp       r3, #0x10
0x00001380: bne       #0x1378
0x00001382: ldr       r0, [pc, #0x188]
0x00001384: add.w     r1, r7, #8
0x00001388: adds      r2, #0xc
0x0000138A: subs      r3, #0xf
0x0000138C: blx       #0xd0c
0x00001390: cbz       r0, #0x139c
0x00001392: movs      r0, #2
0x00001394: movs      r1, #1
0x00001396: movw      r2, #0x316
0x0000139A: b         #0x1448
0x0000139C: ldr.w     r8, [r7, #8]
0x000013A0: mov.w     sb, #1
0x000013A4: mov       r0, r6
0x000013A6: ldr       r2, [pc, #0x164]
0x000013A8: mov       r1, r8
0x000013AA: str.w     sb, [r8]
0x000013AE: blx       #0xcbc
0x000013B2: mov       r1, sb
0x000013B4: mov       r5, r0
0x000013B6: cbz       r0, #0x13c0
0x000013B8: movs      r0, #2
0x000013BA: movw      r2, #0x321
0x000013BE: b         #0x146a
0x000013C0: ldr.w     r3, [r8, #4]
0x000013C4: cmp       r3, #4
0x000013C6: bhi       #0x1432
0x000013C8: tbb       [pc, r3]
0x000013CC: adds      r3, #3
0x000013CE: adds      r6, r4, #0
0x000013D0: movs      r4, r5
0x000013D2: ldr.w     r3, [r8, #8]
0x000013D6: cbnz      r3, #0x13f6
0x000013D8: add.w     r8, r7, #0x10
0x000013DC: ldr       r0, [pc, #0x12c]
0x000013DE: ldr       r1, [r8, #-0x8]!
0x000013E2: blx       #0xdf8
0x000013E6: ldr       r0, [pc, #0x124]
0x000013E8: mov       r1, r8
0x000013EA: movs      r2, #0x14
0x000013EC: movs      r3, #1
0x000013EE: blx       #0xd0c
0x000013F2: cbz       r0, #0x144e
0x000013F4: b         #0x1440
0x000013F6: movs      r3, #3
0x000013F8: movs      r0, #2
0x000013FA: str       r3, [r7, #4]
0x000013FC: movs      r1, #1
0x000013FE: mov.w     r2, #0x330
0x00001402: b         #0x140e
0x00001404: movs      r0, #2
0x00001406: movw      r2, #0x337
0x0000140A: str.w     sb, [r7, #4]
0x0000140E: bl        #0xed4
0x00001412: mov.w     r8, #0
0x00001416: b         #0x14c4
0x00001418: movs      r0, #2
0x0000141A: movs      r1, #1
0x0000141C: str       r0, [r7, #4]
0x0000141E: mov.w     r2, #0x33c
0x00001422: b         #0x140e
0x00001424: movs      r3, #3
0x00001426: movs      r0, #2
0x00001428: str       r3, [r7, #4]
0x0000142A: movs      r1, #1
0x0000142C: movw      r2, #0x341
0x00001430: b         #0x140e
0x00001432: movs      r3, #4
0x00001434: movs      r0, #2
0x00001436: str       r3, [r7, #4]
0x00001438: movs      r1, #1
0x0000143A: movw      r2, #0x346
0x0000143E: b         #0x140e
0x00001440: movs      r0, #2
0x00001442: movs      r1, #1
0x00001444: movw      r2, #0x352
0x00001448: bl        #0xed4
0x0000144C: b         #0x1476
0x0000144E: ldr.w     r8, [r7, #8]
0x00001452: ldr       r2, [pc, #0xb8]
0x00001454: mov       r1, r8
0x00001456: str.w     r0, [r8]
0x0000145A: mov       r0, r6
0x0000145C: blx       #0xcbc
0x00001460: cbz       r0, #0x147c
0x00001462: movs      r0, #2
0x00001464: movs      r1, #1
0x00001466: movw      r2, #0x35d
0x0000146A: bl        #0xed4
0x0000146E: ldr       r0, [pc, #0x9c]
0x00001470: ldr       r1, [r7, #8]
0x00001472: blx       #0xdf8
0x00001476: mvn       r5, #4
0x0000147A: b         #0x14fe
0x0000147C: ldr.w     r3, [r8, #4]
0x00001480: cmp       r3, #4
0x00001482: bhi       #0x14b4
0x00001484: tbb       [pc, r3]
0x00001488: asrs      r6, r3, #0x18
0x0000148A: lsls      r1, r1, #0xc
0x0000148C: movs      r7, r1
0x0000148E: movs      r1, #1
0x00001490: movs      r0, #2
0x00001492: str       r1, [r7, #4]
0x00001494: movw      r2, #0x36b
0x00001498: b         #0x14c0
0x0000149A: movs      r0, #2
0x0000149C: movs      r1, #1
0x0000149E: str       r0, [r7, #4]
0x000014A0: mov.w     r2, #0x370
0x000014A4: b         #0x14c0
0x000014A6: movs      r3, #3
0x000014A8: movs      r0, #2
0x000014AA: str       r3, [r7, #4]
0x000014AC: movs      r1, #1
0x000014AE: movw      r2, #0x375
0x000014B2: b         #0x14c0
0x000014B4: movs      r0, #2
0x000014B6: movs      r1, #1
0x000014B8: movw      r2, #0x37a
0x000014BC: movs      r3, #4
0x000014BE: str       r3, [r7, #4]
0x000014C0: bl        #0xed4
0x000014C4: add.w     r0, r4, #0x10
0x000014C8: adds      r1, r7, #4
0x000014CA: movs      r2, #4
0x000014CC: blx       #0xd18
0x000014D0: ldr       r3, [r7, #4]
0x000014D2: cbnz      r3, #0x14e4
0x000014D4: add.w     r0, r4, #0x14
0x000014D8: add.w     r1, r8, #8
0x000014DC: movs      r2, #0xa
0x000014DE: blx       #0xd18
0x000014E2: b         #0x14f0
0x000014E4: movs      r0, #2
0x000014E6: movs      r1, #1
0x000014E8: movw      r2, #0x38d
0x000014EC: bl        #0xed4
0x000014F0: ldr       r1, [r7, #8]
0x000014F2: ldr       r0, [pc, #0x18]
0x000014F4: blx       #0xdf8
0x000014F8: b         #0x14fe
0x000014FA: mov.w     r5, #-1
0x000014FE: mov       r0, r5
0x00001500: add.w     r7, r7, #0x14
0x00001504: mov       sp, r7
0x00001506: pop.w     {r4, r5, r6, r7, r8, sb, pc}
0x0000150A: nop       
0x0000150C: lsls      r0, r2, #0xf
0x0000150E: lsls      r5, r4, #4
~~~

### Disassembly: _ZN16LensCommunicator10ReadBackupEiiPv

~~~asm
0x00001510: push      {r3, r4, r5, r6, r7, lr}
0x00001512: mov       r0, r2
0x00001514: add       r7, sp, #0
0x00001516: mov       r4, r1
0x00001518: mov       r5, r2
0x0000151A: mov       r6, r3
0x0000151C: blx       #0xd88
0x00001520: cmp       r0, r4
0x00001522: bne       #0x153a
0x00001524: mov       r0, r5
0x00001526: mov       r1, r6
0x00001528: blx       #0xc6c
0x0000152C: cmp       r0, #0
0x0000152E: bge       #0x154c
0x00001530: movs      r0, #2
0x00001532: movs      r1, #1
0x00001534: movw      r2, #0x3b7
0x00001538: b         #0x1542
0x0000153A: movs      r0, #2
0x0000153C: movs      r1, #1
0x0000153E: movw      r2, #0x3c5
0x00001542: bl        #0xed4
0x00001546: mov.w     r0, #-1
0x0000154A: pop       {r3, r4, r5, r6, r7, pc}
0x0000154C: movs      r0, #0
0x0000154E: pop       {r3, r4, r5, r6, r7, pc}
~~~

### Disassembly: _ZN16LensCommunicator13SetInvalidCmdEPv

~~~asm
0x00001550: push      {r4, r5, r7, lr}
0x00001552: sub       sp, #8
0x00001554: mov       r5, r0
0x00001556: add       r7, sp, #0
0x00001558: mov       r4, r1
0x0000155A: cbnz      r1, #0x156e
0x0000155C: movs      r0, #2
0x0000155E: movs      r1, #1
0x00001560: movw      r2, #0x3e7
0x00001564: bl        #0xed4
0x00001568: mov.w     r0, #-1
0x0000156C: b         #0x15ac
0x0000156E: mov       r0, r1
0x00001570: mov.w     r2, #0x2000
0x00001574: movs      r1, #0
0x00001576: blx       #0xcc8
0x0000157A: add.w     r1, r7, #8
0x0000157E: movw      r3, #0x1ff0
0x00001582: mov       r0, r4
0x00001584: str       r3, [r1, #-0x4]!
0x00001588: movs      r2, #4
0x0000158A: blx       #0xd18
0x0000158E: ldrh      r3, [r5, #0x14]
0x00001590: strb      r3, [r4, #4]
0x00001592: ldrh      r3, [r5, #0x14]
0x00001594: lsrs      r3, r3, #8
0x00001596: strb      r3, [r4, #5]
0x00001598: movs      r3, #0
0x0000159A: strb      r3, [r4, #6]
0x0000159C: adds      r3, #1
0x0000159E: strb      r3, [r4, #7]
0x000015A0: adds      r3, #7
0x000015A2: movs      r0, #0
0x000015A4: strb      r0, [r4, r3]
0x000015A6: adds      r3, #1
0x000015A8: cmp       r3, #0x10
0x000015AA: bne       #0x15a2
0x000015AC: add.w     r7, r7, #8
0x000015B0: mov       sp, r7
0x000015B2: pop       {r4, r5, r7, pc}
~~~

### Disassembly: _ZN16LensCommunicator13ReqTranserCmpEP16__extcmd_svc_msg

~~~asm
0x000015B4: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000015B8: sub       sp, #0xc
0x000015BA: mov       r4, r0
0x000015BC: add       r7, sp, #0
0x000015BE: cbnz      r1, #0x15ca
0x000015C0: movs      r0, #2
0x000015C2: adds      r1, #1
0x000015C4: movw      r2, #0x193
0x000015C8: b         #0x163a
0x000015CA: ldr       r5, [r1, #0x24]
0x000015CC: ldr.w     fp, [r0, #8]
0x000015D0: cbz       r5, #0x15fa
0x000015D2: cmp.w     r5, #-1
0x000015D6: bne       #0x15ea
0x000015D8: movs      r0, #2
0x000015DA: movs      r1, #1
0x000015DC: movw      r2, #0x19f
0x000015E0: mov.w     r8, #0
0x000015E4: bl        #0xed4
0x000015E8: b         #0x16f0
0x000015EA: movs      r0, #2
0x000015EC: movs      r1, #1
0x000015EE: movw      r2, #0x1a3
0x000015F2: movs      r5, #0
0x000015F4: bl        #0xed4
0x000015F8: b         #0x1622
0x000015FA: ldr       r3, [r1, #0x10]
0x000015FC: cbnz      r3, #0x160e
0x000015FE: ldr       r3, [r1, #0x14]
0x00001600: movw      r5, #0x2710
0x00001604: mov.w     sl, #0x80
0x00001608: ldrh      r3, [r3, #4]
0x0000160A: strh      r3, [r0, #0x14]
0x0000160C: b         #0x1624
0x0000160E: cmp       r3, #0x80
0x00001610: beq       #0x1622
0x00001612: movs      r0, #2
0x00001614: movs      r1, #1
0x00001616: movw      r2, #0x1b3
0x0000161A: mov       r8, r5
0x0000161C: bl        #0xed4
0x00001620: b         #0x16f0
0x00001622: mov       sl, r5
0x00001624: mov       r0, fp
0x00001626: adds      r1, r7, #4
0x00001628: movs      r2, #0x54
0x0000162A: movs      r3, #1
0x0000162C: blx       #0xd0c
0x00001630: cbz       r0, #0x1644
0x00001632: movs      r0, #2
0x00001634: movs      r1, #1
0x00001636: movw      r2, #0x1bb
0x0000163A: bl        #0xed4
0x0000163E: mov.w     r8, #-1
0x00001642: b         #0x16f0
0x00001644: ldr       r6, [r7, #4]
0x00001646: cmp.w     sl, #0x80
0x0000164A: ldr       r3, [pc, #0xb4]
0x0000164C: ldr.w     sb, [r4, #0x10]
0x00001650: str       r3, [r6]
0x00001652: ldr       r3, [r4, #4]
0x00001654: str       r3, [r6, #8]
0x00001656: ldr       r3, [r4, #0xc]
0x00001658: str       r3, [r6, #0xc]
0x0000165A: ldr       r3, [pc, #0xa8]
0x0000165C: str       r3, [r6, #0x50]
0x0000165E: bne       #0x16a2
0x00001660: ldrh      r3, [r4, #0x14]
0x00001662: cmp       r3, #1
0x00001664: beq       #0x166c
0x00001666: cmp       r3, #2
0x00001668: bne       #0x1680
0x0000166A: b         #0x1676
0x0000166C: mov       r0, r4
0x0000166E: mov       r1, sb
0x00001670: blx       #0xcb0
0x00001674: b         #0x1694
0x00001676: mov       r0, r4
0x00001678: mov       r1, sb
0x0000167A: blx       #0xdac
0x0000167E: b         #0x1694
0x00001680: movs      r0, #2
0x00001682: movs      r1, #1
0x00001684: movw      r2, #0x1d5
0x00001688: bl        #0xed4
0x0000168C: mov       r0, r4
0x0000168E: mov       r1, sb
0x00001690: blx       #0xc60
0x00001694: mov       r8, r0
0x00001696: cbz       r0, #0x16a2
0x00001698: movs      r0, #2
0x0000169A: movs      r1, #1
0x0000169C: movw      r2, #0x1dd
0x000016A0: b         #0x16d2
0x000016A2: movs      r3, #0
0x000016A4: mov.w     r2, #0x2000
0x000016A8: str.w     sl, [r6, #0x10]
0x000016AC: mov       r0, r4
0x000016AE: str       r2, [r6, #0x1c]
0x000016B0: mov       r2, fp
0x000016B2: str.w     sb, [r6, #0x14]
0x000016B6: str       r3, [r6, #0x18]
0x000016B8: str       r5, [r6, #0x20]
0x000016BA: str       r3, [r6, #0x24]
0x000016BC: str       r3, [r6, #0x28]
0x000016BE: str       r3, [r6, #0x2c]
0x000016C0: ldr       r1, [r7, #4]
0x000016C2: blx       #0xcbc
0x000016C6: mov       r8, r0
0x000016C8: cbz       r0, #0x16d6
0x000016CA: movs      r0, #2
0x000016CC: movs      r1, #1
0x000016CE: movw      r2, #0x1f1
0x000016D2: bl        #0xed4
0x000016D6: mov       r0, fp
0x000016D8: ldr       r1, [r7, #4]
0x000016DA: blx       #0xdf8
0x000016DE: cbz       r0, #0x16f0
0x000016E0: movs      r0, #2
0x000016E2: movs      r1, #1
0x000016E4: mov.w     r2, #0x1fa
0x000016E8: mvn       r8, #4
0x000016EC: bl        #0xed4
0x000016F0: movs      r3, #0
0x000016F2: mov       r0, r8
0x000016F4: strh      r3, [r4, #0x14]
0x000016F6: add.w     r7, r7, #0xc
0x000016FA: mov       sp, r7
0x000016FC: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x00001700: movs      r2, r0
0x00001702: movs      r0, #0
~~~

### Disassembly: _ZN16LensCommunicator16OsalSyncRcvMsgCbEPvS0_

~~~asm
0x00001708: push      {r7, lr}
0x0000170A: mov       r3, r1
0x0000170C: add       r7, sp, #0
0x0000170E: mov       r1, r0
0x00001710: cmp       r0, #0
0x00001712: beq       #0x175c
0x00001714: ldr       r2, [r0]
0x00001716: ldr       r0, [pc, #0x48]
0x00001718: cmp       r2, r0
0x0000171A: beq       #0x173e
0x0000171C: bgt       #0x1726
0x0000171E: subs      r0, #1
0x00001720: cmp       r2, r0
0x00001722: bne       #0x175c
0x00001724: b         #0x1734
0x00001726: ldr       r0, [pc, #0x3c]
0x00001728: cmp       r2, r0
0x0000172A: beq       #0x1748
0x0000172C: ldr       r0, [pc, #0x38]
0x0000172E: cmp       r2, r0
0x00001730: bne       #0x175c
0x00001732: b         #0x1752
0x00001734: mov       r0, r3
0x00001736: pop.w     {r7, lr}
0x0000173A: b.w       #0xd48
0x0000173E: mov       r0, r3
0x00001740: pop.w     {r7, lr}
0x00001744: b.w       #0xce0
0x00001748: mov       r0, r3
0x0000174A: pop.w     {r7, lr}
0x0000174E: b.w       #0xc94
0x00001752: mov       r0, r3
0x00001754: pop.w     {r7, lr}
0x00001758: b.w       #0xdd0
0x0000175C: pop       {r7, pc}
0x0000175E: nop       
0x00001760: movs      r2, r0
0x00001762: asrs      r0, r0, #0x20
0x00001764: movs      r2, r0
0x00001766: movs      r1, #0
0x00001768: movs      r1, r0
0x0000176A: adds      r0, #0
~~~

### Disassembly: LensCommunicator_Init

~~~asm
0x0000176C: push      {r7, lr}
0x0000176E: sub       sp, #8
0x00001770: add       r7, sp, #0
0x00001772: add.w     r0, r7, #8
0x00001776: movs      r3, #0
0x00001778: str       r3, [r0, #-0x4]!
0x0000177C: blx       #0xd70
0x00001780: ldr       r3, [pc, #0xc]
0x00001782: add       r3, pc
0x00001784: str       r0, [r3]
0x00001786: add.w     r7, r7, #8
0x0000178A: mov       sp, r7
0x0000178C: pop       {r7, pc}
0x0000178E: nop       
0x00001790: strh      r2, [r3, #0x1a]
0x00001792: movs      r0, r0
~~~

### Disassembly: LensCommunicator_Exit

~~~asm
0x00001794: ldr       r0, [pc, #0x10]
0x00001796: push      {r7, lr}
0x00001798: add       r0, pc
0x0000179A: ldr       r0, [r0]
0x0000179C: add       r7, sp, #0
0x0000179E: pop.w     {r7, lr}
0x000017A2: b.w       #0xcfc
0x000017A6: nop       
0x000017A8: strh      r4, [r0, #0x1a]
0x000017AA: movs      r0, r0
~~~

## libsencore.so

- Defined ARM functions: 589
- Selected functions disassembled: 0

