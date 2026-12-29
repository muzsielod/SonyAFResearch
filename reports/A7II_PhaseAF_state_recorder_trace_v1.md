# PhaseAF state-initialization, recorder-helper, and A7 dispatch trace

Read-only bounded Thumb analysis rooted only at previously verified call targets.

Tool SHA-256: `6381a5871c1354960b91fafbde4adcd65d0c1d45a8815734a5768c2badd93a3e`

Validated A7 RTTI methods: 1
Validated A7 II RTTI methods: 3

## A7 S1 TBB dispatch

TBB at `0x570218`, table `0x57021c`, 7 bounded entries: `10040a080e060c`.

- Index 0: byte `0x10` -> `0x57023c`; 0x57023c movs r3, #9; 0x57023e str r3, [r0, #0x34]; 0x570240 bx lr
- Index 1: byte `0x4` -> `0x570224`; 0x570224 movs r3, #2; 0x570226 b #0x57023e; 0x570228 movs r3, #5
- Index 2: byte `0xa` -> `0x570230`; 0x570230 movs r3, #3; 0x570232 b #0x57023e; 0x570234 movs r3, #0xa
- Index 3: byte `0x8` -> `0x57022c`; 0x57022c movs r3, #4; 0x57022e b #0x57023e; 0x570230 movs r3, #3
- Index 4: byte `0xe` -> `0x570238`; 0x570238 movs r3, #1; 0x57023a b #0x57023e; 0x57023c movs r3, #9
- Index 5: byte `0x6` -> `0x570228`; 0x570228 movs r3, #5; 0x57022a b #0x57023e; 0x57022c movs r3, #4
- Index 6: byte `0xc` -> `0x570234`; 0x570234 movs r3, #0xa; 0x570236 b #0x57023e; 0x570238 movs r3, #1

## A7 II helper roots

### `0x2f3460` — state_init_target_2F3460
11 instructions, 2 blocks; 1 direct calls.
Calls: `0x2f3462 -> 0x2f3444`
Resolved ADD-PC candidates:
- `0x2f346e`: literal `0x3e784a` + Thumb PC `0x2f3472` = `0x6dacbc`; file offset `0x6dacbc` (raw_image_offset_candidate).

### `0x631114` — state_init_tail_target_631114
6 instructions, 2 blocks; 0 direct calls.

### `0x5dd8ec` — called_helper_5DD8EC
1 instructions, 1 blocks; 0 direct calls.

### `0x23848` — recorder_helper_23848
9 instructions, 1 blocks; 1 direct calls.
Calls: `0x23858 -> None`
Resolved ADD-PC candidates:
- `0x2384e`: literal `0xb63a2e` + Thumb PC `0x23852` = `0xb87280`; file offset `0xb87280` (raw_image_offset_candidate).
- Indexed load `0x23850`: `0xb87280 + 0x5d9c = 0xb8d01c`; loaded word `0x43541000`.

### `0x230c54` — recorder_helper_230C54
24 instructions, 4 blocks; 2 direct calls.
Calls: `0x230c6c -> 0x4b6940`, `0x230c76 -> 0x237bc`

### `0x230c98` — recorder_helper_230C98
3 instructions, 1 blocks; 0 direct calls.

### `0x23784` — recorder_helper_23784
9 instructions, 1 blocks; 1 direct calls.
Calls: `0x23794 -> None`
Resolved ADD-PC candidates:
- `0x2378a`: literal `0xb63af2` + Thumb PC `0x2378e` = `0xb87280`; file offset `0xb87280` (raw_image_offset_candidate).
- Indexed load `0x2378c`: `0xb87280 + 0x5d9c = 0xb8d01c`; loaded word `0x43541000`.

### `0x237a0` — recorder_helper_237A0
9 instructions, 1 blocks; 1 direct calls.
Calls: `0x237b0 -> None`
Resolved ADD-PC candidates:
- `0x237a6`: literal `0xb63ad6` + Thumb PC `0x237aa` = `0xb87280`; file offset `0xb87280` (raw_image_offset_candidate).
- Indexed load `0x237a8`: `0xb87280 + 0x5d9c = 0xb8d01c`; loaded word `0x43541000`.

### `0x23864` — recorder_helper_23864
9 instructions, 1 blocks; 1 direct calls.
Calls: `0x23874 -> None`
Resolved ADD-PC candidates:
- `0x2386a`: literal `0xb63a12` + Thumb PC `0x2386e` = `0xb87280`; file offset `0xb87280` (raw_image_offset_candidate).
- Indexed load `0x2386c`: `0xb87280 + 0x5d9c = 0xb8d01c`; loaded word `0x43541000`.

### `0x5ff824` — phaseaf_shared_helper_5FF824
13 instructions, 1 blocks; 0 direct calls.

### `0x2f09d0` — global_value_getter_2F09D0
4 instructions, 1 blocks; 0 direct calls.
Resolved ADD-PC candidates:
- `0x2f09d2`: literal `0x72fae6` + Thumb PC `0x2f09d6` = `0xa204bc`; file offset `0xa204bc` (raw_image_offset_candidate).

### `0x230cf4` — S1_helper_230CF4
103 instructions, 6 blocks; 11 direct calls.
Calls: `0x230d4e -> 0x5dd8ec`, `0x230d6a -> 0x5dd8ec`, `0x230d7c -> 0x23848`, `0x230d98 -> 0x230c54`, `0x230daa -> 0x230c98`, `0x230db2 -> 0x23784`, `0x230dc0 -> 0x23848`, `0x230dda -> 0x230c54`, `0x230de0 -> 0x230c98`, `0x230de8 -> 0x237a0`, `0x230df0 -> 0x23864`
Resolved ADD-PC candidates:
- `0x230d02`: literal `0x6cd45a` + Thumb PC `0x230d06` = `0x8fe160`; file offset `0x8fe160` (raw_image_offset_candidate).
- `0x230d08`: literal `0x956574` + Thumb PC `0x230d0c` = `0xb87280`; file offset `0xb87280` (raw_image_offset_candidate).
- `0x230d2a`: literal `0x6cd432` + Thumb PC `0x230d2e` = `0x8fe160`; file offset `0x8fe160` (raw_image_offset_candidate).
- `0x230d44`: literal `0x6cd418` + Thumb PC `0x230d48` = `0x8fe160`; file offset `0x8fe160` (raw_image_offset_candidate).

## Data and string candidates

- Data at `0x6dacbc`: 64 bytes captured; first words 0x1, 0x2, 0x3, 0x1, 0x1, 0x2.
- Data at `0x8fe160`: 64 bytes captured; first words 0x0, 0x0, 0x0, 0x0, 0x0, 0x0.
- Data at `0xa204bc`: 64 bytes captured; first words 0x0, 0x0, 0x0, 0x0, 0x0, 0x0.
- Data at `0xb87280`: 64 bytes captured; first words 0x1, 0x0, 0x44064a08, 0x437d29a9, 0x44064e40, 0x435722d9.
- Data at `0xb8d01c`: 32 bytes captured; first words 0x43541000, 0x44057778, 0x44035bce, 0x44062378, 0x43efd9c8, 0x440c4d2c.
- Raw offset `0x72fae6` printable=False, NUL-terminated=False: `None`.
- Raw offset `0x8f013a` printable=False, NUL-terminated=True: `None`.
- Raw offset `0x8f0313` printable=False, NUL-terminated=True: `None`.
- Raw offset `0x910042` printable=False, NUL-terminated=True: `None`.

## Limits

- Each function trace is bounded to 48 basic blocks, 420 decoded instructions, and 0x20000 bytes from its root.
- The root list is grounded in the prior hash-checked helper report; this is not a full call graph or complete function census.
- PC-relative ADD targets and raw string offsets are static candidates. Runtime relocation and use semantics are not inferred.
- A 12-byte record stride or clock-like return value does not establish a performance-critical AF role.
- No firmware bytes are changed; no camera is accessed, flashed, or tested.
