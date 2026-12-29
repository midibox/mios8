---
name: sid-generate
description: "Generate new bassline patches and matching drum patches for MIDIbox SID V2 as .syx banks: write riffs in a given style, keep every patch in one scale so that all sequences can be combined while playing, assign knobs 1-5, tune the drums to the basslines. Use it when somebody wants to create, fill, extend or vary a bank with bassline or drum patches, move favourite patches to other slots, or replace single sequences of a patch."
argument-hint: "[what to generate, e.g. 'fill bank2 from B042 with acid and trance basslines']"
---

`sid_generate.py` turns text files with riffs and styles into patch banks, `check.py`
verifies the result. The musical ideas (riffs, names, choice of sounds) are your part,
the scripts do the rest. Requirements: Python 3.7 or newer, no additional packages.
The commands below are for the directory `apps/synthesizers/midibox_sid_v2`.

`examples/basslines.txt` and `examples/styles.txt` are the input of B057-B128 in
`presets/bank2__tk2_soundbank_filled_with_ai_v2.syx` and of `presets/bank6__ai_drums.syx`.

## Workflow

1. **Clarify** what isn't given in the request: style and tempo, first slot, number of
   patches, target bank. Then work without further questions.
2. **Analyse** patches the user likes: `sid_generate.py show <bank.syx> <patch>` prints the
   sequences as riffs, the sid-patches skill shows all parameters. Note density, range,
   octave jumps, slides, accents, sounds. Take over the style, never copy a riff.
3. **Write a riff file** (format below), then generate and check:

       python3 .claude/skills/sid-generate/sid_generate.py bass riffs.txt --base old.syx --first 57 -o new.syx
       python3 .claude/skills/sid-generate/check.py bass new.syx 57-128 --riffs riffs.txt --base old.syx

   Fix errors in the riff file and generate again. `note:` lines are only hints.
4. **HTML overview**: run the sid-patches skill for the new bank.
5. **Let the user listen.** You can't hear the patches: say so, and never claim that
   something sounds good. Ask for the numbers of the favourites.
6. **Next round**: move the favourites to the front and write new riffs in a similar style
   for the remaining slots. With a scale (`:F# min`), wrong or clashing notes are repaired
   and knobs 1-5 are assigned; without it the patch is copied unchanged. `--abw`
   switches the ADSR bug workaround on.

       python3 .claude/skills/sid-generate/sid_generate.py move v1.syx "44:F# min, 50:F phr" --to 42 --base old.syx -o v2.syx

   Single sequences are replaced with
   `sid_generate.py seq v2.syx 53 5 "F2 min" "<16 steps>" ... -o v2b.syx` (first
   sequence, root with octave, one string per sequence). Afterwards run
   `check.py bass v2b.syx 53`: `seq` doesn't adjust clashing notes.
7. **Drums**, once the basslines are final. Write a style file, then:

       python3 .claude/skills/sid-generate/sid_generate.py drums bass.syx styles.txt -o drums.syx --bank F
       python3 .claude/skills/sid-generate/check.py drums drums.syx bass.syx styles.txt

   Drum patch n fits to bassline patch n. If a bassline is changed later, generate
   the drums again. `--base` keeps other patches of an existing drum bank.
8. **Document** the result like `presets/AI_BANKS.md`; `sid_generate.py list bass.syx drums.syx`
   prints names, root notes and kick patterns.

Rules:

- Existing files are never overwritten, and used slots only with `--replace`. Ask before you use it on patches of the user.
- Keep the riff and style files of a bank: the same input always gives the same patches.
  Tell the user where they are. Manual changes with `seq` and `move` are lost when the
  bank is generated again from the riff file.
- Commit or upload only when asked. Banks replace the complete content of a BankStick;
  128 patches need a 64k BankStick.

## Riff file

    # wet
    Wetter Machine|F0 phr|0! 0 1 0 12~ 13 12 0! 0 12 0 0 10! 0 12 0|1!~ 0 13~ 12|12 . 13~ 12 8! . 7 . 12 . 15~ 13 12! . 8 .|20! 19~ 13 12|acid|sync

`# <style>` is valid for the following lines: wet, acid, detroit, garage, breaks, trance,
goa, clash (electroclash), miami, minimal, dark, rave, sid, techno, house. It controls how
often rests are filled with a low pedal note. Fields of a line:

1. Name, max. 16 characters, unique. It also selects the random variations.
2. Root note with octave (0 = lowest) and scale: min, dor, phr, hmi (harmonic minor), phm (phrygian dominant).
3. First bassline, 16 steps. 4. Its fill for the last four steps.
5. Second bassline, 16 steps. 6. Its fill for the last four steps.
7. Sound of the first bassline, 8. sound of the second bassline.

Steps: semitones above the root, `.` rest, `_` hold the previous note, `!` accent, `~` slide into the next step.

Sounds of the first bassline:
acid, acid2 (brighter), acidsq (square), acidlfo, tight, funk, slap (short pulse), pump (detuned saws), sub (triangle),
lfosub, dist, warp (long slides), reese, fat, rolling (trance), psy (very short), saw8 (octaves), hoover, chipbass.

Sounds of the second bassline:
acidhi, pwlead, softsaw, bell, organ, pluck, chordy, chip, chiparp, zap, dubchord, ring, filterup, wah, nasty,
sync, syncpw, syncring, synclfo (sync sweeps).

What worked:

- First bassline: 0-15 semitones, root on step 1, accents on 2-4 steps, 1-3 slides, some octave jumps (12).
- Second bassline: 7-27 semitones, more rests, plays in the gaps of the first one.
- Use only notes of the scale. Wrong notes of the first bassline aren't corrected but reported by `check.py`.
- Vary root, density and sounds between neighbouring patches; use short names with a picture (Acid Umbrella, Night Bus Skip).

From each riff the script makes four sequences: 1-4 for the first bassline (left SID), 5-8 for the
second one (right SID). Notes of the second bassline which are a semitone or tritone apart from any
of the sequences 1-4 on the same step are moved, so all 16 combinations match. Both basslines
share CutOff, Resonance, EnvMod, Decay and Accent, so that knobs 1-5 fit to both.

The ADSR bug workaround (ABW) is switched on, `--no-abw` switches it off. In the
bassline engine it causes no delay, but accents within a slide reach the volume only with the next gate.

## Style file for drums

    techno: 10 11 14 27 30 41
    acid: 7 8 67-74
    root: 48=A 50=D

One line per style (names as above) with patch numbers and ranges. The root note is the most frequent note
of sequences 1-4; `root:` replaces it, e.g. for chord progressions. The kick is tuned to it.

Sequences: 1 kick and hi-hat, 2 with snare, 3 full, 4 full with fill, 5 break, 6-7 second groove, 8 peak with crash.
Voices: left SID kick, hi-hats, percussion/effects; right SID snare/clap, shaker/ride/crash, blips/tom.
Knobs 1-5: CutOff, Resonance, kick tuning, kick length, open hi-hat length.

## Changing the scripts

- Sounds: tables `L` and `R` in `basslines.py`. Drum patterns and kits: `drums.py`.
- After a change, this has to reproduce both banks (`cmp` without output), unless the change is intended:

      B=presets/bank2__tk2_soundbank_filled_with_ai_v2.syx; T=$(mktemp -d)
      python3 .claude/skills/sid-generate/sid_generate.py bass .claude/skills/sid-generate/examples/basslines.txt --base $B --first 57 --replace -o $T/b.syx && cmp $T/b.syx $B
      python3 .claude/skills/sid-generate/sid_generate.py drums $B .claude/skills/sid-generate/examples/styles.txt --bank F -o $T/d.syx && cmp $T/d.syx presets/bank6__ai_drums.syx

- Meaning of the patch bytes: `doc/mbsidv2_sysex_implementation.txt`. If it contradicts the firmware (`src/sid_se_{b,d}.inc`), the firmware is right.
- `check.py` calculates; it doesn't replace listening.
