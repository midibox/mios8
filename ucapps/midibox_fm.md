<!-- HEADER 3 MIDIbox FM -->

# MIDIbox FM

### Created 2004/2005

<div><img src="midibox_fm/midibox_fm.jpg" width="578" height="105" style="display:block;width:100%;height:auto"></div>

MIDIbox FM utilizies the Yamaha YMF262 sound chip ([also known as OPL3](mbhp_opl3.html)) for generating the famous FM sounds known from Soundblaster (compatible) soundcards of the early 90s. In addition to the OPL3 specific features (6 four-operator voices, 5 percussion instruments) some software implemented modulation sources have been added to allow more expressive and very experimental sound creations.

## Application Overview

The following diagram shows MIDIbox FM from the user point of view: what you play it with, how the sound is built from operators, voices, instruments and drums, and what you hear.

<div class="arch">
<svg viewBox="0 0 960 759" width="960" height="759" role="img" aria-labelledby="fm-title fm-desc" xmlns="http://www.w3.org/2000/svg">
<title id="fm-title">MIDIbox FM from the user point of view</title>
<desc id="fm-desc">Left: what you play it with (MIDI keyboard, drums, control surface, MIDI clock, computer). Middle: MIDIbox FM with operators, voices, instruments and drums of the OPL3 chip, the ensemble, the software modulation and sound editing. Right: what you hear (OPL3 audio, external effects, CV outputs for analog filters, SysEx dumps). Bottom: patches, drumsets and ensembles on BankSticks, and the hardware.</desc>
<rect x="0" y="0" width="222" height="571" rx="8" class="band"/>
<rect x="0" y="0" width="6" height="571" rx="3" fill="#1d6f9a"/>
<text x="20" y="26" class="t">What you play</text>
<rect x="14" y="44" width="194" height="105" rx="6" class="sub"/>
<rect x="14" y="44" width="4" height="105" rx="2" fill="#1d6f9a"/>
<text x="28" y="65" class="b">MIDI keyboard</text>
<text x="28" y="83" class="d">4 instruments on separate</text>
<text x="28" y="101" class="d">channels and split zones;</text>
<text x="28" y="119" class="d">velocity, modwheel and</text>
<text x="28" y="137" class="d">aftertouch are assignable</text>
<rect x="14" y="159" width="194" height="69" rx="6" class="sub"/>
<rect x="14" y="159" width="4" height="69" rx="2" fill="#1d6f9a"/>
<text x="28" y="180" class="b">Drums</text>
<text x="28" y="198" class="d">percussion channel with its</text>
<text x="28" y="216" class="d">own key zone for each drum</text>
<rect x="14" y="238" width="194" height="69" rx="6" class="sub"/>
<rect x="14" y="238" width="4" height="69" rx="2" fill="#1d6f9a"/>
<text x="28" y="259" class="b">Control surface</text>
<text x="28" y="277" class="d">2x40 LCD, data dial, 4</text>
<text x="28" y="295" class="d">V-Pots, 24 buttons, 34 LEDs</text>
<rect x="14" y="317" width="194" height="69" rx="6" class="sub"/>
<rect x="14" y="317" width="4" height="69" rx="2" fill="#1d6f9a"/>
<text x="28" y="338" class="b">MIDI clock</text>
<text x="28" y="356" class="d">syncs the LFOs, EG5 and</text>
<text x="28" y="374" class="d">the wavetable sequencer</text>
<rect x="14" y="396" width="194" height="105" rx="6" class="sub"/>
<rect x="14" y="396" width="4" height="105" rx="2" fill="#1d6f9a"/>
<text x="28" y="417" class="b">Computer</text>
<text x="28" y="435" class="d">Ctrlr editor (standalone,</text>
<text x="28" y="453" class="d">AU, VST), patch manager,</text>
<text x="28" y="471" class="d">all parameters via CC</text>
<text x="28" y="489" class="d">and SysEx</text>
<rect x="252" y="0" width="456" height="571" rx="8" class="band"/>
<rect x="252" y="0" width="6" height="571" rx="3" fill="#9bb21e"/>
<text x="272" y="26" class="t">MIDIbox FM</text>
<text x="380" y="26" class="d">one OPL3 chip (Yamaha YMF262)</text>
<text x="266" y="58" class="b">The FM sound, from operator to instrument</text>
<rect x="266" y="68" width="209" height="69" rx="6" class="sub"/>
<rect x="266" y="68" width="4" height="69" rx="2" fill="#9bb21e"/>
<text x="280" y="89" class="b">Operator</text>
<text x="280" y="107" class="d">8 waveforms, ADSR, level,</text>
<text x="280" y="125" class="d">multiplier, key scaling</text>
<rect x="485" y="68" width="209" height="69" rx="6" class="sub"/>
<rect x="485" y="68" width="4" height="69" rx="2" fill="#9bb21e"/>
<text x="499" y="89" class="b">Voice</text>
<text x="499" y="107" class="d">4 operators, 4 algorithms;</text>
<text x="499" y="125" class="d">6 four-operator voices</text>
<rect x="266" y="150" width="209" height="69" rx="6" class="sub"/>
<rect x="266" y="150" width="4" height="69" rx="2" fill="#9bb21e"/>
<text x="280" y="171" class="b">Instrument</text>
<text x="280" y="189" class="d">mono/legato/poly, up to 6</text>
<text x="280" y="207" class="d">voices, unisono, portamento</text>
<rect x="485" y="150" width="209" height="69" rx="6" class="sub"/>
<rect x="485" y="150" width="4" height="69" rx="2" fill="#9bb21e"/>
<text x="499" y="171" class="b">Drums</text>
<text x="499" y="189" class="d">bass drum, snare, tom, hihat</text>
<text x="499" y="207" class="d">and cymbal; 16 drumsets</text>
<rect x="266" y="234" width="428" height="87" rx="6" class="sub"/>
<rect x="266" y="234" width="4" height="87" rx="2" fill="#9bb21e"/>
<text x="280" y="255" class="b">Ensemble</text>
<text x="280" y="273" class="d">4 instruments, each with its own MIDI channel, keyboard</text>
<text x="280" y="291" class="d">split zone, velocity curve and transpose; OP1/2 and</text>
<text x="280" y="309" class="d">OP3/4 of each instrument are routed to the 4 outputs</text>
<rect x="266" y="331" width="428" height="147" rx="6" class="sub"/>
<rect x="266" y="331" width="4" height="147" rx="2" fill="#8a5cb8"/>
<text x="280" y="352" class="b">Modulation (per instrument)</text>
<text x="280" y="370" class="d">software modulation on top of the OPL3 sound</text>
<rect x="280" y="380" width="58" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="309" y="396" class="c" text-anchor="middle">2 LFOs</text>
<rect x="344" y="380" width="101" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="394" y="396" class="c" text-anchor="middle">EG5 envelope</text>
<rect x="280" y="410" width="232" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="396" y="426" class="c" text-anchor="middle">wavetable sequencer (32 steps)</text>
<rect x="518" y="410" width="72" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="554" y="426" class="c" text-anchor="middle">velocity</text>
<rect x="596" y="410" width="72" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="632" y="426" class="c" text-anchor="middle">modwheel</text>
<rect x="280" y="440" width="86" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="323" y="456" class="c" text-anchor="middle">aftertouch</text>
<rect x="266" y="488" width="428" height="69" rx="6" class="sub"/>
<rect x="266" y="488" width="4" height="69" rx="2" fill="#9bb21e"/>
<text x="280" y="509" class="b">Sound editing</text>
<text x="280" y="527" class="d">all parameters in realtime via CC, SysEx or the control</text>
<text x="280" y="545" class="d">surface; SysEx dumps of patches, drumsets and ensembles</text>
<rect x="738" y="0" width="222" height="571" rx="8" class="band"/>
<rect x="738" y="0" width="6" height="571" rx="3" fill="#a5793a"/>
<text x="758" y="26" class="t">What you hear</text>
<rect x="752" y="44" width="194" height="87" rx="6" class="sub"/>
<rect x="752" y="44" width="4" height="87" rx="2" fill="#a5793a"/>
<text x="766" y="65" class="b">OPL3 audio</text>
<text x="766" y="83" class="d">4 audio channels, stereo</text>
<text x="766" y="101" class="d">or quad, routed for each</text>
<text x="766" y="119" class="d">instrument</text>
<rect x="752" y="141" width="194" height="69" rx="6" class="sub"/>
<rect x="752" y="141" width="4" height="69" rx="2" fill="#a5793a"/>
<text x="766" y="162" class="b">External effects</text>
<text x="766" y="180" class="d">chorus, delay and echo</text>
<text x="766" y="198" class="d">enrich the raw FM sound</text>
<rect x="752" y="220" width="194" height="105" rx="6" class="sub"/>
<rect x="752" y="220" width="4" height="105" rx="2" fill="#a5793a"/>
<text x="766" y="241" class="b">Analog filters</text>
<text x="766" y="259" class="d">8 CV outputs (AOUT</text>
<text x="766" y="277" class="d">modules) follow LFOs and</text>
<text x="766" y="295" class="d">EG5, e.g. for Moog or</text>
<text x="766" y="313" class="d">CEM3378 filters</text>
<rect x="752" y="335" width="194" height="69" rx="6" class="sub"/>
<rect x="752" y="335" width="4" height="69" rx="2" fill="#a5793a"/>
<text x="766" y="356" class="b">Your DAW</text>
<text x="766" y="374" class="d">patch, drumset and</text>
<text x="766" y="392" class="d">ensemble dumps via SysEx</text>
<line x1="224" y1="285" x2="242" y2="285" stroke="#1d6f9a" stroke-width="3"/>
<path d="M240,278 L250,285 L240,292 Z" fill="#1d6f9a"/>
<line x1="710" y1="285" x2="728" y2="285" stroke="#a5793a" stroke-width="3"/>
<path d="M726,278 L736,285 L726,292 Z" fill="#a5793a"/>
<rect x="0" y="585" width="960" height="96" rx="8" class="band"/>
<rect x="0" y="585" width="6" height="96" rx="3" fill="#13958f"/>
<text x="20" y="611" class="t">BankSticks</text>
<text x="20" y="635" class="d">Up to 8 BankSticks, each stores 128 patches, 16 drumsets and 32 ensembles.</text>
<text x="20" y="653" class="d">Preset banks: 128 GM compatible patches, the Funky Bank by mburch, and 4096 random patches.</text>
<rect x="0" y="695" width="960" height="64" rx="8" fill="#5d6b78"/>
<text x="20" y="721" class="t w">Hardware</text>
<text x="20" y="742" class="d w">MIOS8</text>
<text x="230" y="723" class="c w b">MBHP_CORE</text>
<text x="230" y="741" class="c w">PIC18F452 or PIC18F4685</text>
<text x="475" y="723" class="c w b">MBHP_OPL3</text>
<text x="475" y="741" class="c w">YMF262 and YAC512 DACs</text>
<text x="720" y="723" class="c w b">Complete solution</text>
<text x="720" y="741" class="c w">sammichFM</text>
</svg>
</div>

<dl><dt><h2> Sound Architecture </h2></dt>
  <dl><p class="DESC"><b> A single operator provides: </b></p>
    <ul class="CL">
      <li> 8 different waveforms</li>
      <li> an adjustable output level with 6-bit resolution which affects the output amplitude (carrier) or the modulation index (modulator)</li>
      <li> a frequency multiplier with 4-bit resolution</li>
      <li> a simple envelope generator (ADSR), each parameter with 4-bit resolution. Sustain phase can be omitted</li>
      <li> key scaling (0 db/oct, 1.5dB/oct, 3.0dB/oct, 6.0dB/oct)</li>
      <li> envelope scaling (higher notes are shorter then lower notes)</li>
      <li> Vibrato and Tremolo (fixed frequency)</li>
      <li> Feedback with 3-bit resolution (only the first OP)</li>
    </ul>
  </dl>
  <dl><p class="DESC"><b> A single voice consists of 4 operators and provides:</b> </p>
    <ul class="CL">
      <li> only a single pitch for all 4 operators (frequency detuning between the operators of one voice not possible)</li>
      <li> 4 different OP connection modes (algorithms)</li>
      <li> 2 software implemented LFOs which can be assigned to the operator volumes and to the pitch</li>
      <li> 1 software implemented envelope generator which can be assigned to the operator volumes and to the pitch</li>
    </ul>
  </dl>
  <dl><p class="DESC"><b> A single instrument can control one or more voices (up to 6), it provides:</b> </p>
    <ul class="CL">
      <li> mono/legato/poly play mode</li>
      <li> automatic voice assignment (longest note will be killed first)</li>
      <li> adjustable pitch bender range and finetune</li>
      <li> portamento (optionally with "Sus-Key" playing behaviour)
      </li><li> Velocity can be assigned to any CC sound parameter</li>
      <li> Modulation Wheel can be assigned to any CC sound parameter</li>
      <li> Aftertouch can be assigned to any CC sound parameter</li>
      <li> A 32-step wavetable sequencer with up to 500 Hz play rate which can be assigned to 3 CC sound parameters</li>
      <li> LFOs/EG5/WT sequencer can be synchronized to MIDI clock</li>
    </ul>
  </dl>
  <dl><p class="DESC"><b> A LFO provides:</b> </p>
    <ul class="CL">
      <li> 5 waveforms</li>
      <li> rate from 0.032 Hz to 45 Hz</li>
      <li> key sync and start phase (0°-360°)</li>
      <li> the LFO signal can control: the pitch depth of a voice, the four operator volumes, the frequency of the co-LFO, the amplitude of an AOUT (CV) output</li>
      <li> separate depth parameters for all modulation targets</li>
    </ul>
  </dl>
  <dl><p class="DESC"><b> The EG5 provides:</b> </p>
    <ul class="CL">
      <li> an attack-decay1-decay2-sustain-release curve (7 parameters). Rates from 2 mS to 27 seconds</li>
      <li> an assignable non-linear curve function for attack/decay/release</li>
      <li> the EG5 signal can control: the pitch depth of a voice, the four operator volumes, the frequency of LFO1, the amplitude of a CV output</li>
      <li> separate depth parameters for all modulation targets</li>
    </ul>
  </dl>
  <dl><p class="DESC"><b> The wavetable sequencer provides:</b> </p>
    <ul class="CL">
      <li> 3 assignable CC parameters</li>
      <li> 32 steps</li>
      <li> absolute (0-127) or relative (-64..63) control</li>
      <li> 3 play modes (note, note step, freerunning)</li>
      <li> frequency rate from 2 Hz..500 Hz</li>
    </ul>
  </dl>
  <dl><p class="DESC"><b> An ensemble consists of 4 instruments and provides:</b> </p>
    <ul class="CL">
      <li> the patch and bank number (8 * 128 patches can be stored in 8 BankSticks)</li>
      <li> a separate MIDI channel for each instrument</li>
      <li> keyboard split zone</li>
      <li> overall volume</li>
      <li> velocity curve (Flat/Hard/Soft</li>
      <li> Semitones Transpose function</li>
      <li> Unisono function (allocates two detuned voices)
      </li><li> separate routing of the OP1/2 and OP3/4 outputs to the 4 audio channels</li>
    </ul>
  </dl>
  <dl><p class="DESC"><b> The separate percussion channel provides:</b> </p>
    <ul class="CL">
      <li> 2-OP Bass Drum</li>
      <li> 1-OP Snare</li>
      <li> 1-OP Tom</li>
      <li> 1-OP HiHat (open and closed)</li>
      <li> 1-OP Cymbal</li>
      <li> Adjustable frequencies (BD: independent, Tom/HiHat/Cymbal: coupled)</li>
      <li> separate keyboard zones for each drum</li>
    </ul>
  </dl>
</dl>

<dl><dt><h2> Additional features </h2></dt>
  <dl>
    <ul class="CL">
      <li> realtime editing of all sound parameters via CC, SysEx or control surface</li>
      <li> control surface with 2x40 LCD, 5 rotary encoders, 24 buttons, 34 LEDs (see also <a href="midibox_fm_manual.html">the MIDIbox FM manual</a>)</li>
      <li> each BankStick can store 128 sound patches, 16 drumsets and 32 ensembles.</li>
      <li> up to 8 BankSticks can be connected</li>
      <li> 8 optional CV outputs which can be assigned to the LFOs and EG5s for controlling analog filters, VCAs, effects, etc...</li>
    </ul>
  </dl>
</dl>

## MIDIbox FM Demo Samples

Most of these samples don't reflect the typical OPL3 sound, but should demonstrate the possibilites of the MIDIbox FM in conjunction with external Fx gear.

<!-- TABLE samples -->
! Demo | Sample
E-Piano | **MP3**"http://www.ucapps.de/mp3/midibox_fm/mbfm_demo1.mp3"#dddddd**<br>The very first demo song. 4 voices are playing an E-Piano like sound, the morphed arpeggio sequence is played live with the [MIDIbox SEQ](midibox_seq.html). From 0:00-0:32 you will hear the raw sound output of the OPL3, at 0:34 it has been enriched with a chorus and delay effect.
FM Drums | **MP3**"http://www.ucapps.de/mp3/midibox_fm/mbfm_demo2.mp3"#dddddd**<br>The second demo song was recorded after the FM drums were working. The background noise will disappear once the LM314 OPA has been replaced by a high quality TL074
Sounds and Tunes | **MP3**"http://www.ucapps.de/mp3/midibox_fm/mbfm_demo4.mp3"#dddddd**<br>This is a collection of some nice sounds and tunes which have been created during development of the sound engine, mostly to test functions like portamento, envelopes and LFOs
Drum Groove | **MP3**"http://www.ucapps.de/mp3/midibox_fm/mbfm_demo5.mp3"#dddddd**<br>A FM drum groove with an external echo effect. Sound parameters are tweaked during the drums are playing to demonstrate some possible variations
Drumsets | **MP3**"http://www.ucapps.de/mp3/midibox_fm/mbfm_drumsets.mp3"#dddddd**<br>The 16 MIDIbox FM drumset presets
Random Patches | **MP3**"http://www.ucapps.de/mp3/midibox_fm/mbfm_demo_random_patches.mp3"#dddddd**<br>Some random patches which have been created with the mk_fm_random.pl script - they demonstrate the possibilities of the mighty MIDIbox FM sound engine. The stereo effects are realized by playing the same patch with four instruments. If the wavetable sequencer or the LFOs are in freerunning mode, the output of each instrument sounds (very) different. The outputs are routed to separate audio channels, which are placed at different panorama positions in the stereo sum. An external delay effect has also been added to improve the results.
Moog Filter | **MP3**"http://www.ucapps.de/mp3/midibox_fm/mbfm_demo6.mp3"#dddddd**<br>This demo demonstrates the possibilities of the AOUT module - an external Moog filter ([Schematic from Rick Jansen (old copy from archive.org)](https://web.archive.org/web/20090502183039/http://dropmix.xs4all.nl/rick/Emusic/Moog/)) has been added and is controlled from one of the eight CV outputs. Since I only own one filter, the different sounds have been recorded one after another via overdub. The song stops at 1:29 (no download error)<br>Are you able to realize the same sounds with a common FM synth? ;-)
CEM3378 Filters | **MP3**"http://www.ucapps.de/mp3/midibox_fm/PimpMyBehringer.mp3"#dddddd**<br>A demo which uses MIDIbox FM + 4 MBHP_AOUT_LC modules + 4 CEM3378 filters - my current setup. See also [this forum article](https://www.midibox.org/forum/index.php?topic=6542.0).
OPL3 Tunes | Burypio created some tunes with OPL3 typical sounds, see [this forum article](https://www.midibox.org/forum/index.php?topic=9094).
<!-- /TABLE -->

<dl>
   <dt><h2>  SysEx Editor </h2></dt>
   <dd>
<p class="INFO">A <a href="https://github.com/RomanKubiak/ctrlr" target="_blank">Ctrlr based</a> SysEx Editor has been created which gives you access over all engines remotely from your computer.</p>
<p class="INFO">Here some teasing snapshots:</p>
<p></p><div><img src="midibox_fm/mbfm_ctrlr_panel_proto2.png" width="575"></div>
<p></p><div><img src="midibox_fm/mbfm_ctrlr_panel_proto3.png" width="575"></div>
<p class="INFO">Ctrlr works standalone, but also as AU and VST plug-in under MacOS, Windows and Linux!</p>
<p class="INFO">The Ctrlr Device Data Base, where the panel was published, doesn't exist anymore. The latest panel can be found in the <a href="https://github.com/midibox/mios8/tree/master/apps/synthesizers/midibox_fm_v1/ctrlr" target="_blank">MIOS8 repository</a>.</p>
<p class="INFO">Please follow <a href="https://forum.midibox.org/t/ctrlr-based-editor-for-mbfm/16376" target="_blank">this forum article</a> for the latest informations.</p>
   </dd>
</dl>

## Hardware costs

MIDIbox FM can be extended successively from a simple synth module without LCD and control elements to a complete rack (or desktop) unit with control surface.

Sounds can be played once the [MBHP_OPL3](mbhp_opl3.html) module has been connected to the [MBHP_CORE](mbhp_core.html). All parameters can be edited with the SysEx editor in realtime from a Windows/Mac/Linux computer. A [BankStick](mbhp_bankstick.html) is highly recommended, otherwise only one patch, one ensemble and one drumset can be stored in the internal memory. Wavetables can only be stored in BankSticks. Note also that up to eight BankSticks can be connected - the large storage is especially useful if fast access to the preset banks is desired. Each BankStick can store 128 Soundpatches, 16 Drumsets and 32 Ensembles.

The next extension step is the use of one 2x40 LCD + eight softbuttons + one ESC button + one CFG button + four Instr/OP select buttons + 10 LEDs + one data dial (rotary encoder) - this enables you to edit all sound parameters directly on the device. One [MBHP_DINX4](mbhp_din.html) module and one [MBHP_DOUTX4](mbhp_dout.html) module is required to interface these parts to the core.

The last extension step is the use of four V-Pots + the 6+4 buttons and 6\*4 LEDs of the selection matrix. No additional DINX4 or DOUTX4 module is required for this extension.

Please read also the [MIDIbox FM Manual](midibox_fm_manual.html) which discusses the details of the user interface!

Below a list of the complete "MIDIbox FM" - costs can be reduced by choosing cheaper buttons, a cheaper case/panel and by organizing collective orders in the <a href="https://forum.midibox.org" target="_blank">MIDIbox Forum</a>!

Note that premade PCBs can be purchased at <a href="https://www.mikes-elektronikseite.de" target="_blank">www.mikes-elektronikseite.de</a> or <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">https://modularaddict.com/shop-by-brand/midibox-ucapps-de</a>. SmashTV also purchases complete kits of the CORE/DINX4 and DOUTX4 modules!!!

Prices and ordering numbers are from <a href="https://www.reichelt.de" target="_blank">Reichelt</a> if not specified. A list of alternative electronic shops outside germany can be found at the <a href="https://www.midibox.org/dokuwiki/where_to_order_components">WhereToOrder</a> page.

<!-- TABLE parts -->
! Part | Description | Price
# Minimal requirements
[1 MBHP_CORE](mbhp_core.html) module | the brain of MIDIbox FM | [Parts: ca. 20 EUR](mbhp/mbhp_core_orderlist.txt)<br>PCB: ca. 6 EUR
[1 MBHP_OPL3](mbhp_opl3.html) module | when the core is the brain, this is the mouth! :-) | [Parts: ca. 8 EUR](mbhp/mbhp_opl3_orderlist.txt)<br>PCB: ca. 6 EUR
1 YMF262<br>1 or 2 YAC512 | The Yamaha OPL3 chip and DAC(s) | re-use from second hand vintage soundcard(s) (e.g. Soundblaster Pro)
PSU 5V | Wall adapter (Power supply) 9V / 500 mA "MW 17-GS/6" | ca. 6 EUR
PSU +/- 12V | Any hint? I'm using a 2x12V transformer which was really cheap, but tinkering with high voltages is only suggested for electronic experts! Please inform me about cheap alternatives! | ???
BankStick | 1 x 24C256, Part #ST 24C256 BN6 from [Reichelt](https://www.reichelt.de). Note: the Atmel EEPROM has only two chip select lines, this means that only 4 BankSticks can operate in parallel (see also [BankStick](mbhp_bankstick.html) page) | ca. 2 EUR
# Casing + optional control surface
[1 DINX4](mbhp_din.html) module | digital inputs for buttons and encoders | [Parts: ca. 5 EUR](mbhp/mbhp_dinx4_orderlist.txt)<br>PCBs: ca. 5 EUR
[1 DOUTX4](mbhp_dout.html) module | digital outputs for LEDs and 4 matrix buttons | [Parts: ca. 3 EUR](mbhp/mbhp_doutx4_orderlist.txt)<br>PCB: ca. 5 EUR
LCD | one 2x40 Displaytech "LCD 402A LED" | ca. 25 EUR
24 buttons | for example 14 x "DT 6 <i>colour</i>" (<i>colour</i> = BL, GN, GR, RT, SW) (big buttons) and 10 x "TASTER 3301D" | ca. 11 EUR
4 diodes | for the button matrix, you can take 4*1N4148 | ca. 0.10 EUR
34 LEDs | for example "LED 3mm St <i>colour</i>" | ca. 2 EUR
5 encoders | for example M-SW-ROT from [Voti](https://www.voti.nl/winkel/producten.html#M-SW-ROT) or the Bourns encoders from [SmashTV's Shop](https://modularaddict.com/shop-by-brand/midibox-ucapps-de) | ca. 6 EUR
5 Knobs | 5 x "DK13-164 black-soft" from [Albs](https://www.albs.de) | ca. 5 EUR
2 vectorboards | for mounting the Buttons/Encoders/LEDs: "H25PR200" | ca. 4 EUR
Case | 19" 2U rack #460 018 from [Pollin](https://www.pollin.de) | ca. 30 EUR
Panel | [mbfm_front_v1.fpd](midibox_fm/mbfm_front_v1.fpd) from [Schaeffer Apparatebau](http://www.schaeffer-apparatebau.de) | ca. 60 EUR
<!-- /TABLE -->

## Download

<!-- TABLE parts -->
! File | Description | Size
# Schematics & PCBs
[MBHP](mbhp.html) | see MIDIbox Hardware Platform. A CORE and a OPL3 module is required, for the (optional) control surface a 2x40 LCD, one DINX4 and DOUTX4 module | LINK
[mbfm_din_default.pdf](midibox_fm/mbfm_din_default.pdf) | Button/Encoder Wiring | 12k
[mbfm_dout_default.pdf](midibox_fm/mbfm_dout_default.pdf) | LED Wiring | 12k
<a href="https://www.midibox.org/midibox_fm_photos/">Pictures</a> | Some pictures of the inner life of MIDIbox FM | LINK
[mbfm_front_v1.fpd](midibox_fm/mbfm_front_v1.fpd) | Panel which can be edited with the Frontpanel Designer of [Schaeffer Apparatebau](http://www.schaeffer-apparatebau.de) | 3k
[mbfm_back_v1.fpd](midibox_fm/mbfm_back_v1.fpd) | The backpanel | 3k
# Firmware
[MIOS Download](mios_download.html) | MIOS based firmware for PIC18F devices with source code | LINK
[ChangeLog](midibox_fm_changelog.html) | MIDIbox FM ChangeLog | LINK
# Documentation
[Manual](midibox_fm_manual.html) | User Manual | LINK
# CC/SysEx
[midibox_fm_cc_voice.txt](midibox_fm/midibox_fm_cc_voice.txt) | all available voice parameters | 28k
[midibox_fm_cc_drums.txt](midibox_fm/midibox_fm_cc_drums.txt) | all available drum parameters | 9k
[midibox_fm_par_ensemble.txt](midibox_fm/midibox_fm_par_ensemble.txt) | all available ensemble parameters | 5k
[midibox_fm_sysex_implementation.txt](midibox_fm/midibox_fm_sysex_implementation.txt) | the SysEx format | 5k
# Preset Patches
<a href="http://www.ucapps.de/midibox_fm/preset_patches_20050212.zip">preset_patches_20050212.zip</a> | 128 Preset Patches for MIDIbox FM + 4096 Random Patches + Random Generator. Please read the README.txt for further informations | 775k
<a href="https://github.com/RomanKubiak/ctrlr">Ctrlr</a> | The Device Database of Ctrlr contains a SysEx editor for MIDIbox FM | LINK
[www.automatic-brain.de/midibox](https://www.automatic-brain.de/midibox/) | TL's MIDIbox FM Patch Manager for Windows | LINK
# Misc.
[MIDIbox Wiki](https://wiki.midibox.org) | A lot of additional informations on MIDIbox, MIOS and MIDIbox FM | LINK
<a href="https://forum.midibox.org">MIDIbox Forum</a> | Support at the MIDIbox Forum | LINK
<!-- /TABLE -->

<dl>
  <dt><h2>  Construction examples </h2></dt>
  <dd style="margin-left:0"><p class="INFO"><img src="https://www.midibox.org/midibox_fm_photos/13.jpg" width="575" height="433" style="display:block;width:100%;height:auto"><br>Inside the original MIDIbox FM - <a href="https://www.midibox.org/midibox_fm_photos/">more pictures can be found here</a>.</p></dd>
</dl>

## License

This project is a DIY project licensed under <a href="http://www.ucapps.de/TAPR_Noncommercial_Hardware_License_v1.0.pdf" target="_blank">TAPR NCL</a>. A commercial release is neither planned, nor allowed! But the license allows you to build and sell up to 10 units per year (e.g. to friends) as long as the given constraints of the license are not violated.

<!-- FOOTER -->
