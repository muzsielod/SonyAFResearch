# A7 / A7S Silent-Shutter Probe 10 Fixed

Generated: `2026-12-30T09:19:02+00:00` UTC
Python: `3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)]`
Capstone: `5.0.7`

Read-only analysis. Both input firmware images were checked against the exact expected size and SHA-256 before analysis.

## Question

Probe 9 found Thumb-tagged function-pointer words in two data neighbourhoods, but its limited literal/ADR xref scan did not connect them to code. Probe 10 Fixed symbolically follows PC-relative literal loads, `ADD Rd, PC`, and object-relative loads in the five wrapper functions, and inspects adjacent Thumb-tagged targets.

## Wrapper-local memory-flow results

### `0x437BB984`

Decoded instructions: 291; literal reads: 2; PC adds: 1; resolved memory reads: 50; tracked indirect BLX calls: 0.

Literal loads:

- `0x437BB994` `ldr r0, [pc, #0x2d8]` reads `0x437BBC70` = `0x007DF122`.
- `0x437BBA40` `ldr r3, [pc, #0x230]` reads `0x437BBC74` = `0x00000400`.

Resolved object/global reads:

| Instruction | Effective address | Loaded value | Wrapper target |
|---|---|---|---|
| `0x437BB98E` `ldr r3, [sp, #0x7c]` | `entry_stack_arg[+0xc]` | `None` | `â€”` |
| `0x437BB992` `ldr r2, [sp, #0x78]` | `entry_stack_arg[+0x8]` | `None` | `â€”` |
| `0x437BB998` `ldr r3, [sp, #0x90]` | `entry_stack_arg[+0x20]` | `None` | `â€”` |
| `0x437BB9A0` `ldr r0, [sp, #0x84]` | `entry_stack_arg[+0x14]` | `None` | `â€”` |
| `0x437BB9A2` `ldr r2, [sp, #0x8c]` | `entry_stack_arg[+0x1c]` | `None` | `â€”` |
| `0x437BB9A6` `ldr r3, [sp, #0x9c]` | `entry_stack_arg[+0x2c]` | `None` | `â€”` |
| `0x437BB9AC` `ldr r0, [sp, #0x94]` | `entry_stack_arg[+0x24]` | `None` | `â€”` |
| `0x437BB9AE` `ldr r2, [sp, #0x98]` | `entry_stack_arg[+0x28]` | `None` | `â€”` |
| `0x437BB9B6` `ldr.w sl, [sp, #0x70]` | `entry_stack_arg[+0x0]` | `None` | `â€”` |
| `0x437BB9BA` `ldr.w r8, [sp, #0x74]` | `entry_stack_arg[+0x4]` | `None` | `â€”` |
| `0x437BB9BE` `ldr.w fp, [sp, #0x80]` | `entry_stack_arg[+0x10]` | `None` | `â€”` |
| `0x437BB9C2` `ldr r6, [sp, #0x88]` | `entry_stack_arg[+0x18]` | `None` | `â€”` |
| `0x437BB9FE` `ldr.w ip, [sp, #0x20]` | `stack_local[-0x50]` | `None` | `â€”` |
| `0x437BBA1A` `ldr.w ip, [sp, #0x20]` | `stack_local[-0x50]` | `None` | `â€”` |
| `0x437BBA2E` `ldr r2, [sp, #0x38]` | `stack_local[-0x38]` | `None` | `â€”` |
| `0x437BBA3E` `ldr r0, [sp, #0x24]` | `stack_local[-0x4c]` | `0x43F9AABE` | `â€”` |
| `0x437BBA44` `ldr r3, [r0, r3]` | `0x43F9AEBE` | `0xC21443F1` | `â€”` |
| `0x437BBA54` `ldr r2, [sp, #0x28]` | `stack_local[-0x48]` | `None` | `â€”` |
| `0x437BBA56` `ldr r3, [sp, #0x2c]` | `stack_local[-0x44]` | `None` | `â€”` |
| `0x437BBA78` `ldr r0, [sp, #0x24]` | `stack_local[-0x4c]` | `0xC21443F1` | `â€”` |
| `0x437BBA7A` `ldrb.w r3, [r0, #0xca]` | `0xC21444BB` | `None` | `â€”` |
| `0x437BBA82` `ldr r2, [sp, #0x28]` | `stack_local[-0x48]` | `None` | `â€”` |
| `0x437BBA86` `ldr r3, [sp, #0x2c]` | `stack_local[-0x44]` | `None` | `â€”` |
| `0x437BBAA8` `ldr r1, [sp, #0x38]` | `stack_local[-0x38]` | `None` | `â€”` |
| `0x437BBAAA` `ldr r2, [sp, #0x34]` | `stack_local[-0x3c]` | `None` | `â€”` |
| `0x437BBAAC` `ldr r3, [sp, #0x40]` | `stack_local[-0x30]` | `None` | `â€”` |
| `0x437BBAC4` `ldr r1, [sp, #0x28]` | `stack_local[-0x48]` | `None` | `â€”` |
| `0x437BBAEA` `ldr r0, [sp, #0x2c]` | `stack_local[-0x44]` | `None` | `â€”` |
| `0x437BBB0C` `ldr r2, [sp, #0x24]` | `stack_local[-0x4c]` | `0xC21443F1` | `â€”` |
| `0x437BBB0E` `ldrb.w r3, [r2, #0xca]` | `0xC21444BB` | `None` | `â€”` |
| `0x437BBB36` `ldr r3, [sp, #0x28]` | `stack_local[-0x48]` | `None` | `â€”` |
| `0x437BBB38` `ldr r0, [sp, #0x2c]` | `stack_local[-0x44]` | `None` | `â€”` |
| `0x437BBB3C` `ldr r2, [sp, #0x30]` | `stack_local[-0x40]` | `None` | `â€”` |
| `0x437BBB44` `ldr r3, [sp, #0x34]` | `stack_local[-0x3c]` | `None` | `â€”` |
| `0x437BBB6C` `ldr r0, [sp, #0x24]` | `stack_local[-0x4c]` | `0xC21443F1` | `â€”` |
| `0x437BBB6E` `ldrb.w r3, [r0, #0xca]` | `0xC21444BB` | `None` | `â€”` |
| `0x437BBB76` `ldr r2, [sp, #0x28]` | `stack_local[-0x48]` | `None` | `â€”` |
| `0x437BBB7A` `ldr r3, [sp, #0x2c]` | `stack_local[-0x44]` | `None` | `â€”` |
| `0x437BBB7C` `ldr r0, [sp, #0x30]` | `stack_local[-0x40]` | `None` | `â€”` |
| `0x437BBB88` `ldr r3, [sp, #0x34]` | `stack_local[-0x3c]` | `None` | `â€”` |
| `0x437BBBC4` `ldr r2, [sp, #0x3c]` | `stack_local[-0x34]` | `None` | `â€”` |
| `0x437BBBE8` `ldr r2, [sp, #0x24]` | `stack_local[-0x4c]` | `0xC21443F1` | `â€”` |
| `0x437BBBEA` `ldrb.w r3, [r2, #0xca]` | `0xC21444BB` | `None` | `â€”` |
| `0x437BBBF6` `ldr r2, [sp, #0x3c]` | `stack_local[-0x34]` | `None` | `â€”` |
| `0x437BBC1C` `ldr r3, [sp, #0x30]` | `stack_local[-0x40]` | `None` | `â€”` |
| `0x437BBC22` `ldr r1, [sp, #0x44]` | `stack_local[-0x2c]` | `None` | `â€”` |
| `0x437BBC3C` `ldr r0, [sp, #0x38]` | `stack_local[-0x38]` | `None` | `â€”` |
| `0x437BBC3E` `ldr r2, [sp, #0x34]` | `stack_local[-0x3c]` | `None` | `â€”` |
| `0x437BBC42` `ldr r3, [sp, #0x30]` | `stack_local[-0x40]` | `None` | `â€”` |
| `0x437BBC50` `ldr r2, [sp, #0x28]` | `stack_local[-0x48]` | `None` | `â€”` |

### `0x437BBC78`

Decoded instructions: 211; literal reads: 5; PC adds: 1; resolved memory reads: 37; tracked indirect BLX calls: 0.

Literal loads:

- `0x437BBC7E` `ldr.w r8, [pc, #0x26c]` reads `0x437BBEEC` = `0x007DEE34`.
- `0x437BBC84` `ldr r3, [pc, #0x268]` reads `0x437BBEF0` = `0x00005B94`.
- `0x437BBD06` `ldr r2, [pc, #0x1e0]` reads `0x437BBEE8` = `0xFFFFE000`.
- `0x437BBD36` `ldr r3, [pc, #0x1bc]` reads `0x437BBEF4` = `0x000066EC`.
- `0x437BBD98` `ldr r3, [pc, #0x15c]` reads `0x437BBEF8` = `0x00000400`.

Resolved object/global reads:

| Instruction | Effective address | Loaded value | Wrapper target |
|---|---|---|---|
| `0x437BBC8C` `ldr.w sb, [sp, #0x50]` | `entry_stack_arg[+0x0]` | `None` | `â€”` |
| `0x437BBC90` `ldr.w r3, [r8, r3]` | `0x43FA0654` | `0x43EEEFB8` | `â€”` |
| `0x437BBC94` `ldr.w sl, [sp, #0x64]` | `entry_stack_arg[+0x14]` | `None` | `â€”` |
| `0x437BBC98` `ldr r6, [sp, #0x68]` | `entry_stack_arg[+0x18]` | `None` | `â€”` |
| `0x437BBC9A` `ldrh.w r1, [r3, #0xdc]` | `0x43EEF094` | `0x00000000` | `â€”` |
| `0x437BBCA6` `ldr r0, [sp, #0x24]` | `stack_local[-0x2c]` | `0x43EEEFB8` | `â€”` |
| `0x437BBCA8` `ldrh.w r3, [r0, #0xde]` | `0x43EEF096` | `0x00000000` | `â€”` |
| `0x437BBCAC` `ldrb.w fp, [r0, #0x40]` | `0x43EEEFF8` | `0x00000000` | `â€”` |
| `0x437BBCDA` `ldr r3, [sp, #0x20]` | `stack_local[-0x30]` | `None` | `â€”` |
| `0x437BBD3C` `ldr.w r3, [r8, r3]` | `0x43FA11AC` | `0x43DB6BA8` | `â€”` |
| `0x437BBD9A` `ldr.w r8, [r8, r3]` | `0x43F9AEC0` | `0x43EEC214` | `â€”` |
| `0x437BBDA4` `ldr r2, [sp, #0x78]` | `entry_stack_arg[+0x28]` | `None` | `â€”` |
| `0x437BBDAC` `ldr r3, [sp, #0x5c]` | `entry_stack_arg[+0xc]` | `None` | `â€”` |
| `0x437BBDBE` `ldr r0, [sp, #0x60]` | `entry_stack_arg[+0x10]` | `None` | `â€”` |
| `0x437BBDD2` `ldr r2, [sp, #0x60]` | `entry_stack_arg[+0x10]` | `None` | `â€”` |
| `0x437BBDD4` `ldr r3, [sp, #0x54]` | `entry_stack_arg[+0x4]` | `None` | `â€”` |
| `0x437BBDD8` `ldr r0, [sp, #0x5c]` | `entry_stack_arg[+0xc]` | `None` | `â€”` |
| `0x437BBDDC` `ldr r2, [sp, #0x6c]` | `entry_stack_arg[+0x1c]` | `None` | `â€”` |
| `0x437BBDE8` `ldr r3, [sp, #0x70]` | `entry_stack_arg[+0x20]` | `None` | `â€”` |
| `0x437BBDF8` `ldrb.w r3, [r8, #0xca]` | `0x43EEC2DE` | `0x00000000` | `â€”` |
| `0x437BBE00` `ldr r3, [sp, #0x5c]` | `entry_stack_arg[+0xc]` | `None` | `â€”` |
| `0x437BBE1A` `ldr r0, [sp, #0x60]` | `entry_stack_arg[+0x10]` | `None` | `â€”` |
| `0x437BBE1C` `ldr r2, [sp, #0x54]` | `entry_stack_arg[+0x4]` | `None` | `â€”` |
| `0x437BBE20` `ldr r3, [sp, #0x5c]` | `entry_stack_arg[+0xc]` | `None` | `â€”` |
| `0x437BBE24` `ldr r0, [sp, #0x6c]` | `entry_stack_arg[+0x1c]` | `None` | `â€”` |
| `0x437BBE30` `ldr r3, [sp, #0x70]` | `entry_stack_arg[+0x20]` | `None` | `â€”` |
| `0x437BBE40` `ldr r2, [sp, #0x54]` | `entry_stack_arg[+0x4]` | `None` | `â€”` |
| `0x437BBE44` `ldr r3, [sp, #0x60]` | `entry_stack_arg[+0x10]` | `None` | `â€”` |
| `0x437BBE4E` `ldr r2, [sp, #0x58]` | `entry_stack_arg[+0x8]` | `None` | `â€”` |
| `0x437BBE54` `ldrb.w r3, [r8, #0xca]` | `0x43EEC2DE` | `0x00000000` | `â€”` |
| `0x437BBE5C` `ldr r3, [sp, #0x54]` | `entry_stack_arg[+0x4]` | `None` | `â€”` |
| `0x437BBE62` `ldr r2, [sp, #0x58]` | `entry_stack_arg[+0x8]` | `None` | `â€”` |
| `0x437BBE6A` `ldr r3, [sp, #0x60]` | `entry_stack_arg[+0x10]` | `None` | `â€”` |
| `0x437BBE70` `ldr r0, [sp, #0x24]` | `stack_local[-0x2c]` | `0x43EEEFB8` | `â€”` |
| `0x437BBE72` `ldrb.w r3, [r0, #0x40]` | `0x43EEEFF8` | `0x00000000` | `â€”` |
| `0x437BBE8E` `ldr r2, [sp, #0x24]` | `stack_local[-0x2c]` | `0x43EEEFB8` | `â€”` |
| `0x437BBE90` `ldrb.w r3, [r2, #0x41]` | `0x43EEEFF9` | `0x00000000` | `â€”` |

### `0x437BC0C8`

Decoded instructions: 119; literal reads: 3; PC adds: 2; resolved memory reads: 25; tracked indirect BLX calls: 0.

Literal loads:

- `0x437BC0D8` `ldr r0, [pc, #0x120]` reads `0x437BC1FC` = `0x007DE9DE`.
- `0x437BC0EC` `ldr r3, [pc, #0x110]` reads `0x437BC200` = `0x00000400`.
- `0x437BC1DE` `ldr r3, [pc, #0x24]` reads `0x437BC204` = `0x007B724A`.

Resolved object/global reads:

| Instruction | Effective address | Loaded value | Wrapper target |
|---|---|---|---|
| `0x437BC0D2` `ldr r3, [sp, #0x68]` | `entry_stack_arg[+0x8]` | `None` | `â€”` |
| `0x437BC0D6` `ldr r2, [sp, #0x64]` | `entry_stack_arg[+0x4]` | `None` | `â€”` |
| `0x437BC0DC` `ldr r3, [sp, #0x80]` | `entry_stack_arg[+0x20]` | `None` | `â€”` |
| `0x437BC0E2` `ldr r2, [sp, #0x7c]` | `entry_stack_arg[+0x1c]` | `None` | `â€”` |
| `0x437BC0EE` `ldr.w sl, [sp, #0x60]` | `entry_stack_arg[+0x0]` | `None` | `â€”` |
| `0x437BC0F2` `ldr.w fp, [sp, #0x6c]` | `entry_stack_arg[+0xc]` | `None` | `â€”` |
| `0x437BC0F6` `ldr r3, [r0, r3]` | `0x43F9AEBE` | `0xC21443F1` | `â€”` |
| `0x437BC0F8` `ldr.w sb, [sp, #0x70]` | `entry_stack_arg[+0x10]` | `None` | `â€”` |
| `0x437BC0FC` `ldr.w r8, [sp, #0x74]` | `entry_stack_arg[+0x14]` | `None` | `â€”` |
| `0x437BC100` `ldr r5, [sp, #0x78]` | `entry_stack_arg[+0x18]` | `None` | `â€”` |
| `0x437BC102` `ldr r2, [sp, #0x88]` | `entry_stack_arg[+0x28]` | `None` | `â€”` |
| `0x437BC136` `ldr r2, [sp, #0x24]` | `stack_local[-0x3c]` | `None` | `â€”` |
| `0x437BC13A` `ldr r3, [sp, #0x2c]` | `stack_local[-0x34]` | `None` | `â€”` |
| `0x437BC148` `ldr r3, [sp, #0x30]` | `stack_local[-0x30]` | `None` | `â€”` |
| `0x437BC15C` `ldr r2, [sp, #0x34]` | `stack_local[-0x2c]` | `0xC21443F1` | `â€”` |
| `0x437BC15E` `ldrb.w r3, [r2, #0xca]` | `0xC21444BB` | `None` | `â€”` |
| `0x437BC182` `ldr r3, [sp, #0x24]` | `stack_local[-0x3c]` | `None` | `â€”` |
| `0x437BC184` `ldr r2, [sp, #0x2c]` | `stack_local[-0x34]` | `None` | `â€”` |
| `0x437BC194` `ldr r3, [sp, #0x30]` | `stack_local[-0x30]` | `None` | `â€”` |
| `0x437BC1A8` `ldr r3, [sp, #0x24]` | `stack_local[-0x3c]` | `None` | `â€”` |
| `0x437BC1AC` `ldr r2, [sp, #0x28]` | `stack_local[-0x38]` | `None` | `â€”` |
| `0x437BC1BC` `ldr r2, [sp, #0x34]` | `stack_local[-0x2c]` | `0xC21443F1` | `â€”` |
| `0x437BC1BE` `ldrb.w r3, [r2, #0xca]` | `0xC21444BB` | `None` | `â€”` |
| `0x437BC1C6` `ldr r3, [sp, #0x24]` | `stack_local[-0x3c]` | `None` | `â€”` |
| `0x437BC1CC` `ldr r2, [sp, #0x28]` | `stack_local[-0x38]` | `None` | `â€”` |

### `0x43846310`

Decoded instructions: 145; literal reads: 2; PC adds: 1; resolved memory reads: 30; tracked indirect BLX calls: 0.

Literal loads:

- `0x43846322` `ldr.w ip, [pc, #0x160]` reads `0x43846484` = `0x00754792`.
- `0x43846380` `ldr r3, [pc, #0x104]` reads `0x43846488` = `0x00000400`.

Resolved object/global reads:

| Instruction | Effective address | Loaded value | Wrapper target |
|---|---|---|---|
| `0x4384631A` `ldr r3, [sp, #0x6c]` | `entry_stack_arg[+0x4]` | `None` | `â€”` |
| `0x4384631E` `ldr r2, [sp, #0x68]` | `entry_stack_arg[+0x0]` | `None` | `â€”` |
| `0x43846328` `ldr r3, [sp, #0x84]` | `entry_stack_arg[+0x1c]` | `None` | `â€”` |
| `0x4384632E` `ldr r2, [sp, #0x70]` | `entry_stack_arg[+0x8]` | `None` | `â€”` |
| `0x43846336` `ldr r2, [sp, #0x88]` | `entry_stack_arg[+0x20]` | `None` | `â€”` |
| `0x4384633A` `ldr.w fp, [sp, #0x74]` | `entry_stack_arg[+0xc]` | `None` | `â€”` |
| `0x4384633E` `ldr.w sl, [sp, #0x78]` | `entry_stack_arg[+0x10]` | `None` | `â€”` |
| `0x43846342` `ldr.w r8, [sp, #0x7c]` | `entry_stack_arg[+0x14]` | `None` | `â€”` |
| `0x43846346` `ldr r5, [sp, #0x80]` | `entry_stack_arg[+0x18]` | `None` | `â€”` |
| `0x4384634A` `ldr.w lr, [sp, #0x90]` | `entry_stack_arg[+0x28]` | `None` | `â€”` |
| `0x43846378` `ldr.w ip, [sp, #0x24]` | `stack_local[-0x44]` | `0x43F9AABE` | `â€”` |
| `0x43846382` `ldr.w r3, [ip, r3]` | `0x43F9AEBE` | `0xC21443F1` | `â€”` |
| `0x438463BC` `ldr r3, [sp, #0x2c]` | `stack_local[-0x3c]` | `None` | `â€”` |
| `0x438463C0` `ldr r2, [sp, #0x28]` | `stack_local[-0x40]` | `None` | `â€”` |
| `0x438463CA` `ldr r3, [sp, #0x34]` | `stack_local[-0x34]` | `None` | `â€”` |
| `0x438463D4` `ldr r3, [sp, #0x38]` | `stack_local[-0x30]` | `None` | `â€”` |
| `0x438463E2` `ldr r2, [sp, #0x3c]` | `stack_local[-0x2c]` | `0xC21443F1` | `â€”` |
| `0x438463E4` `ldrb.w r3, [r2, #0xca]` | `0xC21444BB` | `None` | `â€”` |
| `0x43846408` `ldr r3, [sp, #0x2c]` | `stack_local[-0x3c]` | `None` | `â€”` |
| `0x4384640A` `ldr r2, [sp, #0x28]` | `stack_local[-0x40]` | `None` | `â€”` |
| `0x43846416` `ldr r3, [sp, #0x34]` | `stack_local[-0x34]` | `None` | `â€”` |
| `0x43846420` `ldr r3, [sp, #0x38]` | `stack_local[-0x30]` | `None` | `â€”` |
| `0x43846440` `ldr r2, [sp, #0x28]` | `stack_local[-0x40]` | `None` | `â€”` |
| `0x43846444` `ldr r3, [sp, #0x2c]` | `stack_local[-0x3c]` | `None` | `â€”` |
| `0x43846450` `ldr r2, [sp, #0x30]` | `stack_local[-0x38]` | `None` | `â€”` |
| `0x43846456` `ldr r2, [sp, #0x3c]` | `stack_local[-0x2c]` | `0xC21443F1` | `â€”` |
| `0x43846458` `ldrb.w r3, [r2, #0xca]` | `0xC21444BB` | `None` | `â€”` |
| `0x43846460` `ldr r3, [sp, #0x28]` | `stack_local[-0x40]` | `None` | `â€”` |
| `0x43846464` `ldr r2, [sp, #0x2c]` | `stack_local[-0x3c]` | `None` | `â€”` |
| `0x43846470` `ldr r2, [sp, #0x30]` | `stack_local[-0x38]` | `None` | `â€”` |

### `0x43846B80`

Decoded instructions: 253; literal reads: 4; PC adds: 1; resolved memory reads: 52; tracked indirect BLX calls: 0.

Literal loads:

- `0x43846B86` `ldr r0, [pc, #0x264]` reads `0x43846DEC` = `0x00753F2E`.
- `0x43846BAC` `ldr r3, [pc, #0x240]` reads `0x43846DF0` = `0x00000A3C`.
- `0x43846BCC` `ldr r3, [pc, #0x224]` reads `0x43846DF4` = `0x000015F0`.
- `0x43846D60` `ldr r3, [pc, #0x94]` reads `0x43846DF8` = `0x00000400`.

Resolved object/global reads:

| Instruction | Effective address | Loaded value | Wrapper target |
|---|---|---|---|
| `0x43846B8C` `ldr r2, [sp, #0x70]` | `entry_stack_arg[+0x8]` | `None` | `â€”` |
| `0x43846B90` `ldr r3, [sp, #0x7c]` | `entry_stack_arg[+0x14]` | `None` | `â€”` |
| `0x43846B96` `ldr r0, [sp, #0x84]` | `entry_stack_arg[+0x1c]` | `None` | `â€”` |
| `0x43846B9E` `ldr r2, [sp, #0x88]` | `entry_stack_arg[+0x20]` | `None` | `â€”` |
| `0x43846BA0` `ldr r3, [sp, #0x8c]` | `entry_stack_arg[+0x24]` | `None` | `â€”` |
| `0x43846BA2` `ldr r0, [sp, #0x90]` | `entry_stack_arg[+0x28]` | `None` | `â€”` |
| `0x43846BAA` `ldr r2, [sp, #0x94]` | `entry_stack_arg[+0x2c]` | `None` | `â€”` |
| `0x43846BAE` `ldr r0, [sp, #0x2c]` | `stack_local[-0x3c]` | `0x43F9AABE` | `â€”` |
| `0x43846BB2` `ldr.w sl, [sp, #0x68]` | `entry_stack_arg[+0x0]` | `None` | `â€”` |
| `0x43846BB6` `ldr r3, [r0, r3]` | `0x43F9B4FA` | `0x36F843B1` | `â€”` |
| `0x43846BB8` `ldr r7, [sp, #0x6c]` | `entry_stack_arg[+0x4]` | `None` | `â€”` |
| `0x43846BBA` `ldr.w fp, [sp, #0x74]` | `entry_stack_arg[+0xc]` | `None` | `â€”` |
| `0x43846BBE` `ldrb.w r3, [r3, #0x51]` | `0x36F84402` | `None` | `â€”` |
| `0x43846BC2` `ldr.w sb, [sp, #0x78]` | `entry_stack_arg[+0x10]` | `None` | `â€”` |
| `0x43846BC6` `ldr r6, [sp, #0x80]` | `entry_stack_arg[+0x18]` | `None` | `â€”` |
| `0x43846BCE` `ldr r3, [r0, r3]` | `0x43F9C0AE` | `0x355843F4` | `â€”` |
| `0x43846BD0` `ldrb r3, [r3, #1]` | `0x355843F5` | `None` | `â€”` |
| `0x43846BF8` `ldr r2, [sp, #0x30]` | `stack_local[-0x38]` | `None` | `â€”` |
| `0x43846C06` `ldr r2, [sp, #0x20]` | `stack_local[-0x48]` | `None` | `â€”` |
| `0x43846C1C` `ldr r1, [sp, #0x30]` | `stack_local[-0x38]` | `None` | `â€”` |
| `0x43846C1E` `ldr r2, [sp, #0x28]` | `stack_local[-0x40]` | `None` | `â€”` |
| `0x43846C20` `ldr r3, [sp, #0x3c]` | `stack_local[-0x2c]` | `None` | `â€”` |
| `0x43846C26` `ldr r3, [sp, #0x20]` | `stack_local[-0x48]` | `None` | `â€”` |
| `0x43846C38` `ldr r0, [sp, #0x20]` | `stack_local[-0x48]` | `None` | `â€”` |
| `0x43846C3A` `ldr r2, [sp, #0x24]` | `stack_local[-0x44]` | `None` | `â€”` |
| `0x43846C3E` `ldr r3, [sp, #0x28]` | `stack_local[-0x40]` | `None` | `â€”` |
| `0x43846C62` `ldr r2, [sp, #0x34]` | `stack_local[-0x34]` | `None` | `â€”` |
| `0x43846C74` `ldr r3, [sp, #0x24]` | `stack_local[-0x44]` | `None` | `â€”` |
| `0x43846C7A` `ldr r1, [sp, #0x38]` | `stack_local[-0x30]` | `None` | `â€”` |
| `0x43846C84` `ldr r0, [sp, #0x30]` | `stack_local[-0x38]` | `None` | `â€”` |
| `0x43846C86` `ldr r2, [sp, #0x28]` | `stack_local[-0x40]` | `None` | `â€”` |
| `0x43846C88` `ldr r3, [sp, #0x24]` | `stack_local[-0x44]` | `None` | `â€”` |
| `0x43846CB2` `ldr r2, [sp, #0x30]` | `stack_local[-0x38]` | `None` | `â€”` |
| `0x43846CBA` `ldr r0, [sp, #0x20]` | `stack_local[-0x48]` | `None` | `â€”` |
| `0x43846CCE` `ldr r2, [sp, #0x20]` | `stack_local[-0x48]` | `None` | `â€”` |
| `0x43846CF6` `ldr r3, [sp, #0x20]` | `stack_local[-0x48]` | `None` | `â€”` |
| `0x43846CFA` `ldr r0, [sp, #0x24]` | `stack_local[-0x44]` | `None` | `â€”` |
| `0x43846D08` `ldr r3, [sp, #0x28]` | `stack_local[-0x40]` | `None` | `â€”` |
| `0x43846D20` `ldr r2, [sp, #0x34]` | `stack_local[-0x34]` | `None` | `â€”` |
| `0x43846D32` `ldr r2, [sp, #0x24]` | `stack_local[-0x44]` | `None` | `â€”` |
| `0x43846D38` `ldr r1, [sp, #0x38]` | `stack_local[-0x30]` | `None` | `â€”` |
| `0x43846D42` `ldr r3, [sp, #0x30]` | `stack_local[-0x38]` | `None` | `â€”` |
| `0x43846D44` `ldr r0, [sp, #0x28]` | `stack_local[-0x40]` | `None` | `â€”` |
| `0x43846D46` `ldr r2, [sp, #0x24]` | `stack_local[-0x44]` | `None` | `â€”` |
| `0x43846D62` `ldr r0, [sp, #0x2c]` | `stack_local[-0x3c]` | `0x43F9AABE` | `â€”` |
| `0x43846D64` `ldr r3, [r0, r3]` | `0x43F9AEBE` | `0xC21443F1` | `â€”` |
| `0x43846D66` `ldrb.w r3, [r3, #0xca]` | `0xC21444BB` | `None` | `â€”` |
| `0x43846D74` `ldr r2, [sp, #0x20]` | `stack_local[-0x48]` | `None` | `â€”` |
| `0x43846D90` `ldr r3, [sp, #0x20]` | `stack_local[-0x48]` | `None` | `â€”` |
| `0x43846D92` `ldr r0, [sp, #0x24]` | `stack_local[-0x44]` | `None` | `â€”` |
| `0x43846DA2` `ldr r3, [sp, #0x28]` | `stack_local[-0x40]` | `None` | `â€”` |
| `0x43846DB8` `ldr r2, [sp, #0x34]` | `stack_local[-0x34]` | `None` | `â€”` |

## Thumb-tagged code-pointer targets

Unique targets inspected: **49**.

### `0x437BB984`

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
```

### `0x437BBC78`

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
```

### `0x437BBEFC`

```text
0x437BBEFC  70 b5        push       {r4, r5, r6, lr}
0x437BBEFE  05 46        mov        r5, r0
0x437BBF00  0e 46        mov        r6, r1
0x437BBF02  16 f7 f1 fe  bl         #0x436d2ce8
0x437BBF06  1a 4c        ldr        r4, [pc, #0x68]
0x437BBF08  7c 44        add        r4, pc
0x437BBF0A  02 28        cmp        r0, #2
0x437BBF0C  2c d0        beq        #0x437bbf68
0x437BBF0E  ab 69        ldr        r3, [r5, #0x18]
0x437BBF10  00 2b        cmp        r3, #0
0x437BBF12  2b d0        beq        #0x437bbf6c
0x437BBF14  f3 6a        ldr        r3, [r6, #0x2c]
0x437BBF16  02 2b        cmp        r3, #2
0x437BBF18  0d d1        bne        #0x437bbf36
0x437BBF1A  28 f7 59 fc  bl         #0x436e47d0
0x437BBF1E  b6 f8 46 20  ldrh.w     r2, [r6, #0x46]
0x437BBF22  b6 f8 6a 30  ldrh.w     r3, [r6, #0x6a]
0x437BBF26  d3 18        adds       r3, r2, r3
0x437BBF28  9b b2        uxth       r3, r3
0x437BBF2A  00 8f        ldrh       r0, [r0, #0x38]
0x437BBF2C  c3 1a        subs       r3, r0, r3
0x437BBF2E  58 42        rsbs       r0, r3, #0
0x437BBF30  40 eb 03 00  adc.w      r0, r0, r3
0x437BBF34  14 e0        b          #0x437bbf60
0x437BBF36  0f 4b        ldr        r3, [pc, #0x3c]
0x437BBF38  96 f8 3e 00  ldrb.w     r0, [r6, #0x3e]
0x437BBF3C  e3 58        ldr        r3, [r4, r3]
0x437BBF3E  1b 7f        ldrb       r3, [r3, #0x1c]
0x437BBF40  01 2b        cmp        r3, #1
0x437BBF42  07 d1        bne        #0x437bbf54
0x437BBF44  96 f8 55 30  ldrb.w     r3, [r6, #0x55]
0x437BBF48  02 2b        cmp        r3, #2
```

### `0x437BBF78`

```text
0x437BBF78  02 4b        ldr        r3, [pc, #8]
0x437BBF7A  01 22        movs       r2, #1
0x437BBF7C  7b 44        add        r3, pc
0x437BBF7E  1a 70        strb       r2, [r3]
0x437BBF80  70 47        bx         lr
```

### `0x437BBF88`

```text
0x437BBF88  11 4b        ldr        r3, [pc, #0x44]
0x437BBF8A  00 88        ldrh       r0, [r0]
0x437BBF8C  7b 44        add        r3, pc
0x437BBF8E  1b 68        ldr        r3, [r3]
0x437BBF90  02 2b        cmp        r3, #2
0x437BBF92  40 f2 07 33  movw       r3, #0x307
0x437BBF96  0c d0        beq        #0x437bbfb2
0x437BBF98  99 42        cmp        r1, r3
0x437BBF9A  14 d0        beq        #0x437bbfc6
0x437BBF9C  01 d8        bhi        #0x437bbfa2
0x437BBF9E  05 3b        subs       r3, #5
0x437BBFA0  04 e0        b          #0x437bbfac
0x437BBFA2  40 f2 43 33  movw       r3, #0x343
0x437BBFA6  99 42        cmp        r1, r3
0x437BBFA8  0d d0        beq        #0x437bbfc6
0x437BBFAA  4a 33        adds       r3, #0x4a
0x437BBFAC  99 42        cmp        r1, r3
0x437BBFAE  0d d1        bne        #0x437bbfcc
0x437BBFB0  09 e0        b          #0x437bbfc6
0x437BBFB2  99 42        cmp        r1, r3
0x437BBFB4  09 d0        beq        #0x437bbfca
0x437BBFB6  40 f2 8d 33  movw       r3, #0x38d
0x437BBFBA  99 42        cmp        r1, r3
0x437BBFBC  05 d0        beq        #0x437bbfca
0x437BBFBE  8b 3b        subs       r3, #0x8b
0x437BBFC0  99 42        cmp        r1, r3
0x437BBFC2  03 d1        bne        #0x437bbfcc
0x437BBFC4  01 e0        b          #0x437bbfca
0x437BBFC6  03 20        movs       r0, #3
0x437BBFC8  70 47        bx         lr
```

### `0x437BC0C8`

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
```

### `0x4384648C`

```text
0x4384648C  2d e9 f0 4f  push.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x43846490  8b b0        sub        sp, #0x2c
0x43846492  07 46        mov        r7, r0
0x43846494  0c 46        mov        r4, r1
0x43846496  d1 f8 b4 02  ldr.w      r0, [r1, #0x2b4]
0x4384649A  1d 46        mov        r5, r3
0x4384649C  00 23        movs       r3, #0
0x4384649E  81 f8 49 30  strb.w     r3, [r1, #0x49]
0x438464A2  d1 f8 28 13  ldr.w      r1, [r1, #0x328]
0x438464A6  dd f8 50 80  ldr.w      r8, [sp, #0x50]
0x438464AA  09 92        str        r2, [sp, #0x24]
0x438464AC  dd f8 54 90  ldr.w      sb, [sp, #0x54]
0x438464B0  dd f8 60 b0  ldr.w      fp, [sp, #0x60]
0x438464B4  dd f8 68 a0  ldr.w      sl, [sp, #0x68]
0x438464B8  8e f2 dc f8  bl         #0x43ad4674
0x438464BC  2a 4e        ldr        r6, [pc, #0xa8]
0x438464BE  09 9a        ldr        r2, [sp, #0x24]
0x438464C0  7e 44        add        r6, pc
0x438464C2  02 28        cmp        r0, #2
0x438464C4  12 d1        bne        #0x438464ec
0x438464C6  17 9b        ldr        r3, [sp, #0x5c]
0x438464C8  20 46        mov        r0, r4
0x438464CA  51 46        mov        r1, sl
0x438464CC  cd f8 00 b0  str.w      fp, [sp]
0x438464D0  cd f8 04 90  str.w      sb, [sp, #4]
0x438464D4  04 93        str        r3, [sp, #0x10]
0x438464D6  19 9b        ldr        r3, [sp, #0x64]
0x438464D8  02 95        str        r5, [sp, #8]
0x438464DA  cd f8 0c 80  str.w      r8, [sp, #0xc]
0x438464DE  05 93        str        r3, [sp, #0x14]
0x438464E0  1b 9b        ldr        r3, [sp, #0x6c]
0x438464E2  06 93        str        r3, [sp, #0x18]
```

### `0x43846B80`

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
```

### `0x43ABA960`

```text
0x43ABA960  40 f2 13 33  movw       r3, #0x313
0x43ABA964  00 68        ldr        r0, [r0]
0x43ABA966  99 42        cmp        r1, r3
0x43ABA968  3b d0        beq        #0x43aba9e2
0x43ABA96A  18 d8        bhi        #0x43aba99e
0x43ABA96C  08 3b        subs       r3, #8
0x43ABA96E  99 42        cmp        r1, r3
0x43ABA970  45 d0        beq        #0x43aba9fe
0x43ABA972  09 d8        bhi        #0x43aba988
0x43ABA974  08 3b        subs       r3, #8
0x43ABA976  99 42        cmp        r1, r3
0x43ABA978  41 d0        beq        #0x43aba9fe
0x43ABA97A  02 33        adds       r3, #2
0x43ABA97C  99 42        cmp        r1, r3
0x43ABA97E  30 d0        beq        #0x43aba9e2
0x43ABA980  04 3b        subs       r3, #4
0x43ABA982  99 42        cmp        r1, r3
0x43ABA984  2b d1        bne        #0x43aba9de
0x43ABA986  2e e0        b          #0x43aba9e6
0x43ABA988  b1 f5 43 7f  cmp.w      r1, #0x30c
0x43ABA98C  27 d9        bls        #0x43aba9de
0x43ABA98E  40 f2 0e 33  movw       r3, #0x30e
0x43ABA992  99 42        cmp        r1, r3
0x43ABA994  25 d9        bls        #0x43aba9e2
0x43ABA996  b1 f5 44 7f  cmp.w      r1, #0x310
0x43ABA99A  20 d8        bhi        #0x43aba9de
0x43ABA99C  2d e0        b          #0x43aba9fa
0x43ABA99E  40 f2 2d 33  movw       r3, #0x32d
0x43ABA9A2  99 42        cmp        r1, r3
0x43ABA9A4  11 d8        bhi        #0x43aba9ca
0x43ABA9A6  b1 f5 4b 7f  cmp.w      r1, #0x32c
0x43ABA9AA  24 d2        bhs        #0x43aba9f6
```

### `0x43ABAA02`

```text
0x43ABAA02  70 47        bx         lr
```

### `0x43ABAA04`

```text
0x43ABAA04  40 f2 01 33  movw       r3, #0x301
0x43ABAA08  00 88        ldrh       r0, [r0]
0x43ABAA0A  99 42        cmp        r1, r3
0x43ABAA0C  35 d0        beq        #0x43abaa7a
0x43ABAA0E  b1 f5 49 7f  cmp.w      r1, #0x324
0x43ABAA12  16 d8        bhi        #0x43abaa42
0x43ABAA14  22 33        adds       r3, #0x22
0x43ABAA16  99 42        cmp        r1, r3
0x43ABAA18  24 d2        bhs        #0x43abaa64
0x43ABAA1A  b1 f5 48 7f  cmp.w      r1, #0x320
0x43ABAA1E  29 d0        beq        #0x43abaa74
0x43ABAA20  06 d8        bhi        #0x43abaa30
0x43ABAA22  21 3b        subs       r3, #0x21
0x43ABAA24  99 42        cmp        r1, r3
0x43ABAA26  23 d0        beq        #0x43abaa70
0x43ABAA28  05 33        adds       r3, #5
0x43ABAA2A  99 42        cmp        r1, r3
0x43ABAA2C  25 d1        bne        #0x43abaa7a
0x43ABAA2E  1f e0        b          #0x43abaa70
0x43ABAA30  40 f2 21 33  movw       r3, #0x321
0x43ABAA34  99 42        cmp        r1, r3
0x43ABAA36  1f d0        beq        #0x43abaa78
0x43ABAA38  01 33        adds       r3, #1
0x43ABAA3A  99 42        cmp        r1, r3
0x43ABAA3C  08 bf        it         eq
0x43ABAA3E  0d 20        moveq      r0, #0xd
0x43ABAA40  70 47        bx         lr
```

### `0x43ABAA7C`

```text
0x43ABAA7C  40 f2 07 33  movw       r3, #0x307
0x43ABAA80  00 68        ldr        r0, [r0]
0x43ABAA82  99 42        cmp        r1, r3
0x43ABAA84  17 d0        beq        #0x43abaab6
0x43ABAA86  06 d8        bhi        #0x43abaa96
0x43ABAA88  06 3b        subs       r3, #6
0x43ABAA8A  99 42        cmp        r1, r3
0x43ABAA8C  0f d0        beq        #0x43abaaae
0x43ABAA8E  01 33        adds       r3, #1
0x43ABAA90  99 42        cmp        r1, r3
0x43ABAA92  0a d1        bne        #0x43abaaaa
0x43ABAA94  0f e0        b          #0x43abaab6
0x43ABAA96  40 f2 27 33  movw       r3, #0x327
0x43ABAA9A  99 42        cmp        r1, r3
0x43ABAA9C  09 d0        beq        #0x43abaab2
0x43ABAA9E  b1 f5 60 7f  cmp.w      r1, #0x380
0x43ABAAA2  08 d0        beq        #0x43abaab6
0x43ABAAA4  01 3b        subs       r3, #1
0x43ABAAA6  99 42        cmp        r1, r3
0x43ABAAA8  07 d0        beq        #0x43abaaba
0x43ABAAAA  80 b2        uxth       r0, r0
0x43ABAAAC  70 47        bx         lr
```

### `0x43ABAABE`

```text
0x43ABAABE  64 23        movs       r3, #0x64
0x43ABAAC0  83 61        str        r3, [r0, #0x18]
0x43ABAAC2  70 47        bx         lr
```

### `0x43ABAAC4`

```text
0x43ABAAC4  40 f2 07 33  movw       r3, #0x307
0x43ABAAC8  00 68        ldr        r0, [r0]
0x43ABAACA  99 42        cmp        r1, r3
0x43ABAACC  12 d0        beq        #0x43abaaf4
0x43ABAACE  05 d8        bhi        #0x43abaadc
0x43ABAAD0  05 3b        subs       r3, #5
0x43ABAAD2  99 42        cmp        r1, r3
0x43ABAAD4  0e d0        beq        #0x43abaaf4
0x43ABAAD6  b1 f5 41 7f  cmp.w      r1, #0x304
0x43ABAADA  08 e0        b          #0x43abaaee
0x43ABAADC  40 f2 41 33  movw       r3, #0x341
0x43ABAAE0  99 42        cmp        r1, r3
0x43ABAAE2  07 d0        beq        #0x43abaaf4
0x43ABAAE4  44 33        adds       r3, #0x44
0x43ABAAE6  99 42        cmp        r1, r3
0x43ABAAE8  06 d0        beq        #0x43abaaf8
0x43ABAAEA  b1 f5 43 7f  cmp.w      r1, #0x30c
0x43ABAAEE  03 d0        beq        #0x43abaaf8
0x43ABAAF0  80 b2        uxth       r0, r0
0x43ABAAF2  70 47        bx         lr
```

### `0x43ABAAFC`

```text
0x43ABAAFC  2d e9 f0 47  push.w     {r4, r5, r6, r7, r8, sb, sl, lr}
0x43ABAB00  9a 46        mov        sl, r3
0x43ABAB02  d1 f8 f8 34  ldr.w      r3, [r1, #0x4f8]
0x43ABAB06  0c 46        mov        r4, r1
0x43ABAB08  dd f8 20 90  ldr.w      sb, [sp, #0x20]
0x43ABAB0C  02 2b        cmp        r3, #2
0x43ABAB0E  09 9e        ldr        r6, [sp, #0x24]
0x43ABAB10  0a 9f        ldr        r7, [sp, #0x28]
0x43ABAB12  0c 9d        ldr        r5, [sp, #0x30]
0x43ABAB14  dd f8 38 80  ldr.w      r8, [sp, #0x38]
0x43ABAB18  03 d1        bne        #0x43abab22
0x43ABAB1A  08 46        mov        r0, r1
0x43ABAB1C  31 46        mov        r1, r6
0x43ABAB1E  00 f0 d8 fc  bl         #0x43abb4d2
0x43ABAB22  cd f8 20 a0  str.w      sl, [sp, #0x20]
0x43ABAB26  20 46        mov        r0, r4
0x43ABAB28  cd f8 24 90  str.w      sb, [sp, #0x24]
0x43ABAB2C  41 46        mov        r1, r8
0x43ABAB2E  0a 96        str        r6, [sp, #0x28]
0x43ABAB30  3a 46        mov        r2, r7
0x43ABAB32  2b 46        mov        r3, r5
0x43ABAB34  bd e8 f0 47  pop.w      {r4, r5, r6, r7, r8, sb, sl, lr}
0x43ABAB38  76 f5 2c bd  b.w        #0x43831594
0x43ABAB3C  76 f5 d6 bb  b.w        #0x438312ec
0x43ABAB40  40 f2 27 33  movw       r3, #0x327
0x43ABAB44  00 68        ldr        r0, [r0]
0x43ABAB46  99 42        cmp        r1, r3
0x43ABAB48  0f d0        beq        #0x43abab6a
0x43ABAB4A  03 d8        bhi        #0x43abab54
0x43ABAB4C  26 3b        subs       r3, #0x26
0x43ABAB4E  99 42        cmp        r1, r3
0x43ABAB50  07 d1        bne        #0x43abab62
```

### `0x43ABAB3C`

```text
0x43ABAB3C  76 f5 d6 bb  b.w        #0x438312ec
0x43ABAB40  40 f2 27 33  movw       r3, #0x327
0x43ABAB44  00 68        ldr        r0, [r0]
0x43ABAB46  99 42        cmp        r1, r3
0x43ABAB48  0f d0        beq        #0x43abab6a
0x43ABAB4A  03 d8        bhi        #0x43abab54
0x43ABAB4C  26 3b        subs       r3, #0x26
0x43ABAB4E  99 42        cmp        r1, r3
0x43ABAB50  07 d1        bne        #0x43abab62
0x43ABAB52  08 e0        b          #0x43abab66
0x43ABAB54  40 f2 29 33  movw       r3, #0x329
0x43ABAB58  99 42        cmp        r1, r3
0x43ABAB5A  08 d0        beq        #0x43abab6e
0x43ABAB5C  02 33        adds       r3, #2
0x43ABAB5E  99 42        cmp        r1, r3
0x43ABAB60  07 d0        beq        #0x43abab72
0x43ABAB62  80 b2        uxth       r0, r0
0x43ABAB64  70 47        bx         lr
```

### `0x43ABAB40`

```text
0x43ABAB40  40 f2 27 33  movw       r3, #0x327
0x43ABAB44  00 68        ldr        r0, [r0]
0x43ABAB46  99 42        cmp        r1, r3
0x43ABAB48  0f d0        beq        #0x43abab6a
0x43ABAB4A  03 d8        bhi        #0x43abab54
0x43ABAB4C  26 3b        subs       r3, #0x26
0x43ABAB4E  99 42        cmp        r1, r3
0x43ABAB50  07 d1        bne        #0x43abab62
0x43ABAB52  08 e0        b          #0x43abab66
0x43ABAB54  40 f2 29 33  movw       r3, #0x329
0x43ABAB58  99 42        cmp        r1, r3
0x43ABAB5A  08 d0        beq        #0x43abab6e
0x43ABAB5C  02 33        adds       r3, #2
0x43ABAB5E  99 42        cmp        r1, r3
0x43ABAB60  07 d0        beq        #0x43abab72
0x43ABAB62  80 b2        uxth       r0, r0
0x43ABAB64  70 47        bx         lr
```

### `0x43ABAB7E`

```text
0x43ABAB7E  08 46        mov        r0, r1
0x43ABAB80  01 99        ldr        r1, [sp, #4]
0x43ABAB82  ff f7 f8 bf  b.w        #0x43abab76
0x43ABAB86  40 f2 0e 33  movw       r3, #0x30e
0x43ABAB8A  00 68        ldr        r0, [r0]
0x43ABAB8C  99 42        cmp        r1, r3
0x43ABAB8E  14 d8        bhi        #0x43ababba
0x43ABAB90  b1 f5 43 7f  cmp.w      r1, #0x30c
0x43ABAB94  25 d8        bhi        #0x43ababe2
0x43ABAB96  09 3b        subs       r3, #9
0x43ABAB98  99 42        cmp        r1, r3
0x43ABAB9A  22 d0        beq        #0x43ababe2
0x43ABAB9C  05 d8        bhi        #0x43ababaa
0x43ABAB9E  03 3b        subs       r3, #3
0x43ABABA0  99 42        cmp        r1, r3
0x43ABABA2  20 d0        beq        #0x43ababe6
0x43ABABA4  b1 f5 41 7f  cmp.w      r1, #0x304
0x43ABABA8  18 e0        b          #0x43ababdc
0x43ABABAA  40 f2 07 33  movw       r3, #0x307
0x43ABABAE  99 42        cmp        r1, r3
0x43ABABB0  19 d0        beq        #0x43ababe6
0x43ABABB2  1a d3        blo        #0x43ababea
0x43ABABB4  b1 f5 43 7f  cmp.w      r1, #0x30c
0x43ABABB8  10 e0        b          #0x43ababdc
0x43ABABBA  40 f2 82 33  movw       r3, #0x382
0x43ABABBE  99 42        cmp        r1, r3
0x43ABABC0  15 d0        beq        #0x43ababee
0x43ABABC2  05 d8        bhi        #0x43ababd0
0x43ABABC4  6f 3b        subs       r3, #0x6f
0x43ABABC6  99 42        cmp        r1, r3
0x43ABABC8  0b d0        beq        #0x43ababe2
0x43ABABCA  b1 f5 59 7f  cmp.w      r1, #0x364
```

### `0x43ABAB86`

```text
0x43ABAB86  40 f2 0e 33  movw       r3, #0x30e
0x43ABAB8A  00 68        ldr        r0, [r0]
0x43ABAB8C  99 42        cmp        r1, r3
0x43ABAB8E  14 d8        bhi        #0x43ababba
0x43ABAB90  b1 f5 43 7f  cmp.w      r1, #0x30c
0x43ABAB94  25 d8        bhi        #0x43ababe2
0x43ABAB96  09 3b        subs       r3, #9
0x43ABAB98  99 42        cmp        r1, r3
0x43ABAB9A  22 d0        beq        #0x43ababe2
0x43ABAB9C  05 d8        bhi        #0x43ababaa
0x43ABAB9E  03 3b        subs       r3, #3
0x43ABABA0  99 42        cmp        r1, r3
0x43ABABA2  20 d0        beq        #0x43ababe6
0x43ABABA4  b1 f5 41 7f  cmp.w      r1, #0x304
0x43ABABA8  18 e0        b          #0x43ababdc
0x43ABABAA  40 f2 07 33  movw       r3, #0x307
0x43ABABAE  99 42        cmp        r1, r3
0x43ABABB0  19 d0        beq        #0x43ababe6
0x43ABABB2  1a d3        blo        #0x43ababea
0x43ABABB4  b1 f5 43 7f  cmp.w      r1, #0x30c
0x43ABABB8  10 e0        b          #0x43ababdc
0x43ABABBA  40 f2 82 33  movw       r3, #0x382
0x43ABABBE  99 42        cmp        r1, r3
0x43ABABC0  15 d0        beq        #0x43ababee
0x43ABABC2  05 d8        bhi        #0x43ababd0
0x43ABABC4  6f 3b        subs       r3, #0x6f
0x43ABABC6  99 42        cmp        r1, r3
0x43ABABC8  0b d0        beq        #0x43ababe2
0x43ABABCA  b1 f5 59 7f  cmp.w      r1, #0x364
0x43ABABCE  05 e0        b          #0x43ababdc
0x43ABABD0  40 f2 85 33  movw       r3, #0x385
0x43ABABD4  99 42        cmp        r1, r3
```

### `0x43ABABF2`

```text
0x43ABABF2  10 b5        push       {r4, lr}
0x43ABABF4  03 98        ldr        r0, [sp, #0xc]
0x43ABABF6  02 9c        ldr        r4, [sp, #8]
0x43ABABF8  04 9a        ldr        r2, [sp, #0x10]
0x43ABABFA  02 93        str        r3, [sp, #8]
0x43ABABFC  04 90        str        r0, [sp, #0x10]
0x43ABABFE  08 46        mov        r0, r1
0x43ABAC00  03 94        str        r4, [sp, #0xc]
0x43ABAC02  08 99        ldr        r1, [sp, #0x20]
0x43ABAC04  06 9b        ldr        r3, [sp, #0x18]
0x43ABAC06  bd e8 10 40  pop.w      {r4, lr}
0x43ABAC0A  76 f5 c3 bc  b.w        #0x43831594
0x43ABAC0E  40 f2 27 33  movw       r3, #0x327
0x43ABAC12  00 68        ldr        r0, [r0]
0x43ABAC14  99 42        cmp        r1, r3
0x43ABAC16  13 d0        beq        #0x43abac40
0x43ABAC18  03 d8        bhi        #0x43abac22
0x43ABAC1A  26 3b        subs       r3, #0x26
0x43ABAC1C  99 42        cmp        r1, r3
0x43ABAC1E  07 d1        bne        #0x43abac30
0x43ABAC20  0a e0        b          #0x43abac38
0x43ABAC22  40 f2 29 33  movw       r3, #0x329
0x43ABAC26  99 42        cmp        r1, r3
0x43ABAC28  04 d0        beq        #0x43abac34
0x43ABAC2A  02 33        adds       r3, #2
0x43ABAC2C  99 42        cmp        r1, r3
0x43ABAC2E  05 d0        beq        #0x43abac3c
0x43ABAC30  80 b2        uxth       r0, r0
0x43ABAC32  70 47        bx         lr
```

### `0x43ABAC0E`

```text
0x43ABAC0E  40 f2 27 33  movw       r3, #0x327
0x43ABAC12  00 68        ldr        r0, [r0]
0x43ABAC14  99 42        cmp        r1, r3
0x43ABAC16  13 d0        beq        #0x43abac40
0x43ABAC18  03 d8        bhi        #0x43abac22
0x43ABAC1A  26 3b        subs       r3, #0x26
0x43ABAC1C  99 42        cmp        r1, r3
0x43ABAC1E  07 d1        bne        #0x43abac30
0x43ABAC20  0a e0        b          #0x43abac38
0x43ABAC22  40 f2 29 33  movw       r3, #0x329
0x43ABAC26  99 42        cmp        r1, r3
0x43ABAC28  04 d0        beq        #0x43abac34
0x43ABAC2A  02 33        adds       r3, #2
0x43ABAC2C  99 42        cmp        r1, r3
0x43ABAC2E  05 d0        beq        #0x43abac3c
0x43ABAC30  80 b2        uxth       r0, r0
0x43ABAC32  70 47        bx         lr
```

### `0x43ABAC44`

```text
0x43ABAC44  a1 f5 48 71  sub.w      r1, r1, #0x320
0x43ABAC48  03 68        ldr        r3, [r0]
0x43ABAC4A  03 39        subs       r1, #3
0x43ABAC4C  8a b2        uxth       r2, r1
0x43ABAC4E  0a 2a        cmp        r2, #0xa
0x43ABAC50  08 d8        bhi        #0x43abac64
0x43ABAC52  01 20        movs       r0, #1
0x43ABAC54  09 b2        sxth       r1, r1
0x43ABAC56  40 f2 03 62  movw       r2, #0x603
0x43ABAC5A  10 fa 01 f1  lsls.w     r1, r0, r1
0x43ABAC5E  01 ea 02 02  and.w      r2, r1, r2
0x43ABAC62  02 b9        cbnz       r2, #0x43abac66
0x43ABAC64  98 b2        uxth       r0, r3
0x43ABAC66  70 47        bx         lr
```

### `0x43AD8A20`

```text
0x43AD8A20  40 f2 02 33  movw       r3, #0x302
0x43AD8A24  00 68        ldr        r0, [r0]
0x43AD8A26  99 42        cmp        r1, r3
0x43AD8A28  11 d0        beq        #0x43ad8a4e
0x43AD8A2A  03 d8        bhi        #0x43ad8a34
0x43AD8A2C  01 3b        subs       r3, #1
0x43AD8A2E  99 42        cmp        r1, r3
0x43AD8A30  07 d1        bne        #0x43ad8a42
0x43AD8A32  08 e0        b          #0x43ad8a46
0x43AD8A34  40 f2 07 33  movw       r3, #0x307
0x43AD8A38  99 42        cmp        r1, r3
0x43AD8A3A  08 d0        beq        #0x43ad8a4e
0x43AD8A3C  20 33        adds       r3, #0x20
0x43AD8A3E  99 42        cmp        r1, r3
0x43AD8A40  03 d0        beq        #0x43ad8a4a
0x43AD8A42  80 b2        uxth       r0, r0
0x43AD8A44  70 47        bx         lr
```

### `0x43AD8A52`

```text
0x43AD8A52  2d e9 f0 4f  push.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x43AD8A56  95 b0        sub        sp, #0x54
0x43AD8A58  90 46        mov        r8, r2
0x43AD8A5A  0c 46        mov        r4, r1
0x43AD8A5C  1e 9a        ldr        r2, [sp, #0x78]
0x43AD8A5E  84 46        mov        ip, r0
0x43AD8A60  dd f8 8c a0  ldr.w      sl, [sp, #0x8c]
0x43AD8A64  08 46        mov        r0, r1
0x43AD8A66  dd f8 84 b0  ldr.w      fp, [sp, #0x84]
0x43AD8A6A  41 46        mov        r1, r8
0x43AD8A6C  0e 92        str        r2, [sp, #0x38]
0x43AD8A6E  99 46        mov        sb, r3
0x43AD8A70  1f 9a        ldr        r2, [sp, #0x7c]
0x43AD8A72  22 9e        ldr        r6, [sp, #0x88]
0x43AD8A74  24 9d        ldr        r5, [sp, #0x90]
0x43AD8A76  0d 92        str        r2, [sp, #0x34]
0x43AD8A78  20 9a        ldr        r2, [sp, #0x80]
0x43AD8A7A  27 9f        ldr        r7, [sp, #0x9c]
0x43AD8A7C  cd f8 0c b0  str.w      fp, [sp, #0xc]
0x43AD8A80  11 92        str        r2, [sp, #0x44]
0x43AD8A82  25 9a        ldr        r2, [sp, #0x94]
0x43AD8A84  05 96        str        r6, [sp, #0x14]
0x43AD8A86  0f 92        str        r2, [sp, #0x3c]
0x43AD8A88  26 9a        ldr        r2, [sp, #0x98]
0x43AD8A8A  10 92        str        r2, [sp, #0x40]
0x43AD8A8C  28 9a        ldr        r2, [sp, #0xa0]
0x43AD8A8E  12 92        str        r2, [sp, #0x48]
0x43AD8A90  29 9a        ldr        r2, [sp, #0xa4]
0x43AD8A92  13 92        str        r2, [sp, #0x4c]
0x43AD8A94  0e 9a        ldr        r2, [sp, #0x38]
0x43AD8A96  8d e8 04 04  stm.w      sp, {r2, sl}
0x43AD8A9A  11 9a        ldr        r2, [sp, #0x44]
```

### `0x43AD8BCA`

```text
0x43AD8BCA  00 68        ldr        r0, [r0]
0x43AD8BCC  40 f2 01 33  movw       r3, #0x301
0x43AD8BD0  99 42        cmp        r1, r3
0x43AD8BD2  14 bf        ite        ne
0x43AD8BD4  80 b2        uxthne     r0, r0
0x43AD8BD6  00 20        moveq      r0, #0
0x43AD8BD8  70 47        bx         lr
```

### `0x43AD8BF4`

```text
0x43AD8BF4  08 46        mov        r0, r1
0x43AD8BF6  01 99        ldr        r1, [sp, #4]
0x43AD8BF8  ff f7 ef bf  b.w        #0x43ad8bda
0x43AD8BFC  70 47        bx         lr
```

### `0x43AD8BFC`

```text
0x43AD8BFC  70 47        bx         lr
```

### `0x43AD8BFE`

```text
0x43AD8BFE  40 f2 0b 33  movw       r3, #0x30b
0x43AD8C02  00 68        ldr        r0, [r0]
0x43AD8C04  99 42        cmp        r1, r3
0x43AD8C06  33 d0        beq        #0x43ad8c70
0x43AD8C08  13 d8        bhi        #0x43ad8c32
0x43AD8C0A  08 3b        subs       r3, #8
0x43AD8C0C  99 42        cmp        r1, r3
0x43AD8C0E  2f d0        beq        #0x43ad8c70
0x43AD8C10  06 d8        bhi        #0x43ad8c20
0x43AD8C12  02 3b        subs       r3, #2
0x43AD8C14  99 42        cmp        r1, r3
0x43AD8C16  27 d0        beq        #0x43ad8c68
0x43AD8C18  01 33        adds       r3, #1
0x43AD8C1A  99 42        cmp        r1, r3
0x43AD8C1C  20 d1        bne        #0x43ad8c60
0x43AD8C1E  2f e0        b          #0x43ad8c80
0x43AD8C20  b1 f5 41 7f  cmp.w      r1, #0x304
0x43AD8C24  2a d0        beq        #0x43ad8c7c
0x43AD8C26  a1 f5 40 71  sub.w      r1, r1, #0x300
0x43AD8C2A  07 39        subs       r1, #7
0x43AD8C2C  01 29        cmp        r1, #1
0x43AD8C2E  17 d8        bhi        #0x43ad8c60
0x43AD8C30  26 e0        b          #0x43ad8c80
0x43AD8C32  40 f2 29 33  movw       r3, #0x329
0x43AD8C36  99 42        cmp        r1, r3
0x43AD8C38  1c d0        beq        #0x43ad8c74
0x43AD8C3A  09 d8        bhi        #0x43ad8c50
0x43AD8C3C  06 3b        subs       r3, #6
0x43AD8C3E  99 42        cmp        r1, r3
0x43AD8C40  0e d3        blo        #0x43ad8c60
0x43AD8C42  b1 f5 49 7f  cmp.w      r1, #0x324
0x43AD8C46  11 d9        bls        #0x43ad8c6c
```

### `0x43AD8C84`

```text
0x43AD8C84  a1 f5 48 71  sub.w      r1, r1, #0x320
0x43AD8C88  00 68        ldr        r0, [r0]
0x43AD8C8A  01 39        subs       r1, #1
0x43AD8C8C  0c 29        cmp        r1, #0xc
0x43AD8C8E  08 d8        bhi        #0x43ad8ca2
0x43AD8C90  df e8 01 f0  tbb        [pc, r1]
0x43AD8C94  0f 07        lsls       r7, r1, #0x1c
0x43AD8C96  09 09        lsrs       r1, r1, #4
0x43AD8C98  07 07        lsls       r7, r0, #0x1c
0x43AD8C9A  0b 07        lsls       r3, r1, #0x1c
0x43AD8C9C  0d 07        lsls       r5, r1, #0x1c
0x43AD8C9E  07 09        lsrs       r7, r0, #4
0x43AD8CA0  09 00        movs       r1, r1
0x43AD8CA2  80 b2        uxth       r0, r0
0x43AD8CA4  70 47        bx         lr
```

### `0x43AD8CB6`

```text
0x43AD8CB6  6d f5 d3 be  b.w        #0x43846a60
0x43AD8CBA  40 f2 29 33  movw       r3, #0x329
0x43AD8CBE  00 68        ldr        r0, [r0]
0x43AD8CC0  99 42        cmp        r1, r3
0x43AD8CC2  18 d0        beq        #0x43ad8cf6
0x43AD8CC4  0d d8        bhi        #0x43ad8ce2
0x43AD8CC6  b1 f5 49 7f  cmp.w      r1, #0x324
0x43AD8CCA  06 d8        bhi        #0x43ad8cda
0x43AD8CCC  06 3b        subs       r3, #6
0x43AD8CCE  99 42        cmp        r1, r3
0x43AD8CD0  19 d2        bhs        #0x43ad8d06
0x43AD8CD2  22 3b        subs       r3, #0x22
0x43AD8CD4  99 42        cmp        r1, r3
0x43AD8CD6  0c d1        bne        #0x43ad8cf2
0x43AD8CD8  17 e0        b          #0x43ad8d0a
0x43AD8CDA  b1 f5 4a 7f  cmp.w      r1, #0x328
0x43AD8CDE  08 d1        bne        #0x43ad8cf2
0x43AD8CE0  0b e0        b          #0x43ad8cfa
0x43AD8CE2  40 f2 2b 33  movw       r3, #0x32b
0x43AD8CE6  99 42        cmp        r1, r3
0x43AD8CE8  09 d0        beq        #0x43ad8cfe
0x43AD8CEA  0a d3        blo        #0x43ad8d02
0x43AD8CEC  02 33        adds       r3, #2
0x43AD8CEE  99 42        cmp        r1, r3
0x43AD8CF0  09 d9        bls        #0x43ad8d06
0x43AD8CF2  80 b2        uxth       r0, r0
0x43AD8CF4  70 47        bx         lr
```

### `0x43AD8CBA`

```text
0x43AD8CBA  40 f2 29 33  movw       r3, #0x329
0x43AD8CBE  00 68        ldr        r0, [r0]
0x43AD8CC0  99 42        cmp        r1, r3
0x43AD8CC2  18 d0        beq        #0x43ad8cf6
0x43AD8CC4  0d d8        bhi        #0x43ad8ce2
0x43AD8CC6  b1 f5 49 7f  cmp.w      r1, #0x324
0x43AD8CCA  06 d8        bhi        #0x43ad8cda
0x43AD8CCC  06 3b        subs       r3, #6
0x43AD8CCE  99 42        cmp        r1, r3
0x43AD8CD0  19 d2        bhs        #0x43ad8d06
0x43AD8CD2  22 3b        subs       r3, #0x22
0x43AD8CD4  99 42        cmp        r1, r3
0x43AD8CD6  0c d1        bne        #0x43ad8cf2
0x43AD8CD8  17 e0        b          #0x43ad8d0a
0x43AD8CDA  b1 f5 4a 7f  cmp.w      r1, #0x328
0x43AD8CDE  08 d1        bne        #0x43ad8cf2
0x43AD8CE0  0b e0        b          #0x43ad8cfa
0x43AD8CE2  40 f2 2b 33  movw       r3, #0x32b
0x43AD8CE6  99 42        cmp        r1, r3
0x43AD8CE8  09 d0        beq        #0x43ad8cfe
0x43AD8CEA  0a d3        blo        #0x43ad8d02
0x43AD8CEC  02 33        adds       r3, #2
0x43AD8CEE  99 42        cmp        r1, r3
0x43AD8CF0  09 d9        bls        #0x43ad8d06
0x43AD8CF2  80 b2        uxth       r0, r0
0x43AD8CF4  70 47        bx         lr
```

### `0x43AD8D0E`

```text
0x43AD8D0E  40 f2 25 33  movw       r3, #0x325
0x43AD8D12  00 68        ldr        r0, [r0]
0x43AD8D14  99 42        cmp        r1, r3
0x43AD8D16  14 d0        beq        #0x43ad8d42
0x43AD8D18  09 d8        bhi        #0x43ad8d2e
0x43AD8D1A  23 3b        subs       r3, #0x23
0x43AD8D1C  99 42        cmp        r1, r3
0x43AD8D1E  16 d0        beq        #0x43ad8d4e
0x43AD8D20  05 33        adds       r3, #5
0x43AD8D22  99 42        cmp        r1, r3
0x43AD8D24  13 d0        beq        #0x43ad8d4e
0x43AD8D26  06 3b        subs       r3, #6
0x43AD8D28  99 42        cmp        r1, r3
0x43AD8D2A  08 d1        bne        #0x43ad8d3e
0x43AD8D2C  0b e0        b          #0x43ad8d46
0x43AD8D2E  40 f2 27 33  movw       r3, #0x327
0x43AD8D32  99 42        cmp        r1, r3
0x43AD8D34  09 d0        beq        #0x43ad8d4a
0x43AD8D36  0c d3        blo        #0x43ad8d52
0x43AD8D38  b1 f5 60 7f  cmp.w      r1, #0x380
0x43AD8D3C  07 d0        beq        #0x43ad8d4e
0x43AD8D3E  80 b2        uxth       r0, r0
0x43AD8D40  70 47        bx         lr
```

### `0x43AD8D9E`

```text
0x43AD8D9E  2d e9 f0 4f  push.w     {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x43AD8DA2  8f b0        sub        sp, #0x3c
0x43AD8DA4  17 46        mov        r7, r2
0x43AD8DA6  0c 46        mov        r4, r1
0x43AD8DA8  19 9a        ldr        r2, [sp, #0x64]
0x43AD8DAA  1e 46        mov        r6, r3
0x43AD8DAC  dd f8 60 b0  ldr.w      fp, [sp, #0x60]
0x43AD8DB0  dd f8 6c a0  ldr.w      sl, [sp, #0x6c]
0x43AD8DB4  09 92        str        r2, [sp, #0x24]
0x43AD8DB6  1a 9a        ldr        r2, [sp, #0x68]
0x43AD8DB8  dd f8 70 90  ldr.w      sb, [sp, #0x70]
0x43AD8DBC  dd f8 74 80  ldr.w      r8, [sp, #0x74]
0x43AD8DC0  0a 92        str        r2, [sp, #0x28]
0x43AD8DC2  1f 9a        ldr        r2, [sp, #0x7c]
0x43AD8DC4  1e 9d        ldr        r5, [sp, #0x78]
0x43AD8DC6  0b 92        str        r2, [sp, #0x2c]
0x43AD8DC8  20 9a        ldr        r2, [sp, #0x80]
0x43AD8DCA  0c 92        str        r2, [sp, #0x30]
0x43AD8DCC  22 9a        ldr        r2, [sp, #0x88]
0x43AD8DCE  0d 92        str        r2, [sp, #0x34]
0x43AD8DD0  d1 f8 f8 24  ldr.w      r2, [r1, #0x4f8]
0x43AD8DD4  00 2a        cmp        r2, #0
0x43AD8DD6  3b d1        bne        #0x43ad8e50
0x43AD8DD8  08 46        mov        r0, r1
0x43AD8DDA  ff f7 bc ff  bl         #0x43ad8d56
0x43AD8DDE  e3 7a        ldrb       r3, [r4, #0xb]
0x43AD8DE0  01 2b        cmp        r3, #1
0x43AD8DE2  2a d1        bne        #0x43ad8e3a
0x43AD8DE4  20 46        mov        r0, r4
0x43AD8DE6  29 46        mov        r1, r5
0x43AD8DE8  0d 9a        ldr        r2, [sp, #0x34]
0x43AD8DEA  3b 46        mov        r3, r7
```

### `0x43AD8EDC`

```text
0x43AD8EDC  40 f2 0b 33  movw       r3, #0x30b
0x43AD8EE0  00 68        ldr        r0, [r0]
0x43AD8EE2  99 42        cmp        r1, r3
0x43AD8EE4  2b d0        beq        #0x43ad8f3e
0x43AD8EE6  12 d8        bhi        #0x43ad8f0e
0x43AD8EE8  06 3b        subs       r3, #6
0x43AD8EEA  99 42        cmp        r1, r3
0x43AD8EEC  2b d0        beq        #0x43ad8f46
0x43AD8EEE  06 d8        bhi        #0x43ad8efe
0x43AD8EF0  03 3b        subs       r3, #3
0x43AD8EF2  99 42        cmp        r1, r3
0x43AD8EF4  1f d0        beq        #0x43ad8f36
0x43AD8EF6  01 33        adds       r3, #1
0x43AD8EF8  99 42        cmp        r1, r3
0x43AD8EFA  1a d1        bne        #0x43ad8f32
0x43AD8EFC  1f e0        b          #0x43ad8f3e
0x43AD8EFE  40 f2 06 33  movw       r3, #0x306
0x43AD8F02  99 42        cmp        r1, r3
0x43AD8F04  19 d0        beq        #0x43ad8f3a
0x43AD8F06  01 33        adds       r3, #1
0x43AD8F08  99 42        cmp        r1, r3
0x43AD8F0A  12 d1        bne        #0x43ad8f32
0x43AD8F0C  13 e0        b          #0x43ad8f36
0x43AD8F0E  40 f2 13 33  movw       r3, #0x313
0x43AD8F12  99 42        cmp        r1, r3
0x43AD8F14  17 d0        beq        #0x43ad8f46
0x43AD8F16  05 d8        bhi        #0x43ad8f24
0x43AD8F18  a1 f5 42 71  sub.w      r1, r1, #0x308
0x43AD8F1C  05 39        subs       r1, #5
0x43AD8F1E  01 29        cmp        r1, #1
0x43AD8F20  07 d8        bhi        #0x43ad8f32
0x43AD8F22  10 e0        b          #0x43ad8f46
```

### `0x43AD8F4A`

```text
0x43AD8F4A  b1 f5 4a 7f  cmp.w      r1, #0x328
0x43AD8F4E  00 68        ldr        r0, [r0]
0x43AD8F50  13 d0        beq        #0x43ad8f7a
0x43AD8F52  07 d8        bhi        #0x43ad8f64
0x43AD8F54  40 f2 01 33  movw       r3, #0x301
0x43AD8F58  99 42        cmp        r1, r3
0x43AD8F5A  0c d0        beq        #0x43ad8f76
0x43AD8F5C  26 33        adds       r3, #0x26
0x43AD8F5E  99 42        cmp        r1, r3
0x43AD8F60  07 d1        bne        #0x43ad8f72
0x43AD8F62  10 e0        b          #0x43ad8f86
0x43AD8F64  40 f2 2a 33  movw       r3, #0x32a
0x43AD8F68  99 42        cmp        r1, r3
0x43AD8F6A  0a d0        beq        #0x43ad8f82
0x43AD8F6C  01 33        adds       r3, #1
0x43AD8F6E  99 42        cmp        r1, r3
0x43AD8F70  05 d0        beq        #0x43ad8f7e
0x43AD8F72  80 b2        uxth       r0, r0
0x43AD8F74  70 47        bx         lr
```

### `0x43AD8F8A`

```text
0x43AD8F8A  a1 f5 48 71  sub.w      r1, r1, #0x320
0x43AD8F8E  03 68        ldr        r3, [r0]
0x43AD8F90  02 39        subs       r1, #2
0x43AD8F92  8a b2        uxth       r2, r1
0x43AD8F94  0b 2a        cmp        r2, #0xb
0x43AD8F96  0b d8        bhi        #0x43ad8fb0
0x43AD8F98  01 20        movs       r0, #1
0x43AD8F9A  09 b2        sxth       r1, r1
0x43AD8F9C  40 f6 06 42  movw       r2, #0xc06
0x43AD8FA0  10 fa 01 f1  lsls.w     r1, r0, r1
0x43AD8FA4  01 ea 02 02  and.w      r2, r1, r2
0x43AD8FA8  2a b9        cbnz       r2, #0x43ad8fb6
0x43AD8FAA  11 f0 01 0f  tst.w      r1, #1
0x43AD8FAE  01 d1        bne        #0x43ad8fb4
0x43AD8FB0  98 b2        uxth       r0, r3
0x43AD8FB2  70 47        bx         lr
```

### `0x43E89948`

```text
0x43E89948  00 00        movs       r0, r0
0x43E8994A  00 00        movs       r0, r0
0x43E8994C  00 00        movs       r0, r0
0x43E8994E  00 00        movs       r0, r0
0x43E89950  00 00        movs       r0, r0
0x43E89952  00 00        movs       r0, r0
0x43E89954  00 00        movs       r0, r0
0x43E89956  00 00        movs       r0, r0
0x43E89958  00 00        movs       r0, r0
0x43E8995A  00 00        movs       r0, r0
0x43E8995C  00 00        movs       r0, r0
0x43E8995E  00 00        movs       r0, r0
0x43E89960  00 00        movs       r0, r0
0x43E89962  00 00        movs       r0, r0
0x43E89964  00 00        movs       r0, r0
0x43E89966  00 00        movs       r0, r0
0x43E89968  00 00        movs       r0, r0
0x43E8996A  00 00        movs       r0, r0
0x43E8996C  00 00        movs       r0, r0
0x43E8996E  00 00        movs       r0, r0
0x43E89970  00 00        movs       r0, r0
0x43E89972  00 00        movs       r0, r0
0x43E89974  00 00        movs       r0, r0
0x43E89976  00 00        movs       r0, r0
0x43E89978  00 00        movs       r0, r0
0x43E8997A  00 00        movs       r0, r0
0x43E8997C  00 00        movs       r0, r0
0x43E8997E  00 00        movs       r0, r0
0x43E89980  00 00        movs       r0, r0
0x43E89982  00 00        movs       r0, r0
0x43E89984  00 00        movs       r0, r0
0x43E89986  00 00        movs       r0, r0
```

### `0x43E8994A`

```text
0x43E8994A  00 00        movs       r0, r0
0x43E8994C  00 00        movs       r0, r0
0x43E8994E  00 00        movs       r0, r0
0x43E89950  00 00        movs       r0, r0
0x43E89952  00 00        movs       r0, r0
0x43E89954  00 00        movs       r0, r0
0x43E89956  00 00        movs       r0, r0
0x43E89958  00 00        movs       r0, r0
0x43E8995A  00 00        movs       r0, r0
0x43E8995C  00 00        movs       r0, r0
0x43E8995E  00 00        movs       r0, r0
0x43E89960  00 00        movs       r0, r0
0x43E89962  00 00        movs       r0, r0
0x43E89964  00 00        movs       r0, r0
0x43E89966  00 00        movs       r0, r0
0x43E89968  00 00        movs       r0, r0
0x43E8996A  00 00        movs       r0, r0
0x43E8996C  00 00        movs       r0, r0
0x43E8996E  00 00        movs       r0, r0
0x43E89970  00 00        movs       r0, r0
0x43E89972  00 00        movs       r0, r0
0x43E89974  00 00        movs       r0, r0
0x43E89976  00 00        movs       r0, r0
0x43E89978  00 00        movs       r0, r0
0x43E8997A  00 00        movs       r0, r0
0x43E8997C  00 00        movs       r0, r0
0x43E8997E  00 00        movs       r0, r0
0x43E89980  00 00        movs       r0, r0
0x43E89982  00 00        movs       r0, r0
0x43E89984  00 00        movs       r0, r0
0x43E89986  00 00        movs       r0, r0
0x43E89988  00 00        movs       r0, r0
```

### `0x43E8994C`

```text
0x43E8994C  00 00        movs       r0, r0
0x43E8994E  00 00        movs       r0, r0
0x43E89950  00 00        movs       r0, r0
0x43E89952  00 00        movs       r0, r0
0x43E89954  00 00        movs       r0, r0
0x43E89956  00 00        movs       r0, r0
0x43E89958  00 00        movs       r0, r0
0x43E8995A  00 00        movs       r0, r0
0x43E8995C  00 00        movs       r0, r0
0x43E8995E  00 00        movs       r0, r0
0x43E89960  00 00        movs       r0, r0
0x43E89962  00 00        movs       r0, r0
0x43E89964  00 00        movs       r0, r0
0x43E89966  00 00        movs       r0, r0
0x43E89968  00 00        movs       r0, r0
0x43E8996A  00 00        movs       r0, r0
0x43E8996C  00 00        movs       r0, r0
0x43E8996E  00 00        movs       r0, r0
0x43E89970  00 00        movs       r0, r0
0x43E89972  00 00        movs       r0, r0
0x43E89974  00 00        movs       r0, r0
0x43E89976  00 00        movs       r0, r0
0x43E89978  00 00        movs       r0, r0
0x43E8997A  00 00        movs       r0, r0
0x43E8997C  00 00        movs       r0, r0
0x43E8997E  00 00        movs       r0, r0
0x43E89980  00 00        movs       r0, r0
0x43E89982  00 00        movs       r0, r0
0x43E89984  00 00        movs       r0, r0
0x43E89986  00 00        movs       r0, r0
0x43E89988  00 00        movs       r0, r0
0x43E8998A  00 00        movs       r0, r0
```

### `0x43E8994E`

```text
0x43E8994E  00 00        movs       r0, r0
0x43E89950  00 00        movs       r0, r0
0x43E89952  00 00        movs       r0, r0
0x43E89954  00 00        movs       r0, r0
0x43E89956  00 00        movs       r0, r0
0x43E89958  00 00        movs       r0, r0
0x43E8995A  00 00        movs       r0, r0
0x43E8995C  00 00        movs       r0, r0
0x43E8995E  00 00        movs       r0, r0
0x43E89960  00 00        movs       r0, r0
0x43E89962  00 00        movs       r0, r0
0x43E89964  00 00        movs       r0, r0
0x43E89966  00 00        movs       r0, r0
0x43E89968  00 00        movs       r0, r0
0x43E8996A  00 00        movs       r0, r0
0x43E8996C  00 00        movs       r0, r0
0x43E8996E  00 00        movs       r0, r0
0x43E89970  00 00        movs       r0, r0
0x43E89972  00 00        movs       r0, r0
0x43E89974  00 00        movs       r0, r0
0x43E89976  00 00        movs       r0, r0
0x43E89978  00 00        movs       r0, r0
0x43E8997A  00 00        movs       r0, r0
0x43E8997C  00 00        movs       r0, r0
0x43E8997E  00 00        movs       r0, r0
0x43E89980  00 00        movs       r0, r0
0x43E89982  00 00        movs       r0, r0
0x43E89984  00 00        movs       r0, r0
0x43E89986  00 00        movs       r0, r0
0x43E89988  00 00        movs       r0, r0
0x43E8998A  00 00        movs       r0, r0
0x43E8998C  00 00        movs       r0, r0
```

### `0x43E89950`

```text
0x43E89950  00 00        movs       r0, r0
0x43E89952  00 00        movs       r0, r0
0x43E89954  00 00        movs       r0, r0
0x43E89956  00 00        movs       r0, r0
0x43E89958  00 00        movs       r0, r0
0x43E8995A  00 00        movs       r0, r0
0x43E8995C  00 00        movs       r0, r0
0x43E8995E  00 00        movs       r0, r0
0x43E89960  00 00        movs       r0, r0
0x43E89962  00 00        movs       r0, r0
0x43E89964  00 00        movs       r0, r0
0x43E89966  00 00        movs       r0, r0
0x43E89968  00 00        movs       r0, r0
0x43E8996A  00 00        movs       r0, r0
0x43E8996C  00 00        movs       r0, r0
0x43E8996E  00 00        movs       r0, r0
0x43E89970  00 00        movs       r0, r0
0x43E89972  00 00        movs       r0, r0
0x43E89974  00 00        movs       r0, r0
0x43E89976  00 00        movs       r0, r0
0x43E89978  00 00        movs       r0, r0
0x43E8997A  00 00        movs       r0, r0
0x43E8997C  00 00        movs       r0, r0
0x43E8997E  00 00        movs       r0, r0
0x43E89980  00 00        movs       r0, r0
0x43E89982  00 00        movs       r0, r0
0x43E89984  00 00        movs       r0, r0
0x43E89986  00 00        movs       r0, r0
0x43E89988  00 00        movs       r0, r0
0x43E8998A  00 00        movs       r0, r0
0x43E8998C  00 00        movs       r0, r0
0x43E8998E  00 00        movs       r0, r0
```

### `0x43E89952`

```text
0x43E89952  00 00        movs       r0, r0
0x43E89954  00 00        movs       r0, r0
0x43E89956  00 00        movs       r0, r0
0x43E89958  00 00        movs       r0, r0
0x43E8995A  00 00        movs       r0, r0
0x43E8995C  00 00        movs       r0, r0
0x43E8995E  00 00        movs       r0, r0
0x43E89960  00 00        movs       r0, r0
0x43E89962  00 00        movs       r0, r0
0x43E89964  00 00        movs       r0, r0
0x43E89966  00 00        movs       r0, r0
0x43E89968  00 00        movs       r0, r0
0x43E8996A  00 00        movs       r0, r0
0x43E8996C  00 00        movs       r0, r0
0x43E8996E  00 00        movs       r0, r0
0x43E89970  00 00        movs       r0, r0
0x43E89972  00 00        movs       r0, r0
0x43E89974  00 00        movs       r0, r0
0x43E89976  00 00        movs       r0, r0
0x43E89978  00 00        movs       r0, r0
0x43E8997A  00 00        movs       r0, r0
0x43E8997C  00 00        movs       r0, r0
0x43E8997E  00 00        movs       r0, r0
0x43E89980  00 00        movs       r0, r0
0x43E89982  00 00        movs       r0, r0
0x43E89984  00 00        movs       r0, r0
0x43E89986  00 00        movs       r0, r0
0x43E89988  00 00        movs       r0, r0
0x43E8998A  00 00        movs       r0, r0
0x43E8998C  00 00        movs       r0, r0
0x43E8998E  00 00        movs       r0, r0
0x43E89990  00 00        movs       r0, r0
```

### `0x43E89954`

```text
0x43E89954  00 00        movs       r0, r0
0x43E89956  00 00        movs       r0, r0
0x43E89958  00 00        movs       r0, r0
0x43E8995A  00 00        movs       r0, r0
0x43E8995C  00 00        movs       r0, r0
0x43E8995E  00 00        movs       r0, r0
0x43E89960  00 00        movs       r0, r0
0x43E89962  00 00        movs       r0, r0
0x43E89964  00 00        movs       r0, r0
0x43E89966  00 00        movs       r0, r0
0x43E89968  00 00        movs       r0, r0
0x43E8996A  00 00        movs       r0, r0
0x43E8996C  00 00        movs       r0, r0
0x43E8996E  00 00        movs       r0, r0
0x43E89970  00 00        movs       r0, r0
0x43E89972  00 00        movs       r0, r0
0x43E89974  00 00        movs       r0, r0
0x43E89976  00 00        movs       r0, r0
0x43E89978  00 00        movs       r0, r0
0x43E8997A  00 00        movs       r0, r0
0x43E8997C  00 00        movs       r0, r0
0x43E8997E  00 00        movs       r0, r0
0x43E89980  00 00        movs       r0, r0
0x43E89982  00 00        movs       r0, r0
0x43E89984  00 00        movs       r0, r0
0x43E89986  00 00        movs       r0, r0
0x43E89988  00 00        movs       r0, r0
0x43E8998A  00 00        movs       r0, r0
0x43E8998C  00 00        movs       r0, r0
0x43E8998E  00 00        movs       r0, r0
0x43E89990  00 00        movs       r0, r0
0x43E89992  00 00        movs       r0, r0
```

### `0x43E89956`

```text
0x43E89956  00 00        movs       r0, r0
0x43E89958  00 00        movs       r0, r0
0x43E8995A  00 00        movs       r0, r0
0x43E8995C  00 00        movs       r0, r0
0x43E8995E  00 00        movs       r0, r0
0x43E89960  00 00        movs       r0, r0
0x43E89962  00 00        movs       r0, r0
0x43E89964  00 00        movs       r0, r0
0x43E89966  00 00        movs       r0, r0
0x43E89968  00 00        movs       r0, r0
0x43E8996A  00 00        movs       r0, r0
0x43E8996C  00 00        movs       r0, r0
0x43E8996E  00 00        movs       r0, r0
0x43E89970  00 00        movs       r0, r0
0x43E89972  00 00        movs       r0, r0
0x43E89974  00 00        movs       r0, r0
0x43E89976  00 00        movs       r0, r0
0x43E89978  00 00        movs       r0, r0
0x43E8997A  00 00        movs       r0, r0
0x43E8997C  00 00        movs       r0, r0
0x43E8997E  00 00        movs       r0, r0
0x43E89980  00 00        movs       r0, r0
0x43E89982  00 00        movs       r0, r0
0x43E89984  00 00        movs       r0, r0
0x43E89986  00 00        movs       r0, r0
0x43E89988  00 00        movs       r0, r0
0x43E8998A  00 00        movs       r0, r0
0x43E8998C  00 00        movs       r0, r0
0x43E8998E  00 00        movs       r0, r0
0x43E89990  00 00        movs       r0, r0
0x43E89992  00 00        movs       r0, r0
0x43E89994  00 00        movs       r0, r0
```

### `0x43E89958`

```text
0x43E89958  00 00        movs       r0, r0
0x43E8995A  00 00        movs       r0, r0
0x43E8995C  00 00        movs       r0, r0
0x43E8995E  00 00        movs       r0, r0
0x43E89960  00 00        movs       r0, r0
0x43E89962  00 00        movs       r0, r0
0x43E89964  00 00        movs       r0, r0
0x43E89966  00 00        movs       r0, r0
0x43E89968  00 00        movs       r0, r0
0x43E8996A  00 00        movs       r0, r0
0x43E8996C  00 00        movs       r0, r0
0x43E8996E  00 00        movs       r0, r0
0x43E89970  00 00        movs       r0, r0
0x43E89972  00 00        movs       r0, r0
0x43E89974  00 00        movs       r0, r0
0x43E89976  00 00        movs       r0, r0
0x43E89978  00 00        movs       r0, r0
0x43E8997A  00 00        movs       r0, r0
0x43E8997C  00 00        movs       r0, r0
0x43E8997E  00 00        movs       r0, r0
0x43E89980  00 00        movs       r0, r0
0x43E89982  00 00        movs       r0, r0
0x43E89984  00 00        movs       r0, r0
0x43E89986  00 00        movs       r0, r0
0x43E89988  00 00        movs       r0, r0
0x43E8998A  00 00        movs       r0, r0
0x43E8998C  00 00        movs       r0, r0
0x43E8998E  00 00        movs       r0, r0
0x43E89990  00 00        movs       r0, r0
0x43E89992  00 00        movs       r0, r0
0x43E89994  00 00        movs       r0, r0
0x43E89996  00 00        movs       r0, r0
```

### `0x43E8995A`

```text
0x43E8995A  00 00        movs       r0, r0
0x43E8995C  00 00        movs       r0, r0
0x43E8995E  00 00        movs       r0, r0
0x43E89960  00 00        movs       r0, r0
0x43E89962  00 00        movs       r0, r0
0x43E89964  00 00        movs       r0, r0
0x43E89966  00 00        movs       r0, r0
0x43E89968  00 00        movs       r0, r0
0x43E8996A  00 00        movs       r0, r0
0x43E8996C  00 00        movs       r0, r0
0x43E8996E  00 00        movs       r0, r0
0x43E89970  00 00        movs       r0, r0
0x43E89972  00 00        movs       r0, r0
0x43E89974  00 00        movs       r0, r0
0x43E89976  00 00        movs       r0, r0
0x43E89978  00 00        movs       r0, r0
0x43E8997A  00 00        movs       r0, r0
0x43E8997C  00 00        movs       r0, r0
0x43E8997E  00 00        movs       r0, r0
0x43E89980  00 00        movs       r0, r0
0x43E89982  00 00        movs       r0, r0
0x43E89984  00 00        movs       r0, r0
0x43E89986  00 00        movs       r0, r0
0x43E89988  00 00        movs       r0, r0
0x43E8998A  00 00        movs       r0, r0
0x43E8998C  00 00        movs       r0, r0
0x43E8998E  00 00        movs       r0, r0
0x43E89990  00 00        movs       r0, r0
0x43E89992  00 00        movs       r0, r0
0x43E89994  00 00        movs       r0, r0
0x43E89996  00 00        movs       r0, r0
0x43E89998  00 00        movs       r0, r0
```

### `0x43E8995C`

```text
0x43E8995C  00 00        movs       r0, r0
0x43E8995E  00 00        movs       r0, r0
0x43E89960  00 00        movs       r0, r0
0x43E89962  00 00        movs       r0, r0
0x43E89964  00 00        movs       r0, r0
0x43E89966  00 00        movs       r0, r0
0x43E89968  00 00        movs       r0, r0
0x43E8996A  00 00        movs       r0, r0
0x43E8996C  00 00        movs       r0, r0
0x43E8996E  00 00        movs       r0, r0
0x43E89970  00 00        movs       r0, r0
0x43E89972  00 00        movs       r0, r0
0x43E89974  00 00        movs       r0, r0
0x43E89976  00 00        movs       r0, r0
0x43E89978  00 00        movs       r0, r0
0x43E8997A  00 00        movs       r0, r0
0x43E8997C  00 00        movs       r0, r0
0x43E8997E  00 00        movs       r0, r0
0x43E89980  00 00        movs       r0, r0
0x43E89982  00 00        movs       r0, r0
0x43E89984  00 00        movs       r0, r0
0x43E89986  00 00        movs       r0, r0
0x43E89988  00 00        movs       r0, r0
0x43E8998A  00 00        movs       r0, r0
0x43E8998C  00 00        movs       r0, r0
0x43E8998E  00 00        movs       r0, r0
0x43E89990  00 00        movs       r0, r0
0x43E89992  00 00        movs       r0, r0
0x43E89994  00 00        movs       r0, r0
0x43E89996  00 00        movs       r0, r0
0x43E89998  00 00        movs       r0, r0
0x43E8999A  00 00        movs       r0, r0
```

### `0x43E8995E`

```text
0x43E8995E  00 00        movs       r0, r0
0x43E89960  00 00        movs       r0, r0
0x43E89962  00 00        movs       r0, r0
0x43E89964  00 00        movs       r0, r0
0x43E89966  00 00        movs       r0, r0
0x43E89968  00 00        movs       r0, r0
0x43E8996A  00 00        movs       r0, r0
0x43E8996C  00 00        movs       r0, r0
0x43E8996E  00 00        movs       r0, r0
0x43E89970  00 00        movs       r0, r0
0x43E89972  00 00        movs       r0, r0
0x43E89974  00 00        movs       r0, r0
0x43E89976  00 00        movs       r0, r0
0x43E89978  00 00        movs       r0, r0
0x43E8997A  00 00        movs       r0, r0
0x43E8997C  00 00        movs       r0, r0
0x43E8997E  00 00        movs       r0, r0
0x43E89980  00 00        movs       r0, r0
0x43E89982  00 00        movs       r0, r0
0x43E89984  00 00        movs       r0, r0
0x43E89986  00 00        movs       r0, r0
0x43E89988  00 00        movs       r0, r0
0x43E8998A  00 00        movs       r0, r0
0x43E8998C  00 00        movs       r0, r0
0x43E8998E  00 00        movs       r0, r0
0x43E89990  00 00        movs       r0, r0
0x43E89992  00 00        movs       r0, r0
0x43E89994  00 00        movs       r0, r0
0x43E89996  00 00        movs       r0, r0
0x43E89998  00 00        movs       r0, r0
0x43E8999A  00 00        movs       r0, r0
0x43E8999C  00 00        movs       r0, r0
```

### `0x43E89960`

```text
0x43E89960  00 00        movs       r0, r0
0x43E89962  00 00        movs       r0, r0
0x43E89964  00 00        movs       r0, r0
0x43E89966  00 00        movs       r0, r0
0x43E89968  00 00        movs       r0, r0
0x43E8996A  00 00        movs       r0, r0
0x43E8996C  00 00        movs       r0, r0
0x43E8996E  00 00        movs       r0, r0
0x43E89970  00 00        movs       r0, r0
0x43E89972  00 00        movs       r0, r0
0x43E89974  00 00        movs       r0, r0
0x43E89976  00 00        movs       r0, r0
0x43E89978  00 00        movs       r0, r0
0x43E8997A  00 00        movs       r0, r0
0x43E8997C  00 00        movs       r0, r0
0x43E8997E  00 00        movs       r0, r0
0x43E89980  00 00        movs       r0, r0
0x43E89982  00 00        movs       r0, r0
0x43E89984  00 00        movs       r0, r0
0x43E89986  00 00        movs       r0, r0
0x43E89988  00 00        movs       r0, r0
0x43E8998A  00 00        movs       r0, r0
0x43E8998C  00 00        movs       r0, r0
0x43E8998E  00 00        movs       r0, r0
0x43E89990  00 00        movs       r0, r0
0x43E89992  00 00        movs       r0, r0
0x43E89994  00 00        movs       r0, r0
0x43E89996  00 00        movs       r0, r0
0x43E89998  00 00        movs       r0, r0
0x43E8999A  00 00        movs       r0, r0
0x43E8999C  00 00        movs       r0, r0
0x43E8999E  00 00        movs       r0, r0
```

## Data windows

The following are aligned word dumps around the Probe 9 reference locations. Their boundaries are investigative, not proven object boundaries.

### `0x43F732C0` â€“ `0x43F73520`

| VA | Word | Normalized image target | Thumb tag | Wrapper |
|---|---|---|---|---|
| `0x43F732C0` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F732C4` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F732C8` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F732CC` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F732D0` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F732D4` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F732D8` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F732DC` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F732E0` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F732E4` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F732E8` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F732EC` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F732F0` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F732F4` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F732F8` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F732FC` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F73300` | `0x43BCC7F2` | `0x43BCC7F2` | no | `â€”` |
| `0x43F73304` | `0x43BC3F56` | `0x43BC3F56` | no | `â€”` |
| `0x43F73308` | `0x43BD305A` | `0x43BD305A` | no | `â€”` |
| `0x43F7330C` | `0x43BD98F6` | `0x43BD98F6` | no | `â€”` |
| `0x43F73310` | `0x43BDC92A` | `0x43BDC92A` | no | `â€”` |
| `0x43F73314` | `0x43BCD7F2` | `0x43BCD7F2` | no | `â€”` |
| `0x43F73318` | `0x43BC273C` | `0x43BC273C` | no | `â€”` |
| `0x43F7331C` | `0x43F73384` | `0x43F73384` | no | `â€”` |
| `0x43F73320` | `0x43F73384` | `0x43F73384` | no | `â€”` |
| `0x43F73324` | `0x43F88C48` | `0x43F88C48` | no | `â€”` |
| `0x43F73328` | `0x43F88BC0` | `0x43F88BC0` | no | `â€”` |
| `0x43F7332C` | `0x43F7336C` | `0x43F7336C` | no | `â€”` |
| `0x43F73330` | `0x43F733E8` | `0x43F733E8` | no | `â€”` |
| `0x43F73334` | `0x43F88C60` | `0x43F88C60` | no | `â€”` |
| `0x43F73338` | `0x43F88BA8` | `0x43F88BA8` | no | `â€”` |
| `0x43F7333C` | `0x43F88C00` | `0x43F88C00` | no | `â€”` |
| `0x43F73340` | `0x43F88BE8` | `0x43F88BE8` | no | `â€”` |
| `0x43F73344` | `0x43F88C90` | `0x43F88C90` | no | `â€”` |
| `0x43F73348` | `0x43F88C30` | `0x43F88C30` | no | `â€”` |
| `0x43F7334C` | `0x43F88C78` | `0x43F88C78` | no | `â€”` |
| `0x43F73350` | `0x43F733B4` | `0x43F733B4` | no | `â€”` |
| `0x43F73354` | `0x43F73418` | `0x43F73418` | no | `â€”` |
| `0x43F73358` | `0x43F73400` | `0x43F73400` | no | `â€”` |
| `0x43F7335C` | `0x43F73434` | `0x43F73434` | no | `â€”` |
| `0x43F73360` | `0x43F7339C` | `0x43F7339C` | no | `â€”` |
| `0x43F73364` | `0x43F88C18` | `0x43F88C18` | no | `â€”` |
| `0x43F73368` | `0x43F733D0` | `0x43F733D0` | no | `â€”` |
| `0x43F7336C` | `0x00000003` | `â€”` | yes | `â€”` |
| `0x43F73370` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F73374` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F73378` | `0x437BB985` | `0x437BB984` | yes | `lookup_caller_1` |
| `0x43F7337C` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F73380` | `0x43ABA961` | `0x43ABA960` | yes | `â€”` |
| `0x43F73384` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F73388` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F7338C` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F73390` | `0x43ABAA03` | `0x43ABAA02` | yes | `â€”` |
| `0x43F73394` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F73398` | `0x43ABAA05` | `0x43ABAA04` | yes | `â€”` |
| `0x43F7339C` | `0x00000010` | `â€”` | no | `â€”` |
| `0x43F733A0` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F733A4` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F733A8` | `0x437BBC79` | `0x437BBC78` | yes | `lookup_caller_2` |
| `0x43F733AC` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F733B0` | `0x43ABAA7D` | `0x43ABAA7C` | yes | `â€”` |
| `0x43F733B4` | `0x0000000C` | `â€”` | no | `â€”` |
| `0x43F733B8` | `0x43ABAABF` | `0x43ABAABE` | yes | `â€”` |
| `0x43F733BC` | `0x43ABAB3D` | `0x43ABAB3C` | yes | `â€”` |
| `0x43F733C0` | `0x43ABAAFD` | `0x43ABAAFC` | yes | `â€”` |
| `0x43F733C4` | `0x437BBEFD` | `0x437BBEFC` | yes | `â€”` |
| `0x43F733C8` | `0x43ABAAC5` | `0x43ABAAC4` | yes | `â€”` |
| `0x43F733CC` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F733D0` | `0x00000012` | `â€”` | no | `â€”` |
| `0x43F733D4` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F733D8` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F733DC` | `0x43ABAB7F` | `0x43ABAB7E` | yes | `â€”` |
| `0x43F733E0` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F733E4` | `0x43ABAB41` | `0x43ABAB40` | yes | `â€”` |
| `0x43F733E8` | `0x00000004` | `â€”` | no | `â€”` |
| `0x43F733EC` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F733F0` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F733F4` | `0x43ABABF3` | `0x43ABABF2` | yes | `â€”` |
| `0x43F733F8` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F733FC` | `0x43ABAB87` | `0x43ABAB86` | yes | `â€”` |
| `0x43F73400` | `0x0000000E` | `â€”` | no | `â€”` |
| `0x43F73404` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F73408` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F7340C` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F73410` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F73414` | `0x43ABAC0F` | `0x43ABAC0E` | yes | `â€”` |
| `0x43F73418` | `0x0000000D` | `â€”` | yes | `â€”` |
| `0x43F7341C` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F73420` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F73424` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F73428` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F7342C` | `0x43ABAC45` | `0x43ABAC44` | yes | `â€”` |
| `0x43F73430` | `0x00000002` | `â€”` | no | `â€”` |
| `0x43F73434` | `0x0000000F` | `â€”` | yes | `â€”` |
| `0x43F73438` | `0x437BBF79` | `0x437BBF78` | yes | `â€”` |
| `0x43F7343C` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F73440` | `0x437BC0C9` | `0x437BC0C8` | yes | `lookup_caller_3` |
| `0x43F73444` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F73448` | `0x437BBF89` | `0x437BBF88` | yes | `â€”` |
| `0x43F7344C` | `0x00020486` | `â€”` | no | `â€”` |
| `0x43F73450` | `0x43E3E0CC` | `0x43E3E0CC` | no | `â€”` |
| `0x43F73454` | `0x00020487` | `â€”` | yes | `â€”` |
| `0x43F73458` | `0x43E3E0CE` | `0x43E3E0CE` | no | `â€”` |
| `0x43F7345C` | `0x00020488` | `â€”` | no | `â€”` |
| `0x43F73460` | `0x43E3E0D0` | `0x43E3E0D0` | no | `â€”` |
| `0x43F73464` | `0x00020489` | `â€”` | yes | `â€”` |
| `0x43F73468` | `0x43E3E0D2` | `0x43E3E0D2` | no | `â€”` |
| `0x43F7346C` | `0x0002048A` | `â€”` | no | `â€”` |
| `0x43F73470` | `0x43E3E0D4` | `0x43E3E0D4` | no | `â€”` |
| `0x43F73474` | `0x0002048B` | `â€”` | yes | `â€”` |
| `0x43F73478` | `0x43E3E0D8` | `0x43E3E0D8` | no | `â€”` |
| `0x43F7347C` | `0x0002048C` | `â€”` | no | `â€”` |
| `0x43F73480` | `0x43E3E0DA` | `0x43E3E0DA` | no | `â€”` |
| `0x43F73484` | `0x0002048D` | `â€”` | yes | `â€”` |
| `0x43F73488` | `0x43E3E0DC` | `0x43E3E0DC` | no | `â€”` |
| `0x43F7348C` | `0x00020486` | `â€”` | no | `â€”` |
| `0x43F73490` | `0x43E3E0CC` | `0x43E3E0CC` | no | `â€”` |
| `0x43F73494` | `0x0002048E` | `â€”` | no | `â€”` |
| `0x43F73498` | `0x43E3E0DE` | `0x43E3E0DE` | no | `â€”` |
| `0x43F7349C` | `0x0002048F` | `â€”` | yes | `â€”` |
| `0x43F734A0` | `0x43E3E0E0` | `0x43E3E0E0` | no | `â€”` |
| `0x43F734A4` | `0x00020490` | `â€”` | no | `â€”` |
| `0x43F734A8` | `0x43E3E0E2` | `0x43E3E0E2` | no | `â€”` |
| `0x43F734AC` | `0x00020491` | `â€”` | yes | `â€”` |
| `0x43F734B0` | `0x43E3E0E4` | `0x43E3E0E4` | no | `â€”` |
| `0x43F734B4` | `0x00020492` | `â€”` | no | `â€”` |
| `0x43F734B8` | `0x43EFA524` | `0x43EFA524` | no | `â€”` |
| `0x43F734BC` | `0x00020493` | `â€”` | yes | `â€”` |
| `0x43F734C0` | `0x43EFA526` | `0x43EFA526` | no | `â€”` |
| `0x43F734C4` | `0x00020494` | `â€”` | no | `â€”` |
| `0x43F734C8` | `0x43EFA528` | `0x43EFA528` | no | `â€”` |
| `0x43F734CC` | `0x00020495` | `â€”` | yes | `â€”` |
| `0x43F734D0` | `0x43EFA52A` | `0x43EFA52A` | no | `â€”` |
| `0x43F734D4` | `0x00020496` | `â€”` | no | `â€”` |
| `0x43F734D8` | `0x43E86FD4` | `0x43E86FD4` | no | `â€”` |
| `0x43F734DC` | `0x00020497` | `â€”` | yes | `â€”` |
| `0x43F734E0` | `0x43E86FD0` | `0x43E86FD0` | no | `â€”` |
| `0x43F734E4` | `0x00020498` | `â€”` | no | `â€”` |
| `0x43F734E8` | `0x43E86FD2` | `0x43E86FD2` | no | `â€”` |
| `0x43F734EC` | `0x00020499` | `â€”` | yes | `â€”` |
| `0x43F734F0` | `0x43E86FD8` | `0x43E86FD8` | no | `â€”` |
| `0x43F734F4` | `0x0002049A` | `â€”` | no | `â€”` |
| `0x43F734F8` | `0x43E86FDC` | `0x43E86FDC` | no | `â€”` |
| `0x43F734FC` | `0x0002049B` | `â€”` | yes | `â€”` |
| `0x43F73500` | `0x43E86FE0` | `0x43E86FE0` | no | `â€”` |
| `0x43F73504` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F73508` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F7350C` | `0x0001006A` | `â€”` | no | `â€”` |
| `0x43F73510` | `0x43E4562B` | `0x43E4562A` | yes | `â€”` |
| `0x43F73514` | `0x00010133` | `â€”` | yes | `â€”` |
| `0x43F73518` | `0x43E4562C` | `0x43E4562C` | no | `â€”` |
| `0x43F7351C` | `0x00010BF3` | `â€”` | yes | `â€”` |

### `0x43F88BC0` â€“ `0x43F88D20`

| VA | Word | Normalized image target | Thumb tag | Wrapper |
|---|---|---|---|---|
| `0x43F88BC0` | `0x00000002` | `â€”` | no | `â€”` |
| `0x43F88BC4` | `0x438462F9` | `0x438462F8` | yes | `â€”` |
| `0x43F88BC8` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88BCC` | `0x43AD8A53` | `0x43AD8A52` | yes | `â€”` |
| `0x43F88BD0` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88BD4` | `0x43AD8A21` | `0x43AD8A20` | yes | `â€”` |
| `0x43F88BD8` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88BDC` | `0x00000064` | `â€”` | no | `â€”` |
| `0x43F88BE0` | `0x00000064` | `â€”` | no | `â€”` |
| `0x43F88BE4` | `0x4384648D` | `0x4384648C` | yes | `â€”` |
| `0x43F88BE8` | `0x00000008` | `â€”` | no | `â€”` |
| `0x43F88BEC` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88BF0` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88BF4` | `0x43AD8BF5` | `0x43AD8BF4` | yes | `â€”` |
| `0x43F88BF8` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88BFC` | `0x43AD8BCB` | `0x43AD8BCA` | yes | `â€”` |
| `0x43F88C00` | `0x00000007` | `â€”` | yes | `â€”` |
| `0x43F88C04` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C08` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C0C` | `0x43AD8BFD` | `0x43AD8BFC` | yes | `â€”` |
| `0x43F88C10` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C14` | `0x43AD8BFF` | `0x43AD8BFE` | yes | `â€”` |
| `0x43F88C18` | `0x00000011` | `â€”` | yes | `â€”` |
| `0x43F88C1C` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C20` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C24` | `0x43AD8CB7` | `0x43AD8CB6` | yes | `â€”` |
| `0x43F88C28` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C2C` | `0x43AD8C85` | `0x43AD8C84` | yes | `â€”` |
| `0x43F88C30` | `0x0000000A` | `â€”` | no | `â€”` |
| `0x43F88C34` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C38` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C3C` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C40` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C44` | `0x43AD8CBB` | `0x43AD8CBA` | yes | `â€”` |
| `0x43F88C48` | `0x00000001` | `â€”` | yes | `â€”` |
| `0x43F88C4C` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C50` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C54` | `0x43AD8D9F` | `0x43AD8D9E` | yes | `â€”` |
| `0x43F88C58` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C5C` | `0x43AD8D0F` | `0x43AD8D0E` | yes | `â€”` |
| `0x43F88C60` | `0x00000005` | `â€”` | yes | `â€”` |
| `0x43F88C64` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C68` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C6C` | `0x43846B81` | `0x43846B80` | yes | `lookup_caller_5` |
| `0x43F88C70` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C74` | `0x43AD8EDD` | `0x43AD8EDC` | yes | `â€”` |
| `0x43F88C78` | `0x0000000B` | `â€”` | yes | `â€”` |
| `0x43F88C7C` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C80` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C84` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C88` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C8C` | `0x43AD8F4B` | `0x43AD8F4A` | yes | `â€”` |
| `0x43F88C90` | `0x00000009` | `â€”` | yes | `â€”` |
| `0x43F88C94` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C98` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88C9C` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88CA0` | `0x00000000` | `â€”` | no | `â€”` |
| `0x43F88CA4` | `0x43AD8F8B` | `0x43AD8F8A` | yes | `â€”` |
| `0x43F88CA8` | `0x43E89948` | `0x43E89948` | no | `â€”` |
| `0x43F88CAC` | `0x43E89949` | `0x43E89948` | yes | `â€”` |
| `0x43F88CB0` | `0x43E8994A` | `0x43E8994A` | no | `â€”` |
| `0x43F88CB4` | `0x43E8994B` | `0x43E8994A` | yes | `â€”` |
| `0x43F88CB8` | `0x43E8994C` | `0x43E8994C` | no | `â€”` |
| `0x43F88CBC` | `0x43E8994D` | `0x43E8994C` | yes | `â€”` |
| `0x43F88CC0` | `0x43E8994E` | `0x43E8994E` | no | `â€”` |
| `0x43F88CC4` | `0x43E8994F` | `0x43E8994E` | yes | `â€”` |
| `0x43F88CC8` | `0x43E89950` | `0x43E89950` | no | `â€”` |
| `0x43F88CCC` | `0x43E89951` | `0x43E89950` | yes | `â€”` |
| `0x43F88CD0` | `0x43E89952` | `0x43E89952` | no | `â€”` |
| `0x43F88CD4` | `0x43E89953` | `0x43E89952` | yes | `â€”` |
| `0x43F88CD8` | `0x43E89954` | `0x43E89954` | no | `â€”` |
| `0x43F88CDC` | `0x43E89955` | `0x43E89954` | yes | `â€”` |
| `0x43F88CE0` | `0x43E89956` | `0x43E89956` | no | `â€”` |
| `0x43F88CE4` | `0x43E89957` | `0x43E89956` | yes | `â€”` |
| `0x43F88CE8` | `0x43E89958` | `0x43E89958` | no | `â€”` |
| `0x43F88CEC` | `0x43E89959` | `0x43E89958` | yes | `â€”` |
| `0x43F88CF0` | `0x43E8995A` | `0x43E8995A` | no | `â€”` |
| `0x43F88CF4` | `0x43E8995B` | `0x43E8995A` | yes | `â€”` |
| `0x43F88CF8` | `0x43E8995C` | `0x43E8995C` | no | `â€”` |
| `0x43F88CFC` | `0x43E8995D` | `0x43E8995C` | yes | `â€”` |
| `0x43F88D00` | `0x43E8995E` | `0x43E8995E` | no | `â€”` |
| `0x43F88D04` | `0x43E8995F` | `0x43E8995E` | yes | `â€”` |
| `0x43F88D08` | `0x43E89960` | `0x43E89960` | no | `â€”` |
| `0x43F88D0C` | `0x43E89961` | `0x43E89960` | yes | `â€”` |
| `0x43F88D10` | `0x43E89962` | `0x43E89962` | no | `â€”` |
| `0x43F88D14` | `0x43E89963` | `0x43E89962` | yes | `â€”` |
| `0x43F88D18` | `0x43E89964` | `0x43E89964` | no | `â€”` |
| `0x43F88D1C` | `0x43E89965` | `0x43E89964` | yes | `â€”` |

## Interpretation constraints

- Thumb-tagged words are classified as code-pointer candidates only; they may be inactive metadata or other structures.
- Wrapper-local dataflow is a single linear constant-propagation pass. It does not model branches, stack values, aliases through arbitrary memory, or interprocedural state.
- PC-relative/GOT-style loads are resolved only when all base/index values are statically constant in the same decoded window.
- Data-area boundaries are investigative windows chosen around Probe 9 hits, not proven section or object boundaries.
- A decoded pointer target is not automatically a function entry. Target disassembly is bounded and may decode data or an interior address.
- No discovered address or object has yet been tied to the A7 Silent Shutter setter state block 0x43E2CA2C / field 0x43E2CC4C.
- Even a proven setting-byte consumer would not establish sensor electronic readout, shutter policy, image transfer, or mechanical-curtain suppression.
- No firmware image is modified, repacked, uploaded, or flashed.
