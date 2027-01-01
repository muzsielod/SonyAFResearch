# Probe 105 — Drive-mode mapping and indirect dispatch

Based on Probe 104 commit 7e64e62f07bc618c03a9ae6a445b11202d59be9f. Read-only hash-checked static analysis. Immediate matches, inferred entry points and static pointer chains are candidates. A runtime object may be initialized or relocated later. Mode-table simulation is limited to the known A7S function and logged call assumptions.

## A7S

### Drive mode references
- {'address': '0x43cb148e', 'text': 'GetImagerDriveMode'}
- 0x43826d72 pc_relative GetImagerDriveMode
- 0x43826d94 pc_relative GetImagerDriveMode

### Selector entries and immediate returns
- 0x43826d5a [{'value': 78, 'instruction': ['0x43826d7c', '4e20', 'movs', 'r0, #0x4e'], 'ret': ['0x43826d7e', '08bd', 'pop', '{r3, pc}']}, {'value': 23, 'instruction': ['0x43826d8c', '1720', 'movs', 'r0, #0x17'], 'ret': ['0x43826d8e', '08bd', 'pop', '{r3, pc}']}, {'value': 11, 'instruction': ['0x43826d9e', '0b20', 'movs', 'r0, #0xb'], 'ret': ['0x43826da0', '08bd', 'pop', '{r3, pc}']}, {'value': 12, 'instruction': ['0x43826da2', '0c20', 'movs', 'r0, #0xc'], 'ret': ['0x43826da4', '08bd', 'pop', '{r3, pc}']}, {'value': 79, 'instruction': ['0x43826da6', '4f20', 'movs', 'r0, #0x4f'], 'ret': ['0x43826da8', '08bd', 'pop', '{r3, pc}']}, {'value': 53, 'instruction': ['0x43826daa', '3520', 'movs', 'r0, #0x35'], 'ret': ['0x43826dac', '08bd', 'pop', '{r3, pc}']}]
- 0x43826d58 [{'value': 78, 'instruction': ['0x43826d7c', '4e20', 'movs', 'r0, #0x4e'], 'ret': ['0x43826d7e', '08bd', 'pop', '{r3, pc}']}, {'value': 23, 'instruction': ['0x43826d8c', '1720', 'movs', 'r0, #0x17'], 'ret': ['0x43826d8e', '08bd', 'pop', '{r3, pc}']}, {'value': 11, 'instruction': ['0x43826d9e', '0b20', 'movs', 'r0, #0xb'], 'ret': ['0x43826da0', '08bd', 'pop', '{r3, pc}']}, {'value': 12, 'instruction': ['0x43826da2', '0c20', 'movs', 'r0, #0xc'], 'ret': ['0x43826da4', '08bd', 'pop', '{r3, pc}']}, {'value': 79, 'instruction': ['0x43826da6', '4f20', 'movs', 'r0, #0x4f'], 'ret': ['0x43826da8', '08bd', 'pop', '{r3, pc}']}, {'value': 53, 'instruction': ['0x43826daa', '3520', 'movs', 'r0, #0x35'], 'ret': ['0x43826dac', '08bd', 'pop', '{r3, pc}']}]

### Selector callers
- 0x4354908c -> 0x43826d58
- 0x43826df2 -> 0x43826d58

### Selector simulation

| Input mode | Crop | Shutter type | Return | Status |
|---|---|---|---|---|
| 0x0 | 0 | 0 | 0xb | returned |
| 0x0 | 0 | 2 | 0x4e | returned |
| 0x0 | 1 | 0 | 0x35 | returned |
| 0x0 | 1 | 2 | 0x4f | returned |
| 0x0 | 2 | 0 | 0x17 | returned |
| 0x0 | 2 | 2 | 0x4e | returned |
| 0x0 | 3 | 0 | 0xb | returned |
| 0x0 | 3 | 2 | 0x4e | returned |
| 0x5 | 0 | 0 | 0xc | returned |
| 0x5 | 0 | 2 | 0xc | returned |
| 0x5 | 1 | 0 | 0xc | returned |
| 0x5 | 1 | 2 | 0xc | returned |
| 0x5 | 2 | 0 | 0xc | returned |
| 0x5 | 2 | 2 | 0xc | returned |
| 0x5 | 3 | 0 | 0xc | returned |
| 0x5 | 3 | 2 | 0xc | returned |
| 0x1b | 0 | 0 | 0x1b | returned |
| 0x1b | 0 | 2 | 0x1b | returned |
| 0x1b | 1 | 0 | 0x1b | returned |
| 0x1b | 1 | 2 | 0x1b | returned |
| 0x1b | 2 | 0 | 0x1b | returned |
| 0x1b | 2 | 2 | 0x1b | returned |
| 0x1b | 3 | 0 | 0x1b | returned |
| 0x1b | 3 | 2 | 0x1b | returned |

### Static dispatch chain
- {'address': '0x4402607c', 'initial': '0x43541000', 'pointer_refs': ['0x4402607c'], 'table': '0x435410b4', 'table_refs': ['0x43541014'], 'slot_pointer': '0x0', 'neighbor_slots': {'0x88': '0x0', '0x8c': '0x0', '0x90': '0x0', '0x94': '0x0', '0x98': '0x0', '0x9c': '0x0', '0xa0': '0x0', '0xa4': '0x0', '0xa8': '0x0', '0xac': '0x0'}}
- {'instruction': ['0x4355f06a', '044b', 'ldr', 'r3, [pc, #0x10]'], 'address': '0x4355f07c', 'value': '0xac54ce'}
- {'instruction': ['0x4355f06c', '044a', 'ldr', 'r2, [pc, #0x10]'], 'address': '0x4355f080', 'value': '0x1b3c'}
- {'instruction': ['0x4355f06e', '7b44', 'add', 'r3, pc'], 'value': '0x44024540'}
- {'instruction': ['0x4355f070', '9b58', 'ldr', 'r3, [r3, r2]'], 'address': '0x4402607c', 'value': '0x43541000'}
- {'instruction': ['0x4355f072', '5b69', 'ldr', 'r3, [r3, #0x14]'], 'address': '0x43541014', 'value': '0x435410b4'}
- {'instruction': ['0x4355f074', 'd3f89c30', 'ldr.w', 'r3, [r3, #0x9c]'], 'address': '0x43541150', 'value': '0x0'}
- {'instruction': ['0x4355f078', '9847', 'blx', 'r3'], 'value': '0x0', 'target': None, 'mode': 'arm'}

### Wrapper candidates
- 0x4355f014 {'instruction': ['0x4355f024', '9847', 'blx', 'r3'], 'value': '0x0', 'target': None, 'mode': 'arm'}
- 0x4355f030 {'instruction': ['0x4355f040', '9847', 'blx', 'r3'], 'value': '0x0', 'target': None, 'mode': 'arm'}
- 0x4355f04c {'instruction': ['0x4355f05c', '9847', 'blx', 'r3'], 'value': '0x0', 'target': None, 'mode': 'arm'}
- 0x4355f068 {'instruction': ['0x4355f078', '9847', 'blx', 'r3'], 'value': '0x0', 'target': None, 'mode': 'arm'}
- 0x4355f084 {'instruction': ['0x4355f094', '9847', 'blx', 'r3'], 'value': '0x0', 'target': None, 'mode': 'arm'}
- 0x4355f0c0 {'instruction': ['0x4355f0d0', '9847', 'blx', 'r3'], 'value': '0x0', 'target': None, 'mode': 'arm'}

### Imager Execute mode matches

### Immediate mode inventory (861)
- ['0x435ef704', '4e23', 'movs', 'r3, #0x4e']
- ['0x4360f19a', '4e22', 'movs', 'r2, #0x4e']
- ['0x4381ecc6', '4e20', 'movs', 'r0, #0x4e']
- ['0x43826cfa', '4e2b', 'cmp', 'r3, #0x4e']
- ['0x438d8442', '4e22', 'movs', 'r2, #0x4e']
- ['0x4394cbf2', '4e2b', 'cmp', 'r3, #0x4e']
- ['0x4394cd66', '4e2a', 'cmp', 'r2, #0x4e']
- ['0x43a1fcf2', '4e20', 'movs', 'r0, #0x4e']
- ['0x43a47e72', '4e20', 'movs', 'r0, #0x4e']
- ['0x43a48e9a', '4e22', 'movs', 'r2, #0x4e']
- ['0x43c1fc3c', '4e20', 'movs', 'r0, #0x4e']
- ['0x43c20284', '4e25', 'movs', 'r5, #0x4e']
- ['0x43c205ca', '4e28', 'cmp', 'r0, #0x4e']
- ['0x43c97868', '4e20', 'movs', 'r0, #0x4e']
- ['0x43ce0e08', '4f20', 'movs', 'r0, #0x4f']
- ['0x43ff8ec4', '4e2d', 'cmp', 'r5, #0x4e']

## A7

### Drive mode references
- {'address': '0x43c72b84', 'text': 'GetImagerDriveMode'}
- 0x4380542c pc_relative GetImagerDriveMode

### Selector entries and immediate returns
- 0x4380540a [{'value': 53, 'instruction': ['0x4380544e', '3520', 'movs', 'r0, #0x35'], 'ret': ['0x43805450', '3ebd', 'pop', '{r1, r2, r3, r4, r5, pc}']}]
- 0x43805408 [{'value': 53, 'instruction': ['0x4380544e', '3520', 'movs', 'r0, #0x35'], 'ret': ['0x43805450', '3ebd', 'pop', '{r1, r2, r3, r4, r5, pc}']}]

### Selector callers
- 0x435487fc -> 0x43805408
- 0x4380548e -> 0x43805408

### Wrapper candidates
- 0x4355e37c {'instruction': ['0x4355e38c', '9847', 'blx', 'r3'], 'value': '0x0', 'target': None, 'mode': 'arm'}
- 0x4355e398 {'instruction': ['0x4355e3a8', '9847', 'blx', 'r3'], 'value': '0x0', 'target': None, 'mode': 'arm'}
- 0x4355e3b4 {'instruction': ['0x4355e3c4', '9847', 'blx', 'r3'], 'value': '0x0', 'target': None, 'mode': 'arm'}
- 0x4355e3d0 {'instruction': ['0x4355e3e0', '9847', 'blx', 'r3'], 'value': '0x0', 'target': None, 'mode': 'arm'}
- 0x4355e3ec {'instruction': ['0x4355e3fc', '9847', 'blx', 'r3'], 'value': '0x0', 'target': None, 'mode': 'arm'}
- 0x4355e428 {'instruction': ['0x4355e438', '9847', 'blx', 'r3'], 'value': '0x0', 'target': None, 'mode': 'arm'}

### Imager Execute mode matches

### Immediate mode inventory (894)
- ['0x4355f0f0', '4e20', 'movs', 'r0, #0x4e']
- ['0x435e9844', '4e23', 'movs', 'r3, #0x4e']
- ['0x4360741a', '4e22', 'movs', 'r2, #0x4e']
- ['0x438bb300', '4e22', 'movs', 'r2, #0x4e']
- ['0x439340da', '4e2b', 'cmp', 'r3, #0x4e']
- ['0x4393424e', '4e2a', 'cmp', 'r2, #0x4e']
- ['0x43a30980', '4e20', 'movs', 'r0, #0x4e']
- ['0x43a3199a', '4e22', 'movs', 'r2, #0x4e']
- ['0x43ab0fb8', '4e21', 'movs', 'r1, #0x4e']
- ['0x43be79ac', '4e20', 'movs', 'r0, #0x4e']
- ['0x43be7ff4', '4e25', 'movs', 'r5, #0x4e']
- ['0x43be833a', '4e28', 'cmp', 'r0, #0x4e']
- ['0x43c0a920', '4f20', 'movs', 'r0, #0x4f']
- ['0x43c0a948', '4f20', 'movs', 'r0, #0x4f']
- ['0x43c521d4', '4e20', 'movs', 'r0, #0x4e']
- ['0x43f8ca74', '4f2c', 'cmp', 'r4, #0x4f']
- ['0x43f8ce74', '4f2d', 'cmp', 'r5, #0x4f']
- ['0x43f8d274', '4f28', 'cmp', 'r0, #0x4f']
- ['0x43f8d674', '4f29', 'cmp', 'r1, #0x4f']
- ['0x43f8db14', '4f2e', 'cmp', 'r6, #0x4f']
- ['0x43f8df14', '4f2f', 'cmp', 'r7, #0x4f']
- ['0x43f8e314', '4f2a', 'cmp', 'r2, #0x4f']
- ['0x43f8e714', '4f2b', 'cmp', 'r3, #0x4f']
