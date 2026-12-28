# MIDIbox SID V2 - Review

A MIDI synthesizer firmware (MIOS8, PIC18F4685, assembler) which turns C64 sound chips (SID 6581, 8580/6582, SwinSID, FPGASID) into a Lead, Bassline, Drum or Multi instrument: one core module drives two SIDs, up to four cores are linked over CAN and play as one ensemble.

Measured 2026-12-28, commit `e447364c` · AI part 2026-12-28, commit `e447364c`

## Checklist

| Result | Test | Checks | Note |
|---|---|---|---|
| ✅ passed | `compile/build` | all setup files: no gpasm errors or warnings | 2s, 8 of 8 checks ok |
| ✅ passed | `compile/memcheck` | flash limits, fixed addresses, 64k page rules of the tables, internal EEPROM | 0s, 36 of 36 checks ok |
| ⬜ not available | `compile/static_check` | each gpasm message against a baseline; new messages fail | not written yet |
| ⬜ not available | `virtual/boot` | emulated core: boot, LCD message, a button press, MIDI note to SID registers | not written yet |
| ⬜ not available | `device/boot` | physical core (MIOS Studio): upload, boot message, SysEx ping | not written yet |
| ✅ passed | `compile/reference` | - | additional test, 0s, 7 of 7 checks ok |
| ✅ passed | `compile/options` | - | additional test, 10s, 22 of 22 checks ok |
| ✅ passed | `compile/presets` | - | additional test, 0s, 4 of 4 checks ok |

5 expected · 5 passed · 0 failed · 3 not run

<details><summary>Output of <code>compile/build</code>: passed</summary>

```text
  ok      make: exit code 0
  ok      setup_6581.hex: 0 errors, 0 warnings, 867 messages
  ok      setup_8580.hex: 0 errors, 0 warnings, 867 messages
  ok      setup_mb6582.hex: 0 errors, 0 warnings, 868 messages
  ok      setup_sammich_sid.hex: 0 errors, 0 warnings, 865 messages
  ok      setup_tk.hex: 0 errors, 0 warnings, 899 messages
  ok      setup_tk2.hex: 0 errors, 0 warnings, 869 messages
  ok      sid_filter_table.hex: 0 errors, 0 warnings, 0 messages
```

</details>

<details><summary>Output of <code>compile/memcheck</code>: passed</summary>

```text
setup_6581:
  ok      code ends at 0x15bc3, below the filter table at 0x17000 (5180 bytes free)
  ok      button and LED tables end at 0x3209, below the encoder table at 0x3280
  ok      MBNet clone code at 0x3300 ends at 0x3481, below 0x3500
  ok      menu tables end at 0x0a9ba, inside the lower 64k
  ok      drum models at 0x15744, inside the upper 64k
  ok      internal EEPROM: 770 of 1024 bytes
setup_8580:
  ok      code ends at 0x15bc3, below the filter table at 0x17000 (5180 bytes free)
  ok      button and LED tables end at 0x3205, below the encoder table at 0x3280
  ok      MBNet clone code at 0x3300 ends at 0x3481, below 0x3500
  ok      menu tables end at 0x0a9ba, inside the lower 64k
  ok      drum models at 0x15744, inside the upper 64k
  ok      internal EEPROM: 770 of 1024 bytes
setup_mb6582:
  ok      code ends at 0x15d03, below the filter table at 0x17000 (4860 bytes free)
  ok      button and LED tables end at 0x3205, below the encoder table at 0x3280
  ok      MBNet clone code at 0x3300 ends at 0x3481, below 0x3500
  ok      menu tables end at 0x0aafa, inside the lower 64k
  ok      drum models at 0x15884, inside the upper 64k
  ok      internal EEPROM: 770 of 1024 bytes
setup_sammich_sid:
  ok      code ends at 0x15bbd, below the filter table at 0x17000 (5186 bytes free)
  ok      button and LED tables end at 0x3205, below the encoder table at 0x3280
  ok      MBNet clone code at 0x3300 ends at 0x3481, below 0x3500
  ok      menu tables end at 0x0a9c4, inside the lower 64k
  ok      drum models at 0x1573e, inside the upper 64k
  ok      internal EEPROM: 770 of 1024 bytes
setup_tk:
  ok      code ends at 0x15eeb, below the filter table at 0x17000 (4372 bytes free)
  ok      button and LED tables end at 0x31c9, below the encoder table at 0x3280
  ok      MBNet clone code at 0x3300 ends at 0x3481, below 0x3500
  ok      menu tables end at 0x0abb2, inside the lower 64k
  ok      drum models at 0x15a6c, inside the upper 64k
  ok      internal EEPROM: 770 of 1024 bytes
setup_tk2:
  ok      code ends at 0x15da5, below the filter table at 0x17000 (4698 bytes free)
  ok      button and LED tables end at 0x3205, below the encoder table at 0x3280
  ok      MBNet clone code at 0x3300 ends at 0x3481, below 0x3500
  ok      menu tables end at 0x0ab94, inside the lower 64k
  ok      drum models at 0x15926, inside the upper 64k
  ok      internal EEPROM: 770 of 1024 bytes
```

</details>

<details><summary>Output of <code>compile/reference</code>: passed</summary>

```text
Reference: the .hex files in the application folder (local files, not in git)
  ok      setup_6581.hex: same content as the file of 2023-10-28
  ok      setup_8580.hex: same content as the file of 2023-10-28
  ok      setup_mb6582.hex: same content as the file of 2023-10-28
  ok      setup_sammich_sid.hex: same content as the file of 2023-10-28
  ok      setup_tk.hex: same content as the file of 2023-10-28
  ok      setup_tk2.hex: same content as the file of 2023-10-28
  ok      sid_filter_table.hex: same content as the file of 2023-10-28
```

</details>

<details><summary>Output of <code>compile/options</code>: passed</summary>

```text
One build per option of the setup files (checks that it assembles, not that it works)
  ok      setup_6581 with DEFAULT_ENABLE_FPGASID=1 (code ends at 0x15c8f)
  ok      setup_8580 with DEFAULT_ENABLE_SWINSID=1 (code ends at 0x15d77)
  ok      setup_6581 with DEFAULT_ENABLE_UPPER_WAVEFORMS=1 (code ends at 0x15b6f)
  ok      setup_6581 with DEFAULT_J5_FUNCTION=1 (code ends at 0x15bcf)
  ok      setup_6581 with DEFAULT_J5_FUNCTION=2 (code ends at 0x15bc9)
  ok      setup_6581 with DEFAULT_J5_FUNCTION=3 AOUT_INTERFACE_TYPE=1 (code ends at 0x15c87)
  ok      setup_6581 with AOUT_INTERFACE_TYPE=1 (code ends at 0x15c79)
  ok      setup_6581 with AOUT_INTERFACE_TYPE=2 (code ends at 0x15c4b)
  ok      setup_6581 with AOUT_INTERFACE_TYPE=3 (code ends at 0x15c55)
  ok      setup_6581 with DEFAULT_EXT_SWITCH_DOUT=1 (code ends at 0x15bcd)
  ok      setup_6581 with CS_MENU_DISPLAYED_ITEMS=4 (code ends at 0x15bbf)
  ok      setup_6581 with CS_MENU_DISPLAYED_ITEMS=10 (code ends at 0x15bf3)
  ok      setup_6581 with DEFAULT_LCD_LINES=4 (code ends at 0x15b83)
  ok      setup_6581 with DEFAULT_LCD_PRINT_CURSOR=1 (code ends at 0x15bcb)
  ok      setup_6581 with CS_MENU_USE_INCDEC_BUTTONS=1 (code ends at 0x15bb5)
  ok      setup_6581 with DEFAULT_ENS_BS_CS=-1 (code ends at 0x15b31)
  ok      setup_6581 with DEFAULT_CC32_FILTER=1 (code ends at 0x15bcb)
  ok      setup_6581 with DEFAULT_TESTMODE_ENC_SPEED=1 (code ends at 0x15991)
  ok      setup_6581 with DEFAULT_SHIFT_SPEED_CONTROL_MODE=1 (code ends at 0x15bc7)
  ok      setup_6581 with DEFAULT_DISABLE_EDIT_STORE_FUNCTION=1 (code ends at 0x15bc5)
  ok      setup_sammich_sid with DEFAULT_LEDMATRIX_MODE=2 (code ends at 0x15bbd)
  ok      setup_tk2 with DEFAULT_ENABLE_FPGASID=1 (code ends at 0x15e71)
```

</details>

<details><summary>Output of <code>compile/presets</code>: passed</summary>

```text
  ok      bank1__v2_vintage_bank.syx: 128 of 128 patch dumps have the right length and checksum
  ok      bank2__tk2_soundbank.syx: 128 of 128 patch dumps have the right length and checksum
  ok      bank3__127_arps.syx: 128 of 128 patch dumps have the right length and checksum
  ok      bank4__Midibox_SammichSiD_Patches-chiptraxxx.syx: 128 of 128 patch dumps have the right length and checksum
```

</details>

## Findings

- ⬜ 3 of 8 tests didn't run: `compile/static_check`, `virtual/boot`, `device/boot`.
- ⚠️ Memory nearly full (≥ 90 %), all 6 setups: flash 94-95 % (4.3-5.1 KB free below the filter table), RAM 98 % (52 bytes free, in small gaps).
- ℹ️ gpasm: no errors, no warnings, 865-899 messages per setup.

![Memory consumption](memory.svg)

From the code review (AI, commit `e447364c`):

- **Flash is the limit for new features**: the code has to end below the filter calibration table at 0x17000. The "Bytes Free" value of gpasm is misleading, it also counts the MIOS8 area below 0x3000. Too much code stops the build ("Overwriting previous address contents"); the 64k page rules of the menu tables and the drum models are checked at build time as well.
- **RAM is fully assigned by hand** in `src/app_defines.h`, only small gaps are left (`data/ram_map.txt`); the file names one reserve: 0xa80-0xaff, the wavetable part of the shadow buffer. gpasm doesn't detect overlaps, and there is one: `SID_SEQ1_BASE` is 0x2ea, inside envelope 6, while its comment ends at 0x2fc (so probably 0x2fa was meant). No engine uses both today, so it has no audible effect; it becomes a bug as soon as one does.
- **BankSticks are formatted without asking**: if the two magic bytes don't match when a BankStick is detected, `SID_BANK_CheckStick` (`src/sid_bank.inc`) formats the whole chip. A foreign BankStick or a single read error at this moment can cost all patches in it; there is no second read and no confirmation.
- **Timing is critical and not measured here**: the sound engine runs inside the 1 ms timer interrupt, and `SID_SR_Handler` (`src/sid_sr.inc`) sends the SID registers with interrupts disabled. More modulation or more registers can delay MIDI IN and the button scan. `SID_SE_MEASURE_PERFORMANCE_PORT` (`src/sid_se.inc`) shows the engine load on a scope.
- **There is no functional test**: the checks above prove that everything assembles and fits, not that it sounds right. The FPGASID option isn't enabled in any setup file, so it is only covered by the option build. Hundreds of gpasm messages per build (mostly 1302, RAM bank undefined) would hide a real bank error. Unfinished parts are marked with `TODO`, e.g. some modulation matrix buttons in the Multi engine (`src/cs_menu_buttons.inc`).
- **Formats which must stay compatible**: the patch and ensemble layout (`doc/mbsidv2_sysex_implementation.txt`) is shared by BankSticks, preset banks and the Ctrlr editor panels; the MBNet clone code at 0x3300 is frozen, because the slaves are updated through it. The precompiled `.hex` files named in `README.md` are excluded from git (`.gitignore`), and `make` deletes them before it builds new ones.

## Architecture overview

![Purpose](ai/purpose.svg)

![Architecture](ai/architecture.svg)

- **Setup and hooks**: `setup_*.asm` hold the hardware options and the button, LED and encoder tables and include `src/main.inc`, which connects the MIOS8 hooks (`USER_*`) to the modules.
- **Sound engines**: `src/sid_se.inc` (clock, arpeggiator, pitch, filter and other shared parts) with one file per engine: `sid_se_l.inc` (Lead), `sid_se_b.inc` (Bassline), `sid_se_d.inc` (Drum), `sid_se_m.inc` (Multi); drum models in `sid_dmodel.inc`.
- **MIDI**: `src/sid_midi.inc` and `sid_midi_l/b/d/m.inc` per engine, voice allocation in `sid_voice.inc`, SysEx in `sid_sysex.inc`, C64 tunes (ASID protocol) in `sidplay.inc`.
- **Parameters**: `src/sid_par_table.inc`, `sid_parin.inc`, `sid_parout.inc`, `sid_cc_table.inc` and `sid_knob.inc` give NRPN, CC, knobs and wavetables the same access to the sound parameters.
- **Patches and ensembles**: `src/sid_patch.inc`, `sid_ens.inc`, storage in `sid_bank.inc`, `sid_pbank.inc`, `sid_ebank.inc`; random patches in `sid_rnd.inc`. A patch exists as stored version, as shadow copy for modulations, and in the edit buffer of the control surface.
- **Outputs**: `src/sid_sr.inc` writes changed registers to both SIDs, `sid_ext.inc` serves CV and gates with `modules/aout` and `modules/j5_io`.
- **Control surface** (master only): 18 files `src/cs_menu*.inc`, menu pages defined in `cs_menu_tables.inc`.
- **MBNet**: `src/mbnet.inc` (CAN driver), `sid_mbnet.inc` (slave side), `cs_menu_mbnet.inc` (master side), `mbnet_clone.inc` (firmware update of the slaves).

| Context | Called | Job |
|---|---|---|
| `USER_Timer` | interrupt, every 1 ms | sound engine, one half per call (full update every 2 ms); LFOs, envelopes, wavetables, voices |
| `USER_SR_Service_Prepare`, `USER_SR_Service_Finish` | interrupt, every 1 ms | LED and button matrix |
| `USER_MIDI_NotifyRx` | interrupt, each MIDI byte | MIDI clock, start, continue and stop |
| `USER_Tick` | main loop | SID registers, CV and gates, BankStick check, MBNet, MIDI clock out |
| `USER_DISPLAY_Tick` | main loop | menu on the LCD |
| `USER_MPROC_*`, `USER_DIN_NotifyToggle`, `USER_ENC_NotifyChange` | main loop, on events | MIDI events and SysEx, buttons, encoders |
