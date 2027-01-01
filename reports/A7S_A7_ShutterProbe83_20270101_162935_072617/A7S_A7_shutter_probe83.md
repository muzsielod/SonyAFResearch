# Probe 83 — Shutter mode provenance candidates

Exact hash inputs. No firmware changes. Halfword sweeps may overlap instructions. Strings and stores are candidates, not proven references or argument producers.

## A7
### Local diagnostic strings
- ['0x436c5936', '15f2a3f8', 'bl', '#0x438daa80'] 'SetExposure:SHR = %d.'
- ['0x436c5ada', '14f2d1ff', 'bl', '#0x438daa80'] 'ShutMode:%d is not supported.'
### Image shutter strings
- 0x43c57230 [CAM_IMAGER]: ShutMode:%d is not supported.
### Candidate direct calls
### Candidate argument byte stores
- 0x436c5a94 c671 strb r6, [r0, #7]
- 0x436c63e8 ff71 strb r7, [r7, #7]
- 0x436c7710 c671 strb r6, [r0, #7]
State neighborhood halfword decodes: 0

## A7S
### Local diagnostic strings
- ['0x436f4354', '02f2defe', 'bl', '#0x438f7114'] 'Change ImagerMode. [NowDriveMode:%02x] [NextDriveMode:%02x] [svd:%02x] [shd:%02x] [spl:%02x] [shut:%01x]'
- ['0x436f4376', '02f2cdfe', 'bl', '#0x438f7114'] 'Exposure. [NowDriveMode:%02x] [NextDriveMode:%02x] [svd:%02x] [shd:%02x] [spl:%02x] [shut:%01x]'
- ['0x436f4302', '02f207ff', 'bl', '#0x438f7114'] 'ShutMode:%d is not supported.'
- ['0x436f41f4', '02f28eff', 'bl', '#0x438f7114'] 'SetExposure:SHR = %d.'
- ['0x436f4226', '02f275ff', 'bl', '#0x438f7114'] '@SetExposure MAKERNOTE WRITE INHIBIT STATE'
### Image shutter strings
- 0x43c9c8bb ShutMode:%d is not supported.
### Candidate direct calls
### Candidate argument byte stores
- 0x436f3d74 7a72 strb r2, [r7, #9]
- 0x436f5be4 6972 strb r1, [r5, #9]
State neighborhood halfword decodes: 378
