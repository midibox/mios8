<!-- HEADER 3 MIDIbox SID V2 User Manual --- Multi Engine -->

**[Back to main page...](midibox_sid_manual.html)**

# MIDIbox SID V2

# User Manual --- Multi Engine

In this chapter it is assumed that you are already familar with the [Lead Engine](midibox_sid_manual_l.html), so that only the differences need to be explained in detail.

Main difference of the Multi engine is the dynamical voice allocation. Instead of fixed assignments, voices will be selected automatically for six independent instruments.

Advantages:
- Instruments can be played polyphonic. Algorithm: "oldest note will be killed first" (same handling as used in [MIDIbox FM](midibox_fm.html)).
- But also monophonic assignments are possible, which allows to play up to 6 different instruments the same time (Sidenote: which means, that if your MIDIbox SID is stuffed with 4 cores and 8 SIDs, you can play up to 24 instruments - this section talks about the engine running on a single core, but you are free to use it on multiple cores in parallel).
-
- MIDI channel assignments and keyboard zones can be configured within an [Ensemble](midibox_sid_manual_e.html)
- Each voice has two dedicated LFOs and one envelope with individual depths for Pitch, Pulsewidth and Filter CutOff modulation (makes 12 LFOs and 6 ENVs which are running in parallel!)
- In addition, each voice has an own wavetable (makes 6 wavetables which can run in parallel!!!)
- There are individual velocity and pitchbender assignments for each instrument, but also global velocity/pitchbender/aftertouch and 5 knob assignments which can control the parameters of a specific, or all instruments

But there are also disadvantages, which are mainly based on the construction of the SID chip:
- 6 voices are only available when two SID chips are connected to the MIDIbox SID core (each SID chip contains three oscillators). With a single SID, the 6 instruments have to share three voices, which only makes sense when they are not played the same time.
- in most cases it's better to center the two audio channels (especially in poly mode) - stereo sounds can only be realized by using two instruments and assigning them to specific voices (-> see CFG page), but the [Lead Engine](midibox_sid_manual_l.html) provides more sophisticated functions for stereo effects!
- no modulation and trigger matrix available. There are only static modulation assignments (LFO1/LFO2/ENV -> Pitch/Pulsewidth/Filter), but with individual depths!
- external CV outputs can only be modulated via (steppy) wavetables, or with the F2A (Filter-to-Analog) option in the [Ensemble](midibox_sid_manual_e.html) menu.
- biggest drawback: each SID chip provides only a single filter for three oscillators! Oscillator assignments to the filter are static and they are not dynamically changed by the voice allocator to avoid loud, unintentional switching sounds.
- and another imperfection of the SID chip should be highlighted again: due to the ADSR bug it can happen, that with certain VCA ADSR settings (especially high attack, decay and/or release rates), a note will be broken while it starts to play. Best working ADSR settings have to be tried out while playing the song. Or A, D and R has to be set to 0 (sustain=15).\
  Alternatively the ABW (ADSR Bug Workaround) function can be activated, but this results into a latency of at least 30 mS.

<!-- TOC -->

## Root Menu

This is the root menu of the multi engine. In difference to the [Lead Engine](midibox_sid_manual_l.html), you will miss the MOD (Modulation Matrix) and TRG (Trigger Matrix) entries.
<center><img class="lcd" src="midibox_sid/cs2/m_root1.gif" width="578" height="38" alt="Root"></center>

The root menu gives you quick access the submenus, which are described below.

## "Shift" Menu

To initialise a Multi Patch, press the SHIFT (formerly LINK) button, and press the second select button below the LCD to change to the Ml (Multi) engine:
<center><img src="midibox_sid/cs2/m_shift1.gif" width="242" height="38" alt="Shift"></center>

## OSCillator menu

<center><img class="lcd" src="midibox_sid/cs2/m_osc1.gif" width="722" height="38" alt="Oscillator"></center>

All parameters have the same purpose like described for the [Lead engine](midibox_sid_manual_l.html). Instead of the OSC (oscillator), the **Ins**trument has to be selected (1-6).

Note that due to the voice allocation algorithm, there is no fixed relation between instrument and oscillator number by default. Sync and Ringmodulation effects have to be handled with special care, as the audio pathes for these effects are fixed within the SID chip. A static voice assignment has to be used for these functions (-> CFG menu) to get them properly working.

The variable oscillator phase has only a simple replacement (Phs flag) which restarts the oscillator when the gate is activated. This feature is also known as "hard-sync" and especially useful for percussive sounds.

## FILter menu

<center><img src="midibox_sid/cs2/m_fil1.gif" width="338" height="38" alt="Filter"></center>

As mentioned above, the filter channels are not automatically routed to avoid loud switching sounds while voices are re-assigned. Therefore filtered sounds require a static voice assignment (-> CFG menu) which matches with the enabled filter channel. Alternatively it can be used for a single polyphonic instrument - in this case, all filter channels should be enabled.

## LFO menu

<center><img src="midibox_sid/cs2/m_lfo1.gif" width="578" height="38" alt="LFO"></center>

Each instrument features two LFOs with fixed modulation routing to Pitch, Pulsewidth and Filter. The modulation depth for these targets can be changed individually (**D.P** (Depth Pitch), **DPW** (Depth Pulsewidth), **D.F** (Depth Filter).

## ENVelope menu

<center><img src="midibox_sid/cs2/m_env1.gif" width="434" height="38" alt="Envelope"></center>

Each instrument provides one envelope with fixed modulation routing to Pitch, Pulsewidth and Filter. The modulation depth for these targets can be changed individually (**D.P** (Depth Pitch), **DPW** (Depth Pulsewidth), **D.F** (Depth Filter).

In difference to the [Lead Engine](midibox_sid_manual_l.html), only Attack, Decay, Sustain and Release phase is available. The curve parameter affects all ramps.

## ConFiGuration menu

<center><img src="midibox_sid/cs2/m_cfg1.gif" width="482" height="38" alt="Configuration"></center>

In difference to the [Lead Engine](midibox_sid_manual_l.html), this page has a new **VAs** (Voice Assignments) parameter which provides following selections:
- **LR (Left/Right):** instrument is either played on the left, or right SID audio channel (6 voices available).
- **L- (Left):** instrument is only played on the left SID audio channel (3 voices available).
- **-R (Right):** instrument is only played on the right SID audio channel (3 voices available).
- **O1..O6:** selects an individual oscillator for the instrument. Take note, that this option also locks the oscillator for instruments which haven't explicitely assigned it. Example: if all Instruments are assigned to LR, but Instrument #3 and #4 to OSC3, only these two instruments will use this oscillator, and all others will share the remaining ones.

*If the Mono option is activated in the [Ensemble Menu](midibox_sid_manual_e.html), voices of the instrument are always assigned to both SID audio channels (3 voices only).*

Also new in this menu is the **Poly** flag, which should be selfexplaining! :-) Up to 6 voices can be played the same time. If more than 6 keys are pressed on the keyboard, the oldest note will be killed first. If Poly mode is not activated, the instrument will be played mono (only a single voice is allocated).

**VeA** (Velocity Assignment) and **PbA** (Pitchbender Assignment) allow to control a single sound parameter with the Note velocity and the Pitchbender. In difference to the appr. Knob function (-> KNB menu), they are working individually for each instrument.

The configuration menu has a small inconsistency: the Volume is handled globally for each SID chip and not individually for each separate voice. Sorry for that, but I haven't found a better place.

## ARPeggiator menu

<center><img src="midibox_sid/cs2/m_arp1.gif" width="578" height="38" alt="Arpeggiator"></center>

The arpeggiator works exactly like for the [Lead Engine](midibox_sid_manual_l.html). Polyphonic arpeggios are not supported (the Poly flag in the CFG menu has no effect) - it always plays on a single voice.

## WaveTable Configuration and Editor menu

<center><img src="midibox_sid/cs2/m_wtc1.gif" width="434" height="38" alt="WT Configuration"></center>

<center><img src="midibox_sid/cs2/m_wte1.gif" width="434" height="38" alt="WT Edit"></center>

The wavetable sequencer works similar to the [Lead Engine](midibox_sid_manual_l.html), but instead of 4, up to 6 wavetables can be played in parallel! Each instrument has its individual wavetable. The parameter set is different (see [MIDIbox SID V2 parameter chart](https://github.com/midibox/mios8/blob/master/apps/synthesizers/midibox_sid_v2/doc/mbsidv2_parameter_chart.txt)).

## KNoBs menu

<center><img src="midibox_sid/cs2/m_knb1.gif" width="626" height="38" alt="Knobs"></center>

Knob assignments are available as well. They are working independent from the instrument layer and can control all instruments of a patch. The special coding of the parameter table (see [MIDIbox SID V2 parameter chart](https://github.com/midibox/mios8/blob/master/apps/synthesizers/midibox_sid_v2/doc/mbsidv2_parameter_chart.txt)) allows to control sound parameters individually for a specific instrument, or for all instruments.

Note that each instrument has an additional, dedicated velocity and pitchbender assignment, which has to be configured in the CFG menu.

## EXTernal menu

<center><img class="lcd" src="midibox_sid/cs2/m_ext1.gif" width="770" height="38" alt="External"></center>

In difference to the [Lead Engine](midibox_sid_manual_l.html), CV outputs are not available as modulation target. The static voltage levels and switch states can be changed here.

The only way to modulate analog outputs within multi patches is the use of the F2A (Filter-to-Analog) option, which can be activated in the [Ensemble menu](midibox_sid_manual_e.html).

## SAVe menu

...is available as well of course! :)
<center><img src="midibox_sid/cs2/m_sav1.gif" width="242" height="38" alt="Save"></center>

<center><img src="midibox_sid/cs2/m_sav2.gif" width="242" height="38" alt="Save"></center>

## RaNDom Generator menu

<center><img src="midibox_sid/cs2/m_rnd1.gif" width="434" height="38" alt="Random"></center>

Note, that in Multi mode you can try the random function by controlling a single instrument over a dedicated channel, or by controlling all instruments over a single channel.

<!-- FOOTER -->
