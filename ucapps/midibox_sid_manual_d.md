<!-- HEADER 3 MIDIbox SID V2 User Manual --- Drum Engine -->

**[Back to main page...](midibox_sid_manual.html)**

# MIDIbox SID V2

# User Manual --- Drum Engine

The drum engine provides prepared "drum models" with optimized parameter sets, which allow you to create chiptune typical percussive sounds on a fast and easy way.

Each patch can store up to 16 drum instruments (-> drum kit), which can either be played via MIDI, or from an internal sequencer.

Since a SID features only 3 oscillators, and a core can only access two SIDs, a dynamic voice allocation is used, similar to the [Multi Engine](midibox_sid_manual_m.html). This means, that 6 of 16 instruments can be played the same time from a single core. If your MIDIbox SID is stuffed with multiple core/SID modules, you can easily extend the number of voices and instruments of course. This approach is especially useful, if drum sounds should be routed to different Fx busses. Within the [Ensemble](midibox_sid_manual_e.html) configuration the drum sections can be assigned to individual keyboard zones and/or MIDI channels.

When drums are triggered via MIDI Notes, the velocity can control one sound parameter of the drum model. This can be configured for each instrument individually. For example the ADSR sustain value (-> volume), the tuning (-> frequency), the wavetable speed, etc... it's even possible, that the velocity of one instrument controls the sound parameter of another instrument in all thinkable combinations. This is especially interesting for ringmodulated sounds.

Alternatively, drums can be played from an internal 8 track/16 steps sequencer. Each track controls two drum instruments. 8 Drum patterns are stored within the patch, and the pattern can be interactively selected from a MIDI keyboard on the same way like known from the [Bassline Engine](midibox_sid_manual_b.html). It's an ideal solution for extensive jam sessions. :-)

<!-- TOC -->

## Sound Demos

The sound samples below should demonstrate the wide range of adjustability of the drum models.
- **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_drums_bd_examples.mp3"#ffffff** <span class="LI">BD1 and BD2</span>
- **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_drums_sd_examples.mp3"#ffffff** <span class="LI">SD1 and SD2</span>
- **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_drums_fx_examples.mp3"#ffffff** <span class="LI">FX1, FX4 and FX5</span>

In the next demo, bassline and drum engine are played together. This is a live recording; the sequences and sound parameters are controlled from a MIDI keyboard. Note: the bass drum is very low-tuned and cannot be regognized with cheap speakers.\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_drums_demo1.mp3"#ffffff**

Following drum kits and sequences are part of the preset library. They are played by two SIDs, which are controlled by a single core. Note that some drum sounds are not played if only one SID is connected. For such a configuration, you should at least enable mono mode (-> [Ensemble](midibox_sid_manual_e.html)) so that all instruments are assigned to the single SID!
- **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_drums_preset_a033.mp3"#ffffff** <span class="LI">A033: Drum Kit 1</span>
- **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_drums_preset_a034.mp3"#ffffff** <span class="LI">A034: Drum Kit 2</span>

## Root Menu

This is the root menu of the Drum Engine:
<center><img src="midibox_sid/cs2/d_root1.gif" width="434" height="38" alt="Root"></center>

The root menu gives you quick access the submenus, which are described below.

## "Shift" Menu

To initialise a drum patch, press the SHIFT (formerly LINK) button, and press the second select button below the LCD to change to the Dr (Drum) engine:
<center><img src="midibox_sid/cs2/d_shift1.gif" width="242" height="38" alt="Shift"></center>

Take note, that the default patch is a very "cheap" one where all sound parameters are set to their default value in order to give you a proper start for editing a new drum kit.

Better drum kits can be found in the preset bank from A033 upwards

## SEQuencer menu

As the TRx0x-style sequencer is the most important feature of the drum engine, the appr. page can be entered with the first item of the root menu.
<center><img src="midibox_sid/cs2/d_seq1.gif" width="338" height="38" alt="Sequencer"></center>

A sequence pattern consists of 8 tracks with 16 steps, and 8 patterns are embedded within a patch.

Following functions are available in the SEQ page:
- **SEQ:** selects 1 of 8 patterns, which should be edited
- **Trk:** selects 1 of 8 tracks, which should be edited
- **EDT:** enters the step **ED**i**t**or, more infos about this special page below.
- **Cpy:** copies the current pattern into a buffer
- **Pst:** paste: copies the buffer content into the current pattern
- **Clr:** clears the current pattern
- **SQC:** shortcut to the SQC page

The step editor displays the 16 steps of the selected track, and allows you to modify them. The characters at the upper line are standing for:
- **.:** no instrument is played
- **\*:** primary instrument will be played
- **A:** primary instrument will be played accented (increased sustain, decreased decay)
- **S:** the secondary instrument will be played (w/o accent)

<!-- -->

- Track 1 Controls Instrument #1 (primary: \* and A) and #2 (secondary: S)
- Track 2 Controls Instrument #3 (primary: \* and A) and #4 (secondary: S)
- Track 3 Controls Instrument #5 (primary: \* and A) and #6 (secondary: S)
- Track 4 Controls Instrument #7 (primary: \* and A) and #8 (secondary: S)
- Track 5 Controls Instrument #9 (primary: \* and A) and #10 (secondary: S)
- Track 6 Controls Instrument #11 (primary: \* and A) and #12 (secondary: S)
- Track 7 Controls Instrument #13 (primary: \* and A) and #14 (secondary: S)
- Track 8 Controls Instrument #15 (primary: \* and A) and #16 (secondary: S)

The advantage of this method: it saves memory (8 sequences available instead of 4), and it allows to realize the typical Open/Close HH or High/Low Tom scheme from a single track.
<center><img src="midibox_sid/cs2/d_edt1.gif" width="242" height="38" alt="Sequencer Edit"></center>

- **G/A/S:** toggles the selected step between Off/Gate On/Accented/Secondary mode
- **Rot:** activates a rotate function, which allows you to scroll the pattern left/right. Press the button again to deactivate this function.
- **Rnd:** overwrites the track with a random pattern
- **Clr:** clears the track
- **DRM:** jumps into the DRM menu page. The instrument number will be set automatically according to the selected track

The step is selected with the main encoder.\
Take note that the track can be selected with the Up/Down buttons of the control surface while in this page. Additionally, tracks can be directly selected with the 8 mod target buttons (named with E1/E2/L1/...L6).

The sequencer configuration page contains following items:
<center><img src="midibox_sid/cs2/d_sqc1.gif" width="290" height="38" alt="Sequencer Config"></center>

- **On:** enables/disables the sequencer function. *If disabled, drums can be directly played via MIDI!*
- **Seq:** selects the initial pattern after a patch change. A pattern is normaly started **and selected** by pressing a note on a keyboard. So, this value is only relevant if you are using an alternative start method (e.g. MIDI start event if MBSID Clock generator in slave mode)
- **Spd:** the sequence speed, derived from the global BPM rate (Ensemble->Clk menu). Since the BPM generator is running at quadrupled clock rate, the frequency should be divided by 4 in order to get back the "normal" BPM rate.
- **Len:** the track length (1..16 steps)
- **S16:** if active, pattern changes (e.g. via MIDI keyboard) won't take place immediately, but once the next bar is played. This allows you to synchronize pattern changes to a 4/4 measure.
- **SEQ:** shortcut to the SEQ page

## DRuM menu menu

This is the only page where drum instruments are edited:
<center><img class="lcd" src="midibox_sid/cs2/d_drm1.gif" width="626" height="38" alt="Drums"></center>

- **Ins(trument):** selects the drum instrument (1..16)
- **Mdl (Model):** selects the drum model - the number of available models depends on the firmware version
- **Attack/Decay/Sustain/Release:** controls the VCA envelope of the SID oscillator.
- **Tun(e):** controls the pitch from -2..+2 octaves in 256 steps.
- **GL (Gatelength):** changes the gatelength from -127..0..128 (256 steps)
- **Spd (Speed):** changes the wavetable speed from -127..0..128 (256 steps)
- **PAR:** each drum model provides a special parameter which changes specific parts of the wavetable, for example the pitch of a specific WT step, or the noise frequency. This parameter is adjustable from -127..0..128 (256 steps)
- **VAs:** the voice assignment:
  - **LR (Left/Right):** instrument is either played on the left, or right SID audio channel (6 voices available).
  - **L- (Left):** instrument is only played on the left SID audio channel (3 voices available).
  - **-R (Right):** instrument is only played on the right SID audio channel (3 voices available).
  - **O1..O6:** selects an individual oscillator for the instrument. Take note, that this option also locks the oscillator for instruments which haven't explicitely assigned it. Example: if all Instruments are assigned to LR, but Instrument #3 and #4 to OSC3, only these two instruments will use this oscillator, and all others will share the remaining ones.

  <span class="LI">The voice assignment is important, whenever drum sounds are ringmodulated, or routed through the filter (the filter is not switched dynamically, as this would result into unwanted "popping" sounds). Also for routing to external Fx busses it's useful to predefine the SID audio output channel (L- or -R).</span>
- **VeA (Velocity Assignment):** allows to control a single sound parameter with the Note velocity. In difference to the appr. Knob function (-> KNB menu), they are working individually for each instrument. See also the [MIDIbox SID V2 parameter chart](https://github.com/midibox/mios8/blob/master/apps/synthesizers/midibox_sid_v2/doc/mbsidv2_parameter_chart.txt) for available controllers.
- **Rnd (Random):** a randomizer which only changes the currently selected instrument - it's a very useful feature for finding exotic sound configurations!

## FILter menu

Within the filter menu you can control the parameters of the SID filter. Each SID has only one 12db multistate filter, which can be assigned to the three oscillators and/or to the external audio input. Note that by default changes will take place for the left and right channel. By selecting a single channel within the "Shift" menu, you can do modifications for the two filters separately.

Use the voice assigmment option within the DRM menu (-> VAs) if only specific drum instruments should be filtered.
<center><img src="midibox_sid/cs2/d_fil1.gif" width="338" height="38" alt="Filter"></center>

- **Chn (Channel):** assigns the filter to oscillator channel 1/2/3
- **Cut (CutOff):** sets the cutoff frequency (12bit value) from 000 to FFF (hexadecimal format).
- **Res (Resonance):** is a peaking effect which emphasizes frequency components at the CutOff frequency of the filter, causing a sharper sound. The intensity of the resonance can be set from 0-15.
- **Mod (Filter Mode):** sets the filter mode - note that mixed notes like Lowpass/Highpass are possible, which results into a notch effect (inverted bandpass).
  - **L (Lowpass):** all frequency components below the Cutoff frequency are passed unaltered, while all frequency components above the Cutoff are attenuated at a rate of appr. 12 dB/Octave
  - **B (Bandpass):** all frequency components above and below the Cutoff frequency are attenuated at a rate of appr. 6 dB/Octave
  - **H (Highpass):** all frequency components above the Cutoff frequency are passed unaltered, while all frequency components below the Cutoff are attenuated at a rate of appr. 12 dB/Octave
- **Ext (External):** external Audio IN is passed to the filter
- **3Of (3rd oscillator off):** a special SID function which disconnects the oscillator 3 output from the mixer. This allows to use OSC3 for sync/ringmodulation without any undesirable output.
- **FIP (Filter Interpolation):** this option smoothes CutOff changes. It is especially useful when CutOff is changed via CC (-> low resolution). to reduce the steppiness. The option is not useful when the CutOff parameter is modulated rom a fast LFO or envelope (on the other hand: it produces interesting effects in such cases ;-)

## ConFiGuration menu

Some basic settings for the MBSID Drum engine are collected here.
<center><img src="midibox_sid/cs2/d_cfg1.gif" width="242" height="38" alt="Configuration"></center>

- **ACh:** audio channel (Left/Right) - selects the left/right or both audio channels. Selection is only relevant for the Vol(ume) parameter.
- **Vol (Volume):** adjusts the output volume of the SID.
- **ABW (ADSR Bug Workaround):** (independent from L/R flag) an option which provides a method to overcome the ADSR bug.\
  The drum engine handles this option differently from the other engines. The test bit will be set together with gate for ca. 30 mS in order to reset the oscillator and to start the envelope. The waveform generator will be turned off durig this time in order to disable the sound output. After this delay, the waveform will be enabled again, and the drum sound starts immediately without wacky timings.\
  This approach is also known as "hard-sync", and used in most C64 tunes.\
  It results into a more deterministic sound output, but the latency makes it unsuitable for live playing. So, this feature can only be used in conjunction with the internal sequencer, or with an external sequencer which allows to compensate the delay.\
  Note also, that a part of the ADSR attack phase is skipped (however, thats no real issue for drum sounds...)\
  Due to the better results, this option is enabled by default!\
  *Hot tip:*: there is a simple trick which allows you to play a bassline and drum sequence in synch during a live session: just add an audio delay unit with t_delay=30 mS (e.g. VST based) to the SID outputs which are playing the basslines in order to compensate the timings.

## KNoBs menu

<center><img src="midibox_sid/cs2/d_knb1.gif" width="626" height="38" alt="Knobs"></center>

Knob assignments are available as well. The special coding of the parameter table (see [MIDIbox SID V2 parameter chart](https://github.com/midibox/mios8/blob/master/apps/synthesizers/midibox_sid_v2/doc/mbsidv2_parameter_chart.txt)) allows to control sound parameters individually for a specific, or the currently selected drum instrument.

## EXTernal menu

<center><img class="lcd" src="midibox_sid/cs2/d_ext1.gif" width="770" height="38" alt="Externals"></center>

In difference to the [Lead Engine](midibox_sid_manual_l.html), CV outputs are not available as modulation target. The static voltage levels and switch states can be changed here.

## SAVe menu

...is available as well of course! :)
<center><img src="midibox_sid/cs2/d_sav1.gif" width="242" height="38" alt="Save"></center>

<center><img src="midibox_sid/cs2/d_sav2.gif" width="242" height="38" alt="Save"></center>

## RaNDom Generator menu

<center><img src="midibox_sid/cs2/d_rnd1.gif" width="338" height="38" alt="Random"></center>

Parts of a drum patch can be randomized with a single push on the button.\
Please note, that good results can be found faster by using the randomize function within the DRM and SEQ editor page, because it only changes the currently selected item, and doesn't overwrite the parameters/patterns of the remaining instruments/sequences.

<!-- FOOTER -->
