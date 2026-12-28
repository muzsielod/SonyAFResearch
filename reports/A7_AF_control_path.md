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
- Selected functions disassembled: 83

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

### Disassembly: _ZN12SCALARDAEMON17FocusAreaPosition22getYUVCoordinateSystemERSt4pairIiiES3_

~~~asm
0x000E02C4: movs      r3, #0
0x000E02C6: str       r3, [r0]
0x000E02C8: str       r3, [r0, #4]
0x000E02CA: movw      r3, #0x27f
0x000E02CE: push      {r7, lr}
0x000E02D0: add       r7, sp, #0
0x000E02D2: str       r3, [r1]
0x000E02D4: subs      r3, #0xa0
0x000E02D6: str       r3, [r1, #4]
0x000E02D8: pop       {r7, pc}
~~~

### Disassembly: _ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemENS0_12DISPLAY_TYPEENS0_10WIDE_IMAGEENS0_12ASPECT_RATIOERSt4pairIiiES6_

~~~asm
0x000E03CC: ldr       r1, [pc, #0x9c]
0x000E03CE: push.w    {r3, r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E03D2: mov       r4, r3
0x000E03D4: ldr       r3, [pc, #0x98]
0x000E03D6: add       r1, pc
0x000E03D8: add       r7, sp, #0
0x000E03DA: mov       r6, r0
0x000E03DC: mov       r8, r2
0x000E03DE: mov.w     sb, #0
0x000E03E2: ldr       r3, [r1, r3]
0x000E03E4: ldr       r5, [r7, #0x28]
0x000E03E6: add.w     sl, r3, #8
0x000E03EA: mov       fp, r3
0x000E03EC: blx       #0xcee00 ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition20getImagerAspectRatioEv [GOT 0x001C646C]
0x000E03F0: ldr       r3, [sl, #-0x8]
0x000E03F4: cmp       r0, r3
0x000E03F6: bne       #0xe0456
0x000E03F8: mov       r0, r6
0x000E03FA: blx       #0xd1ec8 ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition20getDisplayTypeDetailENS0_12DISPLAY_TYPEE [GOT 0x001C7440]
0x000E03FE: ldr       r3, [sl, #-0x4]
0x000E0402: cmp       r0, r3
0x000E0404: bne       #0xe0456
0x000E0406: ldr.w     r3, [sl]
0x000E040A: cmp       r8, r3
0x000E040C: bne       #0xe0456
0x000E040E: movs      r3, #0x1c
0x000E0410: mla       r3, r3, sb, fp
0x000E0414: ldr       r1, [r3, #0xc]
0x000E0416: ldr       r2, [r3, #0x10]
0x000E0418: ldr       r0, [r3, #0x14]
0x000E041A: ldr       r3, [r3, #0x18]
0x000E041C: str       r1, [r4]
0x000E041E: adds      r1, r1, r0
0x000E0420: str       r2, [r4, #4]
0x000E0422: adds      r2, r2, r3
0x000E0424: subs      r1, #1
0x000E0426: subs      r2, #1
0x000E0428: cmp.w     sb, #0x12
0x000E042C: str       r1, [r5]
0x000E042E: str       r2, [r5, #4]
0x000E0430: bls       #0xe0466
0x000E0432: ldr       r3, [pc, #0x40]
0x000E0434: mov.w     r0, #0x154
0x000E0438: movs      r1, #0
0x000E043A: movs      r2, #1
0x000E043C: add       r3, pc
0x000E043E: bl        #0xe01e4
0x000E0442: movs      r3, #0
0x000E0444: str       r3, [r4]
0x000E0446: str       r3, [r4, #4]
0x000E0448: movw      r3, #0x27f
0x000E044C: str       r3, [r5]
0x000E044E: subs      r3, #0xa0
0x000E0450: str       r3, [r5, #4]
0x000E0452: pop.w     {r3, r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000E0456: add.w     sb, sb, #1
0x000E045A: add.w     sl, sl, #0x1c
0x000E045E: cmp.w     sb, #0x13
0x000E0462: bne       #0xe03ec
0x000E0464: b         #0xe0432
0x000E0466: pop.w     {r3, r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000E046A: nop       
0x000E046C: mvns      r2, r4
0x000E046E: movs      r6, r1
0x000E0470: subs      r2, #0x38
0x000E0472: movs      r0, r0
0x000E0474: subs      r7, #0x80
0x000E0476: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON17FocusAreaPosition19getCurrentYUVLayoutEv

~~~asm
0x000E0644: ldr       r3, [pc, #0xd0]
0x000E0646: push      {r4, r5, r6, r7, lr}
0x000E0648: sub       sp, #0xc
0x000E064A: add       r3, pc
0x000E064C: mov       r4, r0
0x000E064E: add       r7, sp, #8
0x000E0650: ldm       r3, {r0, r1, r2, r3}
0x000E0652: stm.w     r4, {r0, r1, r2, r3}
0x000E0656: blx       #0xd3224
0x000E065A: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000E065E: mov.w     r1, #0x1600
0x000E0662: mov       r6, r0
0x000E0664: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000E0668: mov       r5, r0
0x000E066A: cbnz      r0, #0xe067a
0x000E066C: ldr       r3, [pc, #0xac]
0x000E066E: mov.w     r0, #0x154
0x000E0672: mov       r1, r5
0x000E0674: movs      r2, #1
0x000E0676: add       r3, pc
0x000E0678: b         #0xe06ce
0x000E067A: ldr       r3, [r0]
0x000E067C: ldr       r3, [r3, #0xc]
0x000E067E: blx       r3
0x000E0680: mov       r0, r5
0x000E0682: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000E0686: mov       r1, r0
0x000E0688: cbz       r0, #0xe06a0
0x000E068A: mov       r0, r5
0x000E068C: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000E0690: subs      r0, #1
0x000E0692: cmp       r0, #1
0x000E0694: bhi       #0xe06ac
0x000E0696: ldr       r3, [pc, #0x88]
0x000E0698: add       r3, pc
0x000E069A: ldr.w     r5, [r3, r0, lsl #2]
0x000E069E: b         #0xe06ae
0x000E06A0: ldr       r3, [pc, #0x80]
0x000E06A2: mov.w     r0, #0x154
0x000E06A6: movs      r2, #1
0x000E06A8: add       r3, pc
0x000E06AA: b         #0xe06ce
0x000E06AC: movs      r5, #1
0x000E06AE: mov       r0, r6
0x000E06B0: movw      r1, #0x3014
0x000E06B4: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000E06B8: mov       r6, r0
0x000E06BA: cbz       r0, #0xe06c2
0x000E06BC: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000E06C0: cbnz      r0, #0xe0700
0x000E06C2: ldr       r3, [pc, #0x64]
0x000E06C4: mov.w     r0, #0x154
0x000E06C8: movs      r1, #0
0x000E06CA: movs      r2, #1
0x000E06CC: add       r3, pc
0x000E06CE: bl        #0xe01e4
0x000E06D2: b         #0xe070e
0x000E06D4: blx       #0xd14fc ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition24getCurrentAspectRatioActEv [GOT 0x001C7114]
0x000E06D8: cmp.w     r0, #-1
0x000E06DC: mov       r2, r0
0x000E06DE: bne       #0xe06f6
0x000E06E0: ldr       r3, [pc, #0x48]
0x000E06E2: mov       r1, r6
0x000E06E4: str       r0, [sp]
0x000E06E6: adds      r2, #2
0x000E06E8: mov.w     r0, #0x154
0x000E06EC: add       r3, pc
0x000E06EE: bl        #0xe01e4
0x000E06F2: b         #0xe070e
0x000E06F4: movs      r2, #1
0x000E06F6: mov       r0, r4
0x000E06F8: mov       r1, r5
0x000E06FA: blx       #0xcba34 ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition12getYUVLayoutENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOE [GOT 0x001C53B0]
0x000E06FE: b         #0xe070e
0x000E0700: mov       r0, r6
0x000E0702: blx       #0xcd914
0x000E0706: mov       r6, r0
0x000E0708: cmp       r0, #0
0x000E070A: bne       #0xe06f4
0x000E070C: b         #0xe06d4
0x000E070E: mov       r0, r4
0x000E0710: add.w     r7, r7, #4
0x000E0714: mov       sp, r7
0x000E0716: pop       {r4, r5, r6, r7, pc}
0x000E0718: ldr       r6, [pc, #0x298]
0x000E071A: movs      r7, r0
0x000E071C: ands      r3, r1
0x000E071E: movs      r7, r0
0x000E0720: adds      r5, #0xf0
0x000E0722: movs      r7, r0
0x000E0724: ands      r0, r3
0x000E0726: movs      r7, r0
0x000E0728: ands      r6, r6
0x000E072A: movs      r7, r0
0x000E072C: eors      r0, r3
0x000E072E: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemERSt4pairIiiES3_

~~~asm
0x000E0730: push      {r4, r5, r6, r7, lr}
0x000E0732: sub       sp, #0xc
0x000E0734: movs      r3, #0
0x000E0736: str       r3, [r0]
0x000E0738: add       r7, sp, #8
0x000E073A: str       r3, [r0, #4]
0x000E073C: movw      r3, #0x27f
0x000E0740: str       r3, [r1]
0x000E0742: subs      r3, #0xa0
0x000E0744: str       r3, [r1, #4]
0x000E0746: mov       r5, r1
0x000E0748: mov       r4, r0
0x000E074A: blx       #0xd3224
0x000E074E: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000E0752: mov.w     r1, #0x1600
0x000E0756: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000E075A: mov       r6, r0
0x000E075C: cbnz      r0, #0xe076c
0x000E075E: ldr       r3, [pc, #0x80]
0x000E0760: mov.w     r0, #0x154
0x000E0764: mov       r1, r6
0x000E0766: movs      r2, #1
0x000E0768: add       r3, pc
0x000E076A: b         #0xe079c
0x000E076C: ldr       r3, [r0]
0x000E076E: ldr       r3, [r3, #0xc]
0x000E0770: blx       r3
0x000E0772: mov       r0, r6
0x000E0774: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000E0778: mov       r1, r0
0x000E077A: cbz       r0, #0xe0792
0x000E077C: mov       r0, r6
0x000E077E: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000E0782: subs      r0, #1
0x000E0784: cmp       r0, #1
0x000E0786: bhi       #0xe07aa
0x000E0788: ldr       r3, [pc, #0x58]
0x000E078A: add       r3, pc
0x000E078C: ldr.w     r6, [r3, r0, lsl #2]
0x000E0790: b         #0xe07ac
0x000E0792: ldr       r3, [pc, #0x54]
0x000E0794: mov.w     r0, #0x154
0x000E0798: movs      r2, #1
0x000E079A: add       r3, pc
0x000E079C: add.w     r7, r7, #4
0x000E07A0: mov       sp, r7
0x000E07A2: pop.w     {r4, r5, r6, r7, lr}
0x000E07A6: b.w       #0xe01e4
0x000E07AA: movs      r6, #1
0x000E07AC: blx       #0xd14fc ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition24getCurrentAspectRatioActEv [GOT 0x001C7114]
0x000E07B0: cmp.w     r0, #-1
0x000E07B4: mov       r2, r0
0x000E07B6: bne       #0xe07cc
0x000E07B8: ldr       r3, [pc, #0x30]
0x000E07BA: movs      r1, #0
0x000E07BC: str       r0, [sp]
0x000E07BE: adds      r2, #2
0x000E07C0: mov.w     r0, #0x154
0x000E07C4: add       r3, pc
0x000E07C6: bl        #0xe01e4
0x000E07CA: b         #0xe07d8
0x000E07CC: mov       r0, r6
0x000E07CE: movs      r1, #0
0x000E07D0: mov       r3, r4
0x000E07D2: str       r5, [sp]
0x000E07D4: blx       #0xd1c0c ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemENS0_12DISPLAY_TYPEENS0_10WIDE_IMAGEENS0_12ASPECT_RATIOERSt4pairIiiES6_ [GOT 0x001C735C]
0x000E07D8: add.w     r7, r7, #4
0x000E07DC: mov       sp, r7
0x000E07DE: pop       {r4, r5, r6, r7, pc}
0x000E07E0: ands      r0, r4
0x000E07E2: movs      r7, r0
0x000E07E4: ldr       r2, [pc, #0x3a8]
0x000E07E6: movs      r7, r0
0x000E07E8: ands      r0, r6
0x000E07EA: movs      r7, r0
0x000E07EC: eors      r3, r1
0x000E07EE: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON17FocusAreaPosition23convertToOsdCoordinatesERKSt4pairIiiE

~~~asm
0x000E0A5C: push      {r4, r5, r6, r7, lr}
0x000E0A5E: sub       sp, #0x34
0x000E0A60: add       r7, sp, #0x10
0x000E0A62: mov       r4, r0
0x000E0A64: add.w     r0, r7, #0x18
0x000E0A68: mov       r6, r1
0x000E0A6A: blx       #0xcc63c ; PLT -> _ZNSt4pairIiiEC1Ev [GOT 0x001C5794]
0x000E0A6E: add.w     r0, r7, #0x10
0x000E0A72: add.w     r5, r7, #8
0x000E0A76: blx       #0xcc63c ; PLT -> _ZNSt4pairIiiEC1Ev [GOT 0x001C5794]
0x000E0A7A: add.w     r1, r7, #0x10
0x000E0A7E: add.w     r0, r7, #0x18
0x000E0A82: blx       #0xd307c
0x000E0A86: mov       r0, r5
0x000E0A88: blx       #0xcc63c ; PLT -> _ZNSt4pairIiiEC1Ev [GOT 0x001C5794]
0x000E0A8C: mov       r0, r7
0x000E0A8E: blx       #0xcc63c ; PLT -> _ZNSt4pairIiiEC1Ev [GOT 0x001C5794]
0x000E0A92: mov       r0, r5
0x000E0A94: mov       r1, r7
0x000E0A96: blx       #0xcae94 ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemERSt4pairIiiES3_ [GOT 0x001C4FE8]
0x000E0A9A: adds      r3, r7, #0
0x000E0A9C: mov       r0, r4
0x000E0A9E: str       r3, [sp, #4]
0x000E0AA0: mov       r1, r6
0x000E0AA2: movs      r3, #1
0x000E0AA4: add.w     r2, r7, #0x18
0x000E0AA8: str       r3, [sp, #8]
0x000E0AAA: add.w     r3, r7, #0x10
0x000E0AAE: str       r5, [sp]
0x000E0AB0: blx       #0xd1fd4 ; PLT -> _ZN12SCALARDAEMON7Utility18convertCoordinatesERKSt4pairIiiES4_S4_S4_S4_b [GOT 0x001C7498]
0x000E0AB4: mov       r0, r4
0x000E0AB6: add.w     r7, r7, #0x24
0x000E0ABA: mov       sp, r7
0x000E0ABC: pop       {r4, r5, r6, r7, pc}
~~~

### Disassembly: _ZN12SCALARDAEMON17FocusAreaPosition26convertToScalarCoordinatesERKSt4pairIiiE

~~~asm
0x000E0ABE: push      {r4, r5, r6, r7, lr}
0x000E0AC0: sub       sp, #0x34
0x000E0AC2: add       r7, sp, #0x10
0x000E0AC4: mov       r4, r0
0x000E0AC6: add.w     r0, r7, #0x18
0x000E0ACA: mov       r6, r1
0x000E0ACC: blx       #0xcc63c ; PLT -> _ZNSt4pairIiiEC1Ev [GOT 0x001C5794]
0x000E0AD0: add.w     r0, r7, #0x10
0x000E0AD4: add.w     r5, r7, #8
0x000E0AD8: blx       #0xcc63c ; PLT -> _ZNSt4pairIiiEC1Ev [GOT 0x001C5794]
0x000E0ADC: add.w     r1, r7, #0x10
0x000E0AE0: add.w     r0, r7, #0x18
0x000E0AE4: blx       #0xcae94 ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemERSt4pairIiiES3_ [GOT 0x001C4FE8]
0x000E0AE8: mov       r0, r5
0x000E0AEA: blx       #0xcc63c ; PLT -> _ZNSt4pairIiiEC1Ev [GOT 0x001C5794]
0x000E0AEE: mov       r0, r7
0x000E0AF0: blx       #0xcc63c ; PLT -> _ZNSt4pairIiiEC1Ev [GOT 0x001C5794]
0x000E0AF4: mov       r0, r5
0x000E0AF6: mov       r1, r7
0x000E0AF8: blx       #0xd307c
0x000E0AFC: adds      r3, r7, #0
0x000E0AFE: mov       r0, r4
0x000E0B00: str       r3, [sp, #4]
0x000E0B02: mov       r1, r6
0x000E0B04: movs      r3, #1
0x000E0B06: add.w     r2, r7, #0x18
0x000E0B0A: str       r3, [sp, #8]
0x000E0B0C: add.w     r3, r7, #0x10
0x000E0B10: str       r5, [sp]
0x000E0B12: blx       #0xd1fd4 ; PLT -> _ZN12SCALARDAEMON7Utility18convertCoordinatesERKSt4pairIiiES4_S4_S4_S4_b [GOT 0x001C7498]
0x000E0B16: mov       r0, r4
0x000E0B18: add.w     r7, r7, #0x24
0x000E0B1C: mov       sp, r7
0x000E0B1E: pop       {r4, r5, r6, r7, pc}
~~~

### Disassembly: _ZN12SCALARDAEMON17FocusAreaPosition19getFlexibleSpotSizeENS0_7ZOOMINGENS0_12AF_AREA_TYPEE

~~~asm
0x000E0BAC: cmp       r0, #1
0x000E0BAE: push      {r4, r7, lr}
0x000E0BB0: sub       sp, #0x14
0x000E0BB2: add       r7, sp, #8
0x000E0BB4: bne       #0xe0c3a
0x000E0BB6: cmp       r1, #2
0x000E0BB8: bne       #0xe0c3a
0x000E0BBA: mov       r0, r7
0x000E0BBC: blx       #0xccf14
0x000E0BC0: movs      r0, #0x6d
0x000E0BC2: mov       r1, r7
0x000E0BC4: blx       #0xd09a8 ; PLT -> _ZN12SCALARDAEMON19SupportedParameters25getSupportedParameterListENS_22SUPPORTED_PARAMETER_IDERSt4listIiSaIiEE [GOT 0x001C6D64]
0x000E0BC8: cbz       r0, #0xe0be4
0x000E0BCA: movs      r0, #0x6d
0x000E0BCC: blx       #0xd1c18 ; PLT -> _ZN12SCALARDAEMON9getStringENS_22SUPPORTED_PARAMETER_IDE [GOT 0x001C7360]
0x000E0BD0: ldr       r3, [pc, #0x94]
0x000E0BD2: movs      r1, #0
0x000E0BD4: movs      r2, #1
0x000E0BD6: add       r3, pc
0x000E0BD8: str       r0, [sp]
0x000E0BDA: mov.w     r0, #0x154
0x000E0BDE: bl        #0xe01e4
0x000E0BE2: b         #0xe0c34
0x000E0BE4: mov       r0, r7
0x000E0BE6: blx       #0xcf698 ; PLT -> _ZNKSt4listIiSaIiEE5emptyEv [GOT 0x001C6734]
0x000E0BEA: cbnz      r0, #0xe0c2a
0x000E0BEC: blx       #0xd3224
0x000E0BF0: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000E0BF4: movw      r1, #0x12eb
0x000E0BF8: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000E0BFC: mov       r4, r0
0x000E0BFE: cbz       r0, #0xe0c06
0x000E0C00: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000E0C04: cbnz      r0, #0xe0c50
0x000E0C06: ldr       r3, [pc, #0x64]
0x000E0C08: mov.w     r0, #0x154
0x000E0C0C: movs      r1, #0
0x000E0C0E: movs      r2, #1
0x000E0C10: add       r3, pc
0x000E0C12: bl        #0xe01e4
0x000E0C16: b         #0xe0c34
0x000E0C18: ldr       r3, [pc, #0x54]
0x000E0C1A: mov.w     r0, #0x154
0x000E0C1E: movs      r1, #0
0x000E0C20: movs      r2, #1
0x000E0C22: add       r3, pc
0x000E0C24: str       r4, [sp]
0x000E0C26: bl        #0xe01e4
0x000E0C2A: movs      r4, #3
0x000E0C2C: mov       r0, r7
0x000E0C2E: blx       #0xcf408 ; PLT -> _ZNSt4listIiSaIiEED1Ev [GOT 0x001C6660]
0x000E0C32: b         #0xe0c3c
0x000E0C34: mov       r0, r7
0x000E0C36: blx       #0xcf408 ; PLT -> _ZNSt4listIiSaIiEED1Ev [GOT 0x001C6660]
0x000E0C3A: movs      r4, #3
0x000E0C3C: mov       r0, r4
0x000E0C3E: add.w     r7, r7, #0xc
0x000E0C42: mov       sp, r7
0x000E0C44: pop       {r4, r7, pc}
0x000E0C46: mov       r0, r7
0x000E0C48: blx       #0xcf408 ; PLT -> _ZNSt4listIiSaIiEED1Ev [GOT 0x001C6660]
0x000E0C4C: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E0C50: mov       r0, r4
0x000E0C52: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000E0C56: cmp       r0, #1
0x000E0C58: mov       r4, r0
0x000E0C5A: beq       #0xe0c2c
0x000E0C5C: cmp       r0, #2
0x000E0C5E: beq       #0xe0c2c
0x000E0C60: cmp       r0, #0
0x000E0C62: bne       #0xe0c18
0x000E0C64: b         #0xe0c2c
0x000E0C66: nop       
0x000E0C68: subs      r6, #0xb3
0x000E0C6A: movs      r7, r0
0x000E0C6C: subs      r6, #0xe1
0x000E0C6E: movs      r7, r0
0x000E0C70: subs      r7, #0x2d
0x000E0C72: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE

~~~asm
0x000E0CF8: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E0CFC: vpush     {d8}
0x000E0D00: sub       sp, #0xac
0x000E0D02: add       r7, sp, #0x18
0x000E0D04: mov       r6, r1
0x000E0D06: ldr.w     r8, [pc, #0x4c4]
0x000E0D0A: ldrb.w    r1, [r7, #0xd0]
0x000E0D0E: cmp       r3, #1
0x000E0D10: add       r8, pc
0x000E0D12: str       r0, [r7, #8]
0x000E0D14: vmov      s16, r2
0x000E0D18: mov       fp, r3
0x000E0D1A: ldr.w     sb, [r7, #0xcc]
0x000E0D1E: str       r1, [r7, #4]
0x000E0D20: bne       #0xe0df6
0x000E0D22: blx       #0xd3224
0x000E0D26: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000E0D2A: movw      r1, #0x3015
0x000E0D2E: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000E0D32: mov       r4, r0
0x000E0D34: cbnz      r0, #0xe0d46
0x000E0D36: ldr.w     r3, [pc, #0x498]
0x000E0D3A: mov.w     r0, #0x154
0x000E0D3E: mov       r1, r4
0x000E0D40: movs      r2, #1
0x000E0D42: add       r3, pc
0x000E0D44: b         #0xe0e6a
0x000E0D46: ldr       r3, [r0]
0x000E0D48: ldr       r3, [r3, #0xc]
0x000E0D4A: blx       r3
0x000E0D4C: mov       r0, r4
0x000E0D4E: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000E0D52: mov       r1, r0
0x000E0D54: cbnz      r0, #0xe0d64
0x000E0D56: ldr.w     r3, [pc, #0x47c]
0x000E0D5A: mov.w     r0, #0x154
0x000E0D5E: movs      r2, #1
0x000E0D60: add       r3, pc
0x000E0D62: b         #0xe0e6a
0x000E0D64: mov       r0, r4
0x000E0D66: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000E0D6A: cmp       r0, #1
0x000E0D6C: ite       eq
0x000E0D6E: moveq.w   sl, #2
0x000E0D72: movne.w   sl, #1
0x000E0D76: mov       r0, sl
0x000E0D78: blx       #0xcf0ec ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition23getMovieSteadyShotStateENS0_8REC_MODEE [GOT 0x001C655C]
0x000E0D7C: ldr.w     r3, [pc, #0x458]
0x000E0D80: movs      r5, #0
0x000E0D82: str       r0, [r7, #0xc]
0x000E0D84: ldr.w     r3, [r8, r3]
0x000E0D88: adds      r4, r3, #4
0x000E0D8A: str       r3, [r7]
0x000E0D8C: ldr       r3, [r4]
0x000E0D8E: cmp       sl, r3
0x000E0D90: bne.w     #0xe11ac
0x000E0D94: ldr       r3, [r4, #4]
0x000E0D96: ldr       r2, [r7, #0xc]
0x000E0D98: cmp       r2, r3
0x000E0D9A: bne.w     #0xe11ac
0x000E0D9E: ldr       r3, [r4, #8]
0x000E0DA0: ldr       r1, [r7, #8]
0x000E0DA2: cmp       r1, r3
0x000E0DA4: bne.w     #0xe11ac
0x000E0DA8: ldr       r3, [r4, #0xc]
0x000E0DAA: cmp       r6, r3
0x000E0DAC: bne.w     #0xe11ac
0x000E0DB0: ldr       r3, [r4, #0x10]
0x000E0DB2: cmp       r3, #1
0x000E0DB4: bne.w     #0xe11ac
0x000E0DB8: ldr.w     r0, [r7, #0xc0]
0x000E0DBC: blx       #0xd1ec8 ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition20getDisplayTypeDetailENS0_12DISPLAY_TYPEE [GOT 0x001C7440]
0x000E0DC0: ldr       r3, [r4, #0x14]
0x000E0DC2: cmp       r0, r3
0x000E0DC4: bne.w     #0xe11ac
0x000E0DC8: ldr       r3, [r4, #0x18]
0x000E0DCA: ldr.w     r2, [r7, #0xc4]
0x000E0DCE: cmp       r2, r3
0x000E0DD0: bne.w     #0xe11ac
0x000E0DD4: ldr       r3, [r4, #0x1c]
0x000E0DD6: cmp       sb, r3
0x000E0DD8: bne.w     #0xe11ac
0x000E0DDC: mov       r0, r6
0x000E0DDE: mov       r1, sb
0x000E0DE0: blx       #0xce19c ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition19getFlexibleSpotSizeENS0_7ZOOMINGENS0_12AF_AREA_TYPEE [GOT 0x001C6068]
0x000E0DE4: ldr       r3, [r4, #0x20]
0x000E0DE6: cmp       r0, r3
0x000E0DE8: bne.w     #0xe11ac
0x000E0DEC: ldr       r1, [r7]
0x000E0DEE: movs      r3, #0x30
0x000E0DF0: mla       r5, r3, r5, r1
0x000E0DF4: b         #0xe0e56
0x000E0DF6: ldr       r3, [pc, #0x3e0]
0x000E0DF8: movs      r5, #0
0x000E0DFA: ldr.w     r4, [r8, r3]
0x000E0DFE: mov       sl, r4
0x000E0E00: blx       #0xcee00 ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition20getImagerAspectRatioEv [GOT 0x001C646C]
0x000E0E04: ldr       r3, [r4]
0x000E0E06: cmp       r0, r3
0x000E0E08: bne.w     #0xe11bc
0x000E0E0C: ldr       r3, [r4, #0x10]
0x000E0E0E: cmp       r6, r3
0x000E0E10: bne.w     #0xe11bc
0x000E0E14: ldr       r3, [r4, #0x14]
0x000E0E16: cmp       fp, r3
0x000E0E18: bne.w     #0xe11bc
0x000E0E1C: ldr.w     r0, [r7, #0xc0]
0x000E0E20: blx       #0xd1ec8 ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition20getDisplayTypeDetailENS0_12DISPLAY_TYPEE [GOT 0x001C7440]
0x000E0E24: ldr       r3, [r4, #0x18]
0x000E0E26: cmp       r0, r3
0x000E0E28: bne.w     #0xe11bc
0x000E0E2C: ldr       r3, [r4, #0x1c]
0x000E0E2E: ldr.w     r2, [r7, #0xc4]
0x000E0E32: cmp       r2, r3
0x000E0E34: bne.w     #0xe11bc
0x000E0E38: ldr       r3, [r4, #0x20]
0x000E0E3A: cmp       sb, r3
0x000E0E3C: bne.w     #0xe11bc
0x000E0E40: mov       r0, r6
0x000E0E42: mov       r1, sb
0x000E0E44: blx       #0xce19c ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition19getFlexibleSpotSizeENS0_7ZOOMINGENS0_12AF_AREA_TYPEE [GOT 0x001C6068]
0x000E0E48: ldr       r3, [r4, #0x24]
0x000E0E4A: cmp       r0, r3
0x000E0E4C: bne.w     #0xe11bc
0x000E0E50: movs      r3, #0x30
0x000E0E52: mla       r5, r3, r5, sl
0x000E0E56: ldr       r6, [r5, #0x2c]
0x000E0E58: ldr       r4, [r5, #0x28]
0x000E0E5A: subs      r6, #1
0x000E0E5C: cbnz      r4, #0xe0e70
0x000E0E5E: ldr       r3, [pc, #0x37c]
0x000E0E60: mov.w     r0, #0x154
0x000E0E64: movs      r1, #0
0x000E0E66: movs      r2, #1
0x000E0E68: add       r3, pc
0x000E0E6A: bl        #0xe01e4
0x000E0E6E: b         #0xe1198
0x000E0E70: add.w     sb, r6, #1
0x000E0E74: lsl.w     r3, sb, #4
0x000E0E78: adds      r3, #8
0x000E0E7A: cmp.w     fp, #1
0x000E0E7E: sub.w     sp, sp, r3
0x000E0E82: add       r5, sp, #0x18
0x000E0E84: bne       #0xe0f7c
0x000E0E86: add.w     r0, r7, #0x38
0x000E0E8A: blx       #0xcc63c ; PLT -> _ZNSt4pairIiiEC1Ev [GOT 0x001C5794]
0x000E0E8E: add.w     r0, r7, #0x30
0x000E0E92: blx       #0xcc63c ; PLT -> _ZNSt4pairIiiEC1Ev [GOT 0x001C5794]
0x000E0E96: add.w     r0, r7, #0x38
0x000E0E9A: add.w     r1, r7, #0x30
0x000E0E9E: blx       #0xcae94 ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemERSt4pairIiiES3_ [GOT 0x001C4FE8]
0x000E0EA2: ldr       r2, [r7, #0x30]
0x000E0EA4: ldr       r3, [r7, #0x38]
0x000E0EA6: add.w     lr, r2, #1
0x000E0EAA: ldr       r0, [r7, #0x34]
0x000E0EAC: rsb       lr, r3, lr
0x000E0EB0: movs      r2, #1
0x000E0EB2: adds      r0, #1
0x000E0EB4: add.w     lr, lr, lr, lsr #31
0x000E0EB8: add.w     lr, r3, lr, asr #1
0x000E0EBC: ldr       r3, [r7, #0x3c]
0x000E0EBE: subs      r0, r0, r3
0x000E0EC0: add.w     r0, r0, r0, lsr #31
0x000E0EC4: add.w     r0, r3, r0, asr #1
0x000E0EC8: ldr       r3, [r4, #0xc]
0x000E0ECA: str       r3, [r5, #0xc]
0x000E0ECC: ldr       r3, [r4, #8]
0x000E0ECE: str       r3, [r5, #8]
0x000E0ED0: ldr       r3, [r4]
0x000E0ED2: str       r3, [r5]
0x000E0ED4: ldr       r3, [r4, #4]
0x000E0ED6: str       r3, [r5, #4]
0x000E0ED8: mov       r3, r5
0x000E0EDA: b         #0xe0f76
0x000E0EDC: vldr      s11, [r4, #0x18]
0x000E0EE0: vcvt.f32.u32 s15, s11
0x000E0EE4: vldr      s13, [r4, #0x1c]
0x000E0EE8: ldr.w     ip, [r4, #0x10]
0x000E0EEC: adds      r2, #1
0x000E0EEE: rsb       r1, ip, lr
0x000E0EF2: add       ip, r1
0x000E0EF4: vmul.f32  s12, s15, s16
0x000E0EF8: vcvt.f32.u32 s15, s13
0x000E0EFC: vmul.f32  s10, s15, s16
0x000E0F00: vmov.f64  d7, #5.000000e-01
0x000E0F04: vcvt.f64.f32 d5, s10
0x000E0F08: vadd.f64  d5, d5, d7
0x000E0F0C: vcvt.s32.f64 s13, d5
0x000E0F10: vstr      s13, [r3, #0x1c]
0x000E0F14: vcvt.f64.f32 d6, s12
0x000E0F18: vadd.f64  d6, d6, d7
0x000E0F1C: vcvt.s32.f64 s11, d6
0x000E0F20: vmov      s12, r1
0x000E0F24: vcvt.f32.s32 s13, s12
0x000E0F28: vstr      s11, [r3, #0x18]
0x000E0F2C: vmul.f32  s12, s13, s16
0x000E0F30: vcvt.f64.f32 d6, s12
0x000E0F34: vadd.f64  d6, d6, d7
0x000E0F38: vcvt.s32.f64 s11, d6
0x000E0F3C: vmov      r1, s11
0x000E0F40: rsb       r1, r1, ip
0x000E0F44: ldr.w     ip, [r4, #0x14]
0x000E0F48: str       r1, [r3, #0x10]
0x000E0F4A: adds      r4, #0x10
0x000E0F4C: rsb       r1, ip, r0
0x000E0F50: add       ip, r1
0x000E0F52: vmov      s12, r1
0x000E0F56: vcvt.f32.s32 s13, s12
0x000E0F5A: vmul.f32  s12, s13, s16
0x000E0F5E: vcvt.f64.f32 d6, s12
0x000E0F62: vadd.f64  d7, d6, d7
0x000E0F66: vcvt.s32.f64 s13, d7
0x000E0F6A: vmov      r1, s13
0x000E0F6E: rsb       r1, r1, ip
0x000E0F72: str       r1, [r3, #0x14]
0x000E0F74: adds      r3, #0x10
0x000E0F76: cmp       r2, sb
0x000E0F78: blo       #0xe0edc
0x000E0F7A: mov       r4, r5
0x000E0F7C: add.w     r5, r7, #0x60
0x000E0F80: add.w     r0, r7, #0x68
0x000E0F84: blx       #0xcc63c ; PLT -> _ZNSt4pairIiiEC1Ev [GOT 0x001C5794]
0x000E0F88: mov       r0, r5
0x000E0F8A: blx       #0xcc63c ; PLT -> _ZNSt4pairIiiEC1Ev [GOT 0x001C5794]
0x000E0F8E: ldr.w     r0, [r7, #0xc0]
0x000E0F92: ldr.w     r1, [r7, #0xc8]
0x000E0F96: add.w     r3, r7, #0x68
0x000E0F9A: ldr.w     r2, [r7, #0xc4]
0x000E0F9E: str       r5, [sp]
0x000E0FA0: blx       #0xd1c0c ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemENS0_12DISPLAY_TYPEENS0_10WIDE_IMAGEENS0_12ASPECT_RATIOERSt4pairIiiES6_ [GOT 0x001C735C]
0x000E0FA4: add.w     r0, r7, #0x58
0x000E0FA8: blx       #0xcc63c ; PLT -> _ZNSt4pairIiiEC1Ev [GOT 0x001C5794]
0x000E0FAC: add.w     r0, r7, #0x50
0x000E0FB0: blx       #0xcc63c ; PLT -> _ZNSt4pairIiiEC1Ev [GOT 0x001C5794]
0x000E0FB4: add.w     r0, r7, #0x58
0x000E0FB8: add.w     r1, r7, #0x50
0x000E0FBC: blx       #0xd307c
0x000E0FC0: ldr       r1, [r7, #4]
0x000E0FC2: cmp       r1, #0
0x000E0FC4: beq       #0xe1078
0x000E0FC6: ldr       r3, [r4]
0x000E0FC8: add.w     r1, r7, #0x8c
0x000E0FCC: add.w     r2, r7, #0x88
0x000E0FD0: add.w     r0, r7, #0x30
0x000E0FD4: str.w     r3, [r7, #0x8c]
0x000E0FD8: ldr       r3, [r4, #4]
0x000E0FDA: str.w     r3, [r7, #0x88]
0x000E0FDE: blx       #0xcddc4
0x000E0FE2: ldr       r2, [r4]
0x000E0FE4: add.w     r1, r7, #0x84
0x000E0FE8: ldr       r3, [r4, #8]
0x000E0FEA: add.w     r0, r7, #0x38
0x000E0FEE: adds      r3, r2, r3
0x000E0FF0: ldr       r2, [r4, #4]
0x000E0FF2: subs      r3, #1
0x000E0FF4: str.w     r3, [r7, #0x84]
0x000E0FF8: ldr       r3, [r4, #0xc]
0x000E0FFA: adds      r3, r2, r3
0x000E0FFC: add.w     r2, r7, #0x80
0x000E1000: subs      r3, #1
0x000E1002: str.w     r3, [r7, #0x80]
0x000E1006: blx       #0xcddc4
0x000E100A: add.w     r3, r7, #0x58
0x000E100E: add.w     r0, r7, #0x40
0x000E1012: str       r3, [sp]
0x000E1014: add.w     r1, r7, #0x30
0x000E1018: add.w     r3, r7, #0x50
0x000E101C: add.w     r2, r7, #0x68
0x000E1020: str       r3, [sp, #4]
0x000E1022: movs      r3, #0
0x000E1024: str       r3, [sp, #8]
0x000E1026: mov       r3, r5
0x000E1028: blx       #0xd1fd4 ; PLT -> _ZN12SCALARDAEMON7Utility18convertCoordinatesERKSt4pairIiiES4_S4_S4_S4_b [GOT 0x001C7498]
0x000E102C: add.w     r3, r7, #0x58
0x000E1030: add.w     r0, r7, #0x48
0x000E1034: str       r3, [sp]
0x000E1036: add.w     r1, r7, #0x38
0x000E103A: add.w     r3, r7, #0x50
0x000E103E: add.w     r2, r7, #0x68
0x000E1042: str       r3, [sp, #4]
0x000E1044: movs      r3, #0
0x000E1046: str       r3, [sp, #8]
0x000E1048: mov       r3, r5
0x000E104A: blx       #0xd1fd4 ; PLT -> _ZN12SCALARDAEMON7Utility18convertCoordinatesERKSt4pairIiiES4_S4_S4_S4_b [GOT 0x001C7498]
0x000E104E: ldr       r0, [r7, #0x48]
0x000E1050: ldr       r1, [r7, #0x40]
0x000E1052: ldr       r3, [r7, #0x44]
0x000E1054: ldr       r2, [r7, #0x4c]
0x000E1056: str       r1, [r7, #0x14]
0x000E1058: subs      r1, r0, r1
0x000E105A: str       r0, [r7, #0x1c]
0x000E105C: str       r1, [r7, #0x24]
0x000E105E: add.w     r1, r7, #0x14
0x000E1062: ldr.w     r0, [r7, #0xd8]
0x000E1066: str       r3, [r7, #0x18]
0x000E1068: subs      r3, r2, r3
0x000E106A: str       r2, [r7, #0x20]
0x000E106C: str       r3, [r7, #0x28]
0x000E106E: movs      r3, #1
0x000E1070: strb.w    r3, [r7, #0x2c]
0x000E1074: blx       #0xce9b0 ; PLT -> _ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9push_backERKS2_ [GOT 0x001C6308]
0x000E1078: ldr.w     r3, [r7, #0xd4]
0x000E107C: movs      r5, #0
0x000E107E: cmp       r6, r3
0x000E1080: ite       lo
0x000E1082: movlo     sb, r6
0x000E1084: movhs     sb, r3
0x000E1086: mov       r6, r5
0x000E1088: b         #0xe118e
0x000E108A: ldr       r3, [r4, #0x10]
0x000E108C: add.w     r1, r7, #0x7c
0x000E1090: add.w     r2, r7, #0x78
0x000E1094: add.w     r0, r7, #0x48
0x000E1098: adds      r6, #1
0x000E109A: str       r3, [r7, #0x7c]
0x000E109C: ldr       r3, [r4, #0x14]
0x000E109E: str       r3, [r7, #0x78]
0x000E10A0: blx       #0xcddc4
0x000E10A4: ldr       r2, [r4, #0x10]
0x000E10A6: add.w     r1, r7, #0x74
0x000E10AA: ldr       r3, [r4, #0x18]
0x000E10AC: add.w     r0, r7, #0x40
0x000E10B0: adds      r3, r2, r3
0x000E10B2: ldr       r2, [r4, #0x14]
0x000E10B4: subs      r3, #1
0x000E10B6: str       r3, [r7, #0x74]
0x000E10B8: ldr       r3, [r4, #0x1c]
0x000E10BA: adds      r3, r2, r3
0x000E10BC: add.w     r2, r7, #0x70
0x000E10C0: subs      r3, #1
0x000E10C2: str       r3, [r7, #0x70]
0x000E10C4: blx       #0xcddc4
0x000E10C8: add.w     r3, r7, #0x58
0x000E10CC: add.w     r0, r7, #0x38
0x000E10D0: str       r3, [sp]
0x000E10D2: add.w     r1, r7, #0x48
0x000E10D6: add.w     r3, r7, #0x50
0x000E10DA: add.w     r2, r7, #0x68
0x000E10DE: str       r3, [sp, #4]
0x000E10E0: movs      r3, #0
0x000E10E2: str       r3, [sp, #8]
0x000E10E4: add.w     r3, r7, #0x60
0x000E10E8: blx       #0xd1fd4 ; PLT -> _ZN12SCALARDAEMON7Utility18convertCoordinatesERKSt4pairIiiES4_S4_S4_S4_b [GOT 0x001C7498]
0x000E10EC: add.w     r3, r7, #0x58
0x000E10F0: add.w     r0, r7, #0x30
0x000E10F4: str       r3, [sp]
0x000E10F6: add.w     r1, r7, #0x40
0x000E10FA: add.w     r3, r7, #0x50
0x000E10FE: add.w     r2, r7, #0x68
0x000E1102: str       r3, [sp, #4]
0x000E1104: movs      r3, #0
0x000E1106: str       r3, [sp, #8]
0x000E1108: add.w     r3, r7, #0x60
0x000E110C: blx       #0xd1fd4 ; PLT -> _ZN12SCALARDAEMON7Utility18convertCoordinatesERKSt4pairIiiES4_S4_S4_S4_b [GOT 0x001C7498]
0x000E1110: ldr       r3, [r7, #0x3c]
0x000E1112: ldr       r2, [r7, #0x34]
0x000E1114: ldr       r1, [r7, #0x38]
0x000E1116: ldr       r0, [r7, #0x30]
0x000E1118: str       r3, [r7, #0x18]
0x000E111A: subs      r3, r2, r3
0x000E111C: str       r3, [r7, #0x28]
0x000E111E: movs      r3, #1
0x000E1120: cmp       fp, r3
0x000E1122: str       r1, [r7, #0x14]
0x000E1124: str       r0, [r7, #0x1c]
0x000E1126: rsb       r1, r1, r0
0x000E112A: str       r2, [r7, #0x20]
0x000E112C: str       r1, [r7, #0x24]
0x000E112E: strb.w    r3, [r7, #0x2c]
0x000E1132: bne       #0xe117e
0x000E1134: ldr       r2, [r7, #8]
0x000E1136: mov.w     r0, #0x154
0x000E113A: cmp       r2, r3
0x000E113C: ldr       r3, [pc, #0xa0]
0x000E113E: ldr.w     r3, [r8, r3]
0x000E1142: add       r3, r5
0x000E1144: ite       eq
0x000E1146: vldreq    s17, [r3]
0x000E114A: vldrne    s17, [r3, #4]
0x000E114E: vcvt.f64.f32 d7, s17
0x000E1152: ldr       r3, [r7, #8]
0x000E1154: movs      r1, #0
0x000E1156: movs      r2, #3
0x000E1158: str       r3, [sp]
0x000E115A: ldr       r3, [pc, #0x88]
0x000E115C: vstr      d7, [sp, #8]
0x000E1160: vcvt.f64.f32 d7, s16
0x000E1164: add       r3, pc
0x000E1166: vstr      d7, [sp, #0x10]
0x000E116A: bl        #0xe01e4
0x000E116E: vcmpe.f32 s17, s16
0x000E1172: vmrs      apsr_nzcv, fpscr
0x000E1176: bpl       #0xe117e
0x000E1178: movs      r3, #0
0x000E117A: strb.w    r3, [r7, #0x2c]
0x000E117E: ldr.w     r0, [r7, #0xd8]
0x000E1182: add.w     r1, r7, #0x14
0x000E1186: blx       #0xce9b0 ; PLT -> _ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9push_backERKS2_ [GOT 0x001C6308]
0x000E118A: adds      r5, #8
0x000E118C: adds      r4, #0x10
0x000E118E: cmp       r6, sb
0x000E1190: blo.w     #0xe108a
0x000E1194: movs      r0, #0
0x000E1196: b         #0xe119a
0x000E1198: movs      r0, #2
0x000E119A: add.w     r7, r7, #0x94
0x000E119E: mov       sp, r7
0x000E11A0: vpop      {d8}
0x000E11A4: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000E11A8: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E11AC: adds      r5, #1
0x000E11AE: movw      r3, #0x15f
0x000E11B2: adds      r4, #0x30
0x000E11B4: cmp       r5, r3
0x000E11B6: bne.w     #0xe0d8c
0x000E11BA: b         #0xe0e5e
0x000E11BC: adds      r5, #1
0x000E11BE: movw      r3, #0x15f
0x000E11C2: adds      r4, #0x30
0x000E11C4: cmp       r5, r3
0x000E11C6: bne.w     #0xe0e00
0x000E11CA: b         #0xe0e5e
0x000E11CC: subs      r2, #0xa8
0x000E11CE: movs      r6, r1
0x000E11D0: subs      r6, #0x7b
0x000E11D2: movs      r7, r0
0x000E11D4: subs      r6, #0xb6
0x000E11D6: movs      r7, r0
0x000E11D8: subs      r1, #0x40
0x000E11DA: movs      r0, r0
0x000E11DC: subs      r6, #0xa
0x000E11DE: movs      r7, r0
0x000E11E0: subs      r1, #0x78
0x000E11E2: movs      r0, r0
0x000E11E4: subs      r3, #0x6d
0x000E11E6: movs      r7, r0
~~~

### Disassembly: _ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEERSt4listINS0_12AF_AREA_RECTESaIS6_EE

~~~asm
0x000E11E8: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000E11EC: sub       sp, #0x24
0x000E11EE: add       r7, sp, #0x20
0x000E11F0: mov       fp, r0
0x000E11F2: mov       r5, r2
0x000E11F4: ldr.w     sb, [r7, #0x2c]
0x000E11F8: mov       sl, r1
0x000E11FA: ldr       r4, [pc, #0x94]
0x000E11FC: mov       r8, r3
0x000E11FE: mov       r0, sb
0x000E1200: blx       #0xcdd30
0x000E1204: movs      r2, #0
0x000E1206: add       r4, pc
0x000E1208: ldr       r3, [pc, #0x88]
0x000E120A: lsls      r1, r2, #5
0x000E120C: ldr       r6, [r4, r3]
0x000E120E: adds      r3, r1, r6
0x000E1210: ldr       r1, [r1, r6]
0x000E1212: cmp       r1, #4
0x000E1214: bne       #0xe123e
0x000E1216: ldr       r2, [r3, #0x10]
0x000E1218: mov       r0, sl
0x000E121A: ldr       r1, [r3, #4]
0x000E121C: stm.w     sp, {r5, r8}
0x000E1220: str       r2, [sp, #8]
0x000E1222: ldr       r2, [r3, #0x14]
0x000E1224: ldr       r3, [r3, #8]
0x000E1226: str.w     sb, [sp, #0x18]
0x000E122A: str       r2, [sp, #0xc]
0x000E122C: movs      r2, #0
0x000E122E: str       r2, [sp, #0x10]
0x000E1230: adds      r2, #1
0x000E1232: str       r2, [sp, #0x14]
0x000E1234: mov       r2, fp
0x000E1236: blx       #0xc9590 ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE [GOT 0x001C47CC]
0x000E123A: cbz       r0, #0xe1246
0x000E123C: b         #0xe1282
0x000E123E: adds      r2, #1
0x000E1240: cmp       r2, #9
0x000E1242: bne       #0xe1208
0x000E1244: movs      r0, #2
0x000E1246: movs      r2, #0
0x000E1248: lsls      r1, r2, #5
0x000E124A: ldr       r4, [r7, #0x28]
0x000E124C: adds      r3, r6, r1
0x000E124E: ldr       r1, [r6, r1]
0x000E1250: cmp       r1, r4
0x000E1252: bne       #0xe127a
0x000E1254: ldr       r2, [r3, #0x10]
0x000E1256: mov       r0, sl
0x000E1258: ldr       r1, [r3, #4]
0x000E125A: stm.w     sp, {r5, r8}
0x000E125E: str       r2, [sp, #8]
0x000E1260: ldr       r2, [r3, #0x14]
0x000E1262: str.w     sb, [sp, #0x18]
0x000E1266: str       r2, [sp, #0xc]
0x000E1268: ldrb      r2, [r3, #0x18]
0x000E126A: str       r2, [sp, #0x10]
0x000E126C: ldr       r2, [r3, #0x1c]
0x000E126E: ldr       r3, [r3, #8]
0x000E1270: str       r2, [sp, #0x14]
0x000E1272: mov       r2, fp
0x000E1274: blx       #0xc9590 ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE [GOT 0x001C47CC]
0x000E1278: b         #0xe1284
0x000E127A: adds      r2, #1
0x000E127C: cmp       r2, #9
0x000E127E: bne       #0xe1248
0x000E1280: b         #0xe1284
0x000E1282: movs      r0, #2
0x000E1284: add.w     r7, r7, #4
0x000E1288: mov       sp, r7
0x000E128A: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000E128E: nop       
0x000E1290: adds      r5, #0xb2
0x000E1292: movs      r6, r1
0x000E1294: adds      r3, #0xf4
0x000E1296: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEERSt4listINS0_12AF_AREA_RECTESaIS6_EE

~~~asm
0x000E1298: push      {r4, r5, r6, r7, lr}
0x000E129A: sub       sp, #0xc
0x000E129C: add       r7, sp, #8
0x000E129E: str       r3, [sp]
0x000E12A0: mov       r6, r0
0x000E12A2: ldr       r3, [r7, #0x18]
0x000E12A4: mov       r5, r1
0x000E12A6: mov       r4, r2
0x000E12A8: mov       r1, r6
0x000E12AA: mov       r2, r5
0x000E12AC: mov.w     r0, #0x3f800000
0x000E12B0: str       r3, [sp, #4]
0x000E12B2: mov       r3, r4
0x000E12B4: blx       #0xccb54
0x000E12B8: add.w     r7, r7, #4
0x000E12BC: mov       sp, r7
0x000E12BE: pop       {r4, r5, r6, r7, pc}
~~~

### Disassembly: _ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEERSt4listINS0_12AF_AREA_RECTESaIS4_EE

~~~asm
0x000E12C0: push      {r7, lr}
0x000E12C2: sub       sp, #8
0x000E12C4: mov       r3, r0
0x000E12C6: stm.w     sp, {r1, r2}
0x000E12CA: movs      r1, #1
0x000E12CC: add       r7, sp, #8
0x000E12CE: mov       r2, r1
0x000E12D0: mov.w     r0, #0x3f800000
0x000E12D4: blx       #0xccb54
0x000E12D8: mov       sp, r7
0x000E12DA: pop       {r7, pc}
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

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList

~~~asm
0x000E5EA0: ldr       r3, [pc, #0xcc]
0x000E5EA2: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E5EA6: sub       sp, #8
0x000E5EA8: add       r3, pc
0x000E5EAA: mov       sb, r0
0x000E5EAC: add       r7, sp, #8
0x000E5EAE: mov       r6, r1
0x000E5EB0: mov.w     r0, #0x154
0x000E5EB4: movs      r1, #0
0x000E5EB6: mov       r8, r2
0x000E5EB8: movs      r2, #4
0x000E5EBA: ldr       r5, [pc, #0xb8]
0x000E5EBC: bl        #0xe5d34
0x000E5EC0: blx       #0xd3224
0x000E5EC4: add       r5, pc
0x000E5EC6: blx       #0xd1144 ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon15getSystemObjectEv [GOT 0x001C6FE0]
0x000E5ECA: mov       sl, r0
0x000E5ECC: movs      r0, #0x10
0x000E5ECE: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E5ED2: rsbs.w    r3, sl, #1
0x000E5ED6: mov       r1, sb
0x000E5ED8: mov       r2, r6
0x000E5EDA: it        lo
0x000E5EDC: movlo     r3, #0
0x000E5EDE: mov       r4, r0
0x000E5EE0: blx       #0xd1550 ; PLT -> _ZN5EventC1Emhh [GOT 0x001C7130]
0x000E5EE4: cbnz      r4, #0xe5ef8
0x000E5EE6: ldr       r3, [pc, #0x90]
0x000E5EE8: mov.w     r0, #0x154
0x000E5EEC: mov       r1, r4
0x000E5EEE: movs      r2, #1
0x000E5EF0: add       r3, pc
0x000E5EF2: bl        #0xe5d34
0x000E5EF6: b         #0xe5f5e
0x000E5EF8: cmp.w     r8, #0
0x000E5EFC: beq       #0xe5f06
0x000E5EFE: mov       r0, r4
0x000E5F00: mov       r1, r8
0x000E5F02: blx       #0xce354 ; PLT -> _ZN5Event12setParamListEP9ParamList [GOT 0x001C60F8]
0x000E5F06: ldr       r3, [pc, #0x74]
0x000E5F08: ldr       r3, [r5, r3]
0x000E5F0A: ldr       r1, [r3]
0x000E5F0C: cbz       r1, #0xe5f44
0x000E5F0E: mov       r0, r4
0x000E5F10: blx       r1
0x000E5F12: cmp       r6, #2
0x000E5F14: beq       #0xe5f20
0x000E5F16: cmp       r6, #4
0x000E5F18: bne       #0xe5f26
0x000E5F1A: ldr       r3, [pc, #0x64]
0x000E5F1C: add       r3, pc
0x000E5F1E: b         #0xe5f2a
0x000E5F20: ldr       r3, [pc, #0x60]
0x000E5F22: add       r3, pc
0x000E5F24: b         #0xe5f2a
0x000E5F26: ldr       r3, [pc, #0x60]
0x000E5F28: add       r3, pc
0x000E5F2A: str       r3, [sp, #4]
0x000E5F2C: mov.w     r0, #0x154
0x000E5F30: ldr       r3, [pc, #0x58]
0x000E5F32: movs      r1, #0
0x000E5F34: movs      r2, #3
0x000E5F36: str.w     sb, [sp]
0x000E5F3A: add       r3, pc
0x000E5F3C: bl        #0xe5d34
0x000E5F40: movs      r0, #0
0x000E5F42: b         #0xe5f60
0x000E5F44: ldr       r3, [pc, #0x48]
0x000E5F46: mov.w     r0, #0x154
0x000E5F4A: movs      r2, #1
0x000E5F4C: add       r3, pc
0x000E5F4E: bl        #0xe5d34
0x000E5F52: mov       r0, r4
0x000E5F54: blx       #0xcb350 ; PLT -> _ZN5EventD1Ev [GOT 0x001C5174]
0x000E5F58: mov       r0, r4
0x000E5F5A: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E5F5E: movs      r0, #1
0x000E5F60: mov       sp, r7
0x000E5F62: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
0x000E5F66: mov       r0, r4
0x000E5F68: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E5F6C: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E5F70: adds      r4, r3, r3
0x000E5F72: movs      r7, r0
0x000E5F74: ldrd      r0, r0, [r4], #0x34
0x000E5F78: adds      r2, r2, r3
0x000E5F7A: movs      r7, r0
0x000E5F7C: adds      r7, #0x8c
0x000E5F7E: movs      r0, r0
0x000E5F80: adds      r4, r3, r1
0x000E5F82: movs      r7, r0
0x000E5F84: adds      r1, r1, r1
0x000E5F86: movs      r7, r0
0x000E5F88: adds      r5, r7, r0
0x000E5F8A: movs      r7, r0
0x000E5F8C: adds      r7, r0, r3
0x000E5F8E: movs      r7, r0
0x000E5F90: adds      r5, r4, r3
0x000E5F92: movs      r7, r0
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

### Disassembly: _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE

~~~asm
0x000E6D6C: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E6D70: sub       sp, #0x18
0x000E6D72: add       r7, sp, #0x10
0x000E6D74: mov       r6, r1
0x000E6D76: mov       r5, r2
0x000E6D78: mov       sl, r0
0x000E6D7A: blx       #0xd0818 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE [GOT 0x001C6CE0]
0x000E6D7E: mov       r4, r0
0x000E6D80: blx       #0xd0e28 ; PLT -> _ZN11IdGenerator3GetEPKc [GOT 0x001C6EDC]
0x000E6D84: mov       r1, r6
0x000E6D86: mov       r8, r0
0x000E6D88: mov       r0, r4
0x000E6D8A: blx       #0xcc264 ; PLT -> _ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm [GOT 0x001C5654]
0x000E6D8E: ldr       r3, [pc, #0xe8]
0x000E6D90: movs      r1, #0
0x000E6D92: movs      r2, #3
0x000E6D94: add       r3, pc
0x000E6D96: mov       sb, r0
0x000E6D98: mov.w     r0, #0x154
0x000E6D9C: stm.w     sp, {r4, r6, sb}
0x000E6DA0: bl        #0xe5d34
0x000E6DA4: movs      r4, #0
0x000E6DA6: movs      r0, #2
0x000E6DA8: uxth.w    r1, r8
0x000E6DAC: uxth      r2, r6
0x000E6DAE: mov       r3, r4
0x000E6DB0: str       r4, [sp]
0x000E6DB2: str       r4, [sp, #4]
0x000E6DB4: blx       #0xcfa20 ; PLT -> _ZN12SCALARDAEMON11LogRecorder10recordLog0Etttttt [GOT 0x001C685C]
0x000E6DB8: cmp       r5, #0
0x000E6DBA: beq       #0xe6e18
0x000E6DBC: str       r4, [r7]
0x000E6DBE: b         #0xe6df8
0x000E6DC0: mov       r0, r5
0x000E6DC2: mov       r1, r4
0x000E6DC4: adds      r2, r7, #4
0x000E6DC6: mov       r3, r7
0x000E6DC8: blx       #0xcd730
0x000E6DCC: cbnz      r0, #0xe6dde
0x000E6DCE: mov       r0, sl
0x000E6DD0: blx       #0xd14a4 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon11getLogPrmIdENS_9SYS_MODELE [GOT 0x001C70F8]
0x000E6DD4: ldr       r1, [r7, #4]
0x000E6DD6: ldr       r2, [r7]
0x000E6DD8: blx       #0xca38c ; PLT -> _ZN12SCALARDAEMON11LogRecorder17recordLogModelPrmEjjP9ParamBase [GOT 0x001C4C58]
0x000E6DDC: b         #0xe6df6
0x000E6DDE: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000E6DE2: ldr       r3, [pc, #0x98]
0x000E6DE4: movs      r1, #0
0x000E6DE6: movs      r2, #1
0x000E6DE8: add       r3, pc
0x000E6DEA: str       r4, [sp]
0x000E6DEC: str       r0, [sp, #4]
0x000E6DEE: mov.w     r0, #0x154
0x000E6DF2: bl        #0xe5d34
0x000E6DF6: adds      r4, #1
0x000E6DF8: mov       r0, r5
0x000E6DFA: blx       #0xd18b8 ; PLT -> _ZNK12SCALARDAEMON12SysParamList7getSizeEv [GOT 0x001C7248]
0x000E6DFE: cmp       r4, r0
0x000E6E00: blo       #0xe6dc0
0x000E6E02: mov       r0, r5
0x000E6E04: blx       #0xcaea0 ; PLT -> _ZN12SCALARDAEMON12SysParamList16deliverParamListEv [GOT 0x001C4FEC]
0x000E6E08: mov       r4, r0
0x000E6E0A: mov       r0, r5
0x000E6E0C: blx       #0xccff8
0x000E6E10: mov       r0, r5
0x000E6E12: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E6E16: b         #0xe6e26
0x000E6E18: movs      r0, #8
0x000E6E1A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E6E1E: mov       r5, r0
0x000E6E20: mov       r4, r0
0x000E6E22: blx       #0xca958 ; PLT -> _ZN9ParamListC1Ev [GOT 0x001C4E34]
0x000E6E26: movs      r0, #0x10
0x000E6E28: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E6E2C: mov       r1, r8
0x000E6E2E: mov       r5, r0
0x000E6E30: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E6E34: mov       r2, r5
0x000E6E36: movs      r1, #7
0x000E6E38: mov       r0, r4
0x000E6E3A: blx       #0xd2244 ; PLT -> _ZN9ParamList3addEmP9ParamBase [GOT 0x001C7564]
0x000E6E3E: movs      r0, #0x10
0x000E6E40: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E6E44: mov       r1, sb
0x000E6E46: mov       r5, r0
0x000E6E48: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E6E4C: mov       r0, r4
0x000E6E4E: movs      r1, #8
0x000E6E50: mov       r2, r5
0x000E6E52: blx       #0xd2244 ; PLT -> _ZN9ParamList3addEmP9ParamBase [GOT 0x001C7564]
0x000E6E56: movs      r1, #2
0x000E6E58: mov       r2, r4
0x000E6E5A: ldr       r0, [pc, #0x18]
0x000E6E5C: blx       #0xd314c
0x000E6E60: add.w     r7, r7, #8
0x000E6E64: mov       sp, r7
0x000E6E66: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
0x000E6E6A: mov       r0, r5
0x000E6E6C: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E6E70: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E6E74: ands      r3, r0
0x000E6E76: asrs      r0, r0, #4
0x000E6E78: asrs      r4, r5, #0xd
0x000E6E7A: movs      r7, r0
0x000E6E7C: asrs      r2, r2, #0xd
0x000E6E7E: movs      r7, r0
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

### Disassembly: _ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE

~~~asm
0x000EE4F8: push.w    {r3, r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000EE4FC: add       r7, sp, #0
0x000EE4FE: blx       #0xd3224
0x000EE502: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000EE506: movw      r1, #0x12db
0x000EE50A: mov       r4, r0
0x000EE50C: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000EE510: mov       sl, r0
0x000EE512: cbnz      r0, #0xee522
0x000EE514: ldr       r3, [pc, #0x124]
0x000EE516: mov.w     r0, #0x154
0x000EE51A: mov       r1, sl
0x000EE51C: movs      r2, #1
0x000EE51E: add       r3, pc
0x000EE520: b         #0xee53c
0x000EE522: mov       r0, r4
0x000EE524: mov.w     r1, #0x12a0
0x000EE528: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000EE52C: mov       sb, r0
0x000EE52E: cbnz      r0, #0xee542
0x000EE530: ldr       r3, [pc, #0x10c]
0x000EE532: mov.w     r0, #0x154
0x000EE536: mov       r1, sb
0x000EE538: movs      r2, #1
0x000EE53A: add       r3, pc
0x000EE53C: bl        #0xee15c
0x000EE540: b         #0xee636
0x000EE542: mov       r0, r4
0x000EE544: movw      r1, #0x1313
0x000EE548: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000EE54C: mov       r8, r0
0x000EE54E: cbnz      r0, #0xee55e
0x000EE550: ldr       r3, [pc, #0xf0]
0x000EE552: mov.w     r0, #0x154
0x000EE556: mov       r1, r8
0x000EE558: movs      r2, #1
0x000EE55A: add       r3, pc
0x000EE55C: b         #0xee53c
0x000EE55E: mov       r0, r4
0x000EE560: movw      r1, #0x12e5
0x000EE564: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000EE568: mov       r6, r0
0x000EE56A: cbnz      r0, #0xee57a
0x000EE56C: ldr       r3, [pc, #0xd8]
0x000EE56E: mov.w     r0, #0x154
0x000EE572: mov       r1, r6
0x000EE574: movs      r2, #1
0x000EE576: add       r3, pc
0x000EE578: b         #0xee53c
0x000EE57A: mov       r0, r4
0x000EE57C: movw      r1, #0x1234
0x000EE580: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000EE584: mov       r5, r0
0x000EE586: cbnz      r0, #0xee596
0x000EE588: ldr       r3, [pc, #0xc0]
0x000EE58A: mov.w     r0, #0x154
0x000EE58E: mov       r1, r5
0x000EE590: movs      r2, #1
0x000EE592: add       r3, pc
0x000EE594: b         #0xee53c
0x000EE596: mov       r0, r4
0x000EE598: movw      r1, #0x123c
0x000EE59C: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000EE5A0: mov       fp, r0
0x000EE5A2: cbnz      r0, #0xee5b2
0x000EE5A4: ldr       r3, [pc, #0xa8]
0x000EE5A6: mov.w     r0, #0x154
0x000EE5AA: mov       r1, fp
0x000EE5AC: movs      r2, #1
0x000EE5AE: add       r3, pc
0x000EE5B0: b         #0xee53c
0x000EE5B2: ldr.w     r3, [sl]
0x000EE5B6: mov       r0, sl
0x000EE5B8: ldr       r3, [r3, #0xc]
0x000EE5BA: blx       r3
0x000EE5BC: ldr.w     r3, [sb]
0x000EE5C0: mov       r0, sb
0x000EE5C2: ldr       r3, [r3, #0xc]
0x000EE5C4: blx       r3
0x000EE5C6: ldr.w     r3, [r8]
0x000EE5CA: mov       r0, r8
0x000EE5CC: ldr       r3, [r3, #0xc]
0x000EE5CE: blx       r3
0x000EE5D0: ldr       r3, [r6]
0x000EE5D2: mov       r0, r6
0x000EE5D4: ldr       r3, [r3, #0xc]
0x000EE5D6: blx       r3
0x000EE5D8: ldr.w     r3, [fp]
0x000EE5DC: mov       r0, fp
0x000EE5DE: ldr       r3, [r3, #0xc]
0x000EE5E0: blx       r3
0x000EE5E2: mov       r0, r4
0x000EE5E4: movw      r1, #0x12e8
0x000EE5E8: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000EE5EC: mov       r6, r0
0x000EE5EE: cbnz      r0, #0xee5fe
0x000EE5F0: ldr       r3, [pc, #0x60]
0x000EE5F2: mov.w     r0, #0x154
0x000EE5F6: mov       r1, r6
0x000EE5F8: movs      r2, #1
0x000EE5FA: add       r3, pc
0x000EE5FC: b         #0xee53c
0x000EE5FE: movw      r1, #0x12e7
0x000EE602: mov       r0, r4
0x000EE604: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000EE608: mov       r1, r0
0x000EE60A: cbnz      r0, #0xee618
0x000EE60C: ldr       r3, [pc, #0x48]
0x000EE60E: mov.w     r0, #0x154
0x000EE612: movs      r2, #1
0x000EE614: add       r3, pc
0x000EE616: b         #0xee53c
0x000EE618: ldr       r3, [r0]
0x000EE61A: ldr       r3, [r3, #0xc]
0x000EE61C: blx       r3
0x000EE61E: ldr       r3, [r6]
0x000EE620: mov       r0, r6
0x000EE622: ldr       r3, [r3, #0xc]
0x000EE624: blx       r3
0x000EE626: ldr       r3, [r5]
0x000EE628: mov       r0, r5
0x000EE62A: ldr       r3, [r3, #0x10]
0x000EE62C: blx       r3
0x000EE62E: ldr       r3, [r5]
0x000EE630: mov       r0, r5
0x000EE632: ldr       r3, [r3, #0xc]
0x000EE634: blx       r3
0x000EE636: movs      r0, #0
0x000EE638: pop.w     {r3, r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000EE63C: bls       #0xee702
0x000EE63E: movs      r6, r0
0x000EE640: bls       #0xee562
0x000EE642: movs      r6, r0
0x000EE644: bls       #0xee5c2
0x000EE646: movs      r6, r0
0x000EE648: bls       #0xee620
0x000EE64A: movs      r6, r0
0x000EE64C: bge       #0xee684
0x000EE64E: movs      r6, r0
0x000EE650: bge       #0xee6ea
0x000EE652: movs      r6, r0
0x000EE654: bge       #0xee6f6
0x000EE656: movs      r6, r0
0x000EE658: bge       #0xee75a
0x000EE65A: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON28CameraEventFocusStartParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE

~~~asm
0x000EE95C: push      {r4, r7, lr}
0x000EE95E: sub       sp, #0xc
0x000EE960: mov       r4, r0
0x000EE962: mov       r0, r1
0x000EE964: add       r7, sp, #8
0x000EE966: blx       #0xce3b4 ; PLT -> _ZNSt4listIP13SDComMsgParamSaIS1_EE5clearEv [GOT 0x001C6118]
0x000EE96A: cbnz      r4, #0xee980
0x000EE96C: ldr       r3, [pc, #0x58]
0x000EE96E: mov.w     r0, #0x154
0x000EE972: mov       r1, r4
0x000EE974: movs      r2, #1
0x000EE976: add       r3, pc
0x000EE978: bl        #0xee15c
0x000EE97C: mov       r0, r4
0x000EE97E: b         #0xee9c0
0x000EE980: mov       r0, r4
0x000EE982: blx       #0xc9fd0 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry14getParameterIdEv [GOT 0x001C4B20]
0x000EE986: movw      r2, #0x1301
0x000EE98A: cmp       r0, r2
0x000EE98C: beq       #0xee996
0x000EE98E: movw      r2, #0x1e01
0x000EE992: cmp       r0, r2
0x000EE994: bne       #0xee9a8
0x000EE996: mov       r0, r4
0x000EE998: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000EE99C: sub.w     r1, r0, #3
0x000EE9A0: rsbs      r0, r1, #0
0x000EE9A2: adc.w     r0, r0, r1
0x000EE9A6: b         #0xee9c0
0x000EE9A8: blx       #0xcbe14 ; PLT -> _ZN12SCALARDAEMON9getStringENS_12PARAMETER_IDE [GOT 0x001C54EC]
0x000EE9AC: ldr       r3, [pc, #0x1c]
0x000EE9AE: movs      r1, #0
0x000EE9B0: movs      r2, #1
0x000EE9B2: add       r3, pc
0x000EE9B4: str       r0, [sp]
0x000EE9B6: mov.w     r0, #0x154
0x000EE9BA: bl        #0xee15c
0x000EE9BE: movs      r0, #0
0x000EE9C0: add.w     r7, r7, #4
0x000EE9C4: mov       sp, r7
0x000EE9C6: pop       {r4, r7, pc}
0x000EE9C8: bls       #0xee98e
0x000EE9CA: movs      r6, r0
0x000EE9CC: bls       #0xee99a
0x000EE9CE: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE

~~~asm
0x000EF288: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000EF28C: sub       sp, #0x5c
0x000EF28E: add       r7, sp, #0x20
0x000EF290: mov       r8, r0
0x000EF292: mov       r0, r1
0x000EF294: str       r1, [r7]
0x000EF296: blx       #0xce3b4 ; PLT -> _ZNSt4listIP13SDComMsgParamSaIS1_EE5clearEv [GOT 0x001C6118]
0x000EF29A: cmp.w     r8, #0
0x000EF29E: bne       #0xef2ae
0x000EF2A0: ldr       r3, [pc, #0x3f0]
0x000EF2A2: mov.w     r0, #0x154
0x000EF2A6: mov       r1, r8
0x000EF2A8: movs      r2, #1
0x000EF2AA: add       r3, pc
0x000EF2AC: b         #0xef398
0x000EF2AE: blx       #0xd3224
0x000EF2B2: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000EF2B6: movw      r1, #0x12db
0x000EF2BA: mov       sb, r0
0x000EF2BC: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000EF2C0: mov.w     r1, #0x12a0
0x000EF2C4: mov       r4, r0
0x000EF2C6: mov       r0, sb
0x000EF2C8: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000EF2CC: movw      r1, #0x12e5
0x000EF2D0: mov       sl, r0
0x000EF2D2: mov       r0, sb
0x000EF2D4: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000EF2D8: movw      r1, #0x1234
0x000EF2DC: str       r0, [r7, #4]
0x000EF2DE: mov       r0, sb
0x000EF2E0: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000EF2E4: movw      r1, #0x123c
0x000EF2E8: mov       r5, r0
0x000EF2EA: mov       r0, sb
0x000EF2EC: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000EF2F0: mov       r6, r0
0x000EF2F2: cbz       r4, #0xef2fe
0x000EF2F4: cmp.w     sl, #0
0x000EF2F8: beq       #0xef2fe
0x000EF2FA: ldr       r1, [r7, #4]
0x000EF2FC: cbnz      r1, #0xef310
0x000EF2FE: ldr       r3, [pc, #0x398]
0x000EF300: mov.w     r0, #0x154
0x000EF304: movs      r1, #0
0x000EF306: movs      r2, #1
0x000EF308: add       r3, pc
0x000EF30A: bl        #0xee15c
0x000EF30E: b         #0xef3f2
0x000EF310: ldr.w     r3, [sl]
0x000EF314: mov       r0, sl
0x000EF316: ldr       r3, [r3, #0xc]
0x000EF318: blx       r3
0x000EF31A: mov       r0, sl
0x000EF31C: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000EF320: mov       r4, r0
0x000EF322: cbnz      r0, #0xef332
0x000EF324: ldr       r3, [pc, #0x374]
0x000EF326: mov.w     r0, #0x154
0x000EF32A: mov       r1, r4
0x000EF32C: movs      r2, #1
0x000EF32E: add       r3, pc
0x000EF330: b         #0xef35c
0x000EF332: mov       r0, sl
0x000EF334: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000EF338: mov       r4, r0
0x000EF33A: mov       r0, r8
0x000EF33C: blx       #0xc9fd0 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry14getParameterIdEv [GOT 0x001C4B20]
0x000EF340: movw      r3, #0x12e5
0x000EF344: cmp       r0, r3
0x000EF346: beq       #0xef34e
0x000EF348: adds      r3, #3
0x000EF34A: cmp       r0, r3
0x000EF34C: bne       #0xef364
0x000EF34E: cbnz      r4, #0xef364
0x000EF350: ldr       r3, [pc, #0x34c]
0x000EF352: mov.w     r0, #0x154
0x000EF356: mov       r1, r4
0x000EF358: movs      r2, #3
0x000EF35A: add       r3, pc
0x000EF35C: bl        #0xee15c
0x000EF360: mov       r5, r4
0x000EF362: b         #0xef670
0x000EF364: movw      r1, #0x12e8
0x000EF368: mov       r0, sb
0x000EF36A: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000EF36E: movw      r1, #0x12e7
0x000EF372: mov       fp, r0
0x000EF374: mov       r0, sb
0x000EF376: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000EF37A: ldr       r3, [r0]
0x000EF37C: mov       sl, r0
0x000EF37E: ldr       r3, [r3, #0xc]
0x000EF380: blx       r3
0x000EF382: mov       r0, sl
0x000EF384: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000EF388: mov       r8, r0
0x000EF38A: cbnz      r0, #0xef3a0
0x000EF38C: ldr       r3, [pc, #0x314]
0x000EF38E: mov.w     r0, #0x154
0x000EF392: mov       r1, r8
0x000EF394: movs      r2, #1
0x000EF396: add       r3, pc
0x000EF398: bl        #0xee15c
0x000EF39C: mov       r5, r8
0x000EF39E: b         #0xef670
0x000EF3A0: ldr.w     r3, [fp]
0x000EF3A4: mov       r0, fp
0x000EF3A6: ldr       r3, [r3, #0xc]
0x000EF3A8: blx       r3
0x000EF3AA: mov       r0, fp
0x000EF3AC: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000EF3B0: mov       r8, r0
0x000EF3B2: cbnz      r0, #0xef3c2
0x000EF3B4: ldr       r3, [pc, #0x2f0]
0x000EF3B6: mov.w     r0, #0x154
0x000EF3BA: mov       r1, r8
0x000EF3BC: movs      r2, #1
0x000EF3BE: add       r3, pc
0x000EF3C0: b         #0xef398
0x000EF3C2: mov       r0, sl
0x000EF3C4: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000EF3C8: cmp       r0, #1
0x000EF3CA: beq       #0xef406
0x000EF3CC: cmp       r0, #2
0x000EF3CE: beq       #0xef3d4
0x000EF3D0: cbz       r0, #0xef406
0x000EF3D2: b         #0xef3f6
0x000EF3D4: mov       r0, fp
0x000EF3D6: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000EF3DA: cbz       r0, #0xef406
0x000EF3DC: cmp       r0, #1
0x000EF3DE: beq       #0xef406
0x000EF3E0: ldr       r3, [pc, #0x2c8]
0x000EF3E2: movs      r1, #0
0x000EF3E4: str       r0, [sp]
0x000EF3E6: movs      r2, #1
0x000EF3E8: mov.w     r0, #0x154
0x000EF3EC: add       r3, pc
0x000EF3EE: bl        #0xee15c
0x000EF3F2: movs      r5, #0
0x000EF3F4: b         #0xef670
0x000EF3F6: ldr       r3, [pc, #0x2b8]
0x000EF3F8: movs      r1, #0
0x000EF3FA: str       r0, [sp]
0x000EF3FC: movs      r2, #1
0x000EF3FE: mov.w     r0, #0x154
0x000EF402: add       r3, pc
0x000EF404: b         #0xef3ee
0x000EF406: mov       sl, r0
0x000EF408: cmp       r4, #0
0x000EF40A: bne       #0xef476
0x000EF40C: cbnz      r5, #0xef41c
0x000EF40E: ldr       r3, [pc, #0x2a4]
0x000EF410: mov.w     r0, #0x154
0x000EF414: mov       r1, r5
0x000EF416: movs      r2, #1
0x000EF418: add       r3, pc
0x000EF41A: b         #0xef53a
0x000EF41C: ldr       r3, [r5]
0x000EF41E: mov       r0, r5
0x000EF420: ldr       r3, [r3, #0xc]
0x000EF422: blx       r3
0x000EF424: mov       r0, r5
0x000EF426: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000EF42A: cbnz      r0, #0xef43a
0x000EF42C: ldr       r3, [pc, #0x288]
0x000EF42E: mov.w     r0, #0x154
0x000EF432: mov       r1, r4
0x000EF434: movs      r2, #1
0x000EF436: add       r3, pc
0x000EF438: b         #0xef35c
0x000EF43A: ldr       r3, [r5]
0x000EF43C: mov       r0, r5
0x000EF43E: ldr       r3, [r3, #0xc]
0x000EF440: blx       r3
0x000EF442: mov       r0, r5
0x000EF444: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000EF448: subs      r3, r0, #1
0x000EF44A: cmp       r3, #0xa
0x000EF44C: bhi       #0xef466
0x000EF44E: tbb       [pc, r3]
0x000EF452: ldr       r7, [pc, #0x134]
0x000EF454: lsls      r2, r2, #0x19
0x000EF456: lsrs      r5, r6, #8
0x000EF458: lsrs      r2, r1, #8
0x000EF45A: lsrs      r2, r2, #9
0x000EF45C: lsls      r5, r1, #1
0x000EF45E: movs      r4, #3
0x000EF460: mov.w     fp, #2
0x000EF464: b         #0xef4fc
0x000EF466: ldr       r3, [pc, #0x254]
0x000EF468: movs      r1, #0
0x000EF46A: str       r0, [sp]
0x000EF46C: movs      r2, #1
0x000EF46E: mov.w     r0, #0x154
0x000EF472: add       r3, pc
0x000EF474: b         #0xef3ee
0x000EF476: cmp       r4, #1
0x000EF478: bne       #0xef4dc
0x000EF47A: cbnz      r6, #0xef48a
0x000EF47C: ldr       r3, [pc, #0x240]
0x000EF47E: mov.w     r0, #0x154
0x000EF482: mov       r1, r6
0x000EF484: mov       r2, r4
0x000EF486: add       r3, pc
0x000EF488: b         #0xef572
0x000EF48A: ldr       r3, [r6]
0x000EF48C: mov       r0, r6
0x000EF48E: ldr       r3, [r3, #0xc]
0x000EF490: blx       r3
0x000EF492: mov       r0, r6
0x000EF494: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000EF498: mov       r5, r0
0x000EF49A: cbnz      r0, #0xef4aa
0x000EF49C: ldr       r3, [pc, #0x224]
0x000EF49E: mov.w     r0, #0x154
0x000EF4A2: mov       r1, r5
0x000EF4A4: mov       r2, r4
0x000EF4A6: add       r3, pc
0x000EF4A8: b         #0xef53a
0x000EF4AA: mov       r0, r6
0x000EF4AC: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000EF4B0: cmp       r0, #1
0x000EF4B2: beq       #0xef4bc
0x000EF4B4: cmp       r0, #2
0x000EF4B6: beq       #0xef4f6
0x000EF4B8: cbz       r0, #0xef4c4
0x000EF4BA: b         #0xef4cc
0x000EF4BC: movs      r4, #6
0x000EF4BE: mov.w     fp, #7
0x000EF4C2: b         #0xef4fc
0x000EF4C4: movs      r4, #0xb
0x000EF4C6: mov.w     fp, #5
0x000EF4CA: b         #0xef4fc
0x000EF4CC: ldr       r3, [pc, #0x1f8]
0x000EF4CE: movs      r1, #0
0x000EF4D0: str       r0, [sp]
0x000EF4D2: mov       r2, r4
0x000EF4D4: mov.w     r0, #0x154
0x000EF4D8: add       r3, pc
0x000EF4DA: b         #0xef3ee
0x000EF4DC: ldr       r3, [pc, #0x1ec]
0x000EF4DE: mov.w     r0, #0x154
0x000EF4E2: str       r4, [sp]
0x000EF4E4: movs      r1, #0
0x000EF4E6: movs      r2, #1
0x000EF4E8: add       r3, pc
0x000EF4EA: b         #0xef3ee
0x000EF4EC: movs      r4, #0
0x000EF4EE: b         #0xef4f2
0x000EF4F0: movs      r4, #1
0x000EF4F2: mov       fp, r4
0x000EF4F4: b         #0xef4fc
0x000EF4F6: movs      r4, #5
0x000EF4F8: mov.w     fp, #6
0x000EF4FC: blx       #0xd14fc ; PLT -> _ZN12SCALARDAEMON17FocusAreaPosition24getCurrentAspectRatioActEv [GOT 0x001C7114]
0x000EF500: cmp.w     r0, #-1
0x000EF504: mov       r8, r0
0x000EF506: bne       #0xef518
0x000EF508: ldr       r3, [pc, #0x1c4]
0x000EF50A: movs      r1, #0
0x000EF50C: str       r0, [sp]
0x000EF50E: movs      r2, #1
0x000EF510: mov.w     r0, #0x154
0x000EF514: add       r3, pc
0x000EF516: b         #0xef3ee
0x000EF518: ldr       r0, [r7, #4]
0x000EF51A: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000EF51E: mov.w     r1, #0x1600
0x000EF522: str       r0, [r7, #4]
0x000EF524: mov       r0, sb
0x000EF526: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000EF52A: mov       r5, r0
0x000EF52C: cbnz      r0, #0xef540
0x000EF52E: ldr       r3, [pc, #0x1a4]
0x000EF530: mov.w     r0, #0x154
0x000EF534: mov       r1, r5
0x000EF536: movs      r2, #1
0x000EF538: add       r3, pc
0x000EF53A: bl        #0xee15c
0x000EF53E: b         #0xef670
0x000EF540: ldr       r3, [r0]
0x000EF542: ldr       r3, [r3, #0xc]
0x000EF544: blx       r3
0x000EF546: mov       r0, r5
0x000EF548: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000EF54C: mov       r6, r0
0x000EF54E: cbz       r0, #0xef566
0x000EF550: mov       r0, r5
0x000EF552: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000EF556: subs      r0, #1
0x000EF558: cmp       r0, #1
0x000EF55A: bhi       #0xef57a
0x000EF55C: ldr       r3, [pc, #0x178]
0x000EF55E: add       r3, pc
0x000EF560: ldr.w     r5, [r3, r0, lsl #2]
0x000EF564: b         #0xef57c
0x000EF566: ldr       r3, [pc, #0x174]
0x000EF568: mov.w     r0, #0x154
0x000EF56C: mov       r1, r6
0x000EF56E: movs      r2, #1
0x000EF570: add       r3, pc
0x000EF572: bl        #0xee15c
0x000EF576: mov       r5, r6
0x000EF578: b         #0xef670
0x000EF57A: movs      r5, #1
0x000EF57C: add.w     r6, r7, #0x24
0x000EF580: mov       r0, r6
0x000EF582: blx       #0xd1828 ; PLT -> _ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC1Ev [GOT 0x001C7218]
0x000EF586: vldr      s13, [r7, #4]
0x000EF58A: vcvt.f32.s32 s14, s13
0x000EF58E: vldr      s15, [pc, #0x100]
0x000EF592: mov       r1, sl
0x000EF594: mov       r2, r5
0x000EF596: mov       r3, r8
0x000EF598: str.w     fp, [sp]
0x000EF59C: str       r6, [sp, #4]
0x000EF59E: vdiv.f32  s13, s14, s15
0x000EF5A2: vmov      r0, s13
0x000EF5A6: blx       #0xccb54
0x000EF5AA: mov       r5, r0
0x000EF5AC: cmp       r0, #0
0x000EF5AE: bne       #0xef656
0x000EF5B0: add.w     r0, r7, #0x34
0x000EF5B4: blx       #0xc9930 ; PLT -> _ZNSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEC1Ev [GOT 0x001C48F4]
0x000EF5B8: mov       r0, r6
0x000EF5BA: blx       #0xcb6e4 ; PLT -> _ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5beginEv [GOT 0x001C529C]
0x000EF5BE: str       r0, [r7, #0x34]
0x000EF5C0: b         #0xef638
0x000EF5C2: add.w     r0, r7, #0x34
0x000EF5C6: blx       #0xcdf28
0x000EF5CA: movs      r1, #0
0x000EF5CC: movs      r2, #3
0x000EF5CE: ldm.w     r0, {r6, r8, sb, sl}
0x000EF5D2: ldrb.w    fp, [r0, #0x18]
0x000EF5D6: stm.w     sp, {r5, r6, r8, sb}
0x000EF5DA: str.w     sl, [sp, #0x10]
0x000EF5DE: ldr       r3, [r0, #0x10]
0x000EF5E0: str       r3, [sp, #0x14]
0x000EF5E2: ldr       r3, [r0, #0x14]
0x000EF5E4: mov.w     r0, #0x154
0x000EF5E8: str       r3, [sp, #0x18]
0x000EF5EA: ldr       r3, [pc, #0xf4]
0x000EF5EC: add       r3, pc
0x000EF5EE: bl        #0xee15c
0x000EF5F2: movs      r0, #0x10
0x000EF5F4: str       r4, [r7, #0xc]
0x000EF5F6: strh      r5, [r7, #0x10]
0x000EF5F8: str       r6, [r7, #0x14]
0x000EF5FA: str.w     r8, [r7, #0x18]
0x000EF5FE: str.w     sb, [r7, #0x1c]
0x000EF602: str.w     sl, [r7, #0x20]
0x000EF606: strb.w    fp, [r7, #0x12]
0x000EF60A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000EF60E: movs      r3, #0
0x000EF610: movs      r1, #0x47
0x000EF612: str       r3, [sp]
0x000EF614: add.w     r2, r7, #0xc
0x000EF618: adds      r3, #0x18
0x000EF61A: mov       r6, r0
0x000EF61C: blx       #0xd04c8 ; PLT -> _ZN19SDComMsgBinaryParamC1EtPKcib [GOT 0x001C6BD0]
0x000EF620: add.w     r1, r7, #0x38
0x000EF624: ldr       r0, [r7]
0x000EF626: str       r6, [r1, #-0xc]!
0x000EF62A: blx       #0xd2c2c
0x000EF62E: add.w     r0, r7, #0x34
0x000EF632: adds      r5, #1
0x000EF634: blx       #0xca078 ; PLT -> _ZNSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEppEv [GOT 0x001C4B58]
0x000EF638: add.w     r0, r7, #0x24
0x000EF63C: blx       #0xcf7c0 ; PLT -> _ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE3endEv [GOT 0x001C6794]
0x000EF640: add.w     r1, r7, #0x30
0x000EF644: str       r0, [r7, #0x30]
0x000EF646: add.w     r0, r7, #0x34
0x000EF64A: blx       #0xcebcc ; PLT -> _ZNKSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEneERKS3_ [GOT 0x001C63B4]
0x000EF64E: cmp       r0, #0
0x000EF650: bne       #0xef5c2
0x000EF652: movs      r5, #1
0x000EF654: b         #0xef668
0x000EF656: ldr       r3, [pc, #0x8c]
0x000EF658: mov.w     r0, #0x154
0x000EF65C: movs      r1, #0
0x000EF65E: movs      r2, #1
0x000EF660: add       r3, pc
0x000EF662: bl        #0xee15c
0x000EF666: movs      r5, #0
0x000EF668: add.w     r0, r7, #0x24
0x000EF66C: blx       #0xcdd3c
0x000EF670: mov       r0, r5
0x000EF672: add.w     r7, r7, #0x3c
0x000EF676: mov       sp, r7
0x000EF678: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000EF67C: mov       r0, r6
0x000EF67E: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000EF682: b         #0xef684
0x000EF684: add.w     r0, r7, #0x24
0x000EF688: blx       #0xcdd3c
0x000EF68C: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000EF690: movs      r0, r0
0x000EF692: cmn       r0, r1
0x000EF694: blt       #0xef6f2
0x000EF696: movs      r6, r0
0x000EF698: blt       #0xef6c0
0x000EF69A: movs      r6, r0
0x000EF69C: blt       #0xef70a
0x000EF69E: movs      r6, r0
0x000EF6A0: blt       #0xef754
0x000EF6A2: movs      r6, r0
0x000EF6A4: blt       #0xef5ca
0x000EF6A6: movs      r6, r0
0x000EF6A8: blt       #0xef60e
0x000EF6AA: movs      r6, r0
0x000EF6AC: blt       #0xef64c
0x000EF6AE: movs      r6, r0
0x000EF6B0: bgt       #0xef6c4
0x000EF6B2: movs      r6, r0
0x000EF6B4: bgt       #0xef738
0x000EF6B6: movs      r6, r0
0x000EF6B8: bgt       #0xef796
0x000EF6BA: movs      r6, r0
0x000EF6BC: bgt       #0xef7be
0x000EF6BE: movs      r6, r0
0x000EF6C0: bgt       #0xef63a
0x000EF6C2: movs      r6, r0
0x000EF6C4: bgt       #0xef69a
0x000EF6C6: movs      r6, r0
0x000EF6C8: ble       #0xef6dc
0x000EF6CA: movs      r6, r0
0x000EF6CC: ble       #0xef766
0x000EF6CE: movs      r6, r0
0x000EF6D0: ble       #0xef7c4
0x000EF6D2: movs      r6, r0
0x000EF6D4: ble       #0xef620
0x000EF6D6: movs      r6, r0
0x000EF6D8: lsrs      r6, r5, #0xc
0x000EF6DA: movs      r7, r0
0x000EF6DC: ble       #0xef64e
0x000EF6DE: movs      r6, r0
0x000EF6E0: ble       #0xef5f6
0x000EF6E2: movs      r6, r0
0x000EF6E4: ble       #0xef7b2
0x000EF6E6: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE

~~~asm
0x000F0830: push      {r4, r5, r6, r7, lr}
0x000F0832: sub       sp, #0x14
0x000F0834: mov       r4, r0
0x000F0836: mov       r0, r1
0x000F0838: add       r7, sp, #8
0x000F083A: mov       r5, r1
0x000F083C: blx       #0xce3b4 ; PLT -> _ZNSt4listIP13SDComMsgParamSaIS1_EE5clearEv [GOT 0x001C6118]
0x000F0840: cbnz      r4, #0xf0856
0x000F0842: ldr       r3, [pc, #0xbc]
0x000F0844: mov.w     r0, #0x154
0x000F0848: mov       r1, r4
0x000F084A: movs      r2, #1
0x000F084C: add       r3, pc
0x000F084E: bl        #0xee15c
0x000F0852: mov       r0, r4
0x000F0854: b         #0xf08ec
0x000F0856: mov       r0, r4
0x000F0858: blx       #0xc9fd0 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry14getParameterIdEv [GOT 0x001C4B20]
0x000F085C: movw      r2, #0x1234
0x000F0860: cmp       r0, r2
0x000F0862: beq       #0xf086c
0x000F0864: adds      r2, #8
0x000F0866: cmp       r0, r2
0x000F0868: bne       #0xf0890
0x000F086A: b         #0xf087c
0x000F086C: mov       r0, r4
0x000F086E: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000F0872: mov       r1, r0
0x000F0874: adds      r0, r7, #4
0x000F0876: blx       #0xd07a4 ; PLT -> _ZN12SCALARDAEMON35CommandProcessorCameraGetParameters32getSDComParamValueIdOfAfAreaModeERii [GOT 0x001C6CBC]
0x000F087A: b         #0xf088a
0x000F087C: mov       r0, r4
0x000F087E: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000F0882: mov       r1, r0
0x000F0884: adds      r0, r7, #4
0x000F0886: blx       #0xcd4e8
0x000F088A: mov       r6, r0
0x000F088C: cbz       r0, #0xf08c0
0x000F088E: b         #0xf08a4
0x000F0890: blx       #0xcbe14 ; PLT -> _ZN12SCALARDAEMON9getStringENS_12PARAMETER_IDE [GOT 0x001C54EC]
0x000F0894: ldr       r3, [pc, #0x6c]
0x000F0896: movs      r1, #0
0x000F0898: movs      r2, #1
0x000F089A: add       r3, pc
0x000F089C: str       r0, [sp]
0x000F089E: mov.w     r0, #0x154
0x000F08A2: b         #0xf08b8
0x000F08A4: mov       r0, r4
0x000F08A6: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000F08AA: ldr       r3, [pc, #0x5c]
0x000F08AC: movs      r1, #0
0x000F08AE: movs      r2, #1
0x000F08B0: add       r3, pc
0x000F08B2: str       r0, [sp]
0x000F08B4: mov.w     r0, #0x154
0x000F08B8: bl        #0xee15c
0x000F08BC: movs      r0, #0
0x000F08BE: b         #0xf08ec
0x000F08C0: movs      r0, #0x10
0x000F08C2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F08C6: movw      r1, #0x10f
0x000F08CA: mov       r2, r6
0x000F08CC: mov       r4, r0
0x000F08CE: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F08D2: ldr       r1, [r7, #4]
0x000F08D4: mov       r0, r4
0x000F08D6: blx       #0xcf32c ; PLT -> _ZN16SDComMsgIntParam7setDataEi [GOT 0x001C6618]
0x000F08DA: add.w     r1, r7, #8
0x000F08DE: mov       r0, r5
0x000F08E0: str       r4, [r1, #-0x8]!
0x000F08E4: mov       r1, r7
0x000F08E6: blx       #0xd2c2c
0x000F08EA: movs      r0, #1
0x000F08EC: add.w     r7, r7, #0xc
0x000F08F0: mov       sp, r7
0x000F08F2: pop       {r4, r5, r6, r7, pc}
0x000F08F4: mov       r0, r4
0x000F08F6: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000F08FA: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000F08FE: nop       
0x000F0900: bvs       #0xf0804
0x000F0902: movs      r6, r0
0x000F0904: bvs       #0xf09f2
0x000F0906: movs      r6, r0
0x000F0908: bvs       #0xf0862
0x000F090A: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON31CameraEventAutoFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE

~~~asm
0x000F0E60: push.w    {r4, r5, r6, r7, r8, lr}
0x000F0E64: sub       sp, #0x10
0x000F0E66: add       r7, sp, #8
0x000F0E68: mov       r4, r0
0x000F0E6A: mov       r0, r2
0x000F0E6C: mov       r5, r2
0x000F0E6E: mov.w     r6, #-1
0x000F0E72: str       r6, [r7, #4]
0x000F0E74: blx       #0xce3b4 ; PLT -> _ZNSt4listIP13SDComMsgParamSaIS1_EE5clearEv [GOT 0x001C6118]
0x000F0E78: movw      r3, #0x1203
0x000F0E7C: cmp       r4, r3
0x000F0E7E: beq       #0xf0e9a
0x000F0E80: mov       r0, r4
0x000F0E82: blx       #0xcfc20 ; PLT -> _ZN12SCALARDAEMON9getStringENS_11SD_EVENT_IDE [GOT 0x001C6900]
0x000F0E86: ldr       r3, [pc, #0x100]
0x000F0E88: movs      r1, #0
0x000F0E8A: movs      r2, #1
0x000F0E8C: add       r3, pc
0x000F0E8E: str       r0, [sp]
0x000F0E90: mov.w     r0, #0x154
0x000F0E94: bl        #0xee15c
0x000F0E98: b         #0xf0f5c
0x000F0E9A: blx       #0xd3224
0x000F0E9E: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000F0EA2: movw      r1, #0x1213
0x000F0EA6: mov       r8, r0
0x000F0EA8: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000F0EAC: mov       r4, r0
0x000F0EAE: cbnz      r0, #0xf0ebe
0x000F0EB0: ldr       r3, [pc, #0xd8]
0x000F0EB2: mov.w     r0, #0x154
0x000F0EB6: mov       r1, r4
0x000F0EB8: movs      r2, #1
0x000F0EBA: add       r3, pc
0x000F0EBC: b         #0xf0ef2
0x000F0EBE: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000F0EC2: cmp       r0, #0
0x000F0EC4: beq       #0xf0f54
0x000F0EC6: mov       r0, r4
0x000F0EC8: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000F0ECC: cmp       r0, #0
0x000F0ECE: beq       #0xf0f54
0x000F0ED0: b         #0xf0f74
0x000F0ED2: ldr       r3, [pc, #0xbc]
0x000F0ED4: add       r3, pc
0x000F0ED6: b         #0xf0f0e
0x000F0ED8: mov       r0, r8
0x000F0EDA: movw      r1, #0x1215
0x000F0EDE: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000F0EE2: mov       r4, r0
0x000F0EE4: cbnz      r0, #0xf0ef8
0x000F0EE6: ldr       r3, [pc, #0xac]
0x000F0EE8: mov.w     r0, #0x154
0x000F0EEC: mov       r1, r4
0x000F0EEE: movs      r2, #1
0x000F0EF0: add       r3, pc
0x000F0EF2: bl        #0xee15c
0x000F0EF6: b         #0xf0f5e
0x000F0EF8: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000F0EFC: cbz       r0, #0xf0f54
0x000F0EFE: mov       r0, r4
0x000F0F00: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000F0F04: mov       r1, r0
0x000F0F06: cbz       r0, #0xf0f58
0x000F0F08: b         #0xf0f7a
0x000F0F0A: ldr       r3, [pc, #0x8c]
0x000F0F0C: add       r3, pc
0x000F0F0E: str       r6, [r3]
0x000F0F10: b         #0xf0f5c
0x000F0F12: ldr       r3, [pc, #0x88]
0x000F0F14: ldr       r2, [r7, #4]
0x000F0F16: add       r3, pc
0x000F0F18: ldr       r3, [r3]
0x000F0F1A: cmp       r2, r3
0x000F0F1C: beq       #0xf0f5c
0x000F0F1E: movs      r0, #0x10
0x000F0F20: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F0F24: movw      r1, #0x14f
0x000F0F28: movs      r2, #0
0x000F0F2A: mov       r4, r0
0x000F0F2C: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F0F30: mov       r0, r4
0x000F0F32: ldr       r1, [r7, #4]
0x000F0F34: blx       #0xcf32c ; PLT -> _ZN16SDComMsgIntParam7setDataEi [GOT 0x001C6618]
0x000F0F38: add.w     r1, r7, #8
0x000F0F3C: mov       r0, r5
0x000F0F3E: str       r4, [r1, #-0x8]!
0x000F0F42: mov       r1, r7
0x000F0F44: blx       #0xd2c2c
0x000F0F48: ldr       r3, [pc, #0x54]
0x000F0F4A: ldr       r2, [r7, #4]
0x000F0F4C: movs      r4, #1
0x000F0F4E: add       r3, pc
0x000F0F50: str       r2, [r3]
0x000F0F52: b         #0xf0f5e
0x000F0F54: mov       r4, r0
0x000F0F56: b         #0xf0f5e
0x000F0F58: mov       r4, r0
0x000F0F5A: b         #0xf0f5e
0x000F0F5C: movs      r4, #0
0x000F0F5E: mov       r0, r4
0x000F0F60: add.w     r7, r7, #8
0x000F0F64: mov       sp, r7
0x000F0F66: pop.w     {r4, r5, r6, r7, r8, pc}
0x000F0F6A: mov       r0, r4
0x000F0F6C: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000F0F70: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000F0F74: cmp       r0, #2
0x000F0F76: bne       #0xf0ed2
0x000F0F78: b         #0xf0ed8
0x000F0F7A: adds      r0, r7, #4
0x000F0F7C: blx       #0xcbe9c ; PLT -> _ZN12SCALARDAEMON35CommandProcessorCameraGetParameters35getSDComParamValueIdOfAutoFocusModeERii [GOT 0x001C5518]
0x000F0F80: cmp       r0, #0
0x000F0F82: beq       #0xf0f12
0x000F0F84: b         #0xf0f0a
0x000F0F86: nop       
0x000F0F88: bpl       #0xf0ffe
0x000F0F8A: movs      r6, r0
0x000F0F8C: bpl       #0xf1036
0x000F0F8E: movs      r6, r0
0x000F0F90: movs      r3, #0xb4
0x000F0F92: movs      r6, r1
0x000F0F94: bpl       #0xf107a
0x000F0F96: movs      r6, r0
0x000F0F98: movs      r3, #0x7c
0x000F0F9A: movs      r6, r1
0x000F0F9C: movs      r3, #0x72
0x000F0F9E: movs      r6, r1
0x000F0FA0: movs      r3, #0x3a
0x000F0FA2: movs      r6, r1
~~~

### Disassembly: _ZN12SCALARDAEMON27CameraEventFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE

~~~asm
0x000F0FA4: push.w    {r4, r5, r6, r7, r8, lr}
0x000F0FA8: sub       sp, #0x10
0x000F0FAA: mov       r4, r0
0x000F0FAC: add       r7, sp, #8
0x000F0FAE: mov       r0, r2
0x000F0FB0: mov       r5, r2
0x000F0FB2: blx       #0xce3b4 ; PLT -> _ZNSt4listIP13SDComMsgParamSaIS1_EE5clearEv [GOT 0x001C6118]
0x000F0FB6: movw      r3, #0x1203
0x000F0FBA: cmp       r4, r3
0x000F0FBC: beq       #0xf0fd4
0x000F0FBE: mov       r0, r4
0x000F0FC0: blx       #0xcfc20 ; PLT -> _ZN12SCALARDAEMON9getStringENS_11SD_EVENT_IDE [GOT 0x001C6900]
0x000F0FC4: ldr       r3, [pc, #0x12c]
0x000F0FC6: movs      r1, #0
0x000F0FC8: movs      r2, #1
0x000F0FCA: add       r3, pc
0x000F0FCC: str       r0, [sp]
0x000F0FCE: mov.w     r0, #0x154
0x000F0FD2: b         #0xf1054
0x000F0FD4: blx       #0xd3224
0x000F0FD8: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000F0FDC: movw      r1, #0x1213
0x000F0FE0: mov       r8, r0
0x000F0FE2: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000F0FE6: mov       r4, r0
0x000F0FE8: cbnz      r0, #0xf0ffe
0x000F0FEA: ldr       r3, [pc, #0x10c]
0x000F0FEC: mov.w     r0, #0x154
0x000F0FF0: mov       r1, r4
0x000F0FF2: movs      r2, #1
0x000F0FF4: add       r3, pc
0x000F0FF6: mov       r6, r4
0x000F0FF8: bl        #0xee15c
0x000F0FFC: b         #0xf10a0
0x000F0FFE: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000F1002: cmp       r0, #0
0x000F1004: beq       #0xf109e
0x000F1006: mov       r0, r4
0x000F1008: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000F100C: cmp       r0, #0
0x000F100E: beq       #0xf109e
0x000F1010: b         #0xf10b6
0x000F1012: ldr       r3, [pc, #0xe8]
0x000F1014: mov.w     r0, #0x154
0x000F1018: mov       r1, r6
0x000F101A: movs      r2, #1
0x000F101C: add       r3, pc
0x000F101E: bl        #0xee15c
0x000F1022: b         #0xf10a0
0x000F1024: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000F1028: cmp       r0, #0
0x000F102A: beq       #0xf109e
0x000F102C: mov       r0, r4
0x000F102E: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000F1032: cmp       r0, #2
0x000F1034: bne       #0xf10c8
0x000F1036: mov       r0, r6
0x000F1038: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000F103C: cmp       r0, #0
0x000F103E: beq       #0xf109e
0x000F1040: b         #0xf10c8
0x000F1042: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000F1046: ldr       r3, [pc, #0xb8]
0x000F1048: movs      r1, #0
0x000F104A: movs      r2, #1
0x000F104C: add       r3, pc
0x000F104E: str       r0, [sp]
0x000F1050: mov.w     r0, #0x154
0x000F1054: bl        #0xee15c
0x000F1058: movs      r6, #0
0x000F105A: b         #0xf10a0
0x000F105C: ldr       r3, [pc, #0xa4]
0x000F105E: ldr       r2, [r7, #4]
0x000F1060: add       r3, pc
0x000F1062: ldr       r3, [r3]
0x000F1064: cmp       r2, r3
0x000F1066: beq       #0xf10a0
0x000F1068: movs      r0, #0x10
0x000F106A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F106E: movw      r1, #0x109
0x000F1072: mov       r2, r6
0x000F1074: mov       r4, r0
0x000F1076: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F107A: ldr       r1, [r7, #4]
0x000F107C: mov       r0, r4
0x000F107E: blx       #0xcf32c ; PLT -> _ZN16SDComMsgIntParam7setDataEi [GOT 0x001C6618]
0x000F1082: add.w     r1, r7, #8
0x000F1086: mov       r0, r5
0x000F1088: movs      r6, #1
0x000F108A: str       r4, [r1, #-0x8]!
0x000F108E: mov       r1, r7
0x000F1090: blx       #0xd2c2c
0x000F1094: ldr       r3, [pc, #0x70]
0x000F1096: ldr       r2, [r7, #4]
0x000F1098: add       r3, pc
0x000F109A: str       r2, [r3]
0x000F109C: b         #0xf10a0
0x000F109E: mov       r6, r0
0x000F10A0: mov       r0, r6
0x000F10A2: add.w     r7, r7, #8
0x000F10A6: mov       sp, r7
0x000F10A8: pop.w     {r4, r5, r6, r7, r8, pc}
0x000F10AC: mov       r0, r4
0x000F10AE: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000F10B2: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000F10B6: mov       r0, r8
0x000F10B8: movw      r1, #0x1215
0x000F10BC: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000F10C0: mov       r6, r0
0x000F10C2: cmp       r0, #0
0x000F10C4: bne       #0xf1024
0x000F10C6: b         #0xf1012
0x000F10C8: add.w     r8, r7, #8
0x000F10CC: mov.w     r3, #-1
0x000F10D0: mov       r0, r4
0x000F10D2: str       r3, [r8, #-0x4]!
0x000F10D6: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000F10DA: mov       r4, r0
0x000F10DC: mov       r0, r6
0x000F10DE: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000F10E2: mov       r1, r4
0x000F10E4: mov       r2, r0
0x000F10E6: mov       r0, r8
0x000F10E8: blx       #0xcda90
0x000F10EC: mov       r6, r0
0x000F10EE: cmp       r0, #0
0x000F10F0: beq       #0xf105c
0x000F10F2: b         #0xf1042
0x000F10F4: bmi       #0xf10ce
0x000F10F6: movs      r6, r0
0x000F10F8: bpl       #0xf1106
0x000F10FA: movs      r6, r0
0x000F10FC: bpl       #0xf115a
0x000F10FE: movs      r6, r0
0x000F1100: bpl       #0xf119e
0x000F1102: movs      r6, r0
0x000F1104: movs      r2, #0x18
0x000F1106: movs      r6, r1
0x000F1108: movs      r1, #0xe0
0x000F110A: movs      r6, r1
~~~

### Disassembly: _ZN12SCALARDAEMON32CameraEventAutoFocusLightEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE

~~~asm
0x000F16E4: push.w    {r4, r5, r6, r7, r8, lr}
0x000F16E8: sub       sp, #0x10
0x000F16EA: mov       r4, r0
0x000F16EC: add       r7, sp, #8
0x000F16EE: mov       r0, r2
0x000F16F0: mov       r8, r2
0x000F16F2: blx       #0xce3b4 ; PLT -> _ZNSt4listIP13SDComMsgParamSaIS1_EE5clearEv [GOT 0x001C6118]
0x000F16F6: movw      r3, #0x131a
0x000F16FA: cmp       r4, r3
0x000F16FC: beq       #0xf171e
0x000F16FE: cmp       r4, #2
0x000F1700: beq       #0xf171e
0x000F1702: mov       r0, r4
0x000F1704: blx       #0xcfc20 ; PLT -> _ZN12SCALARDAEMON9getStringENS_11SD_EVENT_IDE [GOT 0x001C6900]
0x000F1708: ldr       r3, [pc, #0xf0]
0x000F170A: movs      r1, #0
0x000F170C: movs      r2, #1
0x000F170E: add       r3, pc
0x000F1710: str       r0, [sp]
0x000F1712: mov.w     r0, #0x154
0x000F1716: bl        #0xee15c
0x000F171A: movs      r0, #0
0x000F171C: b         #0xf17e4
0x000F171E: blx       #0xd3224
0x000F1722: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000F1726: movw      r1, #0x1354
0x000F172A: mov       r6, r0
0x000F172C: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000F1730: mov       r4, r0
0x000F1732: cbnz      r0, #0xf1748
0x000F1734: ldr       r3, [pc, #0xc8]
0x000F1736: mov.w     r0, #0x154
0x000F173A: mov       r1, r4
0x000F173C: movs      r2, #1
0x000F173E: add       r3, pc
0x000F1740: bl        #0xee15c
0x000F1744: mov       r0, r4
0x000F1746: b         #0xf17e4
0x000F1748: ldr       r3, [r0]
0x000F174A: ldr       r3, [r3, #0xc]
0x000F174C: blx       r3
0x000F174E: mov       r0, r4
0x000F1750: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000F1754: cmp       r0, #0
0x000F1756: beq       #0xf17e4
0x000F1758: mov       r0, r6
0x000F175A: movw      r1, #0x1355
0x000F175E: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000F1762: mov       r5, r0
0x000F1764: cbnz      r0, #0xf177a
0x000F1766: ldr       r3, [pc, #0x9c]
0x000F1768: mov.w     r0, #0x154
0x000F176C: mov       r1, r5
0x000F176E: movs      r2, #1
0x000F1770: add       r3, pc
0x000F1772: bl        #0xee15c
0x000F1776: mov       r0, r5
0x000F1778: b         #0xf17e4
0x000F177A: ldr       r3, [r0]
0x000F177C: ldr       r3, [r3, #0xc]
0x000F177E: blx       r3
0x000F1780: mov       r0, r5
0x000F1782: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000F1786: cbz       r0, #0xf17e4
0x000F1788: movs      r0, #0x10
0x000F178A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F178E: movs      r1, #0x38
0x000F1790: movs      r2, #0
0x000F1792: mov       r6, r0
0x000F1794: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F1798: mov       r0, r4
0x000F179A: blx       #0xcd914
0x000F179E: mov       r1, r0
0x000F17A0: mov       r0, r6
0x000F17A2: blx       #0xcf32c ; PLT -> _ZN16SDComMsgIntParam7setDataEi [GOT 0x001C6618]
0x000F17A6: add.w     r1, r7, #8
0x000F17AA: mov       r0, r8
0x000F17AC: str       r6, [r1, #-0x4]!
0x000F17B0: blx       #0xd2c2c
0x000F17B4: movs      r0, #0x10
0x000F17B6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F17BA: movs      r1, #0x39
0x000F17BC: movs      r2, #0
0x000F17BE: mov       r4, r0
0x000F17C0: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F17C4: mov       r0, r5
0x000F17C6: blx       #0xcd914
0x000F17CA: mov       r1, r0
0x000F17CC: mov       r0, r4
0x000F17CE: blx       #0xcf32c ; PLT -> _ZN16SDComMsgIntParam7setDataEi [GOT 0x001C6618]
0x000F17D2: add.w     r1, r7, #8
0x000F17D6: mov       r0, r8
0x000F17D8: str       r4, [r1, #-0x8]!
0x000F17DC: mov       r1, r7
0x000F17DE: blx       #0xd2c2c
0x000F17E2: movs      r0, #1
0x000F17E4: add.w     r7, r7, #8
0x000F17E8: mov       sp, r7
0x000F17EA: pop.w     {r4, r5, r6, r7, r8, pc}
0x000F17EE: mov       r0, r6
0x000F17F0: b         #0xf17f4
0x000F17F2: mov       r0, r4
0x000F17F4: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000F17F8: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000F17FC: blo       #0xf1810
0x000F17FE: movs      r6, r0
0x000F1800: blo       #0xf1846
0x000F1802: movs      r6, r0
0x000F1804: blo       #0xf188a
0x000F1806: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON27CameraEventFocusDoneEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE

~~~asm
0x000F264C: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000F2650: sub       sp, #0x24
0x000F2652: mov       r4, r0
0x000F2654: add       r7, sp, #8
0x000F2656: mov       r0, r2
0x000F2658: mov       fp, r2
0x000F265A: blx       #0xce3b4 ; PLT -> _ZNSt4listIP13SDComMsgParamSaIS1_EE5clearEv [GOT 0x001C6118]
0x000F265E: movw      r3, #0x1301
0x000F2662: cmp       r4, r3
0x000F2664: beq       #0xf2688
0x000F2666: movw      r3, #0x2001
0x000F266A: cmp       r4, r3
0x000F266C: beq       #0xf2688
0x000F266E: mov       r0, r4
0x000F2670: blx       #0xcfc20 ; PLT -> _ZN12SCALARDAEMON9getStringENS_11SD_EVENT_IDE [GOT 0x001C6900]
0x000F2674: ldr       r3, [pc, #0x390]
0x000F2676: movs      r1, #0
0x000F2678: movs      r2, #1
0x000F267A: add       r3, pc
0x000F267C: str       r0, [sp]
0x000F267E: mov.w     r0, #0x154
0x000F2682: bl        #0xee15c
0x000F2686: b         #0xf297c
0x000F2688: blx       #0xd3224
0x000F268C: blx       #0xd107c ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon19getParameterStorageEv [GOT 0x001C6FA0]
0x000F2690: movw      r3, #0x1301
0x000F2694: cmp       r4, r3
0x000F2696: mov       r5, r0
0x000F2698: bne.w     #0xf2824
0x000F269C: mov       r1, r4
0x000F269E: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000F26A2: movw      r1, #0x1302
0x000F26A6: mov       sl, r0
0x000F26A8: mov       r0, r5
0x000F26AA: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000F26AE: movw      r1, #0x1303
0x000F26B2: mov       r8, r0
0x000F26B4: mov       r0, r5
0x000F26B6: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000F26BA: mov       sb, r0
0x000F26BC: cmp.w     sl, #0
0x000F26C0: beq       #0xf26ca
0x000F26C2: cmp.w     r8, #0
0x000F26C6: beq       #0xf26ca
0x000F26C8: cbnz      r0, #0xf26d8
0x000F26CA: ldr       r3, [pc, #0x340]
0x000F26CC: mov.w     r0, #0x154
0x000F26D0: movs      r1, #0
0x000F26D2: movs      r2, #1
0x000F26D4: add       r3, pc
0x000F26D6: b         #0xf286a
0x000F26D8: mov       r0, sl
0x000F26DA: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000F26DE: cmp       r0, #0
0x000F26E0: beq.w     #0xf29c6
0x000F26E4: mov       r0, sb
0x000F26E6: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000F26EA: cmp       r0, #0
0x000F26EC: beq.w     #0xf29c6
0x000F26F0: movs      r0, #0x18
0x000F26F2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F26F6: movs      r2, #0
0x000F26F8: movs      r1, #9
0x000F26FA: mov       r3, r2
0x000F26FC: mov       r5, r0
0x000F26FE: blx       #0xcaedc ; PLT -> _ZN21SDComMsgIntArrayParamC1EtPKii [GOT 0x001C5000]
0x000F2702: mov       r0, sb
0x000F2704: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000F2708: mov       r4, r0
0x000F270A: cbz       r0, #0xf2712
0x000F270C: cmp       r0, #1
0x000F270E: bne       #0xf274c
0x000F2710: b         #0xf2740
0x000F2712: mov       r0, r8
0x000F2714: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000F2718: cbz       r0, #0xf2750
0x000F271A: mov       r0, r8
0x000F271C: mov       r6, r4
0x000F271E: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000F2722: mov       r8, r0
0x000F2724: movs      r3, #1
0x000F2726: lsls      r3, r4
0x000F2728: tst.w     r3, r8
0x000F272C: beq       #0xf2738
0x000F272E: mov       r0, r5
0x000F2730: adds      r1, r4, #1
0x000F2732: blx       #0xcac90 ; PLT -> _ZN21SDComMsgIntArrayParam7addDataEi [GOT 0x001C4F40]
0x000F2736: adds      r6, #1
0x000F2738: adds      r4, #1
0x000F273A: cmp       r4, #0x20
0x000F273C: bne       #0xf2724
0x000F273E: b         #0xf2752
0x000F2740: mov       r0, r5
0x000F2742: movs      r1, #0
0x000F2744: blx       #0xcac90 ; PLT -> _ZN21SDComMsgIntArrayParam7addDataEi [GOT 0x001C4F40]
0x000F2748: mov       r6, r4
0x000F274A: b         #0xf2752
0x000F274C: movs      r6, #0
0x000F274E: b         #0xf2752
0x000F2750: mov       r6, r0
0x000F2752: mov       r0, sl
0x000F2754: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000F2758: cmp       r0, #4
0x000F275A: bhi.w     #0xf2972
0x000F275E: tbh       [pc, r0, lsl #1]
0x000F2762: movs      r3, r4
0x000F2764: movs      r5, r0
0x000F2766: movs      r7, r5
0x000F2768: lsls      r0, r1, #4
0x000F276A: movs      r7, r1
0x000F276C: movs      r0, #0x10
0x000F276E: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F2772: movs      r1, #0x12
0x000F2774: movs      r2, #0
0x000F2776: mov       r4, r0
0x000F2778: mov       r8, r0
0x000F277A: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F277E: b         #0xf27a2
0x000F2780: movs      r0, #0x10
0x000F2782: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F2786: movs      r1, #0x12
0x000F2788: movs      r2, #0
0x000F278A: mov       r4, r0
0x000F278C: mov       r8, r0
0x000F278E: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F2792: mov       r0, sb
0x000F2794: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000F2798: cmp       r0, #2
0x000F279A: beq       #0xf27a2
0x000F279C: cmp       r6, #0
0x000F279E: beq.w     #0xf29fc
0x000F27A2: mov       r0, r4
0x000F27A4: movs      r1, #1
0x000F27A6: b         #0xf27d6
0x000F27A8: movs      r0, #0x10
0x000F27AA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F27AE: movs      r1, #0x12
0x000F27B0: movs      r2, #0
0x000F27B2: mov       r4, r0
0x000F27B4: mov       r8, r0
0x000F27B6: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F27BA: mov       r0, r4
0x000F27BC: movs      r1, #0
0x000F27BE: b         #0xf27d6
0x000F27C0: movs      r0, #0x10
0x000F27C2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F27C6: movs      r1, #0x12
0x000F27C8: movs      r2, #0
0x000F27CA: mov       r4, r0
0x000F27CC: mov       r8, r0
0x000F27CE: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F27D2: mov       r0, r4
0x000F27D4: movs      r1, #2
0x000F27D6: blx       #0xcf32c ; PLT -> _ZN16SDComMsgIntParam7setDataEi [GOT 0x001C6618]
0x000F27DA: movs      r4, #1
0x000F27DC: cmp.w     r8, #0
0x000F27E0: beq.w     #0xf2972
0x000F27E4: movs      r0, #0x10
0x000F27E6: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F27EA: movs      r1, #0x22
0x000F27EC: movs      r2, #0
0x000F27EE: mov       sb, r0
0x000F27F0: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F27F4: mov       r1, r6
0x000F27F6: mov       r0, sb
0x000F27F8: blx       #0xcf32c ; PLT -> _ZN16SDComMsgIntParam7setDataEi [GOT 0x001C6618]
0x000F27FC: add.w     r1, r7, #0x18
0x000F2800: mov       r0, fp
0x000F2802: str       r8, [r1, #-0x4]!
0x000F2806: blx       #0xd2c2c
0x000F280A: add.w     r1, r7, #0x18
0x000F280E: mov       r0, fp
0x000F2810: str       sb, [r1, #-0x8]!
0x000F2814: blx       #0xd2c2c
0x000F2818: add.w     r1, r7, #0x18
0x000F281C: mov       r0, fp
0x000F281E: str       r5, [r1, #-0xc]!
0x000F2822: b         #0xf29c0
0x000F2824: movw      r3, #0x2001
0x000F2828: cmp       r4, r3
0x000F282A: bne.w     #0xf297c
0x000F282E: movw      r1, #0x1e01
0x000F2832: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000F2836: movw      r1, #0x1e02
0x000F283A: mov       sl, r0
0x000F283C: mov       r0, r5
0x000F283E: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000F2842: movw      r1, #0x1e03
0x000F2846: mov       r8, r0
0x000F2848: mov       r0, r5
0x000F284A: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000F284E: mov       sb, r0
0x000F2850: cmp.w     sl, #0
0x000F2854: beq       #0xf285e
0x000F2856: cmp.w     r8, #0
0x000F285A: beq       #0xf285e
0x000F285C: cbnz      r0, #0xf2870
0x000F285E: ldr       r3, [pc, #0x1b0]
0x000F2860: mov.w     r0, #0x154
0x000F2864: movs      r1, #0
0x000F2866: movs      r2, #1
0x000F2868: add       r3, pc
0x000F286A: bl        #0xee15c
0x000F286E: b         #0xf297c
0x000F2870: mov       r0, sl
0x000F2872: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000F2876: cmp       r0, #0
0x000F2878: beq.w     #0xf29c6
0x000F287C: mov       r0, sb
0x000F287E: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000F2882: cmp       r0, #0
0x000F2884: beq.w     #0xf29c6
0x000F2888: movs      r0, #0x18
0x000F288A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F288E: movs      r2, #0
0x000F2890: movs      r1, #9
0x000F2892: mov       r3, r2
0x000F2894: mov       r5, r0
0x000F2896: blx       #0xcaedc ; PLT -> _ZN21SDComMsgIntArrayParamC1EtPKii [GOT 0x001C5000]
0x000F289A: mov       r0, sb
0x000F289C: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000F28A0: mov       r4, r0
0x000F28A2: cbz       r0, #0xf28aa
0x000F28A4: cmp       r0, #1
0x000F28A6: bne       #0xf28e4
0x000F28A8: b         #0xf28d8
0x000F28AA: mov       r0, r8
0x000F28AC: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000F28B0: cbz       r0, #0xf28e8
0x000F28B2: mov       r0, r8
0x000F28B4: mov       r6, r4
0x000F28B6: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000F28BA: mov       r8, r0
0x000F28BC: movs      r3, #1
0x000F28BE: lsls      r3, r4
0x000F28C0: tst.w     r3, r8
0x000F28C4: beq       #0xf28d0
0x000F28C6: mov       r0, r5
0x000F28C8: adds      r1, r4, #1
0x000F28CA: blx       #0xcac90 ; PLT -> _ZN21SDComMsgIntArrayParam7addDataEi [GOT 0x001C4F40]
0x000F28CE: adds      r6, #1
0x000F28D0: adds      r4, #1
0x000F28D2: cmp       r4, #0x20
0x000F28D4: bne       #0xf28bc
0x000F28D6: b         #0xf28ea
0x000F28D8: mov       r0, r5
0x000F28DA: movs      r1, #0
0x000F28DC: blx       #0xcac90 ; PLT -> _ZN21SDComMsgIntArrayParam7addDataEi [GOT 0x001C4F40]
0x000F28E0: mov       r6, r4
0x000F28E2: b         #0xf28ea
0x000F28E4: movs      r6, #0
0x000F28E6: b         #0xf28ea
0x000F28E8: mov       r6, r0
0x000F28EA: mov       r0, sl
0x000F28EC: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000F28F0: cmp       r0, #4
0x000F28F2: bhi       #0xf2972
0x000F28F4: tbb       [pc, r0]
0x000F28F8: lsls      r0, r4, #0xc
0x000F28FA: subs      r5, #0x2c
0x000F28FC: movs      r5, r1
0x000F28FE: movs      r0, #0x10
0x000F2900: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F2904: movs      r1, #0x12
0x000F2906: movs      r2, #0
0x000F2908: mov       r4, r0
0x000F290A: mov       r8, r0
0x000F290C: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F2910: b         #0xf2932
0x000F2912: movs      r0, #0x10
0x000F2914: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F2918: movs      r1, #0x12
0x000F291A: movs      r2, #0
0x000F291C: mov       r4, r0
0x000F291E: mov       r8, r0
0x000F2920: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F2924: mov       r0, sb
0x000F2926: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000F292A: cmp       r0, #2
0x000F292C: beq       #0xf2932
0x000F292E: cmp       r6, #0
0x000F2930: beq       #0xf2a02
0x000F2932: mov       r0, r4
0x000F2934: movs      r1, #1
0x000F2936: b         #0xf2966
0x000F2938: movs      r0, #0x10
0x000F293A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F293E: movs      r1, #0x12
0x000F2940: movs      r2, #0
0x000F2942: mov       r4, r0
0x000F2944: mov       r8, r0
0x000F2946: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F294A: mov       r0, r4
0x000F294C: movs      r1, #0
0x000F294E: b         #0xf2966
0x000F2950: movs      r0, #0x10
0x000F2952: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F2956: movs      r1, #0x12
0x000F2958: movs      r2, #0
0x000F295A: mov       r4, r0
0x000F295C: mov       r8, r0
0x000F295E: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F2962: mov       r0, r4
0x000F2964: movs      r1, #2
0x000F2966: blx       #0xcf32c ; PLT -> _ZN16SDComMsgIntParam7setDataEi [GOT 0x001C6618]
0x000F296A: movs      r4, #1
0x000F296C: cmp.w     r8, #0
0x000F2970: bne       #0xf2980
0x000F2972: cbz       r5, #0xf29ca
0x000F2974: ldr       r3, [r5]
0x000F2976: mov       r0, r5
0x000F2978: ldr       r3, [r3, #4]
0x000F297A: blx       r3
0x000F297C: movs      r4, #0
0x000F297E: b         #0xf29cc
0x000F2980: movs      r0, #0x10
0x000F2982: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F2986: movs      r1, #0x22
0x000F2988: movs      r2, #0
0x000F298A: mov       sb, r0
0x000F298C: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F2990: mov       r1, r6
0x000F2992: mov       r0, sb
0x000F2994: blx       #0xcf32c ; PLT -> _ZN16SDComMsgIntParam7setDataEi [GOT 0x001C6618]
0x000F2998: add.w     r1, r7, #0x18
0x000F299C: mov       r0, fp
0x000F299E: str       r8, [r1, #-0x10]!
0x000F29A2: blx       #0xd2c2c
0x000F29A6: add.w     r1, r7, #0x18
0x000F29AA: mov       r0, fp
0x000F29AC: str       sb, [r1, #-0x14]!
0x000F29B0: blx       #0xd2c2c
0x000F29B4: add.w     r1, r7, #0x18
0x000F29B8: mov       r0, fp
0x000F29BA: str       r5, [r1, #-0x18]!
0x000F29BE: mov       r1, r7
0x000F29C0: blx       #0xd2c2c
0x000F29C4: b         #0xf29cc
0x000F29C6: mov       r4, r0
0x000F29C8: b         #0xf29cc
0x000F29CA: mov       r4, r5
0x000F29CC: mov       r0, r4
0x000F29CE: add.w     r7, r7, #0x1c
0x000F29D2: mov       sp, r7
0x000F29D4: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000F29D8: b         #0xf29ec
0x000F29DA: mov       r0, r4
0x000F29DC: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000F29E0: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000F29E4: b         #0xf29da
0x000F29E6: b         #0xf29da
0x000F29E8: b         #0xf29da
0x000F29EA: b         #0xf29f8
0x000F29EC: mov       r0, r5
0x000F29EE: b         #0xf29dc
0x000F29F0: b         #0xf29da
0x000F29F2: b         #0xf29da
0x000F29F4: b         #0xf29da
0x000F29F6: b         #0xf29da
0x000F29F8: mov       r0, sb
0x000F29FA: b         #0xf29dc
0x000F29FC: mov       r0, r4
0x000F29FE: movs      r1, #4
0x000F2A00: b         #0xf27d6
0x000F2A02: mov       r0, r4
0x000F2A04: movs      r1, #4
0x000F2A06: b         #0xf2966
0x000F2A08: ldm       r6, {r0, r1, r2, r6, r7}
0x000F2A0A: movs      r6, r0
0x000F2A0C: ldm       r6!, {r0, r4, r5, r7}
0x000F2A0E: movs      r6, r0
0x000F2A10: ldm       r5!, {r0, r2, r3, r4}
0x000F2A12: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON23CameraEventFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE

~~~asm
0x000F3B10: push      {r4, r5, r6, r7, lr}
0x000F3B12: sub       sp, #0x14
0x000F3B14: mov       r4, r0
0x000F3B16: mov       r0, r1
0x000F3B18: add       r7, sp, #8
0x000F3B1A: mov       r6, r1
0x000F3B1C: blx       #0xce3b4 ; PLT -> _ZNSt4listIP13SDComMsgParamSaIS1_EE5clearEv [GOT 0x001C6118]
0x000F3B20: cbnz      r4, #0xf3b34
0x000F3B22: ldr       r3, [pc, #0x110]
0x000F3B24: mov.w     r0, #0x154
0x000F3B28: mov       r1, r4
0x000F3B2A: movs      r2, #1
0x000F3B2C: add       r3, pc
0x000F3B2E: bl        #0xee15c
0x000F3B32: b         #0xf3c18
0x000F3B34: mov       r0, r4
0x000F3B36: blx       #0xc9fd0 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry14getParameterIdEv [GOT 0x001C4B20]
0x000F3B3A: movw      r2, #0x1301
0x000F3B3E: cmp       r0, r2
0x000F3B40: beq       #0xf3b4c
0x000F3B42: movw      r2, #0x1e01
0x000F3B46: cmp       r0, r2
0x000F3B48: bne       #0xf3c00
0x000F3B4A: b         #0xf3ba4
0x000F3B4C: mov       r0, r4
0x000F3B4E: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000F3B52: cmp       r0, #4
0x000F3B54: bhi       #0xf3c16
0x000F3B56: tbb       [pc, r0]
0x000F3B5A: lsls      r7, r1, #0xc
0x000F3B5C: ldrsh     r7, [r1, r0]
0x000F3B5E: movs      r3, r0
0x000F3B60: movs      r0, #0x10
0x000F3B62: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F3B66: movs      r1, #1
0x000F3B68: movs      r2, #0
0x000F3B6A: mov       r4, r0
0x000F3B6C: mov       r5, r0
0x000F3B6E: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F3B72: mov       r0, r4
0x000F3B74: movs      r1, #0
0x000F3B76: b         #0xf3b8e
0x000F3B78: movs      r0, #0x10
0x000F3B7A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F3B7E: movs      r1, #1
0x000F3B80: movs      r2, #0
0x000F3B82: mov       r4, r0
0x000F3B84: mov       r5, r0
0x000F3B86: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F3B8A: mov       r0, r4
0x000F3B8C: movs      r1, #1
0x000F3B8E: blx       #0xcf32c ; PLT -> _ZN16SDComMsgIntParam7setDataEi [GOT 0x001C6618]
0x000F3B92: movs      r4, #1
0x000F3B94: cmp       r5, #0
0x000F3B96: beq       #0xf3c18
0x000F3B98: add.w     r1, r7, #8
0x000F3B9C: mov       r0, r6
0x000F3B9E: str       r5, [r1, #-0x4]!
0x000F3BA2: b         #0xf3bfa
0x000F3BA4: mov       r0, r4
0x000F3BA6: blx       #0xcb548 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry3getEv [GOT 0x001C5218]
0x000F3BAA: cmp       r0, #4
0x000F3BAC: bhi       #0xf3c16
0x000F3BAE: tbb       [pc, r0]
0x000F3BB2: lsls      r7, r1, #0xc
0x000F3BB4: adds      r2, #0xf
0x000F3BB6: movs      r3, r0
0x000F3BB8: movs      r0, #0x10
0x000F3BBA: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F3BBE: movs      r1, #1
0x000F3BC0: movs      r2, #0
0x000F3BC2: mov       r4, r0
0x000F3BC4: mov       r5, r0
0x000F3BC6: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F3BCA: mov       r0, r4
0x000F3BCC: movs      r1, #0
0x000F3BCE: b         #0xf3be6
0x000F3BD0: movs      r0, #0x10
0x000F3BD2: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000F3BD6: movs      r1, #1
0x000F3BD8: movs      r2, #0
0x000F3BDA: mov       r4, r0
0x000F3BDC: mov       r5, r0
0x000F3BDE: blx       #0xd08f0 ; PLT -> _ZN16SDComMsgIntParamC1Eti [GOT 0x001C6D28]
0x000F3BE2: mov       r0, r4
0x000F3BE4: movs      r1, #1
0x000F3BE6: blx       #0xcf32c ; PLT -> _ZN16SDComMsgIntParam7setDataEi [GOT 0x001C6618]
0x000F3BEA: movs      r4, #1
0x000F3BEC: cbz       r5, #0xf3c18
0x000F3BEE: add.w     r1, r7, #8
0x000F3BF2: mov       r0, r6
0x000F3BF4: str       r5, [r1, #-0x8]!
0x000F3BF8: mov       r1, r7
0x000F3BFA: blx       #0xd2c2c
0x000F3BFE: b         #0xf3c18
0x000F3C00: blx       #0xcbe14 ; PLT -> _ZN12SCALARDAEMON9getStringENS_12PARAMETER_IDE [GOT 0x001C54EC]
0x000F3C04: ldr       r3, [pc, #0x30]
0x000F3C06: movs      r1, #0
0x000F3C08: movs      r2, #1
0x000F3C0A: add       r3, pc
0x000F3C0C: str       r0, [sp]
0x000F3C0E: mov.w     r0, #0x154
0x000F3C12: bl        #0xee15c
0x000F3C16: movs      r4, #0
0x000F3C18: mov       r0, r4
0x000F3C1A: add.w     r7, r7, #0xc
0x000F3C1E: mov       sp, r7
0x000F3C20: pop       {r4, r5, r6, r7, pc}
0x000F3C22: b         #0xf3c24
0x000F3C24: mov       r0, r4
0x000F3C26: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000F3C2A: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000F3C2E: b         #0xf3c24
0x000F3C30: b         #0xf3c24
0x000F3C32: nop       
0x000F3C34: stm       r4!, {r1, r3}
0x000F3C36: movs      r6, r0
0x000F3C38: push      {r1, r3, r7}
0x000F3C3A: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorD1Ev

~~~asm
0x000FE8D4: push      {r3, r4, r7, lr}
0x000FE8D6: mov       r4, r0
0x000FE8D8: ldr       r3, [pc, #0x14]
0x000FE8DA: add       r7, sp, #0
0x000FE8DC: ldr       r2, [pc, #0x14]
0x000FE8DE: add       r3, pc
0x000FE8E0: ldr       r3, [r3, r2]
0x000FE8E2: adds      r3, #8
0x000FE8E4: str       r3, [r0]
0x000FE8E6: blx       #0xd09fc ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase13SyncProcessorD2Ev [GOT 0x001C6D80]
0x000FE8EA: mov       r0, r4
0x000FE8EC: pop       {r3, r4, r7, pc}
0x000FE8EE: nop       
0x000FE8F0: ldrsh     r2, [r3, r3]
0x000FE8F2: movs      r4, r1
0x000FE8F4: subs      r2, #0x64
0x000FE8F6: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorD2Ev

~~~asm
0x000FE8D4: push      {r3, r4, r7, lr}
0x000FE8D6: mov       r4, r0
0x000FE8D8: ldr       r3, [pc, #0x14]
0x000FE8DA: add       r7, sp, #0
0x000FE8DC: ldr       r2, [pc, #0x14]
0x000FE8DE: add       r3, pc
0x000FE8E0: ldr       r3, [r3, r2]
0x000FE8E2: adds      r3, #8
0x000FE8E4: str       r3, [r0]
0x000FE8E6: blx       #0xd09fc ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase13SyncProcessorD2Ev [GOT 0x001C6D80]
0x000FE8EA: mov       r0, r4
0x000FE8EC: pop       {r3, r4, r7, pc}
0x000FE8EE: nop       
0x000FE8F0: ldrsh     r2, [r3, r3]
0x000FE8F2: movs      r4, r1
0x000FE8F4: subs      r2, #0x64
0x000FE8F6: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorD0Ev

~~~asm
0x000FE8F8: push      {r3, r4, r7, lr}
0x000FE8FA: mov       r4, r0
0x000FE8FC: add       r7, sp, #0
0x000FE8FE: blx       #0xd1f40 ; PLT -> _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorD1Ev [GOT 0x001C7468]
0x000FE902: mov       r0, r4
0x000FE904: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000FE908: mov       r0, r4
0x000FE90A: pop       {r3, r4, r7, pc}
~~~

### Disassembly: _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusD1Ev

~~~asm
0x000FE90C: push      {r3, r4, r7, lr}
0x000FE90E: mov       r4, r0
0x000FE910: ldr       r3, [pc, #0x28]
0x000FE912: add       r7, sp, #0
0x000FE914: ldr       r2, [pc, #0x28]
0x000FE916: add       r3, pc
0x000FE918: ldr       r3, [r3, r2]
0x000FE91A: adds      r3, #8
0x000FE91C: str       r3, [r0]
0x000FE91E: ldr       r0, [r0, #4]
0x000FE920: cbz       r0, #0xfe928
0x000FE922: ldr       r3, [r0]
0x000FE924: ldr       r3, [r3, #4]
0x000FE926: blx       r3
0x000FE928: mov       r0, r4
0x000FE92A: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x000FE92E: mov       r0, r4
0x000FE930: pop       {r3, r4, r7, pc}
0x000FE932: mov       r0, r4
0x000FE934: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x000FE938: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000FE93C: ldrsh     r2, [r4, r2]
0x000FE93E: movs      r4, r1
0x000FE940: subs      r0, #0x68
0x000FE942: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusD2Ev

~~~asm
0x000FE90C: push      {r3, r4, r7, lr}
0x000FE90E: mov       r4, r0
0x000FE910: ldr       r3, [pc, #0x28]
0x000FE912: add       r7, sp, #0
0x000FE914: ldr       r2, [pc, #0x28]
0x000FE916: add       r3, pc
0x000FE918: ldr       r3, [r3, r2]
0x000FE91A: adds      r3, #8
0x000FE91C: str       r3, [r0]
0x000FE91E: ldr       r0, [r0, #4]
0x000FE920: cbz       r0, #0xfe928
0x000FE922: ldr       r3, [r0]
0x000FE924: ldr       r3, [r3, #4]
0x000FE926: blx       r3
0x000FE928: mov       r0, r4
0x000FE92A: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x000FE92E: mov       r0, r4
0x000FE930: pop       {r3, r4, r7, pc}
0x000FE932: mov       r0, r4
0x000FE934: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x000FE938: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000FE93C: ldrsh     r2, [r4, r2]
0x000FE93E: movs      r4, r1
0x000FE940: subs      r0, #0x68
0x000FE942: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusD0Ev

~~~asm
0x000FE944: push      {r3, r4, r7, lr}
0x000FE946: mov       r4, r0
0x000FE948: add       r7, sp, #0
0x000FE94A: blx       #0xc9b9c ; PLT -> _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusD1Ev [GOT 0x001C49C0]
0x000FE94E: mov       r0, r4
0x000FE950: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000FE954: mov       r0, r4
0x000FE956: pop       {r3, r4, r7, pc}
~~~

### Disassembly: _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessor19extractSDComMessageEP8SDComMsg

~~~asm
0x000FEA14: ldr       r3, [pc, #0xa4]
0x000FEA16: movs      r2, #4
0x000FEA18: push.w    {r4, r5, r6, r7, r8, lr}
0x000FEA1C: mov       r5, r0
0x000FEA1E: sub       sp, #8
0x000FEA20: mov.w     r0, #0x154
0x000FEA24: add       r3, pc
0x000FEA26: add       r7, sp, #8
0x000FEA28: mov       r6, r1
0x000FEA2A: movs      r1, #0
0x000FEA2C: bl        #0xfe958
0x000FEA30: ldr       r0, [r5, #4]
0x000FEA32: blx       #0xca2ac ; PLT -> _ZNK12SCALARDAEMON20CommandProcessorBase6getJobEv [GOT 0x001C4C10]
0x000FEA36: mov       r1, r0
0x000FEA38: cbnz      r0, #0xfea4c
0x000FEA3A: ldr       r3, [pc, #0x84]
0x000FEA3C: mov.w     r0, #0x154
0x000FEA40: movs      r2, #1
0x000FEA42: add       r3, pc
0x000FEA44: bl        #0xfe958
0x000FEA48: movs      r0, #1
0x000FEA4A: b         #0xfeab6
0x000FEA4C: mov       r0, r6
0x000FEA4E: movs      r1, #1
0x000FEA50: blx       #0xc9898 ; PLT -> _ZN12SDComMsgUtil13getFirstParamEP8SDComMsgb [GOT 0x001C48C4]
0x000FEA54: movs      r4, #0
0x000FEA56: mov       r8, r0
0x000FEA58: b         #0xfeaaa
0x000FEA5A: mov       r0, r8
0x000FEA5C: blx       #0xcd16c
0x000FEA60: cmp       r0, #0x42
0x000FEA62: bne       #0xfea8e
0x000FEA64: ldr.w     r3, [r8]
0x000FEA68: mov       r0, r8
0x000FEA6A: ldr       r3, [r3, #0x10]
0x000FEA6C: blx       r3
0x000FEA6E: cmp       r0, #1
0x000FEA70: bne       #0xfea7c
0x000FEA72: mov       r0, r8
0x000FEA74: blx       #0xce610 ; PLT -> _ZNK16SDComMsgIntParam7getDataEv [GOT 0x001C61DC]
0x000FEA78: mov       r4, r0
0x000FEA7A: b         #0xfeaa0
0x000FEA7C: ldr       r3, [pc, #0x44]
0x000FEA7E: mov.w     r0, #0x154
0x000FEA82: movs      r1, #0
0x000FEA84: movs      r2, #3
0x000FEA86: add       r3, pc
0x000FEA88: bl        #0xfe958
0x000FEA8C: b         #0xfeaa0
0x000FEA8E: ldr       r3, [pc, #0x38]
0x000FEA90: movs      r1, #0
0x000FEA92: str       r0, [sp]
0x000FEA94: movs      r2, #3
0x000FEA96: mov.w     r0, #0x154
0x000FEA9A: add       r3, pc
0x000FEA9C: bl        #0xfe958
0x000FEAA0: mov       r0, r6
0x000FEAA2: movs      r1, #1
0x000FEAA4: blx       #0xc9bb8 ; PLT -> _ZN12SDComMsgUtil12getNextParamEP8SDComMsgb [GOT 0x001C49C8]
0x000FEAA8: mov       r8, r0
0x000FEAAA: cmp.w     r8, #0
0x000FEAAE: bne       #0xfea5a
0x000FEAB0: ldr       r3, [r5, #4]
0x000FEAB2: mov       r0, r8
0x000FEAB4: str       r4, [r3, #0x34]
0x000FEAB6: mov       sp, r7
0x000FEAB8: pop.w     {r4, r5, r6, r7, r8, pc}
0x000FEABC: strh      r4, [r7, #0x3a]
0x000FEABE: movs      r6, r0
0x000FEAC0: strh      r5, [r4, #0x3c]
0x000FEAC2: movs      r6, r0
0x000FEAC4: strh      r6, [r5, #0x3c]
0x000FEAC6: movs      r6, r0
0x000FEAC8: strh      r5, [r5, #0x3e]
0x000FEACA: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorC1EPS0_

~~~asm
0x000FEACC: push      {r4, r5, r7, lr}
0x000FEACE: add       r7, sp, #0
0x000FEAD0: ldr       r4, [pc, #0x14]
0x000FEAD2: mov       r5, r0
0x000FEAD4: blx       #0xce7a0 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase13SyncProcessorC2EPS0_ [GOT 0x001C625C]
0x000FEAD8: ldr       r3, [pc, #0x10]
0x000FEADA: add       r4, pc
0x000FEADC: mov       r0, r5
0x000FEADE: ldr       r3, [r4, r3]
0x000FEAE0: adds      r3, #8
0x000FEAE2: str       r3, [r5]
0x000FEAE4: pop       {r4, r5, r7, pc}
0x000FEAE6: nop       
0x000FEAE8: ldrb      r6, [r3, r3]
0x000FEAEA: movs      r4, r1
0x000FEAEC: subs      r2, #0x64
0x000FEAEE: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorC2EPS0_

~~~asm
0x000FEACC: push      {r4, r5, r7, lr}
0x000FEACE: add       r7, sp, #0
0x000FEAD0: ldr       r4, [pc, #0x14]
0x000FEAD2: mov       r5, r0
0x000FEAD4: blx       #0xce7a0 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase13SyncProcessorC2EPS0_ [GOT 0x001C625C]
0x000FEAD8: ldr       r3, [pc, #0x10]
0x000FEADA: add       r4, pc
0x000FEADC: mov       r0, r5
0x000FEADE: ldr       r3, [r4, r3]
0x000FEAE0: adds      r3, #8
0x000FEAE2: str       r3, [r5]
0x000FEAE4: pop       {r4, r5, r7, pc}
0x000FEAE6: nop       
0x000FEAE8: ldrb      r6, [r3, r3]
0x000FEAEA: movs      r4, r1
0x000FEAEC: subs      r2, #0x64
0x000FEAEE: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusC1Ev

~~~asm
0x000FEAF0: push      {r4, r5, r7, lr}
0x000FEAF2: add       r7, sp, #0
0x000FEAF4: ldr       r5, [pc, #0x34]
0x000FEAF6: mov       r4, r0
0x000FEAF8: blx       #0xd17e0 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseC2Ev [GOT 0x001C7200]
0x000FEAFC: ldr       r3, [pc, #0x30]
0x000FEAFE: add       r5, pc
0x000FEB00: movs      r0, #0xc
0x000FEB02: ldr       r3, [r5, r3]
0x000FEB04: adds      r3, #8
0x000FEB06: str       r3, [r4]
0x000FEB08: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000FEB0C: mov       r1, r4
0x000FEB0E: mov       r5, r0
0x000FEB10: blx       #0xc9e84 ; PLT -> _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorC1EPS0_ [GOT 0x001C4AB4]
0x000FEB14: str       r5, [r4, #4]
0x000FEB16: mov       r0, r4
0x000FEB18: pop       {r4, r5, r7, pc}
0x000FEB1A: mov       r0, r5
0x000FEB1C: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000FEB20: b         #0xfeb22
0x000FEB22: mov       r0, r4
0x000FEB24: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x000FEB28: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000FEB2C: ldrb      r2, [r7, r2]
0x000FEB2E: movs      r4, r1
0x000FEB30: subs      r0, #0x68
0x000FEB32: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusC2Ev

~~~asm
0x000FEAF0: push      {r4, r5, r7, lr}
0x000FEAF2: add       r7, sp, #0
0x000FEAF4: ldr       r5, [pc, #0x34]
0x000FEAF6: mov       r4, r0
0x000FEAF8: blx       #0xd17e0 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseC2Ev [GOT 0x001C7200]
0x000FEAFC: ldr       r3, [pc, #0x30]
0x000FEAFE: add       r5, pc
0x000FEB00: movs      r0, #0xc
0x000FEB02: ldr       r3, [r5, r3]
0x000FEB04: adds      r3, #8
0x000FEB06: str       r3, [r4]
0x000FEB08: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000FEB0C: mov       r1, r4
0x000FEB0E: mov       r5, r0
0x000FEB10: blx       #0xc9e84 ; PLT -> _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorC1EPS0_ [GOT 0x001C4AB4]
0x000FEB14: str       r5, [r4, #4]
0x000FEB16: mov       r0, r4
0x000FEB18: pop       {r4, r5, r7, pc}
0x000FEB1A: mov       r0, r5
0x000FEB1C: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000FEB20: b         #0xfeb22
0x000FEB22: mov       r0, r4
0x000FEB24: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x000FEB28: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000FEB2C: ldrb      r2, [r7, r2]
0x000FEB2E: movs      r4, r1
0x000FEB30: subs      r0, #0x68
0x000FEB32: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessor7executeEv

~~~asm
0x000FEB34: ldr       r3, [pc, #0x274]
0x000FEB36: movs      r1, #0
0x000FEB38: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x000FEB3C: mov       r5, r0
0x000FEB3E: sub       sp, #0xc
0x000FEB40: mov.w     r0, #0x154
0x000FEB44: movs      r2, #4
0x000FEB46: add       r7, sp, #8
0x000FEB48: add       r3, pc
0x000FEB4A: bl        #0xfe958
0x000FEB4E: ldr       r0, [r5, #4]
0x000FEB50: blx       #0xca2ac ; PLT -> _ZNK12SCALARDAEMON20CommandProcessorBase6getJobEv [GOT 0x001C4C10]
0x000FEB54: mov       r6, r0
0x000FEB56: cbnz      r0, #0xfeb7a
0x000FEB58: ldr       r3, [pc, #0x254]
0x000FEB5A: mov       r1, r6
0x000FEB5C: mov.w     r0, #0x154
0x000FEB60: movs      r2, #1
0x000FEB62: add       r3, pc
0x000FEB64: bl        #0xfe958
0x000FEB68: ldr       r0, [r5, #4]
0x000FEB6A: movs      r1, #1
0x000FEB6C: add.w     r7, r7, #4
0x000FEB70: mov       sp, r7
0x000FEB72: pop.w     {r4, r5, r6, r7, r8, sb, lr}
0x000FEB76: b.w       #0xcbb00
0x000FEB7A: ldr       r0, [r5, #8]
0x000FEB7C: movw      r1, #0x3001
0x000FEB80: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000FEB84: mov       r4, r0
0x000FEB86: cbz       r0, #0xfeb92
0x000FEB88: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000FEB8C: cmp       r0, #0
0x000FEB8E: bne.w     #0xfed5c
0x000FEB92: ldr       r3, [pc, #0x220]
0x000FEB94: mov.w     r0, #0x154
0x000FEB98: movs      r1, #0
0x000FEB9A: movs      r2, #1
0x000FEB9C: add       r3, pc
0x000FEB9E: b         #0xfec04
0x000FEBA0: cmp       r0, #2
0x000FEBA2: beq.w     #0xfed68
0x000FEBA6: ldr       r3, [pc, #0x210]
0x000FEBA8: mov.w     r0, #0x154
0x000FEBAC: movs      r1, #0
0x000FEBAE: movs      r2, #1
0x000FEBB0: add       r3, pc
0x000FEBB2: b         #0xfebd6
0x000FEBB4: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000FEBB8: cmp       r0, #0
0x000FEBBA: bne.w     #0xfed7c
0x000FEBBE: ldr       r3, [pc, #0x1fc]
0x000FEBC0: mov.w     r0, #0x154
0x000FEBC4: movs      r1, #0
0x000FEBC6: movs      r2, #1
0x000FEBC8: add       r3, pc
0x000FEBCA: b         #0xfec04
0x000FEBCC: ldr       r3, [pc, #0x1f0]
0x000FEBCE: mov.w     r0, #0x154
0x000FEBD2: movs      r2, #1
0x000FEBD4: add       r3, pc
0x000FEBD6: bl        #0xfe958
0x000FEBDA: ldr       r0, [r5, #4]
0x000FEBDC: movs      r1, #5
0x000FEBDE: b         #0xfed46
0x000FEBE0: ldr       r0, [r5, #8]
0x000FEBE2: movw      r1, #0x3015
0x000FEBE6: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000FEBEA: mov       r4, r0
0x000FEBEC: cbz       r0, #0xfebf8
0x000FEBEE: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000FEBF2: cmp       r0, #0
0x000FEBF4: bne.w     #0xfed8c
0x000FEBF8: ldr       r3, [pc, #0x1c8]
0x000FEBFA: mov.w     r0, #0x154
0x000FEBFE: movs      r1, #0
0x000FEC00: movs      r2, #1
0x000FEC02: add       r3, pc
0x000FEC04: bl        #0xfe958
0x000FEC08: ldr       r0, [r5, #4]
0x000FEC0A: movs      r1, #1
0x000FEC0C: b         #0xfed46
0x000FEC0E: mov       r0, r4
0x000FEC10: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000FEC14: cbnz      r0, #0xfec36
0x000FEC16: blx       #0xceeec ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCamera18focusStartForStillEv [GOT 0x001C64B8]
0x000FEC1A: mov       r4, r0
0x000FEC1C: cmp       r0, #0
0x000FEC1E: beq.w     #0xfed42
0x000FEC22: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000FEC26: ldr       r3, [pc, #0x1a0]
0x000FEC28: movs      r1, #0
0x000FEC2A: movs      r2, #1
0x000FEC2C: add       r3, pc
0x000FEC2E: str       r0, [sp]
0x000FEC30: mov.w     r0, #0x154
0x000FEC34: b         #0xfec92
0x000FEC36: cmp       r0, #1
0x000FEC38: bne       #0xfec58
0x000FEC3A: blx       #0xca5ec ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCamera18focusStartForMovieEv [GOT 0x001C4D1C]
0x000FEC3E: mov       r4, r0
0x000FEC40: cmp       r0, #0
0x000FEC42: beq       #0xfed42
0x000FEC44: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000FEC48: ldr       r3, [pc, #0x180]
0x000FEC4A: movs      r1, #0
0x000FEC4C: movs      r2, #1
0x000FEC4E: add       r3, pc
0x000FEC50: str       r0, [sp]
0x000FEC52: mov.w     r0, #0x154
0x000FEC56: b         #0xfec92
0x000FEC58: ldr       r3, [pc, #0x174]
0x000FEC5A: movs      r1, #0
0x000FEC5C: str       r0, [sp]
0x000FEC5E: movs      r2, #1
0x000FEC60: mov.w     r0, #0x154
0x000FEC64: add       r3, pc
0x000FEC66: b         #0xfed28
0x000FEC68: mov       r0, r4
0x000FEC6A: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000FEC6E: mov       sb, r0
0x000FEC70: cbnz      r0, #0xfec98
0x000FEC72: mov       r0, r8
0x000FEC74: mov       r1, r8
0x000FEC76: blx       #0xcbd1c ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForStillEii [GOT 0x001C549C]
0x000FEC7A: mov       r4, r0
0x000FEC7C: cmp       r0, #0
0x000FEC7E: beq       #0xfed42
0x000FEC80: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000FEC84: ldr       r3, [pc, #0x14c]
0x000FEC86: mov       r1, sb
0x000FEC88: mov       r2, r8
0x000FEC8A: add       r3, pc
0x000FEC8C: str       r0, [sp]
0x000FEC8E: mov.w     r0, #0x154
0x000FEC92: bl        #0xfe958
0x000FEC96: b         #0xfed42
0x000FEC98: cmp       r0, #1
0x000FEC9A: bne       #0xfecbc
0x000FEC9C: mov       r1, r0
0x000FEC9E: blx       #0xc96b4 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForMovieEii [GOT 0x001C482C]
0x000FECA2: mov       r4, r0
0x000FECA4: cmp       r0, #0
0x000FECA6: beq       #0xfed42
0x000FECA8: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000FECAC: ldr       r3, [pc, #0x128]
0x000FECAE: movs      r1, #0
0x000FECB0: mov       r2, sb
0x000FECB2: add       r3, pc
0x000FECB4: str       r0, [sp]
0x000FECB6: mov.w     r0, #0x154
0x000FECBA: b         #0xfec92
0x000FECBC: ldr       r3, [pc, #0x11c]
0x000FECBE: movs      r1, #0
0x000FECC0: str       r0, [sp]
0x000FECC2: mov       r2, r8
0x000FECC4: mov.w     r0, #0x154
0x000FECC8: add       r3, pc
0x000FECCA: b         #0xfed28
0x000FECCC: mov       r0, r4
0x000FECCE: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000FECD2: mov       r8, r0
0x000FECD4: cbnz      r0, #0xfecf6
0x000FECD6: movs      r0, #3
0x000FECD8: movs      r1, #1
0x000FECDA: blx       #0xcbd1c ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForStillEii [GOT 0x001C549C]
0x000FECDE: mov       r4, r0
0x000FECE0: cbz       r0, #0xfed42
0x000FECE2: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000FECE6: ldr       r3, [pc, #0xf8]
0x000FECE8: mov       r1, r8
0x000FECEA: movs      r2, #1
0x000FECEC: add       r3, pc
0x000FECEE: str       r0, [sp]
0x000FECF0: mov.w     r0, #0x154
0x000FECF4: b         #0xfec92
0x000FECF6: cmp       r0, #1
0x000FECF8: bne       #0xfed1a
0x000FECFA: movs      r0, #3
0x000FECFC: mov       r1, r8
0x000FECFE: blx       #0xc96b4 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForMovieEii [GOT 0x001C482C]
0x000FED02: mov       r4, r0
0x000FED04: cbz       r0, #0xfed42
0x000FED06: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000FED0A: ldr       r3, [pc, #0xd8]
0x000FED0C: movs      r1, #0
0x000FED0E: movs      r2, #1
0x000FED10: add       r3, pc
0x000FED12: str       r0, [sp]
0x000FED14: mov.w     r0, #0x154
0x000FED18: b         #0xfec92
0x000FED1A: ldr       r3, [pc, #0xcc]
0x000FED1C: movs      r1, #0
0x000FED1E: str       r0, [sp]
0x000FED20: movs      r2, #1
0x000FED22: mov.w     r0, #0x154
0x000FED26: add       r3, pc
0x000FED28: bl        #0xfe958
0x000FED2C: movs      r4, #5
0x000FED2E: b         #0xfed42
0x000FED30: ldr       r3, [pc, #0xb8]
0x000FED32: mov.w     r0, #0x154
0x000FED36: movs      r1, #0
0x000FED38: movs      r2, #1
0x000FED3A: add       r3, pc
0x000FED3C: movs      r4, #1
0x000FED3E: bl        #0xfe958
0x000FED42: ldr       r0, [r5, #4]
0x000FED44: mov       r1, r4
0x000FED46: blx       #0xcbb04 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase10setRetCodeENS_10SD_RETCODEE [GOT 0x001C53F0]
0x000FED4A: mov       r0, r6
0x000FED4C: movs      r1, #2
0x000FED4E: add.w     r7, r7, #4
0x000FED52: mov       sp, r7
0x000FED54: pop.w     {r4, r5, r6, r7, r8, sb, lr}
0x000FED58: b.w       #0xd19ec
0x000FED5C: mov       r0, r4
0x000FED5E: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000FED62: cmp       r0, #1
0x000FED64: bne.w     #0xfeba0
0x000FED68: ldr       r0, [r5, #8]
0x000FED6A: movw      r1, #0x3006
0x000FED6E: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000FED72: mov       r4, r0
0x000FED74: cmp       r0, #0
0x000FED76: bne.w     #0xfebb4
0x000FED7A: b         #0xfebbe
0x000FED7C: mov       r0, r4
0x000FED7E: blx       #0xcd914
0x000FED82: mov       r1, r0
0x000FED84: cmp       r0, #0
0x000FED86: bne.w     #0xfebe0
0x000FED8A: b         #0xfebcc
0x000FED8C: ldr       r3, [r5, #4]
0x000FED8E: ldr.w     r8, [r3, #0x34]
0x000FED92: cmp.w     r8, #1
0x000FED96: beq.w     #0xfec68
0x000FED9A: cmp.w     r8, #2
0x000FED9E: beq       #0xfeccc
0x000FEDA0: cmp.w     r8, #0
0x000FEDA4: beq.w     #0xfec0e
0x000FEDA8: b         #0xfed30
0x000FEDAA: nop       
0x000FEDAC: strh      r0, [r3, #0x3c]
0x000FEDAE: movs      r6, r0
0x000FEDB0: strh      r1, [r7, #0x3c]
0x000FEDB2: movs      r6, r0
0x000FEDB4: strh      r1, [r0, #0x3e]
0x000FEDB6: movs      r6, r0
0x000FEDB8: strh      r5, [r7, #0x3e]
0x000FEDBA: movs      r6, r0
0x000FEDBC: ldrh      r7, [r5]
0x000FEDBE: movs      r6, r0
0x000FEDC0: ldrh      r6, [r6, #2]
0x000FEDC2: movs      r6, r0
0x000FEDC4: ldrh      r3, [r2, #4]
0x000FEDC6: movs      r6, r0
0x000FEDC8: ldrh      r2, [r7, #4]
0x000FEDCA: movs      r6, r0
0x000FEDCC: ldrh      r6, [r5, #6]
0x000FEDCE: movs      r6, r0
0x000FEDD0: ldrh      r6, [r5, #8]
0x000FEDD2: movs      r6, r0
0x000FEDD4: ldrh      r1, [r2, #0xa]
0x000FEDD6: movs      r6, r0
0x000FEDD8: ldrh      r4, [r7, #0xa]
0x000FEDDA: movs      r6, r0
0x000FEDDC: ldrh      r2, [r1, #6]
0x000FEDDE: movs      r6, r0
0x000FEDE0: ldrh      r7, [r5, #6]
0x000FEDE2: movs      r6, r0
0x000FEDE4: ldrh      r6, [r3, #8]
0x000FEDE6: movs      r6, r0
0x000FEDE8: ldrh      r4, [r5, #2]
0x000FEDEA: movs      r6, r0
0x000FEDEC: ldrh      r7, [r0, #0xa]
0x000FEDEE: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessorD1Ev

~~~asm
0x000FEDF0: push      {r3, r4, r7, lr}
0x000FEDF2: mov       r4, r0
0x000FEDF4: ldr       r3, [pc, #0x14]
0x000FEDF6: add       r7, sp, #0
0x000FEDF8: ldr       r2, [pc, #0x14]
0x000FEDFA: add       r3, pc
0x000FEDFC: ldr       r3, [r3, r2]
0x000FEDFE: adds      r3, #8
0x000FEE00: str       r3, [r0]
0x000FEE02: blx       #0xd09fc ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase13SyncProcessorD2Ev [GOT 0x001C6D80]
0x000FEE06: mov       r0, r4
0x000FEE08: pop       {r3, r4, r7, pc}
0x000FEE0A: nop       
0x000FEE0C: ldr       r6, [r7, r6]
0x000FEE0E: movs      r4, r1
0x000FEE10: adds      r5, #0xf4
0x000FEE12: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessorD2Ev

~~~asm
0x000FEDF0: push      {r3, r4, r7, lr}
0x000FEDF2: mov       r4, r0
0x000FEDF4: ldr       r3, [pc, #0x14]
0x000FEDF6: add       r7, sp, #0
0x000FEDF8: ldr       r2, [pc, #0x14]
0x000FEDFA: add       r3, pc
0x000FEDFC: ldr       r3, [r3, r2]
0x000FEDFE: adds      r3, #8
0x000FEE00: str       r3, [r0]
0x000FEE02: blx       #0xd09fc ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase13SyncProcessorD2Ev [GOT 0x001C6D80]
0x000FEE06: mov       r0, r4
0x000FEE08: pop       {r3, r4, r7, pc}
0x000FEE0A: nop       
0x000FEE0C: ldr       r6, [r7, r6]
0x000FEE0E: movs      r4, r1
0x000FEE10: adds      r5, #0xf4
0x000FEE12: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessorD0Ev

~~~asm
0x000FEE14: push      {r3, r4, r7, lr}
0x000FEE16: mov       r4, r0
0x000FEE18: add       r7, sp, #0
0x000FEE1A: blx       #0xd2118 ; PLT -> _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessorD1Ev [GOT 0x001C7504]
0x000FEE1E: mov       r0, r4
0x000FEE20: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000FEE24: mov       r0, r4
0x000FEE26: pop       {r3, r4, r7, pc}
~~~

### Disassembly: _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocusD1Ev

~~~asm
0x000FEE28: push      {r3, r4, r7, lr}
0x000FEE2A: mov       r4, r0
0x000FEE2C: ldr       r3, [pc, #0x28]
0x000FEE2E: add       r7, sp, #0
0x000FEE30: ldr       r2, [pc, #0x28]
0x000FEE32: add       r3, pc
0x000FEE34: ldr       r3, [r3, r2]
0x000FEE36: adds      r3, #8
0x000FEE38: str       r3, [r0]
0x000FEE3A: ldr       r0, [r0, #4]
0x000FEE3C: cbz       r0, #0xfee44
0x000FEE3E: ldr       r3, [r0]
0x000FEE40: ldr       r3, [r3, #4]
0x000FEE42: blx       r3
0x000FEE44: mov       r0, r4
0x000FEE46: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x000FEE4A: mov       r0, r4
0x000FEE4C: pop       {r3, r4, r7, pc}
0x000FEE4E: mov       r0, r4
0x000FEE50: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x000FEE54: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000FEE58: ldr       r6, [r0, r6]
0x000FEE5A: movs      r4, r1
0x000FEE5C: adds      r6, #0x54
0x000FEE5E: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocusD2Ev

~~~asm
0x000FEE28: push      {r3, r4, r7, lr}
0x000FEE2A: mov       r4, r0
0x000FEE2C: ldr       r3, [pc, #0x28]
0x000FEE2E: add       r7, sp, #0
0x000FEE30: ldr       r2, [pc, #0x28]
0x000FEE32: add       r3, pc
0x000FEE34: ldr       r3, [r3, r2]
0x000FEE36: adds      r3, #8
0x000FEE38: str       r3, [r0]
0x000FEE3A: ldr       r0, [r0, #4]
0x000FEE3C: cbz       r0, #0xfee44
0x000FEE3E: ldr       r3, [r0]
0x000FEE40: ldr       r3, [r3, #4]
0x000FEE42: blx       r3
0x000FEE44: mov       r0, r4
0x000FEE46: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x000FEE4A: mov       r0, r4
0x000FEE4C: pop       {r3, r4, r7, pc}
0x000FEE4E: mov       r0, r4
0x000FEE50: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x000FEE54: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000FEE58: ldr       r6, [r0, r6]
0x000FEE5A: movs      r4, r1
0x000FEE5C: adds      r6, #0x54
0x000FEE5E: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocusD0Ev

~~~asm
0x000FEE60: push      {r3, r4, r7, lr}
0x000FEE62: mov       r4, r0
0x000FEE64: add       r7, sp, #0
0x000FEE66: blx       #0xcd950
0x000FEE6A: mov       r0, r4
0x000FEE6C: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000FEE70: mov       r0, r4
0x000FEE72: pop       {r3, r4, r7, pc}
~~~

### Disassembly: _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessor19extractSDComMessageEP8SDComMsg

~~~asm
0x000FEF30: ldr       r3, [pc, #0xa4]
0x000FEF32: movs      r2, #4
0x000FEF34: push.w    {r4, r5, r6, r7, r8, lr}
0x000FEF38: mov       r5, r0
0x000FEF3A: sub       sp, #8
0x000FEF3C: mov.w     r0, #0x154
0x000FEF40: add       r3, pc
0x000FEF42: add       r7, sp, #8
0x000FEF44: mov       r6, r1
0x000FEF46: movs      r1, #0
0x000FEF48: bl        #0xfee74
0x000FEF4C: ldr       r0, [r5, #4]
0x000FEF4E: blx       #0xca2ac ; PLT -> _ZNK12SCALARDAEMON20CommandProcessorBase6getJobEv [GOT 0x001C4C10]
0x000FEF52: mov       r1, r0
0x000FEF54: cbnz      r0, #0xfef68
0x000FEF56: ldr       r3, [pc, #0x84]
0x000FEF58: mov.w     r0, #0x154
0x000FEF5C: movs      r2, #1
0x000FEF5E: add       r3, pc
0x000FEF60: bl        #0xfee74
0x000FEF64: movs      r0, #1
0x000FEF66: b         #0xfefd2
0x000FEF68: mov       r0, r6
0x000FEF6A: movs      r1, #1
0x000FEF6C: blx       #0xc9898 ; PLT -> _ZN12SDComMsgUtil13getFirstParamEP8SDComMsgb [GOT 0x001C48C4]
0x000FEF70: movs      r4, #0
0x000FEF72: mov       r8, r0
0x000FEF74: b         #0xfefc6
0x000FEF76: mov       r0, r8
0x000FEF78: blx       #0xcd16c
0x000FEF7C: cmp       r0, #0x42
0x000FEF7E: bne       #0xfefaa
0x000FEF80: ldr.w     r3, [r8]
0x000FEF84: mov       r0, r8
0x000FEF86: ldr       r3, [r3, #0x10]
0x000FEF88: blx       r3
0x000FEF8A: cmp       r0, #1
0x000FEF8C: bne       #0xfef98
0x000FEF8E: mov       r0, r8
0x000FEF90: blx       #0xce610 ; PLT -> _ZNK16SDComMsgIntParam7getDataEv [GOT 0x001C61DC]
0x000FEF94: mov       r4, r0
0x000FEF96: b         #0xfefbc
0x000FEF98: ldr       r3, [pc, #0x44]
0x000FEF9A: mov.w     r0, #0x154
0x000FEF9E: movs      r1, #0
0x000FEFA0: movs      r2, #3
0x000FEFA2: add       r3, pc
0x000FEFA4: bl        #0xfee74
0x000FEFA8: b         #0xfefbc
0x000FEFAA: ldr       r3, [pc, #0x38]
0x000FEFAC: movs      r1, #0
0x000FEFAE: str       r0, [sp]
0x000FEFB0: movs      r2, #3
0x000FEFB2: mov.w     r0, #0x154
0x000FEFB6: add       r3, pc
0x000FEFB8: bl        #0xfee74
0x000FEFBC: mov       r0, r6
0x000FEFBE: movs      r1, #1
0x000FEFC0: blx       #0xc9bb8 ; PLT -> _ZN12SDComMsgUtil12getNextParamEP8SDComMsgb [GOT 0x001C49C8]
0x000FEFC4: mov       r8, r0
0x000FEFC6: cmp.w     r8, #0
0x000FEFCA: bne       #0xfef76
0x000FEFCC: ldr       r3, [r5, #4]
0x000FEFCE: mov       r0, r8
0x000FEFD0: str       r4, [r3, #0x34]
0x000FEFD2: mov       sp, r7
0x000FEFD4: pop.w     {r4, r5, r6, r7, r8, pc}
0x000FEFD8: strh      r0, [r7, #0x3e]
0x000FEFDA: movs      r6, r0
0x000FEFDC: ldrh      r7, [r4]
0x000FEFDE: movs      r6, r0
0x000FEFE0: ldrh      r6, [r6]
0x000FEFE2: movs      r6, r0
0x000FEFE4: ldrh      r3, [r7, #2]
0x000FEFE6: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessorC1EPS0_

~~~asm
0x000FEFE8: push      {r4, r5, r7, lr}
0x000FEFEA: add       r7, sp, #0
0x000FEFEC: ldr       r4, [pc, #0x14]
0x000FEFEE: mov       r5, r0
0x000FEFF0: blx       #0xce7a0 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase13SyncProcessorC2EPS0_ [GOT 0x001C625C]
0x000FEFF4: ldr       r3, [pc, #0x10]
0x000FEFF6: add       r4, pc
0x000FEFF8: mov       r0, r5
0x000FEFFA: ldr       r3, [r4, r3]
0x000FEFFC: adds      r3, #8
0x000FEFFE: str       r3, [r5]
0x000FF000: pop       {r4, r5, r7, pc}
0x000FF002: nop       
0x000FF004: ldrsb     r2, [r0, r7]
0x000FF006: movs      r4, r1
0x000FF008: adds      r5, #0xf4
0x000FF00A: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessorC2EPS0_

~~~asm
0x000FEFE8: push      {r4, r5, r7, lr}
0x000FEFEA: add       r7, sp, #0
0x000FEFEC: ldr       r4, [pc, #0x14]
0x000FEFEE: mov       r5, r0
0x000FEFF0: blx       #0xce7a0 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase13SyncProcessorC2EPS0_ [GOT 0x001C625C]
0x000FEFF4: ldr       r3, [pc, #0x10]
0x000FEFF6: add       r4, pc
0x000FEFF8: mov       r0, r5
0x000FEFFA: ldr       r3, [r4, r3]
0x000FEFFC: adds      r3, #8
0x000FEFFE: str       r3, [r5]
0x000FF000: pop       {r4, r5, r7, pc}
0x000FF002: nop       
0x000FF004: ldrsb     r2, [r0, r7]
0x000FF006: movs      r4, r1
0x000FF008: adds      r5, #0xf4
0x000FF00A: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocusC1Ev

~~~asm
0x000FF00C: push      {r4, r5, r7, lr}
0x000FF00E: add       r7, sp, #0
0x000FF010: ldr       r5, [pc, #0x34]
0x000FF012: mov       r4, r0
0x000FF014: blx       #0xd17e0 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseC2Ev [GOT 0x001C7200]
0x000FF018: ldr       r3, [pc, #0x30]
0x000FF01A: add       r5, pc
0x000FF01C: movs      r0, #0xc
0x000FF01E: ldr       r3, [r5, r3]
0x000FF020: adds      r3, #8
0x000FF022: str       r3, [r4]
0x000FF024: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000FF028: mov       r1, r4
0x000FF02A: mov       r5, r0
0x000FF02C: blx       #0xcb808 ; PLT -> _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessorC1EPS0_ [GOT 0x001C52FC]
0x000FF030: str       r5, [r4, #4]
0x000FF032: mov       r0, r4
0x000FF034: pop       {r4, r5, r7, pc}
0x000FF036: mov       r0, r5
0x000FF038: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000FF03C: b         #0xff03e
0x000FF03E: mov       r0, r4
0x000FF040: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x000FF044: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000FF048: ldrsb     r6, [r3, r6]
0x000FF04A: movs      r4, r1
0x000FF04C: adds      r6, #0x54
0x000FF04E: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocusC2Ev

~~~asm
0x000FF00C: push      {r4, r5, r7, lr}
0x000FF00E: add       r7, sp, #0
0x000FF010: ldr       r5, [pc, #0x34]
0x000FF012: mov       r4, r0
0x000FF014: blx       #0xd17e0 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseC2Ev [GOT 0x001C7200]
0x000FF018: ldr       r3, [pc, #0x30]
0x000FF01A: add       r5, pc
0x000FF01C: movs      r0, #0xc
0x000FF01E: ldr       r3, [r5, r3]
0x000FF020: adds      r3, #8
0x000FF022: str       r3, [r4]
0x000FF024: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000FF028: mov       r1, r4
0x000FF02A: mov       r5, r0
0x000FF02C: blx       #0xcb808 ; PLT -> _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessorC1EPS0_ [GOT 0x001C52FC]
0x000FF030: str       r5, [r4, #4]
0x000FF032: mov       r0, r4
0x000FF034: pop       {r4, r5, r7, pc}
0x000FF036: mov       r0, r5
0x000FF038: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000FF03C: b         #0xff03e
0x000FF03E: mov       r0, r4
0x000FF040: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x000FF044: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000FF048: ldrsb     r6, [r3, r6]
0x000FF04A: movs      r4, r1
0x000FF04C: adds      r6, #0x54
0x000FF04E: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessor7executeEv

~~~asm
0x000FF050: ldr       r3, [pc, #0x274]
0x000FF052: movs      r1, #0
0x000FF054: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x000FF058: mov       r5, r0
0x000FF05A: sub       sp, #0xc
0x000FF05C: mov.w     r0, #0x154
0x000FF060: movs      r2, #4
0x000FF062: add       r7, sp, #8
0x000FF064: add       r3, pc
0x000FF066: bl        #0xfee74
0x000FF06A: ldr       r0, [r5, #4]
0x000FF06C: blx       #0xca2ac ; PLT -> _ZNK12SCALARDAEMON20CommandProcessorBase6getJobEv [GOT 0x001C4C10]
0x000FF070: mov       r6, r0
0x000FF072: cbnz      r0, #0xff096
0x000FF074: ldr       r3, [pc, #0x254]
0x000FF076: mov       r1, r6
0x000FF078: mov.w     r0, #0x154
0x000FF07C: movs      r2, #1
0x000FF07E: add       r3, pc
0x000FF080: bl        #0xfee74
0x000FF084: ldr       r0, [r5, #4]
0x000FF086: movs      r1, #1
0x000FF088: add.w     r7, r7, #4
0x000FF08C: mov       sp, r7
0x000FF08E: pop.w     {r4, r5, r6, r7, r8, sb, lr}
0x000FF092: b.w       #0xcbb00
0x000FF096: ldr       r0, [r5, #8]
0x000FF098: movw      r1, #0x3001
0x000FF09C: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000FF0A0: mov       r4, r0
0x000FF0A2: cbz       r0, #0xff0ae
0x000FF0A4: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000FF0A8: cmp       r0, #0
0x000FF0AA: bne.w     #0xff278
0x000FF0AE: ldr       r3, [pc, #0x220]
0x000FF0B0: mov.w     r0, #0x154
0x000FF0B4: movs      r1, #0
0x000FF0B6: movs      r2, #1
0x000FF0B8: add       r3, pc
0x000FF0BA: b         #0xff120
0x000FF0BC: cmp       r0, #2
0x000FF0BE: beq.w     #0xff284
0x000FF0C2: ldr       r3, [pc, #0x210]
0x000FF0C4: mov.w     r0, #0x154
0x000FF0C8: movs      r1, #0
0x000FF0CA: movs      r2, #1
0x000FF0CC: add       r3, pc
0x000FF0CE: b         #0xff0f2
0x000FF0D0: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000FF0D4: cmp       r0, #0
0x000FF0D6: bne.w     #0xff298
0x000FF0DA: ldr       r3, [pc, #0x1fc]
0x000FF0DC: mov.w     r0, #0x154
0x000FF0E0: movs      r1, #0
0x000FF0E2: movs      r2, #1
0x000FF0E4: add       r3, pc
0x000FF0E6: b         #0xff120
0x000FF0E8: ldr       r3, [pc, #0x1f0]
0x000FF0EA: mov.w     r0, #0x154
0x000FF0EE: movs      r2, #1
0x000FF0F0: add       r3, pc
0x000FF0F2: bl        #0xfee74
0x000FF0F6: ldr       r0, [r5, #4]
0x000FF0F8: movs      r1, #5
0x000FF0FA: b         #0xff262
0x000FF0FC: ldr       r0, [r5, #8]
0x000FF0FE: movw      r1, #0x3015
0x000FF102: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000FF106: mov       r4, r0
0x000FF108: cbz       r0, #0xff114
0x000FF10A: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x000FF10E: cmp       r0, #0
0x000FF110: bne.w     #0xff2a8
0x000FF114: ldr       r3, [pc, #0x1c8]
0x000FF116: mov.w     r0, #0x154
0x000FF11A: movs      r1, #0
0x000FF11C: movs      r2, #1
0x000FF11E: add       r3, pc
0x000FF120: bl        #0xfee74
0x000FF124: ldr       r0, [r5, #4]
0x000FF126: movs      r1, #1
0x000FF128: b         #0xff262
0x000FF12A: mov       r0, r4
0x000FF12C: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000FF130: cbnz      r0, #0xff152
0x000FF132: blx       #0xd0720 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCamera17focusStopForStillEv [GOT 0x001C6C90]
0x000FF136: mov       r4, r0
0x000FF138: cmp       r0, #0
0x000FF13A: beq.w     #0xff25e
0x000FF13E: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000FF142: ldr       r3, [pc, #0x1a0]
0x000FF144: movs      r1, #0
0x000FF146: movs      r2, #1
0x000FF148: add       r3, pc
0x000FF14A: str       r0, [sp]
0x000FF14C: mov.w     r0, #0x154
0x000FF150: b         #0xff1ae
0x000FF152: cmp       r0, #1
0x000FF154: bne       #0xff174
0x000FF156: blx       #0xd02cc ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCamera17focusStopForMovieEv [GOT 0x001C6B2C]
0x000FF15A: mov       r4, r0
0x000FF15C: cmp       r0, #0
0x000FF15E: beq       #0xff25e
0x000FF160: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000FF164: ldr       r3, [pc, #0x180]
0x000FF166: movs      r1, #0
0x000FF168: movs      r2, #1
0x000FF16A: add       r3, pc
0x000FF16C: str       r0, [sp]
0x000FF16E: mov.w     r0, #0x154
0x000FF172: b         #0xff1ae
0x000FF174: ldr       r3, [pc, #0x174]
0x000FF176: movs      r1, #0
0x000FF178: str       r0, [sp]
0x000FF17A: movs      r2, #1
0x000FF17C: mov.w     r0, #0x154
0x000FF180: add       r3, pc
0x000FF182: b         #0xff244
0x000FF184: mov       r0, r4
0x000FF186: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000FF18A: mov       sb, r0
0x000FF18C: cbnz      r0, #0xff1b4
0x000FF18E: mov       r0, r8
0x000FF190: mov       r1, sb
0x000FF192: blx       #0xcbd1c ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForStillEii [GOT 0x001C549C]
0x000FF196: mov       r4, r0
0x000FF198: cmp       r0, #0
0x000FF19A: beq       #0xff25e
0x000FF19C: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000FF1A0: ldr       r3, [pc, #0x14c]
0x000FF1A2: mov       r1, sb
0x000FF1A4: mov       r2, r8
0x000FF1A6: add       r3, pc
0x000FF1A8: str       r0, [sp]
0x000FF1AA: mov.w     r0, #0x154
0x000FF1AE: bl        #0xfee74
0x000FF1B2: b         #0xff25e
0x000FF1B4: cmp       r0, #1
0x000FF1B6: bne       #0xff1d8
0x000FF1B8: movs      r1, #0
0x000FF1BA: blx       #0xc96b4 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForMovieEii [GOT 0x001C482C]
0x000FF1BE: mov       r4, r0
0x000FF1C0: cmp       r0, #0
0x000FF1C2: beq       #0xff25e
0x000FF1C4: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000FF1C8: ldr       r3, [pc, #0x128]
0x000FF1CA: movs      r1, #0
0x000FF1CC: mov       r2, sb
0x000FF1CE: add       r3, pc
0x000FF1D0: str       r0, [sp]
0x000FF1D2: mov.w     r0, #0x154
0x000FF1D6: b         #0xff1ae
0x000FF1D8: ldr       r3, [pc, #0x11c]
0x000FF1DA: movs      r1, #0
0x000FF1DC: str       r0, [sp]
0x000FF1DE: mov       r2, r8
0x000FF1E0: mov.w     r0, #0x154
0x000FF1E4: add       r3, pc
0x000FF1E6: b         #0xff244
0x000FF1E8: mov       r0, r4
0x000FF1EA: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000FF1EE: mov       r8, r0
0x000FF1F0: cbnz      r0, #0xff212
0x000FF1F2: movs      r0, #3
0x000FF1F4: mov       r1, r8
0x000FF1F6: blx       #0xcbd1c ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForStillEii [GOT 0x001C549C]
0x000FF1FA: mov       r4, r0
0x000FF1FC: cbz       r0, #0xff25e
0x000FF1FE: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000FF202: ldr       r3, [pc, #0xf8]
0x000FF204: mov       r1, r8
0x000FF206: movs      r2, #1
0x000FF208: add       r3, pc
0x000FF20A: str       r0, [sp]
0x000FF20C: mov.w     r0, #0x154
0x000FF210: b         #0xff1ae
0x000FF212: cmp       r0, #1
0x000FF214: bne       #0xff236
0x000FF216: movs      r0, #3
0x000FF218: movs      r1, #0
0x000FF21A: blx       #0xc96b4 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForMovieEii [GOT 0x001C482C]
0x000FF21E: mov       r4, r0
0x000FF220: cbz       r0, #0xff25e
0x000FF222: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000FF226: ldr       r3, [pc, #0xd8]
0x000FF228: movs      r1, #0
0x000FF22A: movs      r2, #1
0x000FF22C: add       r3, pc
0x000FF22E: str       r0, [sp]
0x000FF230: mov.w     r0, #0x154
0x000FF234: b         #0xff1ae
0x000FF236: ldr       r3, [pc, #0xcc]
0x000FF238: movs      r1, #0
0x000FF23A: str       r0, [sp]
0x000FF23C: movs      r2, #1
0x000FF23E: mov.w     r0, #0x154
0x000FF242: add       r3, pc
0x000FF244: bl        #0xfee74
0x000FF248: movs      r4, #5
0x000FF24A: b         #0xff25e
0x000FF24C: ldr       r3, [pc, #0xb8]
0x000FF24E: mov.w     r0, #0x154
0x000FF252: movs      r1, #0
0x000FF254: movs      r2, #1
0x000FF256: add       r3, pc
0x000FF258: movs      r4, #1
0x000FF25A: bl        #0xfee74
0x000FF25E: ldr       r0, [r5, #4]
0x000FF260: mov       r1, r4
0x000FF262: blx       #0xcbb04 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase10setRetCodeENS_10SD_RETCODEE [GOT 0x001C53F0]
0x000FF266: mov       r0, r6
0x000FF268: movs      r1, #2
0x000FF26A: add.w     r7, r7, #4
0x000FF26E: mov       sp, r7
0x000FF270: pop.w     {r4, r5, r6, r7, r8, sb, lr}
0x000FF274: b.w       #0xd19ec
0x000FF278: mov       r0, r4
0x000FF27A: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x000FF27E: cmp       r0, #1
0x000FF280: bne.w     #0xff0bc
0x000FF284: ldr       r0, [r5, #8]
0x000FF286: movw      r1, #0x3006
0x000FF28A: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x000FF28E: mov       r4, r0
0x000FF290: cmp       r0, #0
0x000FF292: bne.w     #0xff0d0
0x000FF296: b         #0xff0da
0x000FF298: mov       r0, r4
0x000FF29A: blx       #0xcd914
0x000FF29E: mov       r1, r0
0x000FF2A0: cmp       r0, #0
0x000FF2A2: bne.w     #0xff0fc
0x000FF2A6: b         #0xff0e8
0x000FF2A8: ldr       r3, [r5, #4]
0x000FF2AA: ldr.w     r8, [r3, #0x34]
0x000FF2AE: cmp.w     r8, #1
0x000FF2B2: beq.w     #0xff184
0x000FF2B6: cmp.w     r8, #2
0x000FF2BA: beq       #0xff1e8
0x000FF2BC: cmp.w     r8, #0
0x000FF2C0: beq.w     #0xff12a
0x000FF2C4: b         #0xff24c
0x000FF2C6: nop       
0x000FF2C8: ldrh      r4, [r5]
0x000FF2CA: movs      r6, r0
0x000FF2CC: ldrh      r3, [r2, #2]
0x000FF2CE: movs      r6, r0
0x000FF2D0: ldrh      r0, [r4, #2]
0x000FF2D2: movs      r6, r0
0x000FF2D4: ldrh      r2, [r4, #4]
0x000FF2D6: movs      r6, r0
0x000FF2D8: ldrh      r2, [r3, #6]
0x000FF2DA: movs      r6, r0
0x000FF2DC: ldrh      r7, [r4, #8]
0x000FF2DE: movs      r6, r0
0x000FF2E0: ldrh      r5, [r1, #0xa]
0x000FF2E2: movs      r6, r0
0x000FF2E4: ldrh      r2, [r7, #0xa]
0x000FF2E6: movs      r6, r0
0x000FF2E8: ldrh      r3, [r6, #0xc]
0x000FF2EA: movs      r6, r0
0x000FF2EC: ldrh      r0, [r7, #0xe]
0x000FF2EE: movs      r6, r0
0x000FF2F0: ldrh      r1, [r4, #0x10]
0x000FF2F2: movs      r6, r0
0x000FF2F4: ldrh      r2, [r2, #0x12]
0x000FF2F6: movs      r6, r0
0x000FF2F8: ldrh      r4, [r2, #0xc]
0x000FF2FA: movs      r6, r0
0x000FF2FC: ldrh      r7, [r7, #0xc]
0x000FF2FE: movs      r6, r0
0x000FF300: ldrh      r4, [r6, #0xe]
0x000FF302: movs      r6, r0
0x000FF304: ldrh      r6, [r6, #8]
0x000FF306: movs      r6, r0
0x000FF308: ldrh      r3, [r4, #0x10]
0x000FF30A: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition14AsyncProcessorD1Ev

~~~asm
0x001148B8: push      {r3, r4, r7, lr}
0x001148BA: mov       r4, r0
0x001148BC: ldr       r3, [pc, #0x14]
0x001148BE: add       r7, sp, #0
0x001148C0: ldr       r2, [pc, #0x14]
0x001148C2: add       r3, pc
0x001148C4: ldr       r3, [r3, r2]
0x001148C6: adds      r3, #8
0x001148C8: str       r3, [r0]
0x001148CA: blx       #0xcb68c ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase14AsyncProcessorD2Ev [GOT 0x001C5280]
0x001148CE: mov       r0, r4
0x001148D0: pop       {r3, r4, r7, pc}
0x001148D2: nop       
0x001148D4: cdp2      p0, #0xf, c0, c6, c10, #0
0x001148D8: adds      r4, #0x64
0x001148DA: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition14AsyncProcessorD2Ev

~~~asm
0x001148B8: push      {r3, r4, r7, lr}
0x001148BA: mov       r4, r0
0x001148BC: ldr       r3, [pc, #0x14]
0x001148BE: add       r7, sp, #0
0x001148C0: ldr       r2, [pc, #0x14]
0x001148C2: add       r3, pc
0x001148C4: ldr       r3, [r3, r2]
0x001148C6: adds      r3, #8
0x001148C8: str       r3, [r0]
0x001148CA: blx       #0xcb68c ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase14AsyncProcessorD2Ev [GOT 0x001C5280]
0x001148CE: mov       r0, r4
0x001148D0: pop       {r3, r4, r7, pc}
0x001148D2: nop       
0x001148D4: cdp2      p0, #0xf, c0, c6, c10, #0
0x001148D8: adds      r4, #0x64
0x001148DA: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition14AsyncProcessorD0Ev

~~~asm
0x001148DC: push      {r3, r4, r7, lr}
0x001148DE: mov       r4, r0
0x001148E0: add       r7, sp, #0
0x001148E2: blx       #0xcb414 ; PLT -> _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition14AsyncProcessorD1Ev [GOT 0x001C51B4]
0x001148E6: mov       r0, r4
0x001148E8: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x001148EC: mov       r0, r4
0x001148EE: pop       {r3, r4, r7, pc}
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessorD1Ev

~~~asm
0x001148F0: push      {r3, r4, r7, lr}
0x001148F2: mov       r4, r0
0x001148F4: ldr       r3, [pc, #0x14]
0x001148F6: add       r7, sp, #0
0x001148F8: ldr       r2, [pc, #0x14]
0x001148FA: add       r3, pc
0x001148FC: ldr       r3, [r3, r2]
0x001148FE: adds      r3, #8
0x00114900: str       r3, [r0]
0x00114902: blx       #0xd09fc ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase13SyncProcessorD2Ev [GOT 0x001C6D80]
0x00114906: mov       r0, r4
0x00114908: pop       {r3, r4, r7, pc}
0x0011490A: nop       
0x0011490C: cdp2      p0, #0xb, c0, c14, c10, #0
0x00114910: subs      r0, #0xf4
0x00114912: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessorD2Ev

~~~asm
0x001148F0: push      {r3, r4, r7, lr}
0x001148F2: mov       r4, r0
0x001148F4: ldr       r3, [pc, #0x14]
0x001148F6: add       r7, sp, #0
0x001148F8: ldr       r2, [pc, #0x14]
0x001148FA: add       r3, pc
0x001148FC: ldr       r3, [r3, r2]
0x001148FE: adds      r3, #8
0x00114900: str       r3, [r0]
0x00114902: blx       #0xd09fc ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase13SyncProcessorD2Ev [GOT 0x001C6D80]
0x00114906: mov       r0, r4
0x00114908: pop       {r3, r4, r7, pc}
0x0011490A: nop       
0x0011490C: cdp2      p0, #0xb, c0, c14, c10, #0
0x00114910: subs      r0, #0xf4
0x00114912: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessorD0Ev

~~~asm
0x00114914: push      {r3, r4, r7, lr}
0x00114916: mov       r4, r0
0x00114918: add       r7, sp, #0
0x0011491A: blx       #0xd1040 ; PLT -> _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessorD1Ev [GOT 0x001C6F8C]
0x0011491E: mov       r0, r4
0x00114920: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x00114924: mov       r0, r4
0x00114926: pop       {r3, r4, r7, pc}
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPositionD1Ev

~~~asm
0x00114928: push      {r3, r4, r7, lr}
0x0011492A: mov       r4, r0
0x0011492C: ldr       r3, [pc, #0x34]
0x0011492E: add       r7, sp, #0
0x00114930: ldr       r2, [pc, #0x34]
0x00114932: add       r3, pc
0x00114934: ldr       r3, [r3, r2]
0x00114936: adds      r3, #8
0x00114938: str       r3, [r0]
0x0011493A: ldr       r0, [r0, #4]
0x0011493C: cbz       r0, #0x114944
0x0011493E: ldr       r3, [r0]
0x00114940: ldr       r3, [r3, #4]
0x00114942: blx       r3
0x00114944: ldr       r0, [r4, #8]
0x00114946: cbz       r0, #0x11494e
0x00114948: ldr       r3, [r0]
0x0011494A: ldr       r3, [r3, #4]
0x0011494C: blx       r3
0x0011494E: mov       r0, r4
0x00114950: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x00114954: mov       r0, r4
0x00114956: pop       {r3, r4, r7, pc}
0x00114958: mov       r0, r4
0x0011495A: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x0011495E: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x00114962: nop       
0x00114964: cdp2      p0, #8, c0, c6, c10, #0
0x00114968: subs      r3, #0xb8
0x0011496A: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPositionD2Ev

~~~asm
0x00114928: push      {r3, r4, r7, lr}
0x0011492A: mov       r4, r0
0x0011492C: ldr       r3, [pc, #0x34]
0x0011492E: add       r7, sp, #0
0x00114930: ldr       r2, [pc, #0x34]
0x00114932: add       r3, pc
0x00114934: ldr       r3, [r3, r2]
0x00114936: adds      r3, #8
0x00114938: str       r3, [r0]
0x0011493A: ldr       r0, [r0, #4]
0x0011493C: cbz       r0, #0x114944
0x0011493E: ldr       r3, [r0]
0x00114940: ldr       r3, [r3, #4]
0x00114942: blx       r3
0x00114944: ldr       r0, [r4, #8]
0x00114946: cbz       r0, #0x11494e
0x00114948: ldr       r3, [r0]
0x0011494A: ldr       r3, [r3, #4]
0x0011494C: blx       r3
0x0011494E: mov       r0, r4
0x00114950: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x00114954: mov       r0, r4
0x00114956: pop       {r3, r4, r7, pc}
0x00114958: mov       r0, r4
0x0011495A: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x0011495E: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x00114962: nop       
0x00114964: cdp2      p0, #8, c0, c6, c10, #0
0x00114968: subs      r3, #0xb8
0x0011496A: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPositionD0Ev

~~~asm
0x0011496C: push      {r3, r4, r7, lr}
0x0011496E: mov       r4, r0
0x00114970: add       r7, sp, #0
0x00114972: blx       #0xceda0 ; PLT -> _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPositionD1Ev [GOT 0x001C644C]
0x00114976: mov       r0, r4
0x00114978: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x0011497C: mov       r0, r4
0x0011497E: pop       {r3, r4, r7, pc}
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition14AsyncProcessor18extractSystemEventENS_11SD_EVENT_IDEPK9ParamList

~~~asm
0x00114A3C: ldr       r3, [pc, #0x14]
0x00114A3E: mov.w     r0, #0x154
0x00114A42: push      {r7, lr}
0x00114A44: movs      r1, #0
0x00114A46: add       r7, sp, #0
0x00114A48: movs      r2, #4
0x00114A4A: add       r3, pc
0x00114A4C: bl        #0x114980
0x00114A50: movs      r0, #0
0x00114A52: pop       {r7, pc}
0x00114A54: ldrb      r4, [r7, #0x1e]
0x00114A56: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessorC1EPS0_

~~~asm
0x00114A58: push      {r4, r5, r7, lr}
0x00114A5A: add       r7, sp, #0
0x00114A5C: ldr       r4, [pc, #0x14]
0x00114A5E: mov       r5, r0
0x00114A60: blx       #0xce7a0 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase13SyncProcessorC2EPS0_ [GOT 0x001C625C]
0x00114A64: ldr       r3, [pc, #0x10]
0x00114A66: add       r4, pc
0x00114A68: mov       r0, r5
0x00114A6A: ldr       r3, [r4, r3]
0x00114A6C: adds      r3, #8
0x00114A6E: str       r3, [r5]
0x00114A70: pop       {r4, r5, r7, pc}
0x00114A72: nop       
0x00114A74: ldc2l     p0, c0, [r2, #-0x28]
0x00114A78: subs      r0, #0xf4
0x00114A7A: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessorC2EPS0_

~~~asm
0x00114A58: push      {r4, r5, r7, lr}
0x00114A5A: add       r7, sp, #0
0x00114A5C: ldr       r4, [pc, #0x14]
0x00114A5E: mov       r5, r0
0x00114A60: blx       #0xce7a0 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase13SyncProcessorC2EPS0_ [GOT 0x001C625C]
0x00114A64: ldr       r3, [pc, #0x10]
0x00114A66: add       r4, pc
0x00114A68: mov       r0, r5
0x00114A6A: ldr       r3, [r4, r3]
0x00114A6C: adds      r3, #8
0x00114A6E: str       r3, [r5]
0x00114A70: pop       {r4, r5, r7, pc}
0x00114A72: nop       
0x00114A74: ldc2l     p0, c0, [r2, #-0x28]
0x00114A78: subs      r0, #0xf4
0x00114A7A: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition14AsyncProcessorC1EPS0_

~~~asm
0x00114A7C: push      {r4, r5, r7, lr}
0x00114A7E: add       r7, sp, #0
0x00114A80: ldr       r4, [pc, #0x14]
0x00114A82: mov       r5, r0
0x00114A84: blx       #0xd2a1c
0x00114A88: ldr       r3, [pc, #0x10]
0x00114A8A: add       r4, pc
0x00114A8C: mov       r0, r5
0x00114A8E: ldr       r3, [r4, r3]
0x00114A90: adds      r3, #8
0x00114A92: str       r3, [r5]
0x00114A94: pop       {r4, r5, r7, pc}
0x00114A96: nop       
0x00114A98: stc2      p0, c0, [lr, #-0x28]!
0x00114A9C: adds      r4, #0x64
0x00114A9E: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition14AsyncProcessorC2EPS0_

~~~asm
0x00114A7C: push      {r4, r5, r7, lr}
0x00114A7E: add       r7, sp, #0
0x00114A80: ldr       r4, [pc, #0x14]
0x00114A82: mov       r5, r0
0x00114A84: blx       #0xd2a1c
0x00114A88: ldr       r3, [pc, #0x10]
0x00114A8A: add       r4, pc
0x00114A8C: mov       r0, r5
0x00114A8E: ldr       r3, [r4, r3]
0x00114A90: adds      r3, #8
0x00114A92: str       r3, [r5]
0x00114A94: pop       {r4, r5, r7, pc}
0x00114A96: nop       
0x00114A98: stc2      p0, c0, [lr, #-0x28]!
0x00114A9C: adds      r4, #0x64
0x00114A9E: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPositionC1Ev

~~~asm
0x00114AA0: push      {r4, r5, r7, lr}
0x00114AA2: add       r7, sp, #0
0x00114AA4: ldr       r5, [pc, #0x48]
0x00114AA6: mov       r4, r0
0x00114AA8: blx       #0xd17e0 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseC2Ev [GOT 0x001C7200]
0x00114AAC: ldr       r3, [pc, #0x44]
0x00114AAE: add       r5, pc
0x00114AB0: movs      r0, #0xc
0x00114AB2: ldr       r3, [r5, r3]
0x00114AB4: adds      r3, #8
0x00114AB6: str       r3, [r4]
0x00114AB8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x00114ABC: mov       r1, r4
0x00114ABE: mov       r5, r0
0x00114AC0: blx       #0xcfef8 ; PLT -> _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessorC1EPS0_ [GOT 0x001C69EC]
0x00114AC4: str       r5, [r4, #4]
0x00114AC6: movs      r0, #0xc
0x00114AC8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x00114ACC: mov       r1, r4
0x00114ACE: mov       r5, r0
0x00114AD0: blx       #0xcb59c ; PLT -> _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition14AsyncProcessorC1EPS0_ [GOT 0x001C5234]
0x00114AD4: str       r5, [r4, #8]
0x00114AD6: mov       r0, r4
0x00114AD8: pop       {r4, r5, r7, pc}
0x00114ADA: b         #0x114adc
0x00114ADC: mov       r0, r5
0x00114ADE: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x00114AE2: b         #0x114ae4
0x00114AE4: mov       r0, r4
0x00114AE6: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x00114AEA: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x00114AEE: nop       
0x00114AF0: stc2      p0, c0, [sl, #-0x28]
0x00114AF4: subs      r3, #0xb8
0x00114AF6: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPositionC2Ev

~~~asm
0x00114AA0: push      {r4, r5, r7, lr}
0x00114AA2: add       r7, sp, #0
0x00114AA4: ldr       r5, [pc, #0x48]
0x00114AA6: mov       r4, r0
0x00114AA8: blx       #0xd17e0 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseC2Ev [GOT 0x001C7200]
0x00114AAC: ldr       r3, [pc, #0x44]
0x00114AAE: add       r5, pc
0x00114AB0: movs      r0, #0xc
0x00114AB2: ldr       r3, [r5, r3]
0x00114AB4: adds      r3, #8
0x00114AB6: str       r3, [r4]
0x00114AB8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x00114ABC: mov       r1, r4
0x00114ABE: mov       r5, r0
0x00114AC0: blx       #0xcfef8 ; PLT -> _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessorC1EPS0_ [GOT 0x001C69EC]
0x00114AC4: str       r5, [r4, #4]
0x00114AC6: movs      r0, #0xc
0x00114AC8: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x00114ACC: mov       r1, r4
0x00114ACE: mov       r5, r0
0x00114AD0: blx       #0xcb59c ; PLT -> _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition14AsyncProcessorC1EPS0_ [GOT 0x001C5234]
0x00114AD4: str       r5, [r4, #8]
0x00114AD6: mov       r0, r4
0x00114AD8: pop       {r4, r5, r7, pc}
0x00114ADA: b         #0x114adc
0x00114ADC: mov       r0, r5
0x00114ADE: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x00114AE2: b         #0x114ae4
0x00114AE4: mov       r0, r4
0x00114AE6: blx       #0xcb444 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBaseD2Ev [GOT 0x001C51C4]
0x00114AEA: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x00114AEE: nop       
0x00114AF0: stc2      p0, c0, [sl, #-0x28]
0x00114AF4: subs      r3, #0xb8
0x00114AF6: movs      r0, r0
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition14AsyncProcessor7executeEv

~~~asm
0x00114AF8: ldr       r3, [pc, #0xc4]
0x00114AFA: movs      r1, #0
0x00114AFC: push.w    {r4, r5, r6, r7, r8, lr}
0x00114B00: mov       r4, r0
0x00114B02: add       r7, sp, #0
0x00114B04: mov.w     r0, #0x154
0x00114B08: movs      r2, #4
0x00114B0A: add       r3, pc
0x00114B0C: bl        #0x114980
0x00114B10: ldr       r0, [r4, #4]
0x00114B12: blx       #0xca2ac ; PLT -> _ZNK12SCALARDAEMON20CommandProcessorBase6getJobEv [GOT 0x001C4C10]
0x00114B16: mov       r5, r0
0x00114B18: cbnz      r0, #0x114b28
0x00114B1A: ldr       r3, [pc, #0xa8]
0x00114B1C: mov.w     r0, #0x154
0x00114B20: mov       r1, r5
0x00114B22: movs      r2, #1
0x00114B24: add       r3, pc
0x00114B26: b         #0x114bb6
0x00114B28: movw      r1, #0x1c06
0x00114B2C: ldr       r0, [r4, #8]
0x00114B2E: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x00114B32: movw      r1, #0x1c07
0x00114B36: mov       r6, r0
0x00114B38: ldr       r0, [r4, #8]
0x00114B3A: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x00114B3E: mov       r8, r0
0x00114B40: cbz       r6, #0x114b44
0x00114B42: cbnz      r0, #0x114b56
0x00114B44: ldr       r3, [pc, #0x80]
0x00114B46: mov.w     r0, #0x154
0x00114B4A: movs      r1, #0
0x00114B4C: movs      r2, #1
0x00114B4E: add       r3, pc
0x00114B50: bl        #0x114980
0x00114B54: b         #0x114b96
0x00114B56: mov       r0, r6
0x00114B58: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x00114B5C: mov       r6, r0
0x00114B5E: mov       r0, r5
0x00114B60: blx       #0xcb97c ; PLT -> _ZNK12SCALARDAEMON5SDJob8getJobIdEv [GOT 0x001C5374]
0x00114B64: cmp       r6, r0
0x00114B66: bne       #0x114baa
0x00114B68: mov       r0, r8
0x00114B6A: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x00114B6E: subs      r0, #1
0x00114B70: cmp       r0, #5
0x00114B72: bhi       #0x114b96
0x00114B74: tbb       [pc, r0]
0x00114B78: lsls      r3, r0, #0x18
0x00114B7A: lsrs      r4, r1, #4
0x00114B7C: lsrs      r7, r1, #4
0x00114B7E: ldr       r0, [r4, #4]
0x00114B80: movs      r1, #0
0x00114B82: b         #0x114b9a
0x00114B84: ldr       r0, [r4, #4]
0x00114B86: movs      r1, #2
0x00114B88: b         #0x114b9a
0x00114B8A: ldr       r0, [r4, #4]
0x00114B8C: movs      r1, #5
0x00114B8E: b         #0x114b9a
0x00114B90: ldr       r0, [r4, #4]
0x00114B92: movs      r1, #6
0x00114B94: b         #0x114b9a
0x00114B96: ldr       r0, [r4, #4]
0x00114B98: movs      r1, #1
0x00114B9A: blx       #0xcbb04 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase10setRetCodeENS_10SD_RETCODEE [GOT 0x001C53F0]
0x00114B9E: mov       r0, r5
0x00114BA0: movs      r1, #2
0x00114BA2: pop.w     {r4, r5, r6, r7, r8, lr}
0x00114BA6: b.w       #0xd19ec
0x00114BAA: ldr       r3, [pc, #0x20]
0x00114BAC: mov.w     r0, #0x154
0x00114BB0: movs      r1, #0
0x00114BB2: movs      r2, #4
0x00114BB4: add       r3, pc
0x00114BB6: pop.w     {r4, r5, r6, r7, r8, lr}
0x00114BBA: b.w       #0x114980
0x00114BBE: nop       
0x00114BC0: ldrb      r4, [r1, #0x1d]
0x00114BC2: movs      r6, r0
0x00114BC4: ldrb      r7, [r6, #0x1d]
0x00114BC6: movs      r6, r0
0x00114BC8: ldrb      r6, [r1, #0x1e]
0x00114BCA: movs      r6, r0
0x00114BCC: ldrb      r6, [r5, #0x1d]
0x00114BCE: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessor7executeEv

~~~asm
0x00114BD0: ldr       r3, [pc, #0xe0]
0x00114BD2: movs      r1, #0
0x00114BD4: push      {r4, r5, r6, r7, lr}
0x00114BD6: mov       r5, r0
0x00114BD8: sub       sp, #0xc
0x00114BDA: mov.w     r0, #0x154
0x00114BDE: movs      r2, #4
0x00114BE0: add       r7, sp, #8
0x00114BE2: add       r3, pc
0x00114BE4: bl        #0x114980
0x00114BE8: ldr       r0, [r5, #4]
0x00114BEA: blx       #0xca2ac ; PLT -> _ZNK12SCALARDAEMON20CommandProcessorBase6getJobEv [GOT 0x001C4C10]
0x00114BEE: mov       r4, r0
0x00114BF0: cbnz      r0, #0x114c0c
0x00114BF2: ldr       r3, [pc, #0xc4]
0x00114BF4: mov.w     r0, #0x154
0x00114BF8: mov       r1, r4
0x00114BFA: movs      r2, #1
0x00114BFC: add       r3, pc
0x00114BFE: add.w     r7, r7, #4
0x00114C02: mov       sp, r7
0x00114C04: pop.w     {r4, r5, r6, r7, lr}
0x00114C08: b.w       #0x114980
0x00114C0C: ldr       r0, [r5, #8]
0x00114C0E: movw      r1, #0x3001
0x00114C12: blx       #0xd0350 ; PLT -> _ZN12SCALARDAEMON16ParameterStorage17getParameterEntryENS_12PARAMETER_IDE [GOT 0x001C6B58]
0x00114C16: mov       r6, r0
0x00114C18: cbz       r0, #0x114c22
0x00114C1A: blx       #0xce254 ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry7isValidEv [GOT 0x001C60A4]
0x00114C1E: cmp       r0, #0
0x00114C20: bne       #0x114c8a
0x00114C22: ldr       r3, [pc, #0x98]
0x00114C24: mov.w     r0, #0x154
0x00114C28: movs      r1, #0
0x00114C2A: movs      r2, #1
0x00114C2C: add       r3, pc
0x00114C2E: bl        #0x114980
0x00114C32: ldr       r0, [r5, #4]
0x00114C34: movs      r1, #1
0x00114C36: b         #0x114c6c
0x00114C38: cmp       r0, #2
0x00114C3A: beq       #0x114c94
0x00114C3C: ldr       r3, [pc, #0x80]
0x00114C3E: mov.w     r0, #0x154
0x00114C42: movs      r1, #0
0x00114C44: movs      r2, #1
0x00114C46: add       r3, pc
0x00114C48: bl        #0x114980
0x00114C4C: ldr       r0, [r5, #4]
0x00114C4E: movs      r1, #5
0x00114C50: b         #0x114c6c
0x00114C52: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x00114C56: ldr       r3, [pc, #0x6c]
0x00114C58: movs      r1, #0
0x00114C5A: movs      r2, #1
0x00114C5C: add       r3, pc
0x00114C5E: str       r0, [sp]
0x00114C60: mov.w     r0, #0x154
0x00114C64: bl        #0x114980
0x00114C68: ldr       r0, [r5, #4]
0x00114C6A: mov       r1, r6
0x00114C6C: blx       #0xcbb04 ; PLT -> _ZN12SCALARDAEMON20CommandProcessorBase10setRetCodeENS_10SD_RETCODEE [GOT 0x001C53F0]
0x00114C70: mov       r0, r4
0x00114C72: movs      r1, #2
0x00114C74: add.w     r7, r7, #4
0x00114C78: mov       sp, r7
0x00114C7A: pop.w     {r4, r5, r6, r7, lr}
0x00114C7E: b.w       #0xd19ec
0x00114C82: add.w     r7, r7, #4
0x00114C86: mov       sp, r7
0x00114C88: pop       {r4, r5, r6, r7, pc}
0x00114C8A: mov       r0, r6
0x00114C8C: blx       #0xc9a9c ; PLT -> _ZNK12SCALARDAEMON14ParameterEntry9getNumberEv [GOT 0x001C496C]
0x00114C90: cmp       r0, #1
0x00114C92: bne       #0x114c38
0x00114C94: movw      r1, #0x1e03
0x00114C98: mov       r0, r4
0x00114C9A: blx       #0xcbd5c ; PLT -> _ZN12SCALARDAEMON5SDJob15addWaitingEventENS_11SD_EVENT_IDE [GOT 0x001C54B0]
0x00114C9E: mov       r0, r4
0x00114CA0: blx       #0xcb97c ; PLT -> _ZNK12SCALARDAEMON5SDJob8getJobIdEv [GOT 0x001C5374]
0x00114CA4: ldr       r3, [r5, #4]
0x00114CA6: ldr       r1, [r3, #0x34]
0x00114CA8: blx       #0xd0568 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCamera9bracketAFEii [GOT 0x001C6C04]
0x00114CAC: mov       r6, r0
0x00114CAE: cmp       r0, #0
0x00114CB0: beq       #0x114c82
0x00114CB2: b         #0x114c52
0x00114CB4: ldrb      r4, [r0, #0x1e]
0x00114CB6: movs      r6, r0
0x00114CB8: ldrb      r6, [r5, #0x1e]
0x00114CBA: movs      r6, r0
0x00114CBC: ldrb      r6, [r7, #0x1e]
0x00114CBE: movs      r6, r0
0x00114CC0: ldrb      r5, [r7, #0x1f]
0x00114CC2: movs      r6, r0
0x00114CC4: strh      r2, [r7]
0x00114CC6: movs      r6, r0
~~~

### Disassembly: _ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessor19extractSDComMessageEP8SDComMsg

~~~asm
0x00114CC8: ldr       r3, [pc, #0x84]
0x00114CCA: movs      r2, #4
0x00114CCC: push      {r4, r5, r6, r7, lr}
0x00114CCE: mov       r4, r0
0x00114CD0: sub       sp, #0xc
0x00114CD2: mov.w     r0, #0x154
0x00114CD6: add       r3, pc
0x00114CD8: add       r7, sp, #8
0x00114CDA: mov       r5, r1
0x00114CDC: movs      r1, #0
0x00114CDE: bl        #0x114980
0x00114CE2: ldr       r0, [r4, #4]
0x00114CE4: blx       #0xca2ac ; PLT -> _ZNK12SCALARDAEMON20CommandProcessorBase6getJobEv [GOT 0x001C4C10]
0x00114CE8: mov       r1, r0
0x00114CEA: cbnz      r0, #0x114cfe
0x00114CEC: ldr       r3, [pc, #0x64]
0x00114CEE: mov.w     r0, #0x154
0x00114CF2: movs      r2, #1
0x00114CF4: add       r3, pc
0x00114CF6: bl        #0x114980
0x00114CFA: movs      r0, #1
0x00114CFC: b         #0x114d2a
0x00114CFE: movs      r1, #1
0x00114D00: mov       r0, r5
0x00114D02: blx       #0xc9898 ; PLT -> _ZN12SDComMsgUtil13getFirstParamEP8SDComMsgb [GOT 0x001C48C4]
0x00114D06: mov       r5, r0
0x00114D08: blx       #0xcd16c
0x00114D0C: cmp       r0, #0xc
0x00114D0E: mov       r6, r0
0x00114D10: bne       #0x114d32
0x00114D12: ldr       r3, [r5]
0x00114D14: mov       r0, r5
0x00114D16: ldr       r3, [r3, #0x10]
0x00114D18: blx       r3
0x00114D1A: cmp       r0, #1
0x00114D1C: bne       #0x114d32
0x00114D1E: mov       r0, r5
0x00114D20: blx       #0xce610 ; PLT -> _ZNK16SDComMsgIntParam7getDataEv [GOT 0x001C61DC]
0x00114D24: ldr       r3, [r4, #4]
0x00114D26: str       r0, [r3, #0x34]
0x00114D28: movs      r0, #0
0x00114D2A: add.w     r7, r7, #4
0x00114D2E: mov       sp, r7
0x00114D30: pop       {r4, r5, r6, r7, pc}
0x00114D32: mov       r0, r6
0x00114D34: blx       #0xca2d0 ; PLT -> _ZN12SCALARDAEMON9getStringEN15ScalarDaemonMsg12MSG_PARAM_IDE [GOT 0x001C4C1C]
0x00114D38: ldr       r3, [pc, #0x1c]
0x00114D3A: movs      r1, #0
0x00114D3C: movs      r2, #1
0x00114D3E: add       r3, pc
0x00114D40: str       r0, [sp]
0x00114D42: mov.w     r0, #0x154
0x00114D46: bl        #0x114980
0x00114D4A: movs      r0, #2
0x00114D4C: b         #0x114d2a
0x00114D4E: nop       
0x00114D50: strh      r3, [r1]
0x00114D52: movs      r6, r0
0x00114D54: ldrb      r6, [r6, #0x1a]
0x00114D56: movs      r6, r0
0x00114D58: ldrb      r3, [r6, #0x1f]
0x00114D5A: movs      r6, r0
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

