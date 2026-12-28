---
name: sid-patches
description: "Generate the .html overview of a MIDIbox SID V2 patch bank (.syx): every patch as difference from the init patch of its engine, with sequences, drum patterns and wavetables drawn graphically. Use it when a bank in presets/ was changed or added, when somebody wants to visualise, document or compare the content of a MIDIbox SID V2 .syx file, or when the init patches, the parameter chart or the page layout change."
argument-hint: "[bank.syx ...]"
---

The pages `presets/*.html` are generated from the `.syx` files with the same name
by `sid_patches.py` in this folder. Never edit them by hand.

Requirements: Python 3.6 or newer, no additional packages. The scripts find the
application directory on their own, so they can be started from anywhere. The
commands below are for the directory `apps/synthesizers/midibox_sid_v2`.

1. Generate the pages:
   - all banks in `presets/`: `python3 .claude/skills/sid-patches/sid_patches.py`
   - selected banks: `python3 .claude/skills/sid-patches/sid_patches.py <bank.syx> ...`.
     The page is written next to the `.syx` file; an existing page with the same
     name is replaced.
   - other output file: `-o <file.html>` (only with a single bank)

   Files may contain any number of patch dumps; ensembles and other SysEx strings
   are ignored. A wrong checksum stops the script.
2. Check the result: `python3 .claude/skills/sid-patches/check.py [<bank.syx> ...]`
   It decodes the dumps independently and compares bassline steps, drum patterns,
   wavetables and trigger matrix grids with the page. It has to report
   `0 differences`. It does not check the parameter tables.
3. After a change of the script, look at one patch of each engine in a browser, in
   light and dark mode.
4. Tell the user which pages were written and what stands out (empty slots, patches
   without audible difference). Commit only when asked.

How the pages work:

- The same input always gives the same output (no date, no random values), so
  `git diff` shows only real changes.
- Init patches: `src/sid_preset_{lead,bassline,drum,multi}.inc`. Names for knob and
  wavetable assignments: `doc/mbsidv2_parameter_chart.txt`. If these files change,
  generate all pages again.
- Meaning of the patch bytes: `doc/mbsidv2_sysex_implementation.txt`. If it
  contradicts the firmware (`src/sid_se_{l,b,d,m}.inc`), the firmware is right.
- Lead: oscillators (left and right separately only if they differ), modulation
  paths, envelopes, LFOs, wavetables, trigger matrix (as grid if more than 10
  connections differ). Bassline: piano rolls, left/right parameters. Drum: step
  grids and drum kit. Multi: the six instruments.
- No difference is dropped: values without effect on the sound (e.g. an LFO which
  isn't used by a modulation path) are listed with the reason in the folded table at
  the end of a patch. New parameters need an entry in the parameter tables of the
  script: `VOICE`, `F`, `GLOB` (Bassline) or the lists in `lead()`, `drum()`, `multi()`.
- Envelope curves are schematic, their widths follow the rate values and not the time.
