# Tooling reconnaissance

## PMCA-RE / PMCA-RE Reloaded

The original Sony-PMCA-RE project documents USB camera communication, firmware dumping, and an updater-shell mode. Its updater-shell description says custom code can be executed in the camera's update environment while the installed camera firmware remains untouched. This is distinct from flashing or replacing the installed firmware.

The maintained PMCA-RE Reloaded project describes model-dependent capabilities. Its documentation distinguishes older PlayMemories Camera Apps-era cameras (including α7 and α7 II) from newer generations, and warns that capabilities vary by model.

References:
- Original Sony-PMCA-RE: https://github.com/ma1co/Sony-PMCA-RE
- PMCA-RE Reloaded: https://github.com/masterflai/pmca-re-reloaded
- PMCA-RE Reloaded capability overview: https://masterflai.github.io/pmca-re-reloaded/

## What this means for this project

1. **First task is read-only identification.** Confirm the exact model and firmware reported by the connected ILCE-7, and record the PMCA-RE Reloaded version actually installed.
2. **Check the per-model capability matrix.** Do not assume that a feature documented for α7 or α7 II is available on α7 III.
3. **Firmware dumping is not firmware modification.** A dump gives us material to inspect; it does not establish that the AF subsystem is understood or that any component is replaceable.
4. **Updater-shell execution is not AF-engine access.** It may provide a Linux environment and access to some system interfaces, but it does not prove that the proprietary real-time autofocus pipeline can be intercepted or replaced.
5. **No updater shell or write operation should be run yet.** The next user-side step, when ready, is a normal USB connection and read-only camera identification using the installed tool.

## Open questions

- Does the user's installed PMCA-RE Reloaded 1.13.0 expose firmware dump and updater-shell features for ILCE-7 firmware 3.20?
- What exact dump formats and component boundaries are produced for this model?
- Can the α7 II firmware be obtained and inspected in a legally appropriate way?
- Is there any documented interface between the Android/PlayMemories application environment and native AF controls, or is AF processing isolated from that environment?

## Safety boundary

Do not install experimental firmware, alter settings memory, run write tests, or flash any image during the reconnaissance phase. Save any camera dump locally and do not publish proprietary firmware payloads.


## Offline updater extraction: fwtool.py

The original `ma1co/fwtool.py` README documents FDAT extraction for `CXD90014` and accepts Windows updater EXEs directly. Its device database lists both `ILCE-7` and `ILCE-7M2` as `CXD90014` devices. This makes the tool a credible candidate for both comparison packages, although it still needs to be tested against the exact updater binaries.

References:
- https://github.com/ma1co/fwtool.py
- https://github.com/ma1co/fwtool.py/blob/master/devices.yml

Expected commands after obtaining the EXEs (run on copies, offline; do not launch the Sony updater):

```powershell
fwtool unpack -f Update_ILCE7V320.exe -o out-a7
fwtool unpack -f Update_ILCE7M2V401.exe -o out-a7m2
```

See [Firmware acquisition status](FIRMWARE_ACQUISITION_STATUS.md) for the actual retrieval attempt and current limitation.
