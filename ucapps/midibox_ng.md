<!-- HEADER 3 MIDIbox NG -->

# MIDIbox NG

### Created 2012/13

<div><img class="full" src="midibox_ng/mbng_header_controllers.svg" width="1600" height="560" alt="One MIDIbox NG core, many different MIDI controllers"></div>

MIDIbox NG is the "next generation" controller, running on a [MBHP_CORE_LPC17](mbhp_core_lpc17.html) or [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) module.\
It replaces the old PIC based projects [MIDIbox64](midibox64.html), [MIDIbox64E](midibox16e.html) and [MIDIbox LC](midibox_lc.html)

All details can be found in the [User Manual](midibox_ng_manual.html). Questions and feedback can be posted in <a href="https://forum.midibox.org/t/midibox-ng-release-feedback/17146" target="_blank">this forum article</a>.

## Application Overview

The overview shows how MIDIbox NG fits into your setup: on the left the control elements you touch, in the middle how MIDIbox NG turns them into MIDI messages and actions, and on the right what you see and what it controls. All of this is defined in text files on the SD card, no programming is required.

<div class="arch">
<svg viewBox="0 0 960 829" width="960" height="829" role="img" aria-labelledby="ng-title ng-desc" xmlns="http://www.w3.org/2000/svg">
<title id="ng-title">MIDIbox NG from the user point of view</title>
<desc id="ng-desc">Left: the control elements (buttons, encoders, pots, faders and motorfaders, keyboards) and incoming MIDI. Middle: MIDIbox NG with the events of the .NGC configuration, banks, radio groups, meta functions, scripts, snapshots and MIDI tools. Right: what it controls (MIDI ports, LEDs, RGB LED strips, displays, motorfaders, CV outputs). Bottom: configuration files on SD card and the supported MIOS32 core modules.</desc>
<rect x="0" y="0" width="222" height="641" rx="8" class="band"/>
<rect x="0" y="0" width="6" height="641" rx="3" fill="#1d6f9a"/>
<text x="20" y="26" class="t">What you touch</text>
<rect x="14" y="44" width="194" height="87" rx="6" class="sub"/>
<rect x="14" y="44" width="4" height="87" rx="2" fill="#1d6f9a"/>
<text x="28" y="65" class="b">Buttons</text>
<text x="28" y="83" class="d">up to 256 buttons at DIN</text>
<text x="28" y="101" class="d">modules, up to 8 button</text>
<text x="28" y="119" class="d">matrices: 2048 buttons</text>
<rect x="14" y="141" width="194" height="69" rx="6" class="sub"/>
<rect x="14" y="141" width="4" height="69" rx="2" fill="#1d6f9a"/>
<text x="28" y="162" class="b">Rotary encoders</text>
<text x="28" y="180" class="d">up to 128 encoders,</text>
<text x="28" y="198" class="d">detented or non-detented</text>
<rect x="14" y="220" width="194" height="105" rx="6" class="sub"/>
<rect x="14" y="220" width="4" height="105" rx="2" fill="#1d6f9a"/>
<text x="28" y="241" class="b">Pots and faders</text>
<text x="28" y="259" class="d">up to 128 pots/faders</text>
<text x="28" y="277" class="d">(AINSER64/AINSER8), up to</text>
<text x="28" y="295" class="d">32 touch sensitive</text>
<text x="28" y="313" class="d">motorfaders (MF_NG)</text>
<rect x="14" y="335" width="194" height="69" rx="6" class="sub"/>
<rect x="14" y="335" width="4" height="69" rx="2" fill="#1d6f9a"/>
<text x="28" y="356" class="b">Keyboards</text>
<text x="28" y="374" class="d">up to 2 velocity sensitive</text>
<text x="28" y="392" class="d">keyboards like MIDIbox KB</text>
<rect x="14" y="414" width="194" height="105" rx="6" class="sub"/>
<rect x="14" y="414" width="4" height="105" rx="2" fill="#1d6f9a"/>
<text x="28" y="435" class="b">MIDI from your gear</text>
<text x="28" y="453" class="d">MIDI IN 1..4, USB, OSC:</text>
<text x="28" y="471" class="d">values sent by the DAW</text>
<text x="28" y="489" class="d">or a synth update LEDs,</text>
<text x="28" y="507" class="d">displays and motorfaders</text>
<rect x="252" y="0" width="456" height="641" rx="8" class="band"/>
<rect x="252" y="0" width="6" height="641" rx="3" fill="#9bb21e"/>
<text x="272" y="26" class="t">MIDIbox NG</text>
<text x="380" y="26" class="d">everything is configured in text files</text>
<rect x="266" y="44" width="428" height="135" rx="6" class="sub"/>
<rect x="266" y="44" width="4" height="135" rx="2" fill="#9bb21e"/>
<text x="280" y="65" class="b">Events (.NGC configuration)</text>
<text x="280" y="83" class="d">each control element is an event: which MIDI message</text>
<text x="280" y="101" class="d">it sends and receives, value range, ports, label</text>
<rect x="280" y="111" width="43" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="302" y="127" class="c" text-anchor="middle">Note</text>
<rect x="329" y="111" width="28" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="343" y="127" class="c" text-anchor="middle">CC</text>
<rect x="363" y="111" width="116" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="421" y="127" class="c" text-anchor="middle">Program Change</text>
<rect x="485" y="111" width="86" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="528" y="127" class="c" text-anchor="middle">Aftertouch</text>
<rect x="577" y="111" width="86" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="620" y="127" class="c" text-anchor="middle">Pitch Bend</text>
<rect x="280" y="141" width="108" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="334" y="157" class="c" text-anchor="middle">NRPN (14 bit)</text>
<rect x="394" y="141" width="108" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="448" y="157" class="c" text-anchor="middle">SysEx streams</text>
<rect x="508" y="141" width="43" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="530" y="157" class="c" text-anchor="middle">Meta</text>
<rect x="266" y="189" width="428" height="87" rx="6" class="sub"/>
<rect x="266" y="189" width="4" height="87" rx="2" fill="#9bb21e"/>
<text x="280" y="210" class="b">Banks, radio groups and chains</text>
<text x="280" y="228" class="d">all control elements can be banked to multiply the</text>
<text x="280" y="246" class="d">MIDI parameters; radio groups combine buttons and</text>
<text x="280" y="264" class="d">LEDs; one element can trigger multiple actions</text>
<rect x="266" y="286" width="428" height="129" rx="6" class="sub"/>
<rect x="266" y="286" width="4" height="129" rx="2" fill="#8a5cb8"/>
<text x="280" y="307" class="b">Meta functions for buttons and scripts</text>
<rect x="280" y="317" width="43" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="302" y="333" class="c" text-anchor="middle">Bank</text>
<rect x="329" y="317" width="72" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="365" y="333" class="c" text-anchor="middle">Snapshot</text>
<rect x="407" y="317" width="86" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="450" y="333" class="c" text-anchor="middle">MIDI Learn</text>
<rect x="499" y="317" width="86" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="542" y="333" class="c" text-anchor="middle">Run script</text>
<rect x="591" y="317" width="86" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="634" y="333" class="c" text-anchor="middle">MIDI clock</text>
<rect x="280" y="347" width="101" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="330" y="363" class="c" text-anchor="middle">CV transpose</text>
<rect x="387" y="347" width="72" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="423" y="363" class="c" text-anchor="middle">RGB LEDs</text>
<rect x="465" y="347" width="101" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="516" y="363" class="c" text-anchor="middle">Fast encoder</text>
<rect x="280" y="377" width="123" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="342" y="393" class="c" text-anchor="middle">Control Surface</text>
<rect x="266" y="425" width="428" height="87" rx="6" class="sub"/>
<rect x="266" y="425" width="4" height="87" rx="2" fill="#8a5cb8"/>
<text x="280" y="446" class="b">Scripts (.NGR)</text>
<text x="280" y="464" class="d">IF/ELSE conditions, send MIDI and SysEx, set values,</text>
<text x="280" y="482" class="d">print to LCDs, delays; sections are started by</text>
<text x="280" y="500" class="d">buttons or other events</text>
<rect x="266" y="522" width="428" height="105" rx="6" class="sub"/>
<rect x="266" y="522" width="4" height="105" rx="2" fill="#9bb21e"/>
<text x="280" y="543" class="b">Snapshots and MIDI tools</text>
<text x="280" y="561" class="d">128 snapshots store, restore and dump all values</text>
<text x="280" y="579" class="d">(e.g. as synth programmer with patch storage);</text>
<text x="280" y="597" class="d">MIDI router with 16 nodes, MIDI monitor, MIDI learn,</text>
<text x="280" y="615" class="d">MIDI clock master with tempo and divider</text>
<rect x="738" y="0" width="222" height="641" rx="8" class="band"/>
<rect x="738" y="0" width="6" height="641" rx="3" fill="#a5793a"/>
<text x="758" y="26" class="t">What you see and play</text>
<rect x="752" y="44" width="194" height="87" rx="6" class="sub"/>
<rect x="752" y="44" width="4" height="87" rx="2" fill="#a5793a"/>
<text x="766" y="65" class="b">MIDI to your gear</text>
<text x="766" y="83" class="d">MIDI OUT 1..4, USB-MIDI,</text>
<text x="766" y="101" class="d">IIC MIDI, OSC (Ethernet):</text>
<text x="766" y="119" class="d">synths, DAW, other cores</text>
<rect x="752" y="141" width="194" height="123" rx="6" class="sub"/>
<rect x="752" y="141" width="4" height="123" rx="2" fill="#a5793a"/>
<text x="766" y="162" class="b">LEDs</text>
<text x="766" y="180" class="d">up to 256 LEDs with 16</text>
<text x="766" y="198" class="d">brightness levels, LED</text>
<text x="766" y="216" class="d">matrices: 2048 LEDs, Duo</text>
<text x="766" y="234" class="d">and RGB LEDs, LED rings,</text>
<text x="766" y="252" class="d">7-segment digits</text>
<rect x="752" y="274" width="194" height="51" rx="6" class="sub"/>
<rect x="752" y="274" width="4" height="51" rx="2" fill="#a5793a"/>
<text x="766" y="295" class="b">RGB LED strips</text>
<text x="766" y="313" class="d">up to 64 WS2812 LEDs</text>
<rect x="752" y="335" width="194" height="87" rx="6" class="sub"/>
<rect x="752" y="335" width="4" height="87" rx="2" fill="#a5793a"/>
<text x="766" y="356" class="b">Displays</text>
<text x="766" y="374" class="d">up to 64 character or</text>
<text x="766" y="392" class="d">graphical LCDs, values</text>
<text x="766" y="410" class="d">with names (.NGL labels)</text>
<rect x="752" y="432" width="194" height="51" rx="6" class="sub"/>
<rect x="752" y="432" width="4" height="51" rx="2" fill="#a5793a"/>
<text x="766" y="453" class="b">Motorfaders</text>
<text x="766" y="471" class="d">follow the received values</text>
<rect x="752" y="493" width="194" height="69" rx="6" class="sub"/>
<rect x="752" y="493" width="4" height="69" rx="2" fill="#a5793a"/>
<text x="766" y="514" class="b">Analog gear</text>
<text x="766" y="532" class="d">up to 32 CV outputs and</text>
<text x="766" y="550" class="d">gates (AOUT modules)</text>
<line x1="224" y1="320" x2="242" y2="320" stroke="#1d6f9a" stroke-width="3"/>
<path d="M240,313 L250,320 L240,327 Z" fill="#1d6f9a"/>
<line x1="710" y1="320" x2="728" y2="320" stroke="#a5793a" stroke-width="3"/>
<path d="M726,313 L736,320 L726,327 Z" fill="#a5793a"/>
<rect x="0" y="655" width="960" height="96" rx="8" class="band"/>
<rect x="0" y="655" width="6" height="96" rx="3" fill="#13958f"/>
<text x="20" y="681" class="t">SD card</text>
<text x="20" y="705" class="d">.NGC configuration, .NGL labels, .NGR scripts, .NGS snapshots, .NGK keyboard calibration: edit them with the</text>
<text x="20" y="723" class="d">file browser of MIOS Studio, and switch between complete setups by loading another configuration.</text>
<rect x="0" y="765" width="960" height="64" rx="8" fill="#5d6b78"/>
<text x="20" y="791" class="t w">Hardware</text>
<text x="20" y="812" class="d w">MIOS32 core modules</text>
<text x="230" y="793" class="c w b">MBHP_CORE_STM32F4</text>
<text x="230" y="811" class="c w">STM32F407, recommended</text>
<text x="475" y="793" class="c w b">MBHP_CORE_LPC17</text>
<text x="475" y="811" class="c w">LPC1769, Ethernet on board</text>
<text x="720" y="793" class="c w b">MBHP_CORE_STM32</text>
<text x="720" y="811" class="c w">STM32F103</text>
</svg>
</div>

## Concept

<div><img class="full" src="midibox_ng/mbng_footer_midi.svg" width="1600" height="560" alt="Control elements turned into MIDI messages"></div>

- MIDI messages received and sent over multiple (traditional) MIDI IN/OUT ports, USB-MIDI and [OSC (Ethernet)](midibox_osc.html)
- up to 256 buttons which are directly connected to [MBHP_DIN](mbhp_din.html) modules
- up to 8 button matrices with 4x8, 8x8, 4x16, 8x16 or 16x16 configuration which are connected to [MBHP_DIN](mbhp_din.html)/[MBHP_DOUT](mbhp_din.html), or to the [MBHP_DIO_MATRIX](mbhp_dio_matrix.html) module -&gt; up to 2048 buttons accesible!
- up to 256 LEDs which are directly connected to [MBHP_DOUT](mbhp_dout.html) modules.\
  Individual brightness levels for each LED with 16 steps!
- up to 8 LED matrices with 4x8, 8x8, 4x16, 8x16 or 16x16 configuration which are connected to [MBHP_DOUT](mbhp_dout.html) modules -&gt; up to 2048 LEDs accessible! Duo and RGB Colour LEDs are supported as well!\
  Supported brightness levels for each individual LED in the matrix: 8 steps in a 4-row matrix, 4 steps in a 8-row matrix, 2 steps in a 16-row matrix.
- up to 64 WS2812 (LED strip) based RGB LEDs with 3x8 bit resolution
- up to 128 rotary encoders connected to [MBHP_DIN](mbhp_din.html) modules
- up to 128 pots/faders connected to [MBHP_AINSER64](mbhp_ainser64.html) modules - the [MBHP_AINSER8](mbhp_ainser8.html) module is supported as well.
- up to 32 motorfaders connected to [MBHP_MF_NG](mbhp_mf_ng.html) modules
- up to 32 CV output channels connected to [MBHP_AOUT](mbhp_aout.html), [MBHP_AOUT_LC](mbhp_aout_lc.html) or <a href="https://www.midibox.org/dokuwiki/aout_ng" target="_blank">MBHP_AOUT_NG</a> modules
- up to 64 [character or graphical displays](midibox_ng_manual_lcd.html) can be connected!
- up to 2 velocity sensitive keyboards can be connected (like known from [MIDIbox KB](midibox_kb.html))

It doesn't matter if you are planning a Mini-Controller or a huge Monster-Controller. MIDIbox NG can be used as a simple MIDI-&gt;USB or OSC-&gt;MIDI router or just as a MIDI processor based on a single [MBHP_CORE_LPC17](mbhp_core_lpc17.html) or [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) module without additional hardware.

But it could also consist of multiple cores which are linked together either at the host or client side, either via MIDI, USB or Ethernet, to scale the hardware indefinitely.

In order achieve the highest flexibility, the [.NGC configuration format](midibox_ng_manual_ngc.html):
- allows to process common MIDI messages, such as Note, CC, Aftertouch, Program Change, PitchBend
- allows to process NRPN events for higher resolution (14bit)
- allows to process SysEx streams - it's even possible to print LCD messages from SysEx dumps, or to map the SysEx dump of a MIDI device to multiple control elements to implement a "Synthesizer Programmer" (!)
- allows to trigger multiple actions when a control element has been moved or a MIDI message has been received
- allows to combine actions in "radio groups"
- allows to ouput to character or grapical LCDs with a printf-like format - the [.NGL format](midibox_ng_manual_ngl.html) enables you to name each value!
- allows to pass LED patterns to LED Rings, and BCD digits to 7-segment displays connected to LED matrices.

All control elements, such as buttons, LEDs, encoders, pots/faders, can be banked to multiply the access to MIDI parameters.

Additional features:
- Optional [Control Surface](midibox_ng_manual_scs.html)
- MIDI Router with 16 nodes
- MIDI Monitor for all ports
- MIDI Learn function for common MIDI events and NRPNs
- Snapshots of the control element values can be stored, restored and dumped (e.g. to use the controller as synth programmer with patch storage)
- Supports a (primitive) script language (.NGR scripts)

For a more detailed impresssion, please have a look into the [First Steps](midibox_ng_manual_fs.html) chapter of the [User's Manual](midibox_ng_manual.html)

## Planned Features

- improved documentation, example setups with pictures (users have to help out!)
- "Morph" function to fade smoothly between two snapshots
- SysEx receiver/dumper to store and "fire" SysEx dumps to/from SD Card
- complete support of Logic/Mackie Control and Motormix protocol
- integrated test modes for all control elements to troubleshoot hardware issues

## Already known Design Limitations

- no support for big GLCDs, no support for touchpanels. Re-inventing Lemur, an iPad or similar tablet PC is out of scope. However, second-hand iPad1s are cheap today, and you could connect to the MBNG via OSC

<!-- FOOTER -->
