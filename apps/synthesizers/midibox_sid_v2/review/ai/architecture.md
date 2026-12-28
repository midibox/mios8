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
