<!-- HEADER 3 MIDIbox SEQ V2 -->

# MIDIbox SEQ V2

# 16 Track Live Step and Morph Sequencer + advanced Arpeggiator

### Created 2003-2004

<p><a href="midibox_seq/mbseq_panel_proto_final.gif"><img src="midibox_seq/mbseq_final1.jpg" width="574" height="285" style="display:block;width:100%;height:auto"></a></p>

**NOTE:** This design is expired! In 2009 MIDIbox SEQ V4 has been developed which replaced the old version. See [this page](midibox_seq.html) for more details.

<!-- TOC -->

<a name="features"></a>
<dl>
  <dt><h2>  Feature list of the OLD V2 version:</h2></dt>
  <ul class="CL" type="DISC">
    <li> optimized for live playing and editing</li>
    <li> every parameter can be modified in realtime w/o affecting the sequencer timings</li>
    <li> one sequencer pattern consists of 4 independent tracks</li>
    <li> four patterns can be played at the same time -> makes 16 tracks</li>
    <li> Each track consists of 3 layers which can be assigned to
    <ul class="CL">
       <li> Note Number, Velocity, Gate Length (on Note Events, Aftertouch, etc..)</li>
       <li> CC Number, CC Value, Gate Length (on Controllers) </li>
       <li> Pitch Bender, Gatelength</li>
       <li> CV Outputs</li>
    </ul>
    </li>
    <li> in drum mode, one track can play three drum lines, makes up to 48 drum lines</li>
    <li> available modes for every track: Normal/Transpose/Transpose+Hold/Arpeggiator/Arp.+Hold/Drums/Controller</li>
    <li> available directions for every track: Forward/Backward/PingPong/Random</li>
    <li> available clock divider for every track: BPM/1, BPM/2, BPM/4, BPM/8, BPM/16, BPM/32, BPM/64 </li>
    <li> available length for every track: 1-16</li>
    <li> step events can be triggered multiple times (up to 4 times per step) with a delay value of 1-31 to realize drumrolls, ratterbeats, flams...</li>
    <li> two groove styles (shuffle and inverse shuffle), prepared for 16 styles</li>
    <li> two morphing modes (smooth and threshold)</li>
    <li> enhanced humanizer function (random modification of note/velocity/gatelength)</li>
    <li> Manual step triggering</li>
    <li> Simple Step Record function</li>
    <li> comfortable step shifting function</li>
    <li> tracks and single steps can be muted</li>
    <li> parameters can be changed for a single or for multiple tracks and steps at the same time (with a single rotary encoder turn)</li>
    <li> Accent/Slide/CC sequences</li>
    <li> 8 optional CV outputs for analog gear</li>
    <li> 128 patterns can be saved in every BankStick</li>
    <li> additional BankStick for up to 16 songs with 16 parts, each consists of 8 pattern sets</li>
    <li> pattern sets can be looped and chained in song mode</li>
    <li> it's possible to switch between the 16 parts quickly without affecting the sequencer timings, so that a song can be divided into fills/breaks/chorus, etc...</li>
    <li> pattern switching can be synchronized to the measure</li>
    <li> <a href="midibox_seq/mbseq_remote_functions.pdf">MIDI Remote</a> functions</li>
    <li> 48-255 BPM (MIDI clock master)</li>
    <li> external sync (MIDI clock slave)</li>
    <li> works with quadrubled MIDI clock resolution (96 ppqn)</li>
    <li> several <a href="midibox_seq_v3_options.html">hardware options</a> (from vintage design with 64 pots to ergonomic design with two 2x40 LCDs and 17 rotary encoders)</li>
  </ul>
</dl>

<dl><dt><h2>  Sequencer Demos </h2></dt>
   <dl> <p class="INFO">These samples are intended for people who want to know more about the advantages of a hardware step sequencer. Note that the parts are mostly played live within one evening regardless of the sound quality. You see: the results come fast and sound interesting :)</p>
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr><td colspan="2"> 
    **MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseq_v2_demo1.mp3"#dddddd**<br>
    <span class="NORM">Very experimental (the original is about 3 hours long, but I forgot to record it ;-), many Fx have been added, some of them are controlled from the sequencer via CCs. all patterns made with MIDIbox SEQ and recorded with Logic whenether they worked (means: the MIDIbox SEQ didn't play the whole song in this example since the song mode was not implemented at this time)</span>
  </td></tr>                                                             
  <tr><td colspan="2"> 
    **MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseq_v2_demo2.mp3"#dddddd**<br>
    <span class="NORM">Just an arpeggiator test, nothing more - edited within 5 minutes, played some random chords and took the best ones ;-)</span>
  </td></tr>                                                             
  <tr><td colspan="2"> 
    **MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseq_v2_demo3.mp3"#dddddd**<br>
    <span class="NORM">This example demonstrates the "shuffle" groove style, where every second step can be shifted by up to 15 microticks (@96 ppqn) - the shuffle feeling can be changed continuously during the sequencer is playing w/o affecting the timings!</span>
  </td></tr>                                                             
  <tr><td colspan="2"> 
    **MP3**"http://www.ucapps.de/mp3/midibox_fm/mbfm_demo1.mp3"#dddddd**<br>
    <span class="NORM">A morphed arpeggiator texture which consists of two 4-track patterns. Some three-finger chords are played with a keyboard, and the modulation wheel slightly "morphes" between the two patterns during the sequence is running. The resulting variations are nice and expressive and don't require additional edit effort.</span>
  </td></tr>                                                             
  <tr>
    <td><a href="midibox_seq_tutorial1.html">DOC</a> </td>
    <td> <span class="NORM">A tutorial sequence which demonstrates the advanced arpeggiator capabilities can be found <a href="midibox_seq_tutorial1.html">here</a></span></td>
  </tr>                                                             
  <tr>
    <td><a href="midibox_seq_tutorial2.html">DOC</a> </td>
    <td> <span class="NORM">A tutorial which introduces the two morphing modes can be found <a href="midibox_seq_tutorial2.html">here</a></span></td>
  </tr>                                                             
  <tr>
    <td><a href="midibox_seq_tutorial3.html">DOC</a> </td>
    <td> <span class="NORM">A tutorial which introduces the drum mode and multiple-events-per-step function can be found <a href="midibox_seq_tutorial3.html">here</a></span></td>
  </tr>                                                             
  <tr>
    <td><a href="midibox_seq_tutorial4.html">DOC</a> </td>
    <td> <span class="NORM">A tutorial which introduces multi-arp events can be found <a href="midibox_seq_tutorial4.html">here</a></span></td>
  </tr>                                                             
  </table></dl>
</dl>

<dl>
   <dt><h2>  Hardware costs </h2></dt>
   <dd>
   <p class="INFO">The MIDIbox SEQ can be extended successively from the minimal configuration to the complete control surface.<br>
   Please read also the <a href="midibox_seq_v3_options.html">discussion about the various hardware options</a> before selecting the parts!</p>
   <p class="INFO">Here a list of the complete "MIDIbox SEQ V2" option - you can reduce the costs by choosing cheaper buttons, a cheaper case/panel and by organizing collective orders in the <a href="https://forum.midibox.org" target="_blank">MIDIbox Forum</a>!</p>
   <p class="INFO">Note that premade PCBs can be purchased at <a href="https://www.mikes-elektronikseite.de" target="_blank">www.mikes-elektronikseite.de</a> or <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">https://modularaddict.com/shop-by-brand/midibox-ucapps-de</a>. SmashTV also purchases complete kits of the CORE/DINX4 and DOUTX4 modules!!!</p>
   <p class="INFO">Prices and ordering numbers are from <a href="https://www.reichelt.de" target="_blank">Reichelt</a> if not specified. A list of alternative electronic shops outside germany can be found at the WhereToOrder page.</p>
   <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Part</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Price</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_core.html">1 MBHP_CORE</a><br>module</td>
      <td class="TABCOLOR2">the brain of MIDIbox SEQ</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_orderlist.txt">Parts: ca. 20 EUR</a><br>
                          PCB: ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_din.html">3 DINX4</a><br>module</td>
      <td class="TABCOLOR2">digital inputs for buttons and encoders</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx4_orderlist.txt">Parts: ca. 15 EUR</a><br>
                          PCBs: ca. 15 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_dout.html">1 DOUTX4</a><br>module</td>
      <td class="TABCOLOR2">digital outputs for 32 LEDs</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx4_orderlist.txt">Parts: ca. 3 EUR</a><br>
                          PCB: ca. 5 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">LCDs</td>
      <td class="TABCOLOR2"><b>cheap</b>: one 1x16 Displaytech "LCD 162C LED"<br>
                          <b>deluxe</b>: two 2x40 Displaytech "LCD 402A LED"</td>
      <td class="TABCOLOR2">ca. 11 / 49 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">BankSticks</td>
      <td class="TABCOLOR2">2 x 24C256, Part #ST 24C256 BN6 from <a href="https://www.reichelt.de" target="_blank">Reichelt</a><br>
                          or 1 x 24LC512 I/P, Part #579-24LC512-I/P from <a href="https://www.mouser.com" target="_blank">Mouser</a></td>
      <td class="TABCOLOR2">ca. 4 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">44 buttons</td>
      <td class="TABCOLOR2">for example "DT 6 <i>colour</i>" (<i>colour</i> = BL, GN, GR, RT, SW)</td>
      <td class="TABCOLOR2">ca. 19 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">32 LEDs</td>
      <td class="TABCOLOR2">for example "LED 3mm St <i>colour</i>"</td>
      <td class="TABCOLOR2">ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">17 encoders</td>
      <td class="TABCOLOR2">for example M-SW-ROT from <a href="https://www.voti.nl/winkel/producten.html#M-SW-ROT" target="_blank">Voti</a> or the Bourns encoders from <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV's Shop</a> </td>
      <td class="TABCOLOR2">ca. 20 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">16 Knobs<br>1 datawheel</td>
      <td class="TABCOLOR2">12 x "DK13-164 black-soft", 4 x "DK13-164 gray-soft", 1 x "DK38-144" from <a href="https://www.albs.de" target="_blank">Albs</a></td>
      <td class="TABCOLOR2">ca. 12 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">3 vectorboards</td>
      <td class="TABCOLOR2">for mounting the Buttons/Encoders/LEDs: "H25PR200"</td>
      <td class="TABCOLOR2">ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">PSU</td>
      <td class="TABCOLOR2">Wall adapter (Power supply) 9V / 500 mA "MW 17-GS/6"</td>
      <td class="TABCOLOR2">ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">Case</td>
      <td class="TABCOLOR2">19" 3U rack #460 019 from <a href="https://www.pollin.de" target="_blank">Pollin</a></td>
      <td class="TABCOLOR2">ca. 33 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">Panel</td>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_v2.fpd">mbseq_v2.fpd</a> from <a href="http://www.schaeffer-apparatebau.de" target="_blank">Schaeffer Apparatebau</a></td>
      <td class="TABCOLOR2">ca. 100 EUR</td>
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
      <td class="TABCOLOR2">see MIDIbox Hardware Platform</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_din_v2.pdf">mbseq_din_v2.pdf</a></td>
      <td class="TABCOLOR2">26k</td>
      <td class="TABCOLOR2">default DIN pin assignments for the setup_mbseq_v2 option</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_dout_v2.pdf">mbseq_dout_v2.pdf</a></td>
      <td class="TABCOLOR2">11k</td>
      <td class="TABCOLOR2">default DOUT pin assignments for the setup_mbseq_v2 option</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_din_vintage.pdf">mbseq_din_vintage.pdf</a></td>
      <td class="TABCOLOR2">26k</td>
      <td class="TABCOLOR2">default DIN pin assignments for the setup_mbseq_vintage option</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_dout_vintage.pdf">mbseq_dout_vintage.pdf</a></td>
      <td class="TABCOLOR2">11k</td>
      <td class="TABCOLOR2">default DOUT pin assignments for the setup_mbseq_vintage option</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/midibox_seq_photos/">Pictures</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Some pictures of the inner life of MIDIbox SEQ</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_v2.fpd">mbseq_v2.fpd</a></td>
      <td class="TABCOLOR2">3k</td>
      <td class="TABCOLOR2">Panel which can be edited with the Frontpanel Designer of <a href="http://www.schaeffer-apparatebau.de" target="_blank">Schaeffer Apparatebau</a></td>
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
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Documentation</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq_v3_options.html">Options</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Description about various hardware options</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq_manual.html">Manual</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">User Manual</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq_tutorial1.html">Tutorial #1</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Tutorial #1</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq_tutorial2.html">Tutorial #2</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Tutorial #2</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq_tutorial3.html">Tutorial #3</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Tutorial #3</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq_tutorial4.html">Tutorial #4</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Tutorial #4</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_remote_functions.txt">mbseq_remote_functions.txt</a></td>
      <td class="TABCOLOR2">2k</td>
      <td class="TABCOLOR2">MIDI Remote functions of MIDIbox SEQ</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_remote_functions.pdf">mbseq_remote_functions.pdf</a></td>
      <td class="TABCOLOR2">2k</td>
      <td class="TABCOLOR2">Graphical overview about the MIDI Remote functions of MIDIbox SEQ</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_cc_implementation.txt">mbseq_cc_implementation.txt</a></td>
      <td class="TABCOLOR2">12k</td>
      <td class="TABCOLOR2">CC Implementation of MIDIbox SEQ</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_sysex_implementation.txt">mbseq_sysex_implementation.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2">SysEx Implementation of MIDIbox SEQ</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_preset_list.pdf">mbseq_preset_list.pdf</a></td>
      <td class="TABCOLOR2">22k</td>
      <td class="TABCOLOR2">Matteo Bosi has created a useful sheet template where you can write down some notes about the saved tracks - it improves the overview a lot!</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Misc.</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://web.archive.org/web/20260206081045/http://forum.ucapps.de">MIDIbox Forum (old copy from archive.org)</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Support at the MIDIbox Forum</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://wiki.midibox.org" target="_blank">MIDIbox Wiki</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">A lot of additional informations on MIDIbox and MIOS</td>
    </tr>
  </table></dd>
</dl>

# MIDIbox SEQ V2

# Hardware Options

This page discusses various hardware options which are provided by [MIDIbox SEQ](midibox_seq.html). All these settings can be changed in the main.asm, resp. in the preconfigured setup\_\*.asm file. Once you've changed an option, you have to reassemble and upload the code to your MIDIbox like described in the [GPASM](howto_tools_gpasm.html) tutorial
<dl>
  <dt><h2>  Pots or Encoders? </h2></dt>
  <dd>
   <p class="DESC">MIDIbox SEQ allows to modify step values with rotary encoders (endless knobs) or pots.</p>
   <p class="DESC">Since pot control sounds like "vintage", "old style" and "analog sequencer", and possibly could imply that pots are the best solution for perfect sequences, I want to warn you that this is just a popular fallacy and nothing else! In fact pots are only useful for sequencers which are controlling the analog gear directly, but for a MIDI sequencer you defenitely want to have features like "total recall" and "jumpless switching" between tracks, layers and patterns.</p>
   <p class="DESC">Therefore the most preferred option for MIDIbox SEQ should be <b>rotary encoders</b>!</p>
   <p class="DESC">There are two reasons why MIDIbox SEQ supports pots: 1) pots were used by the first PIC16F based implementation (MIDIbox SEQ V1) - users who already built this sequencer are able to upgrade to V2 by exchanging the PIC and the crystal in order to benefit from all the new features. 2) users who built the MIDIbox64 hardware are able to upload the MIDIbox SEQ firmware in order to have a lot of additional fun :-)</p>
  </dd>
</dl>

<dl>
  <dt><h2>  setup_*.asm </h2></dt>
  <dd>
   <p class="DESC">Two preconfigured setups are part of the MIDIbox SEQ package: setup_mbseq_vintage.asm (configuration with pots, called MIDIbox SEQ Vintage below) and setup_mbseq_v2.asm (configuration with rotary encoders, called MIDIbox SEQ V2 below). You can copy an existing setup to a new .asm file and change it for your needs if required. Keep in mind that changing the .asm filename also require to adapt the convert.bat script which converts the .hex binary to a .syx file.<br>
   <i>The third setup "main.asm" is similar to setup_mbseq_v2.asm, but different encoders types are specified - this file matches with my own hardware.</i></p>
  </dd>
</dl>

<dl>
  <dt><h2>  How many buttons? </h2></dt>
  <dd>
   <p class="DESC">If you are building a new MIDIbox SEQ it's highly recommended to mount at least the buttons which are used in the original V2 design to ensure best ergonomic handling. This means, that you want to use at least 44 buttons!</p>
   <p class="DESC">But this doesn't mean that you are not able to use MIDIbox SEQ without these buttons. The <a href="midibox_seq/mbseq_remote_functions.pdf">MIDI Remote</a> feature allows you to trigger the remaining functions with a MIDI keyboard. However, the handling isn't so perfect like with dedicated buttons (especially since the LEDs are missing on a master keyboard), but it works!</p>
   <p class="DESC">It's also not required that the buttons are assigned to the same DIN input pins like predefined in the setup files. You are able to change the pinning for your (existing) hardware. But if you want to keep it compatible, then use exactly the same pinning like me.</p>
   <p class="DESC"><a href="midibox_seq/mbseq_din_vintage.pdf">DIN Pinning of setup_mbseq_vintage</a>,<br>
                 <a href="midibox_seq/mbseq_din_v2.pdf">DIN Pinning of setup_mbseq_v2</a></p>
  </dd>
</dl>

<dl>
  <dt><h2>  How many LEDs? </h2></dt>
  <dd>
   <p class="DESC">Some button functions require a LED as some kind of feedback which is not given by the LCD. For example, the selected Track and Layer are normaly not displayed by the LCD, also Solo/Fast/All and especially the played (unmuted) steps.</p>
   <p class="DESC">This means that you want to have at least 30 LEDs. One additional LED can be added as beat indicator. Two others to display the MIDI Rx/Tx activity (I don't use these two LEDs for my own design).</p>
   <p class="DESC">By default the 16 "general purpose" LEDs (which belong to the 16 "general purpose" buttons) display the mute status of the current selected track. If the sequencer is running, they display also the current sequencer position by inverting the appr. step LED. MIDIbox SEQ supports an option to handle 64 LEDs for all 4*16 steps of a pattern (which consists of 4 tracks) for people who think that this might be useful. This option requires just 4 additional DOUT pins which are driving the cathodes of the LED rows (The LED rows are driven time multiplexed like known from the LED rings of MIDIbox64E).</p>
   <p class="DESC"><a href="midibox_seq/mbseq_dout_vintage.pdf">DOUT Pinning of setup_mbseq_vintage</a>,<br>
                 <a href="midibox_seq/mbseq_dout_vintage_ledmatrix.pdf">Vintage design with 4x16 LED matrix</a>,<br>
                 <a href="midibox_seq/mbseq_dout_v2.pdf">DOUT Pinning of setup_mbseq_v2</a>,<br>
                 <a href="midibox_seq/mbseq_dout_v2_ledmatrix.pdf">V2 design with 4x16 LED matrix</a></p>
   <p class="DESC">Note: the LED matrix has to be enabled in the .asm setup you are using!</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Which display size? </h2></dt>
  <dd>
   <p class="DESC">MIDIbox SEQ V1 provided only a 2x16 display, but it turned out that this is not enough for a sequencer, where you want to have an oversight over at least 4 beats. Therefore MIDIbox SEQ V2 supports up to 2x80 characters (two 2x40 displays).</p>
   <p class="DESC">Since especially the LCDs are different on some existing MIDIbox hardwares, MIDIbox SEQ supports following sizes:
  </p><ul class="CL">
    <li> <b>two 2x40 LCD</b> <a href="midibox_seq/mbseq_lcd_two_2x40.gif"><img src="midibox_seq/mbseq_lcd_two_2x40.gif" alt="two 2x40 option" width="482" height="19"></a><br>
         all 16 steps are visible on screen.</li>
    <li> <b>2x40 LCD</b> <img src="midibox_seq/mbseq_lcd_2x40.gif" alt="2x40 option" width="482" height="38"><br>
         only 8 steps are visible on screen (visible beats selected by last changed value).</li>
    <li> <b>2x20 LCD</b> <img src="midibox_seq/mbseq_lcd_2x20.gif" alt="2x20 option" width="242" height="38"><br>
         only 4 steps are visible on screen (visible beat selected by last changed value).</li>
    <li> <b>2x16 LCD</b> <img src="midibox_seq/mbseq_lcd_2x16.gif" alt="2x16 option" width="194" height="38"><br>
         only 4 steps are visible on screen (compressed without spaces, visible beat selected by last changed value).</li>
  </ul>
  <p class="DESC">Menu pages are still layouted for 2x16 characters to simplify the application development. <i>For future releases it is planned to provide extented views for larger displays</i>
  </p><ul class="CL">
    <li> <b>two 2x40 LCD</b> <a href="midibox_seq/mbseq_lcd_menu_two_2x40.gif"><img src="midibox_seq/mbseq_lcd_menu_two_2x40.gif" alt="two 2x40 option" width="482" height="19"></a><br>
         menu pages are aligned to the right side of the first LCD.</li>
    <li> <b>2x40 LCD</b> <img src="midibox_seq/mbseq_lcd_menu_2x40.gif" alt="2x40 option" width="482" height="38"><br>
         menu pages are aligned to the right side of the LCD.</li>
    <li> <b>2x20 LCD</b> <img src="midibox_seq/mbseq_lcd_menu_2x20.gif" alt="2x20 option" width="242" height="38"><br>
         menu pages are centered on screen.</li>
    <li> <b>2x16 LCD</b> <img src="midibox_seq/mbseq_lcd_menu_2x16.gif" alt="2x16 option" width="194" height="38"><br>
         the whole menu page is visible on screen.</li>
  </ul>
   <p class="DESC"><b>Note:</b> If you are planning an upgrade to <a href="midibox_seq.html">MIDIbox SEQ V3</a> later, two 2x40 LCDs are strongly recommended! This firmware won't support other display options anymore!</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Left/Right button or Datawheel? </h2></dt>
  <dd>
   <p class="DESC">For the menu navigation and data entry either Left/Right buttons or a datawheel can be used. The datawheel (rotary encoder with big knob) should be the most preferred solution since it simplifies the selection of parameters with a wide value range (like BPM).</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Banksticks </h2></dt>
  <dd>
   <p class="DESC">
   </p><ul class="CL">
      <li>MIDIbox SEQ stores only a single pattern when no BankStick is connected!</li>
      <li>With a 32k BankStick (24LC256) you are able to store 128 patterns</li>
      <li>An additional BankStick (24LC256) is required to store 16 songs</li>
      <li>Optionally you can use a 64k BankStick (24LC512) to store 128 patterns and 16 songs in a single EEPROM. This is the solution which I'm using for my own MIDIbox.</li>
      <li>Multiple BankSticks for more than 128 patterns and 16 songs are not supported yet, but planned.</li>
      <li>Keep in mind that every song consists of 128 positions, which can be looped up to 16 times. By setting jump points you are able to split a single song into multiple parts!</li>
  </ul></dd>
</dl>

<dl>
  <dt><h2>  Detented or Non-Detented Encoders? </h2></dt>
  <dd>
   <p class="DESC">In difference to suggestions for MIOS based MIDI controllers, for MIDIbox SEQ I strongly suggest <b>detented rotary encoders</b>! Of course, MIOS provides three types, and all are working. But for a sequencer, where you want to select the notes exactly and not "smoothly", detented encoders are really the preferred ones.</p>
   <p class="DESC">For pots I solved this "problem" by reducing the value range of note values from 128 to 32 (the transpose function has to be used to select the octaves). This function could also be used for non-detented encoders, but this is only some kind of workaround and not what you really want for a sequencer.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  CV outputs </h2></dt>
  <dd>
   <p class="DESC">MIDIbox SEQ can control up to 8 analog outputs by connecting an AOUT (<a href="mbhp/mbhp_aout.pdf">mbhp_aout.pdf</a>) module to the core. The interconnections are a little bit different from the schematic, since J10:RC is already allocated by the enable line of the second 2x40 LCD:
   </p><ul class="CL">
      <li>AOUT J1:Vs -> CORE J10:Vs</li>
      <li>AOUT J1:Vd -> CORE J10:Vd</li>
      <li>AOUT J1:CS -> CORE J10:SO</li>
      <li>AOUT J1:DIN -> CORE J14 (different to standard wiring)</li>
      <li>AOUT J1:SC -> CORE J10:MD (was J10:SC before, has been changed in V2.1!)</li>
   </ul>
   <p class="DESC">Tracks can be assigned to the outputs in the MIDI event menu. The AOUT "channels" route the events to following CV outputs:
   </p><ul class="CL">
      <li>Channel 1 routed to CV Out #1 and #2 and sets the gate #1 (for Notes)</li>
      <li>Channel 2 routed to CV Out #3 and #4 and sets the gate #2 (for Notes)</li>
      <li>Channel 3 routed to CV Out #5 and #6 and sets the gate #3 (for Notes)</li>
      <li>Channel 4 routed to CV Out #7 and #8 and sets the gate #4 (for Notes)</li>
      <li>Channel 5 routed to CV Out #1 and #2 and sets the gate #1  (for CCs)</li>
      <li>Channel 6 routed to CV Out #3 and #4 and sets the gate #2  (for CCs)</li>
      <li>Channel 7 routed to CV Out #5 and #6 and sets the gate #3  (for CCs)</li>
      <li>Channel 8 routed to CV Out #7 and #8 and sets the gate #4  (for CCs)</li>
      <li>Channel 9-16 routed to CV Out #1-8 (only the second MIDI byte is sent to the AOUT)</li>
   </ul>
   <p class="DESC">Since the AOUT module provides only two gate outputs, the remaining gates are available at pin RC0 (CORE::J6::RC) and RC1 (CORE::J6::SC) of the PIC</p>
  </dd>
</dl>

# User Manual for MIDIbox SEQ V2

<div><a href="midibox_seq/mbseq_panel_proto_final.gif"><img src="midibox_seq/mbseq_final3.jpg" width="575"></a></div>

<dl>
  <dt><h2>  Buttons </h2></dt>
  <dd>
  <table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
    <tr>
      <td> <span class="BIG">GP #1-16</span></td>
      <td> <span class="NORM">The "general purpose" buttons have various functions depending on following modes:<br>
        <b>In Edit Mode:</b> the GP buttons are used to mute/unmute the steps. The appr. LED will be lit when the step is not muted, and therefore will be played by the sequencer once it passes the position.<br>
        <b>In Mute Mode:</b> the GP buttons are used to mute/unmute the 16 tracks. In difference to edit mode the LED will be lit when a track is muted!<br>
        <b>In Pattern Mode:</b> the GP buttons are used to select a pattern. The 8 buttons at the left side are used to select one of 16 Pattern groups (A-h - press the button twice to select a "lower case" group), the 8 buttons at the right side are used to select the pattern number (1-8).<br>
        <b>In Menu mode:</b> the GP buttons are used to jump directly to a menu page (shortcut)
        <b>In Manual Trigger Mode:</b> the GP buttons are used to trigger the step of all active tracks manually.<br>
        <b>In Step Record Mode:</b> the GP buttons are used to select the step where the record function should start.
      </span></td>
    </tr>
    <tr>
      <td> <span class="BIG">(Track) 1-4</span></td>
      <td> <span class="NORM">Use these buttons to select the track(s) which should be edited.<br>The track buttons behave like "radio buttons" if only one is pressed so that you can quickly change between the tracks views. It's also possible to select multiple tracks by holding one, and pushing the additional track buttons - in this case every parameter change will be done not only on one, but on all selected tracks.<br>
         In pattern and song mode these buttons are used to select the pattern group (1-4).</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">(Layer) A-C</span></td>
      <td> <span class="NORM">Use these buttons to select the layer which should be edited.<br>The layer buttons behave like "radio buttons", in distance to the track buttons multiple layers cannot be selected at once (since this doesn't make sense). <br>
         In song mode these buttons are used to select the song number/song position and loop points.</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">EDIT</span></td>
      <td> <span class="NORM">Changes to the edit menu.</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">MUTE</span></td>
      <td> <span class="NORM">Changes to the mute menu.</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">PATTERN</span></td>
      <td> <span class="NORM">Changes to the pattern menu.</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">SONG</span></td>
      <td> <span class="NORM">Change to the song menu.</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">SOLO</span></td>
      <td> <span class="NORM">If this function is active, only the selected tracks of the current pattern will be played. All other tracks will be muted.<br>
           Note that the behaviour of this button can be changed in the setup file. It behaves like a toggle button by default.</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">FAST</span></td>
      <td> <span class="NORM">Use this button to speed up the encoder and datawheel increments/decrements.<br>
           Note that the behaviour of this button can be changed in the setup file. It behaves like a toggle button by default.</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">ALL</span></td>
      <td> <span class="NORM">If this function active, value changes will be made for all selected tracks, layers and steps. This feature is very powerfull in conjunction with the step mutes, since it allows you to change all selected notes, CC numbers, gatelengths, etc. at the same time.<br>
           Note that the behaviour of this button can be changed in the setup file. In the setup_mbseq_v2 it behaves like a toggle button, in setup_mbseq_vintage it behaves like a push button.</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">F1-F4</span></td>
    <td> <span class="NORM">These are user programmable buttons, the function has to be changed in the source code (seq_buttons.inc).<br>
      Following functions are assigned to the F buttons by default:<br>
      <b>F1:</b> shortcut to the save menu<br>
      <b>F2:</b> shortcut to step record menu<br>
      <b>F3:</b> unmutes all tracks<br>
      <b>F4:</b> mutes all tracks<br>
      It's planned to provide much more alternative functions for these buttons later (e.g. a randomizer, etc...)</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">MENU</span></td>
      <td> <span class="NORM">press this button together with a GP button in order to jump to a menu page directly. The page assignments are documented <a href="midibox_seq/mbseq_din_v2.pdf">here</a>.</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">SELECT</span></td>
      <td> <span class="NORM">in most menus this button is used to select the parameter (cursor position).</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">EXIT</span></td>
      <td> <span class="NORM">use this button to exit the current menu page.</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">LEFT/RIGHT or Datawheel</span></td>
      <td> <span class="NORM">used to increment/decrement the selected parameter.</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">SCRUB</span></td>
      <td> <span class="NORM">if active, the sequencer position can be shifted with the datawheel (smoothly!). <i>Currently only the forward direction is supported!</i><br>
           Note that the behaviour of this button can be changed in the setup file. It behaves like a push button by default.</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">METRONOME</span></td>
      <td> <span class="NORM">if active, the note for a metronome click will be sent on every beat. The note event can be configured in the setup file (C#1 by default), the MIDI channel can be selected in the appr. menu page.<br>
           Note that the behaviour of this button can be changed in the setup file. It behaves like a toggle button by default.</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">STOP</span></td>
      <td> <span class="NORM">stops the sequencer.</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">PAUSE</span></td>
      <td> <span class="NORM">halts the sequencer until pause is pressed again.</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">PLAY</span></td>
      <td> <span class="NORM">resets the pattern/song position and (re)starts the sequencer.</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">REW</span></td>
      <td> <span class="NORM">decrements the song position (in song mode only)<br>If not in song mode, this button can be used to decrement the menu value alternatively to the datawheel</span></td>
    </tr>
    <tr>
      <td> <span class="BIG">FWD</span></td>
      <td> <span class="NORM">increments the song position (in song mode only)<br>If not in song mode, this button can be used to increment the menu value alternatively to the datawheel</span></td>
    </tr>
  </table>
  </dd>
</dl>

<dl>
  <dt><h2>  Menus </h2></dt>
  <dd>
  <p class="DESC">These snapshots are self explaining, no? ;-)<br>
     However, I never found the time to complete the description, and with MIDIbox SEQ V3 they got obsolete...</p>
  <table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu01.gif" width="194" height="38" alt="Display Page"></p><p class="INFO">Display Page</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img class="lcd" src="midibox_seq/cs/menu01_01.gif" width="962" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu01_02.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu01_03.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu02.gif" width="194" height="38" alt="Mute Tracks"></p><p class="INFO">Mute Tracks</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu02_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu03.gif" width="194" height="38" alt="Patterns"></p><p class="INFO">Patterns</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu03_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu04.gif" width="194" height="38" alt="Song"></p><p class="INFO">Song</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu04_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu04_02.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu04_03.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu04_04.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu04_05.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu05.gif" width="194" height="38" alt="Track Events"></p><p class="INFO">Track Events</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu05_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu05_02.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu05_03.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu05_04.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu05_05.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu05_06.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu05_07.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu05_08.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu06.gif" width="194" height="38" alt="Track Mode"></p><p class="INFO">Track Mode</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu06_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu06_02.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu06_03.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu06_04.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu06_05.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu06_06.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu06_07.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu07.gif" width="194" height="38" alt="Direction"></p><p class="INFO">Direction</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu07_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu07_02.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu07_03.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu07_04.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu08.gif" width="194" height="38" alt="Clock Divider"></p><p class="INFO">Clock Divider</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu08_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu08_02.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu09.gif" width="194" height="38" alt="Track Length"></p><p class="INFO">Track Length</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu09_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu09_02.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu10.gif" width="194" height="38" alt="Track Transpose"></p><p class="INFO">Track Transpose</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu10_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu10_02.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu11.gif" width="194" height="38" alt="Track Groove"></p><p class="INFO">Track Groove</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu11_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu11_02.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu11_03.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu12.gif" width="194" height="38" alt="Layer Assignments"></p><p class="INFO">Layer Assignments</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu12_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu13.gif" width="194" height="38" alt="Track Shift"></p><p class="INFO">Track Shift</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu13_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu14.gif" width="194" height="38" alt="Manual Trigger"></p><p class="INFO">Manual Trigger</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu14_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu21.gif" width="194" height="38" alt="Record Steps"></p><p class="INFO">Record Steps</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu21_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu15.gif" width="194" height="38" alt="Morphing"></p><p class="INFO">Morphing</p></td>
    <td>
      <p class="DESC"><img src="midibox_seq/cs/menu15_01b.gif" width="194" height="38" alt="" align="left">This menu allows you to configure the morphing features of MIDIbox SEQ. The screen shows the target pattern (Pt), the morphing position which can be modified directly with the datawheel or with the modulation wheel of an external keyboard, the selected track and the morphing mode.</p>
      <p class="DESC"><img src="midibox_seq/cs/menu15_02.gif" width="194" height="38" alt="" align="left">Smth stands for "Smooth morphing": Layer A, B and C (on Notes: Note number, velocity, gatelength - on CC: CC number, value and gatelength) are faded smoothly from one to another pattern with the data/modulation wheel.</p>
      <p class="DESC"><img src="midibox_seq/cs/menu15_03.gif" width="194" height="38" alt="" align="left">Thrs stands for "Threshold morphing" which has been implemented especially for Note events (Drum patterns):<br> Note and Velocity (Layer A and B) are switched to an alternative track once the morph position (controlled from the menu or with a modulation wheel) passes the so called threshold level of the played step.</p>
      <p class="DESC">The threshold can be set for each step separately in Layer C (normaly used for the gatelength).<br>In other words: the threshold levels of every step are used to determine at which morphing level the sequencer should play the note from another track.</p>
      <p class="DESC">The gatelength itself is fixed in this mode.</p>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu16.gif" width="194" height="38" alt="BPM"></p><p class="INFO">BPM</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu16_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu16_02.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu17.gif" width="194" height="38" alt="Save Pattern"></p><p class="INFO">Save Pattern</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu17_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu17_02.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td><img src="midibox_seq/cs/menu17_03.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu18.gif" width="194" height="38" alt="Metronome"></p><p class="INFO">Metronome</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td><img src="midibox_seq/cs/menu18_01.gif" width="194" height="38" alt=""></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p></p><p class="INFO">MBSEQ Options</p></td>
    <td>
      <table align="LEFT" cellspacing="2" cellpadding="3">
      <tr>   
        <td></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      <tr>   
        <td></td>
        <td><p class="DESC">&nbsp;</p>
      </td></tr>
      </table>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu19.gif" width="194" height="38" alt="MIDI Configuration"></p><p class="INFO">MIDI Configuration</p></td>
    <td>
      <p class="DESC"><img src="midibox_seq/cs/menu19_01.gif" width="194" height="38" alt="" align="left">The MIDI merger allows you to plug the MIDIbox and a keyboard to a computer w/o the need for a second MIDI In interface. Just plug the MIDI Out of your keyboard to the MIDI In of MIDIbox and the MIDI Out of the MIDIbox to the MIDI In of your computer.</p>
      <p class="DESC"><img src="midibox_seq/cs/menu19_02.gif" width="194" height="38" alt="" align="left">If you connect the MIDI In of the MIDIbox with MIDI Out of your computer, you should disable the MIDI merger in order to avoid endless feedback loops.</p>
      <p class="DESC"><img src="midibox_seq/cs/menu19_04.gif" width="194" height="38" alt="" align="left">If multiple MIDIboxes should be cascaded based on the <a href="midibox_link.html">MIDIbox Link</a> concept, all MIDIboxes have to be declared as MIDIbox Link Forwarding Point...</p>
      <p class="DESC"><img src="midibox_seq/cs/menu19_03.gif" width="194" height="38" alt="" align="left">except for the last MIDIbox which has to be declared as MIDIbox Link Endpoint.</p>
      <p class="DESC"><img src="midibox_seq/cs/menu19_05.gif" width="194" height="38" alt="" align="left"><b>Note:</b> In this menu, you are also able to enable the MIDIbox-to-COM option with the SELECT button. Find more informations at the <a href="midibox_to_com.html">MIDIbox-to-COM Interface Page</a>!</p>
    </td>
  </tr>
  <!---------------------------------------------------------------------------->
  <tr>
    <td><p><img class="lcd" src="midibox_seq/cs/menu20.gif" width="194" height="38" alt="Send SysEx"></p><p class="INFO">Send SysEx</p></td>
    <td>
      <p class="DESC"><img src="midibox_seq/cs/menu20_01.gif" width="194" height="38" alt="" align="left">In this submenu the device ID can be selected, and a SysEx dump of the current pattern can be triggered manually with the SELECT button.<br>Note that the device ID won't be saved in the EEPROM memory, it will be derived from the MIOS device ID after power-on.</p>
    </td>
  </tr>
  </table>
  </dd>
</dl>

**NOTE:** This design is expired! In 2009 MIDIbox SEQ V4 has been developed which replaced the old version. See [this page](midibox_seq.html) for more details.

<!-- FOOTER -->
