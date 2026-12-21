<!-- HEADER 3 MIDIbox SEQ V4 Lite -->

# MIDIbox SEQ V4 Lite

# Advanced Live Performance Sequencer

### Created 2011

<p><img src="midibox_seq/mbseqv4l_2.jpg" width="575" height="431" style="display:block;width:100%;height:auto"></p>

<a href="https://forum.midibox.org/t/midibox-seq-v4lite/15726" target="_blank">Link to Forum Article</a>

MIDIbox SEQ V4 Lite (in short: MBSEQV4L) is a minimalistic but powerful "MIDI sequence looper" which allows to apply various MIDI effects to spice up the original recording. The sequencer never has to be stopped! Even when a new sequence should be entered, loaded or stored from/on a SD Card, MIDI effects are added, etc. It will always run in sync with the internal or externally supplied clock.

<!-- TOC -->

## Demo Samples

Following samples demonstrate the MIDI effects which can be applied on a recorded sequence. The instruments are controlled by MBSEQV4L itself, drums have been added on some samples, they are played by an external drum machine and synchronized via MIDI clock to MBSEQV4L.
<!-- TABLE samples -->
! Effect | Sample
Force-to-Scale | **MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4l_demo_fts1.mp3"#ffffff**<br>First 4 bars: Pentatonic E Major, next 4 bars: Pentatonic E Minor, next 4 bars: Pentatonic Blues E, next 4 bars: Pentatonic G# Major<br>Please note that this piano sequence has been entered in step recording mode, because I'm a really bad live performer (and therefore rely on such a sequencer! ;-)
Step Progression | **MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4l_demo_progr1.mp3"#ffffff**<br>The original sequence is played on the first 4 bars, thereafter different step progression modes (backward/forward/repeat/skip) are selected to show the difference. This feature is especially useful for stretching a sequence. When it's turned off again, the sequence is automatically synchronized to the measure.
Groove Styles | **MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4l_demo_groove1.mp3"#ffffff**<br>Different groove styles are selected after the first 4 bars. A groove style varies the velocity, note delay and note length. Extreme settings have been used so that the effect can be noticed.
Echo | **MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4l_demo_echo1.mp3"#ffffff**<br>The MIDI echo effect repeats notes after a predefined delay. In addition it lowers (or increases) the velocity. Some selections even increase/decrease the note value of the repeated note (used at 0:13), which works perfectly if the Force-to-Scale function is enabled!
Echo | **MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4l_demo_echo2.mp3"#ffffff**<br>Another echo demonstration on a different sequence with an instrument which doesn't react on different velocity values.
Echo | **MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4l_demo_echo3.mp3"#ffffff**<br>And a third example where MIDI echo is used for a "mono instrument", which can only play a single note. The echo effect mostly causes different rhythms. Echo is enabled at 0:14
LFO | **MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4l_demo_lfo1.mp3"#ffffff**<br>The LFO effect varies note value, velocity and length based on a periodic sine or saw waveform which spans 16 or up to 64 steps. Some LFO settings can also vary CC values.<br> In this demo different LFO modes are selected at 0:04 - the result sounds like typical "berlin school" sequences, and we will get them with a single push on the button!
LFO | **MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4l_demo_lfo2.mp3"#ffffff**<br>Another demonstration on a different sequence.
Humanizer | **MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4l_demo_humanizer1.mp3"#ffffff**<br>This effect randomizes note value, velocity, length and CC values. It especially works well with natural instrument emulations, resp. synths which select different sounds based on velocity, as demonstrated in this sample.
<!-- /TABLE -->

## Demo Video

Following video has been recorded during a session with the first prototype which was built on a veroboard. The MBHP_CORE_LPC17 module was under the table, the MIDI keyboard has been used to enter notes. The [MIDIbox SEQ](midibox_seq.html) in background was only used as a OSC->MIDI proxy for the short iPad live jam. More details about the video are described at the Vimeo page:
<div>
<iframe src="https://player.vimeo.com/video/28838483?title=0&byline=0&portrait=0" width="600" height="338" frameborder="0" webkitallowfullscreen allowfullscreen></iframe><p><a href="https://vimeo.com/28838483" target="_blank">MIDIbox SEQ V4L Teaser (made with the first Prototype)</a></p>
</div>

## Application Overview

The overview shows how MIDIbox SEQ V4 Lite fits into your setup: on the left what you control it with, in the middle how the two sequences are organized, and on the right what it plays. The sequencer never has to be stopped - patterns, effects and even the SD card can be changed while it is running.

<div class="arch">
<svg viewBox="0 0 960 756" width="960" height="756" role="img" aria-labelledby="seql-title seql-desc" xmlns="http://www.w3.org/2000/svg">
<title id="seql-title">MIDIbox SEQ V4 Lite from the user point of view</title>
<desc id="seql-desc">Left: what you control the sequencer with (front panel with 48 buttons and 64 LEDs, MIDI keyboard, clock, remote control). Middle: 2 sequences of 8 tracks which play at the same time (notes, pitch bend, CCs), 64 patterns per sequence and the effects. Right: what it plays (synths via MIDI, drum machines, computer) and the exchange with MIDIbox SEQ V4. Bottom: sessions on SD card and the supported MIOS32 core modules.</desc>
<rect x="0" y="0" width="222" height="568" rx="8" class="band"/>
<rect x="0" y="0" width="6" height="568" rx="3" fill="#1d6f9a"/>
<text x="20" y="26" class="t">You and your gear</text>
<rect x="14" y="44" width="194" height="150" rx="6" class="sub"/>
<rect x="14" y="44" width="4" height="150" rx="2" fill="#1d6f9a"/>
<text x="28" y="65" class="b">Front panel</text>
<text x="28" y="84" class="d">48 buttons and 64 LEDs,</text>
<text x="28" y="101" class="d">a dedicated button for</text>
<text x="28" y="118" class="d">each function, no LCD,</text>
<text x="28" y="135" class="d">16 buttons for the steps,</text>
<text x="28" y="152" class="d">optional BPM encoder and</text>
<text x="28" y="169" class="d">button/LED matrix (BLM)</text>
<rect x="14" y="204" width="194" height="116" rx="6" class="sub"/>
<rect x="14" y="204" width="4" height="116" rx="2" fill="#1d6f9a"/>
<text x="28" y="225" class="b">MIDI keyboard</text>
<text x="28" y="244" class="d">MIDI IN, USB or OSC</text>
<text x="28" y="261" class="d">→ step and live recording</text>
<text x="28" y="278" class="d">→ transpose</text>
<text x="28" y="295" class="d">→ IN-OUT forwarding</text>
<rect x="14" y="330" width="194" height="116" rx="6" class="sub"/>
<rect x="14" y="330" width="4" height="116" rx="2" fill="#1d6f9a"/>
<text x="28" y="351" class="b">Clock</text>
<text x="28" y="370" class="d">tap tempo, or slave of an</text>
<text x="28" y="387" class="d">external MIDI clock</text>
<text x="28" y="404" class="d">(switches automatically),</text>
<text x="28" y="421" class="d">start synced to the next bar</text>
<rect x="14" y="456" width="194" height="98" rx="6" class="sub"/>
<rect x="14" y="456" width="4" height="98" rx="2" fill="#1d6f9a"/>
<text x="28" y="477" class="b">Remote control</text>
<text x="28" y="496" class="d">OSC over Ethernet,</text>
<text x="28" y="513" class="d">terminal of MIOS Studio</text>
<text x="28" y="530" class="d">(sessions, scripts)</text>
<rect x="252" y="0" width="456" height="568" rx="8" class="band"/>
<rect x="252" y="0" width="6" height="568" rx="3" fill="#9bb21e"/>
<text x="272" y="26" class="t">MIDIbox SEQ V4 Lite</text>
<text x="466" y="26" class="d">never stops playing</text>
<rect x="266" y="44" width="428" height="96" rx="6" class="sub"/>
<rect x="266" y="44" width="4" height="96" rx="2" fill="#9bb21e"/>
<text x="280" y="65" class="b">2 sequences play at the same time</text>
<text x="280" y="82" class="d">own MIDI channel, length, effects and mute, editable together</text>
<rect x="280" y="94" width="196" height="34" rx="4" class="chip" stroke="#9bb21e"/>
<text x="378" y="108" class="c" text-anchor="middle">Seq1</text>
<text x="378" y="123" class="d" text-anchor="middle">8 tracks</text>
<rect x="484" y="94" width="196" height="34" rx="4" class="chip" stroke="#9bb21e"/>
<text x="582" y="108" class="c" text-anchor="middle">Seq2</text>
<text x="582" y="123" class="d" text-anchor="middle">8 tracks</text>
<rect x="266" y="150" width="428" height="116" rx="6" class="sub"/>
<rect x="266" y="150" width="4" height="116" rx="2" fill="#9bb21e"/>
<text x="280" y="171" class="b">Each sequence</text>
<text x="280" y="190" class="d">1..64 steps (up to 4 bars of 16 steps), recorded from the keyboard</text>
<rect x="280" y="200" width="275" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="418" y="216" class="c" text-anchor="middle">Tracks 1-3: notes, up to 16 per step</text>
<rect x="280" y="230" width="152" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="356" y="246" class="c" text-anchor="middle">Track 4: Pitch Bend</text>
<rect x="438" y="230" width="123" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="500" y="246" class="c" text-anchor="middle">Tracks 5-8: CCs</text>
<rect x="266" y="276" width="428" height="70" rx="6" class="sub"/>
<rect x="266" y="276" width="4" height="70" rx="2" fill="#9bb21e"/>
<text x="280" y="297" class="b">Patterns</text>
<text x="280" y="316" class="d">64 patterns per sequence, switched while the sequencer is playing</text>
<text x="280" y="333" class="d">copy, paste, clear and undo</text>
<rect x="266" y="356" width="428" height="96" rx="6" class="sub"/>
<rect x="266" y="356" width="4" height="96" rx="2" fill="#8a5cb8"/>
<text x="280" y="377" class="b">Effects per sequence</text>
<text x="432" y="377" class="d">one button each, in this order</text>
<rect x="280" y="388" width="94" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="327" y="404" class="c" text-anchor="middle">Progression</text>
<text x="383" y="404" class="a" text-anchor="middle">→</text>
<rect x="392" y="388" width="72" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="428" y="404" class="c" text-anchor="middle">Humanize</text>
<text x="473" y="404" class="a" text-anchor="middle">→</text>
<rect x="482" y="388" width="36" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="500" y="404" class="c" text-anchor="middle">LFO</text>
<text x="527" y="404" class="a" text-anchor="middle">→</text>
<rect x="536" y="388" width="58" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="565" y="404" class="c" text-anchor="middle">Groove</text>
<text x="603" y="404" class="a" text-anchor="middle">→</text>
<rect x="280" y="418" width="116" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="338" y="434" class="c" text-anchor="middle">Force-to-Scale</text>
<text x="405" y="434" class="a" text-anchor="middle">→</text>
<rect x="414" y="418" width="43" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="436" y="434" class="c" text-anchor="middle">Echo</text>
<rect x="738" y="0" width="222" height="568" rx="8" class="band"/>
<rect x="738" y="0" width="6" height="568" rx="3" fill="#a5793a"/>
<text x="758" y="26" class="t">Your setup</text>
<rect x="752" y="44" width="194" height="116" rx="6" class="sub"/>
<rect x="752" y="44" width="4" height="116" rx="2" fill="#a5793a"/>
<text x="766" y="65" class="b">Synths via MIDI</text>
<text x="766" y="84" class="d">notes via MIDI OUT and</text>
<text x="766" y="101" class="d">USB, optionally OSC</text>
<text x="766" y="118" class="d">over Ethernet; a synth</text>
<text x="766" y="135" class="d">can run in "local off" mode</text>
<rect x="752" y="170" width="194" height="98" rx="6" class="sub"/>
<rect x="752" y="170" width="4" height="98" rx="2" fill="#a5793a"/>
<text x="766" y="191" class="b">Drum machines</text>
<text x="766" y="210" class="d">MIDI clock master,</text>
<text x="766" y="227" class="d">synchronized with the</text>
<text x="766" y="244" class="d">sequencer</text>
<rect x="752" y="278" width="194" height="98" rx="6" class="sub"/>
<rect x="752" y="278" width="4" height="98" rx="2" fill="#a5793a"/>
<text x="766" y="299" class="b">Computer / DAW</text>
<text x="766" y="318" class="d">USB MIDI: notes and</text>
<text x="766" y="335" class="d">clock, the PC is not</text>
<text x="766" y="352" class="d">needed to play</text>
<rect x="752" y="386" width="194" height="116" rx="6" class="sub"/>
<rect x="752" y="386" width="4" height="116" rx="2" fill="#a5793a"/>
<text x="766" y="407" class="b">MIDIbox SEQ V4</text>
<text x="766" y="426" class="d">same session format:</text>
<text x="766" y="443" class="d">exchange patterns, or</text>
<text x="766" y="460" class="d">play back sequences</text>
<text x="766" y="477" class="d">which were made on V4</text>
<line x1="224" y1="284" x2="242" y2="284" stroke="#1d6f9a" stroke-width="3"/>
<path d="M240,277 L250,284 L240,291 Z" fill="#1d6f9a"/>
<line x1="710" y1="284" x2="728" y2="284" stroke="#a5793a" stroke-width="3"/>
<path d="M726,277 L736,284 L726,291 Z" fill="#a5793a"/>
<rect x="0" y="582" width="960" height="96" rx="8" class="band"/>
<rect x="0" y="582" width="6" height="96" rx="3" fill="#13958f"/>
<text x="20" y="608" class="t">SD card</text>
<text x="20" y="632" class="d">Sessions with the patterns of both sequences and the hardware setup. The SD card can be swapped while the</text>
<text x="20" y="650" class="d">sequencer is running, e.g. to get more patterns.</text>
<rect x="0" y="692" width="960" height="64" rx="8" fill="#5d6b78"/>
<text x="20" y="718" class="t w">Hardware</text>
<text x="20" y="739" class="d w">MIOS32 core modules</text>
<text x="230" y="720" class="c w b">MBHP_CORE_LPC17</text>
<text x="230" y="738" class="c w">LPC1769, the original</text>
<text x="475" y="720" class="c w b">MBHP_CORE_STM32F4</text>
<text x="475" y="738" class="c w">STM32F407</text>
<text x="720" y="720" class="c w b">MBHP_CORE_STM32</text>
<text x="720" y="738" class="c w">STM32F103</text>
</svg>
</div>

## The Concept

MBSEQV4L is a derivative of [MBSEQV4](midibox_seq.html) with reduced control surface and feature set, tailored for a single usecase: using it during a live session! The firmware contains the same sequencing engine like the original V4, but only provides access to the most important functions, such as various MIDI effects. Instead of entering effect parameters directly, 15 presets are available per effect. This reduces the possibilities, on the other hand the prepared setups are working well and they are available immediately with a single push on a button.

The control surface consists of 48 buttons and 64 LEDs. Neither LCDs to display sequences and parameters, nor rotary encoders for data entry are supported. Have a look on [MIDIbox SEQ](midibox_seq.html) if you are searching for such possibilities. This limitation makes the sequencer inexpensive and easier to build. You could even build a dedicated MBSEQV4L for each of your synths. :-)

Note, Pitchbender and CC values can only be entered by recording the MIDI events from an external MIDI keyboard. Step and Realtime (Live) recording are supported, both are useful! Use Step Recording to quickly enter some notes/chords on selected steps, use realtime recording to enter notes and CCs on-the-fly at the position which is currently played by the sequencer.

Although MBSEQV4L plays 16 tracks at once, only two sequences (Seq1 and Seq2) are available, because each sequence allocates 8 tracks. The first three tracks are used to store Note/Velocity/Length, layered to up to 16 notes polyphony per step. The remaining 5 tracks are used to store Pitchbend and CC values at high resolution. Each track stores 4 CC layers, accordingly up to 19 CC lines can be recorded.

Both sequences are working independent from each other. It's possible to apply different MIDI effects, and to select an individual MIDI channel. Parameter changes can also be done for both sequences by selecting Seq1 and Seq2 together.

The sequence length is selectable from 1 to 64 steps. Longer sequences would require more Bar buttons and LEDs, therefore they are not supported to follow the philosophy "only directly selectable functions are available". In general you will notice, that all functions have a dedicated button. With two exceptions (Scale button and the "general purpose" buttons) no double assignments are used to simplify and speed up the usage.

Both sequences can be stored (and restored) on/from a SD Card. The session format is compatible to [MIDIbox SEQ V4](midibox_seq.html), therefore it's possible to exchange patterns. This also means, that it's possible to play back a 16 track sequence which has been created on MBSEQV4 - use MBSEQV4L as a simple playback machine!

Only a single session is available, which consists of 64 patterns. If you need more patterns, just swap the SD Card. This can be done during runtime without power-cycling the hardware.

The sequencer can be synchronized to an external MIDI clock, or it can be clocked internally. In this case the tempo has to be entered with the "tap tempo" function. MBSEQV4L switches automatically from MIDI Clock master to slave mode once it receives a clock over any MIDI IN.

The MIDI Clock Slave mode supports a special synchronization mechanism: if you are pushing the Start button, the sequencer won't start immediately, but with the next 16-step bar of the master clock. We find this especially useful in live situations, because it prevents that MBSEQV4L starts with the first step "in between" the measure given by the master clock.

MIDI events are output on MIDI OUT1 and USB. The remaining MIDI OUTs only output a MIDI clock. Optionally it is possible to send [OSC datagrams via Ethernet](midibox_osc.html). A planned option is to play sequences via a directly connected CV interface. Here we have the same situation: working, but configuration is too difficult, therefore not documented.

MIDI events and clocks are received from all available MIDI INs, USB and OSC (Ethernet). A MIDI Router is available which forwards incoming MIDI events to MIDI OUT1, USB, OSC, CV Out when enabled ("IN-&gt;OUT" button). This means, that a synth could be used in "local off" mode, so that MIDI notes played on the keyboard will be routed through MBSEQV4L before they are played.

## Hardware

A complete kit isn't planned yet for this project due to the difficult and time consuming handling.

But most components are widely available and can be purchased from various sources. Prices and ordering numbers are from <a href="https://www.reichelt.de" target="_blank">Reichelt</a> if not specified. A list of alternative electronic shops outside germany can be found in the <a href="https://www.midibox.org/dokuwiki/doku.php?id=where_to_order_components" target="_blank">Wiki</a>

Premade PCBs are available as well, but due to the DIY friendly design the circuit could also be built on verboards.
<!-- TABLE parts -->
! Part | Description | Price
[LPCXPRESSO LPC1769](mbhp_core_lpc17.html) | The brain of MIDIbox SEQ V4 Lite<br>Note that for MBSEQV4L it isn't required to cut the LPC Link part of LPCXPRESSO since it nicely fits under the frontpanel. | see [MBHP_CORE_LPC17](mbhp_core_lpc17.html) page: ca. 24 EUR
[MBHP_CORE_LPC17](mbhp_core_lpc17.html) module | The LPCXPRESSO module is hooked on this board.<br> PCBs and kits of the MIDIbox modules are available at [Modular Addict's MIDIbox Shop](https://modularaddict.com/shop-by-brand/midibox-ucapps-de). Especially interesting for Europeans: buy the PCB only (-&gt; lower shipping costs and taxes), and buy the [remaining parts](mbhp/mbhp_core_lpc17_orderlist.txt) at [Reichelt](https://www.reichelt.de) or a similar shop in your country. | Kit: ca. 27 EUR, see [Modular Addict's MIDIbox Shop](https://modularaddict.com/shop-by-brand/midibox-ucapps-de)
[SD Card](mbhp_sdcard.html) | A micro SD Card with adapter is recommended, as this saves you from buying an expensive SD Card socket. Size should be around 1GB (but 2GB and 4GB cards will work as well). | ca. 3 EUR
MBSEQV4L Frontpanel PCB | [Schematic](midibox_seq/mbseq_lite_blm.pdf).<br> Please check the availability of the PCB at [Modular Addict's MIDIbox Shop](https://modularaddict.com/shop-by-brand/midibox-ucapps-de), it can be ordered together with the MBHP_CORE_LPC17 PCB. | ca. 13 EUR
Frontpanel Components |  | ca. 13 EUR
  48 | Mini Buttons | [Reichelt: TASTER 3301B](https://www.reichelt.de/Kurzhubtaster/TASTER-3301B/index.html?ACTION=3&GROUPID=3278&ARTICLE=27893&SHOW=1&START=0&OFFSET=16&;PROVID=2402)
  48 | green LEDs | [Reichelt: LED 3MM ST GN](https://www.reichelt.de/LEDs-standard-hell/LED-3MM-ST-GN/index.html?ACTION=3&GROUPID=3018&ARTICLE=6829&SHOW=1&START=0&OFFSET=16&;PROVID=2402)
  16 | red LEDs | [Reichelt: LED 3MM ST RT](https://www.reichelt.de/LEDs-standard-hell/LED-3MM-ST-RT/index.html?ACTION=3&GROUPID=3018&ARTICLE=6828&SHOW=1&START=0&OFFSET=16&;PROVID=2402)
  48 | Diodes | [Reichelt: 1N 4148](https://www.reichelt.de/1N-UF-AA-Dioden/1N-4148/index.html?ACTION=3&GROUPID=2987&ARTICLE=1730&SHOW=1&START=0&OFFSET=16&;PROVID=2402)
  8 | BC337 Transistors | [Reichelt: BC337](https://www.reichelt.de/BC-Transistoren/BC-337-16/index.html?ACTION=3&GROUPID=2881&ARTICLE=4985&SHOW=1&START=0&OFFSET=16&;PROVID=2402)
  8 | 1k Resistors | [Reichelt: 1/4W 1,0K](https://www.reichelt.de/1-4W-5-1-0-k-Ohm-9-1-k-Ohm/1-4W-1-0K/index.html?ACTION=3&GROUPID=3065&ARTICLE=1315&SHOW=1&START=0&OFFSET=16&;PROVID=2402)
  8 | 100 Ohm Resistors | [Reichelt: 1/4W 100](https://www.reichelt.de/1-4W-5-100-Ohm-910-Ohm/1-4W-100/index.html?ACTION=3&GROUPID=3064&ARTICLE=1336&SHOW=1&START=0&OFFSET=16&;PROVID=2402)
  1 | 2x8 DIL Header | [Reichelt: WSL 16G](https://www.reichelt.de/Pfosten-Wannenstecker/WSL-16G/index.html?ACTION=3&GROUPID=3231&ARTICLE=22822&SHOW=1&START=0&OFFSET=16&;PROVID=2402)
  2 | 2x8 DIL Sockets | [Reichelt: PFL 16](https://www.reichelt.de/Pfosten-Wannenstecker/PFL-16/index.html?ACTION=3&GROUPID=3231&ARTICLE=14573&SHOW=1&START=0&OFFSET=16&;PROVID=2402)
  3 | 2x5 DIL Headers | [Reichelt: WSL 10G](https://www.reichelt.de/Pfosten-Wannenstecker/WSL-10G/index.html?ACTION=3&GROUPID=3231&ARTICLE=22816&SHOW=1&START=0&OFFSET=16&;PROVID=2402)
  6 | 2x5 DIL Sockets | [Reichelt: PFL 10](https://www.reichelt.de/Pfosten-Wannenstecker/PFL-10/index.html?ACTION=3&GROUPID=3231&ARTICLE=14571&SHOW=1&START=0&OFFSET=16&;PROVID=2402)
  14 | 18mm bolt spacers | [Reichelt: DA 18MM](https://www.reichelt.de/Distanzhuelsen-etc-/DA-18MM/index.html?ACTION=3&GROUPID=3365&ARTICLE=44789&SHOW=1&START=0&OFFSET=16&;PROVID=2402)
  7 | 5mm bolt spacers | [Reichelt: DA 5MM](https://www.reichelt.de/Distanzhuelsen-etc-/DA-5MM/index.html?;ACTION=3;LA=444;GROUP=C77;GROUPID=3365;ARTICLE=7021;START=0;SORT=artnr;OFFSET=16;SID=11TVLbZ38AAAIAAG9MIgIec1e46ae3eb4fc2fe4e011f269170227)
  some | 10mm M3 Screws | [Reichelt: SZK M3X10-200](https://www.reichelt.de/Zylinderkopf-Schlitz-DIN84-/SZK-M3X10-200/index.html?ACTION=3&GROUPID=2753&ARTICLE=65694&SHOW=1&START=0&OFFSET=16&;PROVID=2402)
  some | M3 hexagon nuts | [Reichelt: SK M3](https://www.reichelt.de/6-kant-Muttern/SK-M3/index.html?ACTION=3&GROUPID=2761&ARTICLE=18083&SHOW=1&START=0&OFFSET=16&;PROVID=2402)
Case | More informations to the case below | ca. 16 EUR
<!-- /TABLE -->

Accordingly the total price of a complete MBSEQV4L is around 100 EUR + shipping costs

## Acryl Case

Christian created a nice minimalistic acryl case, see also <a href="https://forum.midibox.org/t/midibox-seq-v4lite/15726" target="_blank">this forum article</a>.
<p><img src="midibox_seq/mbseqv4l_acryl_case1.jpg" width="575" height="263" style="display:block;width:100%;height:auto"></p>

<p><img src="midibox_seq/mbseqv4l_acryl_case2.jpg" width="575" height="259" style="display:block;width:100%;height:auto"></p>

By using <a href="http://www.ucapps.de/midibox_seq/mbseqv4l_acryl_case.zip" target="_blank">this .svg file</a> it can be directly ordered at <a href="https://www.formulor.de/" target="_blank">Formulor</a> in Germany.

Some guys already considered to create a new <a href="https://www.ponoko.com/" target="_blank">Ponoko Case</a>, please follow <a href="https://forum.midibox.org/t/midibox-seq-v4lite/15726" target="_blank">the thread</a> regarding this topic.\
Alternative cases are definitely welcomed!!!

Please note that Christian was using spacers with different lengths, my recommended sizes (5 mm + 2x18 mm) are already in the order list above. Together with the Screws and Nuts they are mounted as shown in this picture:
<div><img src="midibox_seq/mbseqv4l_acryl_case3.jpg" width="575" height="206"></div>

Additional notes to distance between frontpanel and PCB: transistors have to be clipped after soldering so that they fit under the case. Sometimes it might also be necessary to adjust the LEDs if they touch the acryl. This can be done by heading up the legs from the bottom side, and pressing the LED against the PCB - this has to be done quickly (in less than 5 seconds), so that the LED won't be heat up too much!

And last but not least: jumper J15_S of the MBHP_CORE_LPC17 module has to select the 5V option, otherwise buttons and LEDs won't work correctly:
<div><img src="midibox_seq/mbseqv4l_3.jpg" width="575" height="431" alt="And last but not least: jumper J15_S of the MBHP_CORE_LPC17 module has to select the 5V option, otherwise buttons and LEDs..."></div>

## Additional Hardware Options

Since MBSEQV4L inherits features of the original [MIDIbox SEQ V4](midibox_seq.html) hardware, some extensions are available as well and can be enabled in the MBSEQ_HW.V4L file:
- BPM LED Digits (require two [DOUT](mbhp_dout.html)) Shift registers connected to J8/9 of the core module.
- BPM Encoder (requires one [DIN](mbhp_din.html)) Shift register connected to J8/9 of the core module.
- A third MIDI IN/OUT port (connected to J4B of the core module as described [here](mbhp_core_lpc17.html))
- AOUT/AOUT_LC/AOUT_NG module for CV Outputs (planned) - 2 Gates, DIN Sync Clock and Start/Stop signal are available at J28 of the MBHP_CORE_LPC17 module

See the [MBSEQV4 Hardware Manual](midibox_seq_manual_hw.html) for further details.

## Firmware Installation and Preparations

The MIDIbox SEQ V4L firmware is released as a precompiled binary, which can be easily updated via USB MIDI by using MIOS Studio. Details about the bootloader are explained [here](mios32_bootstrap_newbies.html).
- It's assumed that you already tested the USB MIDI communication by pressing the Query button in MIOS Studio as explained in the [Bootloader page](mios32_bootstrap_newbies.html) - you should get some informations about the chip and the running application.\
  If this procedure sounds unfamiliar to you, please follow the hardware test procedure first as explained in the [MBHP_CORE_LPC17](mbhp_core_lpc17.html) page.
- download the latest midibox_seq_v4l\_\* release package from the [MIOS32 Download Page](mios32_download.html).
- unzip the .zip archive.
- load the project.hex file with the "Hex Upload" window of MIOS Studio and press the Start button.
- the new firmware will be transfered to your MIDIbox.
- once the "Upload completed" message is displayed by MIOS Studio (after ca. 20..30 seconds), your MIDIbox will reboot, and the new firmware will be started..

The sequencer will already work without a connected SD Card. In this case, the firmware will hang for the first 5 seconds (to search for the SD Card), the LED will show an animated progress bar. Without a SD Card, Load/Store and the Copy/Paste/Undo function won't work.

Once a SD Card is connected the first time, a directory will be created under /SESSIONS/DEF_V4L and pattern banks will be generated. This takes some seconds (ca. 20..30 seconds depending on the performance of your SD Card) - the LEDs will show a progress bar, and the MIOS Terminal will show some messages.

Please don't switch off the MIDIbox until this process is finished!

Once the default session has been created, your MBSEQV4L will be available immediately ca. 1 second after power-on, considered that the "fastboot" option has been enabled in MIOS32 Bootloader.

Please note also that the firmware contains an integrated SD Card reader function for the USB port, e.g. for the case that you want to swap files or create backups. Just enter "msd on" in MIOS Terminal. Once enabled, the SD Card should be automatically mounted by the operating system (Windows/MacOS/Linux). USB MIDI will be disabled, which means that you have to power-cycle the core after unmounting the SD Card to bring the firmware back to normal operation mode.

The firmware release package contains a default MBSEQ_HW.V4L, which can be copied into the root directory of the SD Card if hardware default settings should be modified (e.g. to customize button and LED assignments). This file will be loaded after startup.

## Working under Windows?

MIDIbox SEQ Lite enables 4 USB MIDI ports. Unfortunately some windows versions can't handle this correctly: MIDI is stucking sometimes, Filebrowser operations are failing, etc.

In order to overcome this issue, sometimes it helps to install the GM5 USB MIDI driver, which can be downloaded from the [MIOS32 Download page](mios32_download.html).

Unfortunately the GM5 driver can cause new issues if multiple cores are connected. And users reported that it doesn't work stable under Windows XP. In such cases it's recommended to force the usage of a single USB port which solves the MIDI transfer issues with the drawback of the reduced functionality.

So: if you notice MIDI transfer issues, please enable the single_usb option with the [MIOS32 Bootloader](mios32_bootstrap_newbies.html) update application.

## Working under MacOS?

The USB MIDI implementation of MacOS is perfectly working, regardless of the number of USB MIDI ports!

So far we only noticed a minor issue when an app changes the number of USB MIDI ports or the device name. Such changes won't be taken over automatically, instead you've to delete the old interface description in the Audio-MIDI-Setup:
- start the Audio-MIDI-Setup of MacOS (e.g. search for "audio-midi" with Spotlight)
- disconnect the core module from USB
- delete the interface in the Audio-MIDI-Setup
- connect the core module to USB again

Thereafter you should see an interface with the new names and the right number of USB MIDI Ports:
<a href="mios32/macos_midi_setup.png"><img class="full" src="mios32/macos_midi_setup.png" width="1528" height="452" alt="Thereafter you should see an interface with the new names and the right number of USB MIDI Ports"></a>

## Button Functions

<!-- TABLE buttons -->
# Navigation
GP 1-16: The 16 "general purpose" buttons at the middle of the frontpanel are used for various functions depending on the selected page (see descriptions below).
Bar 1-4: Selects the bar (step view) which is currently edited/recorded: Bar1 = step 1-16, Bar2 = step 17-32, Bar3 = step 33-48, Bar4 = step 49-64
Seq1/Seq2: Selects the sequence which is currently edited/recorded.<br>Please note that both sequences can be selected at once (e.g. press&amp;hold Seq1 Button and press Seq2 in addition)
# Patterns
Load: Allows to load a pattern from SD Card. This can be done during runtime, the sequencer will be kept in sync!<br>The 8 leftmost GP buttons allow to select a group (A, B, C..H), and 8 rightmost GP buttons initiate the load operation from 1 of 8 slots per group (A1..H8)
Save: Allows to store a pattern on SD Card. This can be done during runtime, the sequencer will be kept in sync!<br>The 8 leftmost GP buttons allow to select a group (A, B, C..H), and 8 rightmost GP buttons initiate the store operation into 1 of 8 slots per group (A1..H8)<br>Please note that the save operation will take place **immediately**!
Copy: Copies the selected sequence(s) into a buffer.
Paste: Copies the buffer content into the selected sequence(s). Use the Copy/Paste function to copy patterns from one into another sequence, to copy patterns from one into another pattern, or to create backups (e.g. before continuing working on the current sequence).
Clear: Press this button + one of the SEQ1/SEQ2 or General Purpose (GP) buttons to clear the whole, or parts of a sequence:
  CLEAR+SEQ1: clear entire Seq1 + configuration (*)
  CLEAR+SEQ2: clear entire Seq2 + configuration (*)
  CLEAR+GP1: clear note triggers (values are kept but not played)
  CLEAR+GP2: reset velocity values to 64
  CLEAR+GP3: reset note length values to half step
  CLEAR+GP4: clear Track 4 (Pitchbend + last CC lines)
  CLEAR+GP5..8: clear CCs of Track 5..8
  CLEAR+GP9..16: same for Seq2
  > (*) All steps and parameters will be cleared. Only the "Force-to-Scale" selection and current mutes won't be touched. Track configuration won't be changed if 'PasteClrAll' set to 0 in MBSEQ_GC.V4 file
Undo: Allows to revert the last Paste or Clear operation.
# Clock and Transport
Master: Allows to switch between MIDI Clock Master or Slave mode. As a master, MBSEQV4L will generate an external clock, as a slave it will sync on an external clock which is supplied via any MIDI Input, USB or [OSC (Ethernet)](midibox_osc.html). Note that in any case, a MIDI Clock will be output over all MIDI OUT ports, USB and the DIN Sync Clock output at J28
Tempo: Tap this button 5 times to change the tempo. Master Mode should be enabled to use this function!<br>In addition, this page allows to select the step length:
  GP1..7: 64th, 32th, 16th (default), 8th, 4th, 2th, 1
  GP9..15: 64T, 32T, 16T, 8T, 4T, 2T, 1T (triplets)
  > The tracks will be automatically re-synchronized to the measure on divider changes.
Stop: Stops the sequencer
Start: Starts the sequencer. In MIDI Clock Slave mode, the sequencer will wait until the master clock starts a new measure before the sequence will output MIDI events.
# Steps
Trigger: In this page steps can be enabled/disabled with the GP buttons
Length: In this page the sequence length can be entered via GP and Bar (!) buttons. Any length between 1 and 64 steps is supported.<br>**New:** the loop point can be set by pressing &amp; holding the Length button!
# Effects
Progr(ession): In this page a step progression effect can be selected. GP1 disables the effect, GP2..16 select various presets from "nice" to "extreme".
Groove: In this page a groove style can be selected. GP1 disables the effect, GP2..16 select various presets from "nice" to "extreme".
Echo: In this page an echo effect can be selected. GP1 disables the effect, GP2..16 select various presets from "nifty" to "magic".
Humanizer: In this page the humanizer effect can be selected. GP1 disables the effect, GP2..16 select various presets from "discreet" to "drunk".
LFO: In this page the LFO effect can be selected. GP1 disables the effect, GP2..16 select various presets from "Berlin" to "Detroit".
Scale: This page (unfortunately) has two functions. Press &amp; Hold the Scale button to select the scale:
  **GP1** | No Scale (disabled, default!) | **GP2** | Major
  **GP3** | Harmonic Minor | **GP4** | Melodic Minor
  **GP5** | Natural Minor | **GP6** | Chromatic
  **GP7** | Whole Tone | **GP8** | Pentatonic Major
  **GP9** | Pentatonic Minor | **GP10** | Pentatonic Blues
  **GP11** | Pentatonic Neutral | **GP12** | Octatonic (H-W)
  **GP13** | Octatonic (W-H) | **GP14** | Ionian
  **GP15** | Dorian | **GP16** | Phrygian
  > By releasing the Scale button the base note can be selected:
  GP1..12: C, C#, D, D#, ... B
  GP13..16: Base note taken from MIDI keyboard if Transpose function is activated (default)
  > **Activating the Force-to-Scale function is strongly recommended when MIDI effects are selected which vary MIDI Note values!** Therefore a usual procedure after power-on is:<br>1) press Scale button, select the scale (e.g. GP8 for Pentatonic Major)<br>2) release Scale button and select a base note (e.g. GP1 for C)<br>3) start recording
# Tracks
Mute: In this page tracks can be muted:
  GP1 / GP9: MIDI Notes of Seq1 / Seq2
  GP2, GP3 / GP10, GP11: no effect (because these tracks store velocity and gatelength)
  GP4 / GP12: Pitchbender and CC
  GP5..8 / GP13..16: additional CCs
MidiChn.: In this page the MIDI channel (1..16) can be selected with the GP buttons.<br>Please note that each Sequence has it's own MIDI channel.<br>Use the same channel for two sequences with independent control of the same instrument. E.g. Seq1 stores MIDI notes for a basis pattern, Seq2 additional notes which will be enriched by MIDI effects, or which are only temporary used and later cleared without destroying the basis pattern.
RecArm: In this page the automatic track selection for recording can be modified after a Sequence has been selected. Only an "armed" track will be recorded. E.g. if you want to record some new notes, but no CCs during the recording, you could deselect track 4..8 resp. 12..16.<br>Please note that using this page is only required for such special cases. The "arm" selection is automatically set whenever you are switching to another sequence by pressing the "Seq1" or "Seq2" button.
# Recording
RecStep: One of the most important pages! Press this button, select a step with the Bar/GP buttons, and play a MIDI note or chord, or send a CC controller/Pitchbender event. It will be recorded into the selected step. Note that the note length will be recorded as well; in order to get some practice with this function, try long and short notes and check how the sequencer plays them back.<br>Whenever a step is selected with a GP button, the previous recording for this step will be deleted once a new note value is entered. This allows you to quickly remove wrong notes if they haven't been entered correctly. The note won't be deleted if CC are recorded.
RecLive: In this page realtime recording takes place. Start the sequencer and play some notes, they will be repeated once the step position pointer reaches the steps again.<br>CC and Pitchbender values will be recorded as well with high resolution (64th). CCs will be automatically assigned to free track slots (4 slots per track). Following track and layer assignment algorithm is used (same for Track 12..16 for Seq2):
  CC line 1..4: Track 5, 6, 7, 8, Layer A
  CC line 5..7: Track 8, Layer B, C, D
  CC line 8..10: Track 7, Layer B, C, D
  CC line 11..13: Track 6, Layer B, C, D
  CC line 14..16: Track 5, Layer B, C, D
  CC line 17..19: Track 4, Layer B, C, D
  > Advantage: if only a few CC lines are recorded, we've dedicated tracks for PitchBend and CCs (Track 4-8, Layer A) which can be individually muted and cleared. Additional CCs populate the remaining layers from Track 8 backwards, so that PitchBend remains an individual track if not more than 17 CC lines are recorded.
Poly: Allows to switch between Poly and Mono recording mode. In Poly mode, chords will be stored into a step, in Mono mode only a single (the last played) note will be stored.
In-&gt;Out: Enables MIDI forwarding. Incoming MIDI events will be forwarded to MIDI OUT1, USB, OSC, CV Out.<br>The Force-to-Scale function is applied on incoming events if enabled.<br>If the MIDI IN/OUT port of a synth is directly connected to MBSEQV4L, it's recommended to turn the synth into "local off" mode.
Transpose: Enables the transpose function: sequences will be transposed based on the key which is played on the MIDI keyboard. If enabled in the Scale page, it's also possible to change the base note of the Scale in this mode.
<!-- /TABLE -->

## User Documentation

[Wiki page maintained by the MIDIbox community](https://www.midibox.org/dokuwiki/doku.php?id=mididocs:index)

## License

This project is a DIY project licensed under <a href="http://www.ucapps.de/TAPR_Noncommercial_Hardware_License_v1.0.pdf" target="_blank">TAPR NCL</a>. A commercial release is neither planned, nor allowed! But the license allows you to build and sell up to 10 units per year (e.g. to friends) as long as the given constraints of the license are not violated.

## Credits

A big thank you goes to Christian Delfs, who gave me some initial ideas, proposed the control surface and created the PCB layout for it.

<!-- FOOTER -->
