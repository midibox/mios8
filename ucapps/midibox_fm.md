<!-- HEADER 3 MIDIbox FM -->

# MIDIbox FM

### Created 2004/2005

<div><img src="midibox_fm/midibox_fm.jpg" width="578" height="105" style="display:block;width:100%;height:auto"></div>

MIDIbox FM utilizies the Yamaha YMF262 sound chip ([also known as OPL3](mbhp_opl3.html)) for generating the famous FM sounds known from Soundblaster (compatible) soundcards of the early 90s. In addition to the OPL3 specific features (6 four-operator voices, 5 percussion instruments) some software implemented modulation sources have been added to allow more expressive and very experimental sound creations.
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

<dl><dt><h2> MIDIbox FM Demo Samples </h2></dt>
   <dl>
 <p class="INFO">Most of these samples don't reflect the typical OPL3 sound, but should demonstrate the possibilites of the MIDIbox FM in conjunction with external Fx gear.</p>
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_fm/mbfm_demo1.mp3"#dddddd**<br>
    <span class="NORM">The very first demo song. 4 voices are playing an E-Piano like sound, the morphed arpeggio sequence is played live with the <a href="midibox_seq.html">MIDIbox SEQ</a>. From 0:00-0:32 you will hear the raw sound output of the OPL3, at 0:34 it has been enriched with a chorus and delay effect. </span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_fm/mbfm_demo2.mp3"#dddddd**<br>
    <span class="NORM">The second demo song was recorded after the FM drums were working. The background noise will disappear once the LM314 OPA has been replaced by a high quality TL074</span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_fm/mbfm_demo4.mp3"#dddddd**<br>
    <span class="NORM">This is a collection of some nice sounds and tunes which have been created during development of the sound engine, mostly to test functions like portamento, envelopes and LFOs</span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_fm/mbfm_demo5.mp3"#dddddd**<br>
    <span class="NORM">A FM drum groove with an external echo effect. Sound parameters are tweaked during the drums are playing to demonstrate some possible variations</span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_fm/mbfm_drumsets.mp3"#dddddd**<br>
    <span class="NORM">The 16 MIDIbox FM drumset presets</span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_fm/mbfm_demo_random_patches.mp3"#dddddd**<br>
    <span class="NORM">Some random patches which have been created with the mk_fm_random.pl script - they demonstrate the possibilities of the mighty MIDIbox FM sound engine. The stereo effects are realized by playing the same patch with four instruments. If the wavetable sequencer or the LFOs are in freerunning mode, the output of each instrument sounds (very) different. The outputs are routed to separate audio channels, which are placed at different panorama positions in the stereo sum. An external delay effect has also been added to improve the results.</span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_fm/mbfm_demo6.mp3"#dddddd**<br>
    <span class="NORM">This demo demonstrates the possibilities of the AOUT module - an external Moog filter (<a href="http://dropmix.xs4all.nl/rick/Emusic/Moog/" target="_blank">Schematic from Rick Jansen</a>) has been added and is controlled from one of the eight CV outputs. Since I only own one filter, the different sounds have been recorded one after another via overdub. The song stops at 1:29 (no download error)<br>Are you able to realize the same sounds with a common FM synth? ;-)</span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_fm/PimpMyBehringer.mp3"#dddddd**<br>
    <span class="NORM">A demo which uses MIDIbox FM + 4 MBHP_AOUT_LC modules + 4 CEM3378 filters - my current setup. See also <a href="https://www.midibox.org/forum/index.php?topic=6542.0" target="_blank">this forum article</a>.</span>
  </td></tr>                                                             
  <tr><td colspan="2">
    <span class="NORM">Burypio created some tunes with OPL3 typical sounds, see <a href="https://www.midibox.org/forum/index.php?topic=9094" target="_blank">this forum article</a>.</span>
  </td></tr>                                                             
  </table></dl>
</dl>

<dl>
   <dt><h2>  SysEx Editor </h2></dt>
   <dd>
<p class="INFO">A <a href="http://www.ctrlr.org" target="_blank">Ctrlr based</a> SysEx Editor has been created which gives you access over all engines remotely from your computer.</p>
<p class="INFO">Here some teasing snapshots:</p>
<p></p><div><img src="midibox_fm/mbfm_ctrlr_panel_proto2.png" width="575"></div>
<p></p><div><img src="midibox_fm/mbfm_ctrlr_panel_proto3.png" width="575"></div>
<p class="INFO">Ctrlr works standalone, but also as AU and VST plug-in under MacOS, Windows and Linux!</p>
<p class="INFO">The panel is part of the the <a href="http://www.ctrlr.org/page.php?p=ddb" target="_blank">Device Data Base</a>, so that it can be downloaded directly from Ctrlr (or from this webpage)</p>
<p class="INFO">Please follow <a href="https://forum.midibox.org/t/ctrlr-based-editor-for-mbfm/16376" target="_blank">this forum article</a> for the latest informations.</p>
   </dd>
</dl>

<dl>
   <dt><h2>  Hardware costs </h2></dt>
   <dd>
   <p class="INFO">MIDIbox FM can be extended successively from a simple synth module without LCD and control elements to a complete rack (or desktop) unit with control surface.</p>
   <p class="INFO">Sounds can be played once the <a href="mbhp_opl3.html">MBHP_OPL3</a> module has been connected to the <a href="mbhp_core.html">MBHP_CORE</a>. All parameters can be edited with the SysEx editor in realtime from a Windows/Mac/Linux computer. A <a href="mbhp_bankstick.html">BankStick</a> is highly recommended, otherwise only one patch, one ensemble and one drumset can be stored in the internal memory. Wavetables can only be stored in BankSticks. Note also that up to eight BankSticks can be connected - the large storage is especially useful if fast access to the preset banks is desired. Each BankStick can store 128 Soundpatches, 16 Drumsets and 32 Ensembles.</p>
   <p class="INFO">The next extension step is the use of one 2x40 LCD + eight softbuttons + one ESC button + one CFG button + four Instr/OP select buttons + 10 LEDs + one data dial (rotary encoder) - this enables you to edit all sound parameters directly on the device. One <a href="mbhp_din.html">MBHP_DINX4</a> module and one <a href="mbhp_dout.html">MBHP_DOUTX4</a> module is required to interface these parts to the core.</p>
   <p class="INFO">The last extension step is the use of four V-Pots + the 6+4 buttons and 6*4 LEDs of the selection matrix. No additional DINX4 or DOUTX4 module is required for this extension.</p>
   <p class="INFO">Please read also the <a href="midibox_fm_manual.html">MIDIbox FM Manual</a> which discusses the details of the user interface!</p>
   <p class="INFO">Below a list of the complete "MIDIbox FM" - costs can be reduced by choosing cheaper buttons, a cheaper case/panel and by organizing collective orders in the <a href="https://forum.midibox.org" target="_blank">MIDIbox Forum</a>!</p>
   <p class="INFO">Note that premade PCBs can be purchased at <a href="https://www.mikes-elektronikseite.de" target="_blank">www.mikes-elektronikseite.de</a> or <a href="http://mbhp.coinoptech.com/" target="_blank">http://mbhp.coinoptech.com</a>. SmashTV also purchases complete kits of the CORE/DINX4 and DOUTX4 modules!!!</p>
   <p class="INFO">Prices and ordering numbers are from <a href="https://www.reichelt.de" target="_blank">Reichelt</a> if not specified. A list of alternative electronic shops outside germany can be found at the <a href="https://www.midibox.org/dokuwiki/where_to_order_components">WhereToOrder</a> page.</p>
   <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Minimal requirements</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Part</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Price</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_core.html">1 MBHP_CORE</a><br>module</td>
      <td class="TABCOLOR2">the brain of MIDIbox FM</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_orderlist.txt">Parts: ca. 20 EUR</a><br>
                          PCB: ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_opl3.html">1 MBHP_OPL3</a><br>module</td>
      <td class="TABCOLOR2">when the core is the brain, this is the mouth! :-)</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_opl3_orderlist.txt">Parts: ca. 8 EUR</a><br>
                          PCB: ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">1 YMF262<br>1 or 2 YAC512</td>
      <td class="TABCOLOR2">The Yamaha OPL3 chip and DAC(s)</td>
      <td class="TABCOLOR2">re-use from second hand vintage soundcard(s) (e.g. Soundblaster Pro)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">PSU 5V</td>
      <td class="TABCOLOR2">Wall adapter (Power supply) 9V / 500 mA "MW 17-GS/6"</td>
      <td class="TABCOLOR2">ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">PSU +/- 12V</td>
      <td class="TABCOLOR2">Any hint? I'm using a 2x12V transformer which was really cheap, but tinkering with high voltages is only suggested for electronic experts! Please inform me about cheap alternatives!</td>
      <td class="TABCOLOR2">???</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">BankStick</td>
      <td class="TABCOLOR2">1 x 24C256, Part #ST 24C256 BN6 from <a href="https://www.reichelt.de" target="_blank">Reichelt</a>. Note: the Atmel EEPROM has only two chip select lines, this means that only 4 BankSticks can operate in parallel (see also <a href="mbhp_bankstick.html">BankStick</a> page)</td>
      <td class="TABCOLOR2">ca. 2 EUR</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Casing + optional control surface</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_din.html">1 DINX4</a><br>module</td>
      <td class="TABCOLOR2">digital inputs for buttons and encoders</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx4_orderlist.txt">Parts: ca. 5 EUR</a><br>
                          PCBs: ca. 5 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_dout.html">1 DOUTX4</a><br>module</td>
      <td class="TABCOLOR2">digital outputs for LEDs and 4 matrix buttons</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx4_orderlist.txt">Parts: ca. 3 EUR</a><br>
                          PCB: ca. 5 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">LCD</td>
      <td class="TABCOLOR2">one 2x40 Displaytech "LCD 402A LED"</td>
      <td class="TABCOLOR2">ca. 25 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">24 buttons</td>
      <td class="TABCOLOR2">for example 14 x "DT 6 <i>colour</i>" (<i>colour</i> = BL, GN, GR, RT, SW) (big buttons) and 10 x "TASTER 3301D"</td>
      <td class="TABCOLOR2">ca. 11 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">4 diodes</td>
      <td class="TABCOLOR2">for the button matrix, you can take 4*1N4148</td>
      <td class="TABCOLOR2">ca. 0.10 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">34 LEDs</td>
      <td class="TABCOLOR2">for example "LED 3mm St <i>colour</i>"</td>
      <td class="TABCOLOR2">ca. 2 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">5 encoders</td>
      <td class="TABCOLOR2">for example M-SW-ROT from <a href="https://www.voti.nl/winkel/producten.html#M-SW-ROT" target="_blank">Voti</a> or the Bourns encoders from <a href="http://mbhp.coinoptech.com" target="_blank">SmashTV's Shop</a> </td>
      <td class="TABCOLOR2">ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">5 Knobs</td>
      <td class="TABCOLOR2">5 x "DK13-164 black-soft" from <a href="https://www.albs.de" target="_blank">Albs</a></td>
      <td class="TABCOLOR2">ca. 5 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">2 vectorboards</td>
      <td class="TABCOLOR2">for mounting the Buttons/Encoders/LEDs: "H25PR200"</td>
      <td class="TABCOLOR2">ca. 4 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">Case</td>
      <td class="TABCOLOR2">19" 2U rack #460 018 from <a href="https://www.pollin.de" target="_blank">Pollin</a></td>
      <td class="TABCOLOR2">ca. 30 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">Panel</td>
      <td class="TABCOLOR2"><a href="midibox_fm/mbfm_front_v1.fpd">mbfm_front_v1.fpd</a> from <a href="http://www.schaeffer-apparatebau.de" target="_blank">Schaeffer Apparatebau</a></td>
      <td class="TABCOLOR2">ca. 60 EUR</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Download </h2></dt>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Schematics &amp; PCBs</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>File</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Size</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp.html">MBHP</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">see MIDIbox Hardware Platform. A CORE and a OPL3 module is required, for the (optional) control surface a 2x40 LCD, one DINX4 and DOUTX4 module</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_fm/mbfm_din_default.pdf">mbfm_din_default.pdf</a></td>
      <td class="TABCOLOR2">12k</td>
      <td class="TABCOLOR2">Button/Encoder Wiring</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_fm/mbfm_dout_default.pdf">mbfm_dout_default.pdf</a></td>
      <td class="TABCOLOR2">12k</td>
      <td class="TABCOLOR2">LED Wiring</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/midibox_fm_photos/">Pictures</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Some pictures of the inner life of MIDIbox FM</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_fm/mbfm_front_v1.fpd">mbfm_front_v1.fpd</a></td>
      <td class="TABCOLOR2">3k</td>
      <td class="TABCOLOR2">Panel which can be edited with the Frontpanel Designer of <a href="http://www.schaeffer-apparatebau.de" target="_blank">Schaeffer Apparatebau</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_fm/mbfm_back_v1.fpd">mbfm_back_v1.fpd</a></td>
      <td class="TABCOLOR2">3k</td>
      <td class="TABCOLOR2">The backpanel</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Firmware</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mios_download.html">MIOS Download</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">MIOS based firmware for PIC18F devices with source code</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_fm_changelog.html">ChangeLog</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">MIDIbox FM ChangeLog</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Documentation</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_fm_manual.html">Manual</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">User Manual</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>CC/SysEx</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_fm/midibox_fm_cc_voice.txt">midibox_fm_cc_voice.txt</a></td>
      <td class="TABCOLOR2">28k</td>
      <td class="TABCOLOR2">all available voice parameters</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_fm/midibox_fm_cc_drums.txt">midibox_fm_cc_drums.txt</a></td>
      <td class="TABCOLOR2">9k</td>
      <td class="TABCOLOR2">all available drum parameters</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_fm/midibox_fm_par_ensemble.txt">midibox_fm_par_ensemble.txt</a></td>
      <td class="TABCOLOR2">5k</td>
      <td class="TABCOLOR2">all available ensemble parameters</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_fm/midibox_fm_sysex_implementation.txt">midibox_fm_sysex_implementation.txt</a></td>
      <td class="TABCOLOR2">5k</td>
      <td class="TABCOLOR2">the SysEx format</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Preset Patches</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="http://www.ucapps.de/midibox_fm/preset_patches_20050212.zip">preset_patches_20050212.zip</a></td>
      <td class="TABCOLOR2">775k</td>
      <td class="TABCOLOR2">128 Preset Patches for MIDIbox FM + 4096 Random Patches + Random Generator. Please read the README.txt for further informations</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="http://www.ctrlr.org">Ctrlr</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">The Device Database of Ctrlr contains a SysEx editor for MIDIbox FM</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.automatic-brain.de/midibox/" target="_blank">www.automatic-brain.de/midibox</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">TL's MIDIbox FM Patch Manager for Windows</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Misc.</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://wiki.midibox.org" target="_blank">MIDIbox Wiki</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">A lot of additional informations on MIDIbox, MIOS and MIDIbox FM</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://forum.midibox.org">MIDIbox Forum</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Support at the MIDIbox Forum</td>
    </tr>
  </table></dd>
</dl>

<dl>
  <dt><h2>  Construction examples </h2></dt>
  <dd style="margin-left:0"><p class="INFO"><img src="https://www.midibox.org/midibox_fm_photos/13.jpg" width="575" height="433" style="display:block;width:100%;height:auto"><br>Inside the original MIDIbox FM - <a href="https://www.midibox.org/midibox_fm_photos/">more pictures can be found here</a>.</p></dd>
</dl>

## License

This project is a DIY project licensed under <a href="http://www.ucapps.de/TAPR_Noncommercial_Hardware_License_v1.0.pdf" target="_blank">TAPR NCL</a>. A commercial release is neither planned, nor allowed! But the license allows you to build and sell up to 10 units per year (e.g. to friends) as long as the given constraints of the license are not violated.

<!-- FOOTER -->
