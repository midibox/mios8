<!-- HEADER 3 MIDIbox SID V2 -->

# MIDIbox SID V2

### Created 2002-2007

<div><img src="midibox_sid/midibox_sid_cs2.jpg" width="575" height="502" style="display:block;width:100%;height:auto"></div>

- **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_demo1.mp3"#ffffff** <span class="LI"><a href="midibox_sid_manual_l.html"><b>Lead Engine</b></a></span>
- **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsid_v2_tk2_soundbank_demo.mp3"#ffffff** <span class="LI"><a href="midibox_sid_manual_b.html"><b>Bassline Engine</b></a></span>
- **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_drums_preset_a034.mp3"#ffffff** <span class="LI"><a href="midibox_sid_manual_d.html"><b>Drum Engine</b></a></span>
- **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_cv_out2.mp3"#ffffff** <span class="LI"><a href="midibox_sid_manual_m.html"><b>Multi Engine (w/ external analog filters)</b></a></span>
- **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_superpoly_experiment.mp3"#ffffff** <span class="LI"><a href="midibox_sid_manual_e.html"><b>Superpoly</b></a></span>
- **MP3**"http://www.ucapps.de/mp3/midibox_sid/j00lz-MB_6582_Test3.mp3"#ffffff** <span class="LI">Demo by j00lz</span>

<div>
<iframe src="https://player.vimeo.com/video/1633684" width="640" height="483" frameborder="0" webkitallowfullscreen mozallowfullscreen allowfullscreen></iframe>
<p><a href="https://vimeo.com/1633684">MIDIbox SID V2 Bassline Demo #3 c64</a> from <a href="https://vimeo.com/ucapps">Thorsten Klose</a> on <a href="https://vimeo.com">Vimeo</a>.</p>
</div>

<div>
<iframe src="https://player.vimeo.com/video/1634079" width="640" height="483" frameborder="0" webkitallowfullscreen mozallowfullscreen allowfullscreen></iframe>
<p><a href="https://vimeo.com/1634079">MIDIbox SID V2 Bassline Demo #5</a> from <a href="https://vimeo.com/ucapps">Thorsten Klose</a> on <a href="https://vimeo.com">Vimeo</a>.</p>
</div>

<div>
<iframe src="https://player.vimeo.com/video/8003266" width="640" height="360" frameborder="0" webkitallowfullscreen mozallowfullscreen allowfullscreen></iframe>
<p><a href="https://vimeo.com/8003266">sammichSID, MB-808, MIDIbox SEQ</a> from <a href="https://vimeo.com/ucapps">Thorsten Klose</a> on <a href="https://vimeo.com">Vimeo</a>.</p>
</div>

<div><iframe width="560" height="315" src="https://www.youtube.com/embed/2DkwQ9ldVxk" frameborder="0" allowfullscreen></iframe>
<br><a href="https://www.youtube.com/watch?v=2DkwQ9ldVxk" target="_blank">Demo Tune by Robert Engstrand</a></div>

<div><iframe width="560" height="315" src="https://www.youtube.com/embed/-4jPz548xKc" frameborder="0" allowfullscreen></iframe>
<br><a href="https://www.youtube.com/watch?v=-4jPz548xKc" target="_blank">MIDIbox SID V2 Bassline Demo 2026</a></div>

[Users Manual of MIDIbox SID V2](midibox_sid_manual.html) (provides a lot of details and additional sound samples)

[Link to old MIDIbox SID V1 page](midibox_sid_v1.html)
<div><img src="midibox_sid/midibox_sid_v2_inside.jpg" width="575" height="431" style="display:block;width:100%;height:auto"><br><i>The home of 4xPIC18F4685 and 8xSIDs</i></div>

## Application Overview

The overview shows how MIDIbox SID V2 fits into your setup: on the left what you play it with, in the middle how the synthesizer creates its sounds, and on the right what you hear.

<div class="arch">
<svg viewBox="0 0 960 757" width="960" height="757" role="img" aria-labelledby="sid-title sid-desc" xmlns="http://www.w3.org/2000/svg">
<title id="sid-title">MIDIbox SID V2 from the user point of view</title>
<desc id="sid-desc">Left: what you play it with (MIDI keyboard, control surface, knobs and CV inputs, MIDI clock, computer). Middle: MIDIbox SID V2 with the Lead, Bassline, Drum and Multi engines, the SID sound, the modulation system and ensembles. Right: what you hear (SID audio, external analog filters, CV outputs for analog synths, SysEx dumps). Bottom: patches and ensembles on BankSticks, and the PIC18F4685 based core modules.</desc>
<rect x="0" y="0" width="222" height="569" rx="8" class="band"/>
<rect x="0" y="0" width="6" height="569" rx="3" fill="#1d6f9a"/>
<text x="20" y="26" class="t">What you play</text>
<rect x="14" y="44" width="194" height="105" rx="6" class="sub"/>
<rect x="14" y="44" width="4" height="105" rx="2" fill="#1d6f9a"/>
<text x="28" y="65" class="b">MIDI keyboard</text>
<text x="28" y="83" class="d">notes, velocity, aftertouch,</text>
<text x="28" y="101" class="d">modwheel, pitch bender;</text>
<text x="28" y="119" class="d">channels and split zones</text>
<text x="28" y="137" class="d">per instrument</text>
<rect x="14" y="159" width="194" height="87" rx="6" class="sub"/>
<rect x="14" y="159" width="4" height="87" rx="2" fill="#1d6f9a"/>
<text x="28" y="180" class="b">Control surface</text>
<text x="28" y="198" class="d">LCD, encoders, buttons and</text>
<text x="28" y="216" class="d">a modulation matrix with</text>
<text x="28" y="234" class="d">LEDs, on the master core</text>
<rect x="14" y="256" width="194" height="87" rx="6" class="sub"/>
<rect x="14" y="256" width="4" height="87" rx="2" fill="#1d6f9a"/>
<text x="28" y="277" class="b">Knobs and CV inputs</text>
<text x="28" y="295" class="d">5 knob functions, each</text>
<text x="28" y="313" class="d">controls 2 of up to 256</text>
<text x="28" y="331" class="d">sound parameters</text>
<rect x="14" y="353" width="194" height="87" rx="6" class="sub"/>
<rect x="14" y="353" width="4" height="87" rx="2" fill="#1d6f9a"/>
<text x="28" y="374" class="b">MIDI clock</text>
<text x="28" y="392" class="d">master or slave, 96 ppqn:</text>
<text x="28" y="410" class="d">syncs sequences, arps,</text>
<text x="28" y="428" class="d">LFOs and envelopes</text>
<rect x="14" y="450" width="194" height="105" rx="6" class="sub"/>
<rect x="14" y="450" width="4" height="105" rx="2" fill="#1d6f9a"/>
<text x="28" y="471" class="b">Computer</text>
<text x="28" y="489" class="d">editor panels (Ctrlr), all</text>
<text x="28" y="507" class="d">parameters via NRPN, CC</text>
<text x="28" y="525" class="d">and SysEx; C64 tunes</text>
<text x="28" y="543" class="d">via the ASID protocol</text>
<rect x="252" y="0" width="456" height="569" rx="8" class="band"/>
<rect x="252" y="0" width="6" height="569" rx="3" fill="#9bb21e"/>
<text x="272" y="26" class="t">MIDIbox SID V2</text>
<text x="418" y="26" class="d">up to 4 cores with 2 SIDs each</text>
<text x="266" y="58" class="b">Every patch selects one of four sound engines</text>
<rect x="266" y="68" width="209" height="69" rx="6" class="sub"/>
<rect x="266" y="68" width="4" height="69" rx="2" fill="#9bb21e"/>
<text x="280" y="89" class="b">Lead Engine</text>
<text x="280" y="107" class="d">stereo leads with 6 OSCs,</text>
<text x="280" y="125" class="d">superpoly over several cores</text>
<rect x="485" y="68" width="209" height="69" rx="6" class="sub"/>
<rect x="485" y="68" width="4" height="69" rx="2" fill="#9bb21e"/>
<text x="499" y="89" class="b">Bassline Engine</text>
<text x="499" y="107" class="d">303ish basslines with internal</text>
<text x="499" y="125" class="d">sequencer, 2 per core (L/R)</text>
<rect x="266" y="150" width="209" height="69" rx="6" class="sub"/>
<rect x="266" y="150" width="4" height="69" rx="2" fill="#9bb21e"/>
<text x="280" y="171" class="b">Drum Engine</text>
<text x="280" y="189" class="d">16 instruments, 20 models,</text>
<text x="280" y="207" class="d">sequencer with 8 tracks</text>
<rect x="485" y="150" width="209" height="69" rx="6" class="sub"/>
<rect x="485" y="150" width="4" height="69" rx="2" fill="#9bb21e"/>
<text x="499" y="171" class="b">Multi Engine</text>
<text x="499" y="189" class="d">polyphonic, 6 instruments on</text>
<text x="499" y="207" class="d">different channels or zones</text>
<rect x="266" y="234" width="428" height="87" rx="6" class="sub"/>
<rect x="266" y="234" width="4" height="87" rx="2" fill="#9bb21e"/>
<text x="280" y="255" class="b">The SID sound</text>
<text x="280" y="273" class="d">3 oscillators per SID with triangle, saw, pulse, noise and</text>
<text x="280" y="291" class="d">mixed waveforms, sync and ring modulation, 12 dB multimode</text>
<text x="280" y="309" class="d">filter, calibrated for 6581 and 8580/6582</text>
<rect x="266" y="331" width="428" height="117" rx="6" class="sub"/>
<rect x="266" y="331" width="4" height="117" rx="2" fill="#8a5cb8"/>
<text x="280" y="352" class="b">Modulation (Lead Engine)</text>
<text x="280" y="370" class="d">updated every 2 mS with 24 bit resolution</text>
<rect x="280" y="380" width="58" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="309" y="396" class="c" text-anchor="middle">6 LFOs</text>
<rect x="344" y="380" width="94" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="391" y="396" class="c" text-anchor="middle">2 envelopes</text>
<rect x="444" y="380" width="94" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="491" y="396" class="c" text-anchor="middle">8 mod paths</text>
<rect x="544" y="380" width="116" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="602" y="396" class="c" text-anchor="middle">trigger matrix</text>
<rect x="280" y="410" width="101" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="330" y="426" class="c" text-anchor="middle">4 wavetables</text>
<rect x="387" y="410" width="116" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="445" y="426" class="c" text-anchor="middle">6 arpeggiators</text>
<rect x="509" y="410" width="86" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="552" y="426" class="c" text-anchor="middle">portamento</text>
<rect x="266" y="458" width="428" height="87" rx="6" class="sub"/>
<rect x="266" y="458" width="4" height="87" rx="2" fill="#9bb21e"/>
<text x="280" y="479" class="b">Patches, ensembles and tools</text>
<text x="280" y="497" class="d">ensembles store the MIDI, clock and instrument setup</text>
<text x="280" y="515" class="d">of all cores; random patch generator, non-destructive</text>
<text x="280" y="533" class="d">parameter changes from all control sources</text>
<rect x="738" y="0" width="222" height="569" rx="8" class="band"/>
<rect x="738" y="0" width="6" height="569" rx="3" fill="#a5793a"/>
<text x="758" y="26" class="t">What you hear</text>
<rect x="752" y="44" width="194" height="105" rx="6" class="sub"/>
<rect x="752" y="44" width="4" height="105" rx="2" fill="#a5793a"/>
<text x="766" y="65" class="b">SID audio</text>
<text x="766" y="83" class="d">up to 8 SID chips: 6581,</text>
<text x="766" y="101" class="d">8580/6582 or SwinSID,</text>
<text x="766" y="119" class="d">stereo with 2 SIDs per</text>
<text x="766" y="137" class="d">core</text>
<rect x="752" y="159" width="194" height="105" rx="6" class="sub"/>
<rect x="752" y="159" width="4" height="105" rx="2" fill="#a5793a"/>
<text x="766" y="180" class="b">External filters and FX</text>
<text x="766" y="198" class="d">analog filters like Moog,</text>
<text x="766" y="216" class="d">SSM, CEM or TB303 circuits,</text>
<text x="766" y="234" class="d">controlled by envelopes</text>
<text x="766" y="252" class="d">and LFOs</text>
<rect x="752" y="274" width="194" height="87" rx="6" class="sub"/>
<rect x="752" y="274" width="4" height="87" rx="2" fill="#a5793a"/>
<text x="766" y="295" class="b">Analog synths</text>
<text x="766" y="313" class="d">up to 8 CV outputs with</text>
<text x="766" y="331" class="d">12 bit and 8 digital</text>
<text x="766" y="349" class="d">switches per core</text>
<rect x="752" y="371" width="194" height="69" rx="6" class="sub"/>
<rect x="752" y="371" width="4" height="69" rx="2" fill="#a5793a"/>
<text x="766" y="392" class="b">Your DAW</text>
<text x="766" y="410" class="d">patch and bank dumps</text>
<text x="766" y="428" class="d">via SysEx</text>
<line x1="224" y1="284" x2="242" y2="284" stroke="#1d6f9a" stroke-width="3"/>
<path d="M240,277 L250,284 L240,291 Z" fill="#1d6f9a"/>
<line x1="710" y1="284" x2="728" y2="284" stroke="#a5793a" stroke-width="3"/>
<path d="M726,277 L736,284 L726,291 Z" fill="#a5793a"/>
<rect x="0" y="583" width="960" height="96" rx="8" class="band"/>
<rect x="0" y="583" width="6" height="96" rx="3" fill="#13958f"/>
<text x="20" y="609" class="t">BankSticks</text>
<text x="20" y="633" class="d">Up to 7 BankSticks (64k EEPROMs) store 896 patches for any engine, one more BankStick stores 128 ensembles.</text>
<text x="20" y="651" class="d">Preset sound banks (e.g. vintage, basslines, arpeggios) are included as SysEx files.</text>
<rect x="0" y="693" width="960" height="64" rx="8" fill="#5d6b78"/>
<text x="20" y="719" class="t w">Hardware</text>
<text x="20" y="740" class="d w">MIOS8, PIC18F4685</text>
<text x="230" y="721" class="c w b">Master core</text>
<text x="230" y="739" class="c w">control surface, 2 SIDs</text>
<text x="475" y="721" class="c w b">Up to 3 slave cores</text>
<text x="475" y="739" class="c w">linked via MBNet (CAN)</text>
<text x="720" y="721" class="c w b">Complete solutions</text>
<text x="720" y="739" class="c w">MB-6582, sammichSID</text>
</svg>
</div>

## Features

MIDIbox SID is a non-commercial & "DIY-only" project. Beside of the common SID functions (three oscillators, triangle/saw/pulse/noise and mixed waveforms, independent envelope generators for the amplitudes, sync & ringmodulation, 12db multistate low/band/highpass/notch filter) it features four different software based synthesizer engine implementations:

**Lead Engine:**
- Mono or Legato Play Mode, optional SusKey portamento/glide control
- 8 modulation pathes with 24bit resolution. Each consists of two sources (e.g. ENV/LFO/MP Feedback/Wavetable/Constants), which can be combined with an operator (e.g. Add/Sub/Mul/XOR/AND/OR/Binary Operations/S&H/...) and routed to multiple modulation targets (e.g. Pitch/Pulsewidth/Filter/Volume/LFO Depth/Rate/Wavetable Position/CV outputs/...)
- Stereo modulation of two SID chips (=2\*3 oscillators assigned to two audio channels), controlled from a single core
- 2 DADDSRR envelopes sources with optional non-linear curve for Attack/Decay/Release. Positive/Negative (invertable) depth. Delayable. Different Loop Point configuration possible. Synchable to MIDI Clock. Retriggerable via Trigger Matrix.
- 6 LFOs sources with different waveforms. Freerunning or synched. LFO Cross- and MIDI-Synchronisation possible via Trigger Matrix. Optional oneshot mode. Delayable. Selectable Phase. Positive/Negative (invertable) depth. Depth and Rate can be modulated via Modulation Matrix.
- 6 independent Arpeggiators with various direction modes, variable octave range and gatelength. Optional oneshot mode and "constant cycle" time.
- 4 independent Wavetable Sequencers with access to a 128 step memory, assignable to different sound parameters (also usable as sequencer for complex arpeggiator textures). Loop or Oneshot function. Wavetable position can be modulated from any source (e.g. Key Number, Velocity, ModWheel, Envelope, LFO, ...) via Modulation matrix. Step position can be incremented/reset via Trigger Matrix.
- Trigger matrix with various sources (e.g. Note/Envelope/LFO/MIDI Clock/...) and targets (e.g. OSC Gate/Envelope Attack and Release/LFO Restart/Wavetable Step and Restart/...)
- Fine Tuning and Pitch Bender with configurable Pitch Range
- Portamento/Glide function with different modes (logarithmic/constant time/Glissando)
- Oscillator Phase Synchronization with selectable delay between oscillators
- Detune function which affects all 6 oscillators (stereo configuration)) with a single parameter for fat sounds!
- Lead engines, running on multiple cores, can be combined to a "superpoly mode"

**Multi Engine:**
- polyphonic playing of two SID chips, and/or individual control of 2\*3 SID oscillators
- dynamic or explicit voice allocation assignments
- 6 instruments which can be assigned to different MIDI channels and/or keyboard split zones
- two dedicated LFOs and one envelope for each voice, which can be assigned to Pitch/Pulsewidth and Filter CutOff with individual depths
- 6 independent Arpeggiators with various direction modes, variable octave range and gatelength
- 6 wavetable sequencers (an own for each voice)

**Bassline Engine:**
- optimized for 303ish sounds with dedicated parameter set (easy to use for fast success)
- two independent basslines are available for left/right SID audio channel
- One master and two slave oscillators with different waveforms/octave transpose/sync/ringmod/static note/detune/variable phase offset!
- supports direct MIDI control or internal sequencing
- the basslines can be assigned to different MIDI channels and/or keyboard split zones
- 2 independent Arpeggiators with various direction modes, variable octave range and gatelength
- 8 sequences, directly controllable from MIDI keyboard or Control Surface
- Sequencer controls Note/Octave/Accent/Slide/assignable sound parameter
- external analog filters (e.g. Moog Ladder, SSM based, CEM based, original TB303 circuit, etc...) can be controlled from SW based envelopes and LFOs (-> F2A option)

**Drum Engine:**
- optimized for C64ish drum sounds with dedicated parameter set (easy to use for fast success)
- 16 drum instruments with dynamic or explicit voice allocation assignments
- 20 different drum models with variable parameters (firmware allows to add more models in future)
- Supports direct MIDI control or internal sequencing
- 8 sequences with 8 tracks, directly controllable from MIDI keyboard or Control Surface

**Thanks to the generic concept, each engine supports in addition:**
- a consistent user interface
- "ensembles" which store the MIDI/Clock/Instrument configuration of 4 MBSID cores
- access to two SIDs per core
- each core can handle any synth engine (selectable via patch configuration)
- 7\*64k [BankSticks](mbhp_bankstick.html) can store 7\*128 (=896) patches, independent from the used engines
- one additional [BankSticks](mbhp_bankstick.html) used to store 128 ensembles
- a global clock generator with 96ppqn resolution (master/slave) with selectable BPM (in master mode) which can synch Sequences, Arpeggiators, LFOs, Envelopes and trigger targets which are part of the Trigger Matrix
- control of up to 8 external CV outputs (analog voltages with 12bit resolution) per core
- control of up to 8 external digital switches per core
- 5 "knob" functions. Sources: MIDI/Control Surface/Analog Inputs (CV Inputs); Target of each knob: 2 of up to 256 sound parameters with configurable min/max range
- Modulation Wheel/Velocity/Aftertouch/PitchBender Assignments
- up to 256 parameters can be accessed via NRPN messages with full resolution
- access to all parameters and patches via SysEx
- non-destructive accesses to sound parameters (shadowed patches) from all control sources (e.g. Wavetable, Knobs, NRPN, CC, etc...)
- filter calibration for each connected SID (allows you to equalize both types, 6581 and 8580/6582)
- a random patch generator - not only for the whole patch, but also for individual parts

**Special Features:**
- sophisticated [control surface](midibox_sid_manual_fp.html) which is running on the master core
- get control over up to 8 SID chips with 4 PIC18F4685 cores!
- enjoy the extremely high update rate of 2 mS and modulation resolution of 24bit (C64 based solutions normaly support 20 mS and 8bit resolution, and can only control a single SID chip)
- exploring new land by adding analog circuitry (Filters/Fx) and controlling it from the modulation matrix
- control the internal sequencers from your MIDI keyboard - concept is focused on live jam sessions
- listen to good old C64 tunes on original SID chips by using the ASID protocol (SidStation)
- control your analog synths from the [mighty sound engine](midibox_sid_manual_cv.html)!
- [Modular](mbhp.html) and <a href="https://www.midibox.org/dokuwiki/wilba_mb_6582" target="_blank">complete</a> PCB solutions available
- extend the source code by individual features
- a <a href="https://forum.midibox.org" target="_blank">helpful DIY community</a>

<div><img src="midibox_sid/mb-6582.jpg" width="500" height="333" style="display:block;width:100%;height:auto"><br><a href="https://www.midibox.org/dokuwiki/wilba_mb_6582" target="_blank">MIDIbox SID V2 in a MB-6582 case made by Wilba</a></div>

## License

This project is a DIY project licensed under <a href="http://www.ucapps.de/TAPR_Noncommercial_Hardware_License_v1.0.pdf" target="_blank">TAPR NCL</a>. A commercial release is neither planned, nor allowed! But the license allows you to build and sell up to 10 units per year (e.g. to friends) as long as the given constraints of the license are not violated.

## Project Documentation

Details about the MIDIbox SID V2 project are documented in the [User Manual](midibox_sid_manual.html)!

<!-- FOOTER -->
