<!-- HEADER 3 MIDIbox SEQ V3 Hardware Options -->

# MIDIbox SEQ V3

# Hardware Options

<div><a href="midibox_seq/mbseq_v3_interconnections.pdf"><img src="midibox_seq/mbseq_v3_interconnections.gif" width="575" height="600"></a></div>

This page discusses various hardware options which are provided by [MIDIbox SEQ V3](midibox_seq.html). Most of these settings can be adapted in the setup_mbseq_v3.asm if they are not enabled by default. Once you've changed an option, you have to reassemble and upload the code to your MIDIbox like described in the [GPASM](howto_tools_gpasm.html) tutorial

<!-- TOC -->

<dl>
  <dt><h2>  setup_*.asm </h2></dt>
  <dd>
   <p class="DESC">Two preconfigured setups are part of the MIDIbox SEQ package: setup_mbseq_v3.asm (default configuration of MIDIbox SEQ V3) and setup_mbseq_tk.asm (my own configuration). You can copy the setup_mbseq_v3.asm file to a new .asm file and change it for your needs. This private setup can be re-used for firmware updates. New parameters will be notified in the ChangeLog.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Pots or Encoders? </h2></dt>
  <dd>
   <p class="DESC">In distance to previous MIDIbox SEQ versions, MIDIbox SEQ V3 only provides an user interface with 16 rotary encoders (endless knobs) + 1 data wheel (the 17th rotary encoder).</p>
   <p class="DESC">Analog pots are not supported anymore. The reason: pot control might sound like "vintage", "old style" and "analog sequencer", and possibly could imply that pots are the best solution for perfect sequences, but this is just a popular fallacy and nothing else! In fact pots are only useful for sequencers which are controlling the analog gear directly, but for a MIDI sequencer you defenitely want to have features like "total recall" and "jumpless switching" between tracks, layers and patterns.</p>
   <p class="DESC">In addition, the menu pages of MIDIbox SEQ V3 rely on rotary encoders more than before. MIDIbox SEQ has a flat menu hierarchy, and this requires that all values can be changed directly - with the 16 rotary encoders.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Inc/Dec button or Datawheel? </h2></dt>
  <dd>
   <p class="DESC">For the menu navigation and data entry either Inc/Dec buttons and/or a datawheel can be used. The datawheel (rotary encoder with big knob) should be the preferred solution since it simplifies the selection of parameters with a wide value range (like BPM).</p>
   <p class="DESC">If you are planning a new frontpanel, it even could make sense to consider both - datawheel <b>and</b> Inc/Dec buttons, because buttons are sometimes better for finetuning parameters. The Fwd/Rew buttons can be used for the same purpose by default, but only as long as the Song mode is not active.
  </p></dd>
</dl>

<dl>
  <dt><h2>  Detented or Non-Detented Encoders? </h2></dt>
  <dd>
   <p class="DESC">In difference to suggestions for MIOS based MIDI controllers, for MIDIbox SEQ I strongly recomment <b>detented rotary encoders</b>! Of course, MIOS provides three types, and all are working. But for a sequencer, where you want to select the notes exactly and not "smoothly", detented encoders are really the preferred ones.</p>
   <p class="DESC">Note that there are two different types of detented rotary encoders (see also <a href="https://www.midibox.org/dokuwiki/doku.php?id=encoders">this Wiki page</a>). The setup_mbseq_v3.asm file has been preconfigured for "MIOS_ENC_MODE_DETENTED2", which is the most commonly used (encoders provided by Voti/SmashTV). If you notice, that your encoders only work in one direction, please change the type to "MIOS_ENC_MODE_DETENTED" at the bottom of the setup file.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  How many buttons? </h2></dt>
  <dd>
   <p class="DESC">If you are building a new MIDIbox SEQ it's highly recommended to mount at least the buttons which are used in the original V3 design to ensure best ergonomic handling. This means, that you want to use at least 44 buttons!</p>
   <p class="DESC">With MIDIbox SEQ V3, some new button functions have been introduced, which should be considered on new frontpanel layouts. These are:
</p><ul class="CL">
  <li><b>Group Select Button 1/2/3/4</b>: Four buttons which provide a direct access to the four track groups. In combination with the four track buttons, this allows you to change between the 16 tracks quickly.<br>
    With the MBSEQ V2 frontpanel, the track group has to be selected with the F4 button</li>
  <li><b>Trigger Layer A/B/C:</b> Three buttons which provide a direct access to the 3 trigger layers.<br>
      With the MBSEQ V2 frontpanel, the trigger layer has to be selected with the F3 button</li>
  <li><b>Step View:</b> Changes the display view between step 1-16 and 17-32.<br>
      With the MBSEQ V2 frontpanel, the step view has to be selected with the F2 button</li>
</ul>
   <p class="DESC">Note that there is also a <a href="midibox_seq/mbseqv3_remote_functions.pdf">MIDI Remote</a> feature available which allows you to trigger button functions with a MIDI keyboard. However, the handling isn't so perfect like with dedicated buttons (especially since the LEDs are missing on a master keyboard), but it works!</p>
   <p class="DESC">It isn't required that the buttons are assigned to the same DIN input pins like predefined in the setup_mbseq_v3.asm file. You are able to change the pinning for your (existing) hardware. But if you want to keep it compatible, then use exactly the same pinning like me.</p>
   <p class="DESC"><a href="midibox_seq/mbseq_v3_din.pdf">DIN Pinning of setup_mbseq_v3</a></p>
  </dd>
</dl>

<dl>
  <dt><h2>  How many LEDs? </h2></dt>
  <dd>
   <p class="DESC">Some button functions require a LED as some kind of feedback which is not given by the LCD. For example, the selected Track and Layer is not always displayed by the LCD, also Solo/Fast/All and especially the played (unmuted) steps.</p>
   <p class="DESC">This means that you want to have at least 30 LEDs. One additional LED can be added as beat indicator. Two others to display the MIDI Rx/Tx activity (I don't use these two LEDs for my own design).</p>
   <p class="DESC">With MIDIbox SEQ V3, some new LED functions have been introduced, which should be considered on new frontpanel layouts. These are:
</p><ul class="CL">
  <li><b>Group Select LED 1/2/3/4</b>: to display the selected group</li>
  <li><b>Trigger Layer A/B/C:</b> to display the selected trigger layer</li>
  <li><b>Step View:</b> either one LED which shows if step view 17-32 selected, or two LEDs which display if step view 1-16 or 17-32 are selected.</li>
</ul>
   <p class="DESC">Also LEDs for Play/Stop/Pause are available now. These LEDs have been requested, but if you ask me: they are not required...</p>
   <p class="DESC"><a href="midibox_seq/mbseq_v3_dout.pdf">DOUT Pinning of setup_mbseq_v3</a></p>
  </dd>
</dl>

<dl>
  <dt><h2>  Button/LED matrix </h2></dt>
  <dd>
   <p class="DESC">By default the 16 "general purpose" LEDs (which belong to the 16 "general purpose" buttons) display the triggers of the current selected track. If the sequencer is running, they also display the current sequencer position by inverting the appr. step LED.</p>
   <p class="DESC">MIDIbox SEQ supports an option to handle 64 LEDs for all 4*16 steps of a pattern (which consists of 4 tracks). This option requires just 4 additional DOUT pins which are driving the cathodes of the LED rows.</p>
   <p class="DESC">It's even possible to use Duo-Colour LEDs, so that the step pointer gets an individual colour (no inversion of the active step required)</p>
   <p class="DESC">Another hardware option allows to use 64 instead of 16 GP buttons, or, to use the 64 buttons in addition to the 16 GP buttons.</p>
   <p class="DESC">All possible options, and the appr. settings are described in the CHANGELOG.txt, and setup_mbseq_v3.asm file of the release package.</p>
   <p class="DESC"><a href="mbhp/button_duoled_matrix.pdf">Pinning of Button/Duo-LED matrix</a> <i>(Note: circuit needs to be improved for high-current LEDs!)</i></p>
   <p class="DESC">I built such a Button/Duo-LED matrix as some kind of "breakout box" for my MIDIbox SEQ, which sits on top of the sequencer - <a href="https://www.midibox.org/midibox_seq_blm_ext/">pictures</a>. <b>WARNING:</b> there is no premade PCB available - design not recommended for beginners!</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Which display size? </h2></dt>
  <dd>
   <p class="DESC">For MIDIbox SEQ V3, <b>two 2x40 LCDs are required</b>! The menu pages won't be displayed completely on smaller LCDs, a software solution for 2x16 or 2x20 LCDs is not supported (and very hard to realize)!</p>
   <p class="DESC">A single 4x40 LCD as replacement for the two 2x20 LCDs is possible, but keep in mind, that this requires to arrange the GP buttons and rotary encoders at the top and the bottom of the LCD, so that they are aligned with the 8*5 character segments of the display. Without this alignment, menu item values cannot be edited intuitively.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  BPM LED digits </h2></dt>
  <dd>
   <p class="DESC">Optionally MIDIbox SEQ can be stuffed with 3 LED digits which display the current BPM value. Note that this only works in master mode, in slave mode SLA will be displayed instead. LED digits with common anode or cathode are supported. They are driven time multiplexed, and have to be connected to two dedicated shift registers like documented in <a href="midibox_seq/mbseq_v3_bpm_digits.pdf">this schematic</a>.
  </p></dd>
</dl>

<dl>
  <dt><h2>  MBHP_IIC_MIDI modules </h2></dt>
  <dd><p class="DESC">Older PIC18F4620 were affected by the <a href="https://www.midibox.org/dokuwiki/eusart_bug">EUSART bug</a>, so that at least one <a href="mbhp_iic_midi.html">MBHP_IIC_MIDI</a> module was recommended for a stable MIDI output.</p>
<p class="DESC">For newer chip revisions (PIC18F4620 B4 and higher), this workaround is not required anymore. But using MBHP_IIC_MIDI still has advantages!</p>
<p class="DESC">Main advantage of multiple MIDI ports is reduced latency (as MIDI events can be sent in parallel), and relaxed MIDI channel handling (for 4 synths you don't need to take care about the MIDI channel at all)</p>
  <p class="DESC">For the first MBHP_IIC_MIDI module the MIDI OUT and IN port is supported. The MIDI IN is intended as <b>alternative</b> input to connect a MIDI keyboard if the core based MIDI IN is already allocated by a connection to a MIDI clock master device. Incoming data can also be routed to the MIDI OUT and AOUT ports. But: this MIDI input neither supports receiving MIDI clock, nor forwarding SysEx data (this possibility would affect the overall performance of the application).</p>
  <p class="DESC">For the remaining three MBHP_IIC_MIDI modules the MIDI IN port is <b>not</b> supported, accordingly the <a href="mbhp/mbhp_iic_midi_out_only.pdf">"OUT only"</a> version is sufficient.</p>
  <p class="DESC">Following diagram shows the <a href="midibox_seq/mbseq_v3_interconnections.pdf">module interconnections</a>. Note that J2:RI of the first IIC module has to be connected to J6:SI of the core module. This connection is new since MIDIbox SEQ V3.2 - without this connection MIDI IN data won't be transfered to the core!</p>
  <p class="DESC">The modules will be detected by the MIDIbox SEQ application automatically during startup. "Hot plug&amp;play" while the application is running is not supported.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Banksticks </h2></dt>
  <dd>
   <p class="DESC">
   </p><ul class="CL">
      <li>MIDIbox SEQ stores only a single pattern when no BankStick is connected!</li>
      <li>With a 32k BankStick (24LC256) you are able to store 64 patterns</li>
      <li>With a 64k BankStick (24LC512) you are able to store 128 patterns (recommended)</li>
      <li>Up to 6 "Pattern BankSticks" are supported</li>
      <li>An additional BankStick (24LC256 or 24LC512 (recommended)) is required to store 16 (24LC512: 32) songs</li>
      <li>An additional BankStick (24LC256 or 24LC512, only 32k used) is required to store 128 mixer maps</li>
      <li>Each BankStick needs an individual "chip select" address. Microchip EEPROMs are recommended (e.g., ST EEPROMs don't support the chip select function, Atmel EEPROMs only support 4 CS lines)</li>
      <li>The BankStick assignments can be adapted in setup_mbseq_v3.asm, the default setup:</li>
      <ul class="CL">
        <li><b>CS0:</b> 64 Patterns (32k) - should be changed to 64k if possible</li>
        <li><b>CS1:</b> 64 Patterns (32k) - should be changed to 64k if possible</li>
        <li><b>CS2:</b> 16 Songs (32k) - should be changed to 64k if possible</li>
        <li><b>CS2:</b> Mixer Map (32k)</li>
        <li><b>CS4:</b> 64 Patterns (32k) - should be changed to 64k if possible</li>
        <li><b>CS5:</b> 64 Patterns (32k) - should be changed to 64k if possible</li>
        <li><b>CS6:</b> 64 Patterns (32k) - should be changed to 64k if possible</li>
        <li><b>CS7:</b> 64 Patterns (32k) - should be changed to 64k if possible</li>
      </ul>
    <li>As you can see, 32k BankSticks are preconfigured. This is to avoid data incoherency for the case than somebody uses the prebuilt .hex file on a MIDIbox which is stuffed with 32k EEPROMs. If your MIDIbox is stuffed with 64k EEPROMs, please adapt the setup_mbseq_v3.asm file, so that you are able to use the full memory range. After this change, the EEPROMs can be formatted again in the "Format" menu page (see <a href="midibox_seq_manual.html">User Manual</a>).</li>
   </ul>
  </dd>
</dl>

<dl>
  <dt><h2>  CV outputs </h2></dt>
  <dd>
   <p class="DESC">MIDIbox SEQ V4 can control up to 8 analog outputs by connecting an <a href="mbhp_aout.html">MBHP_AOUT</a> or <a href="https://www.midibox.org/dokuwiki/aout_ng">MBHP_AOUT_NG</a> module, or up to 4 <a href="mbhp_aout_lc.html">MBHP_AOUT_LC</a> modules to the core.</p>
   <p class="DESC">Up to 8 digital triggers (gates) are available at J5 of the core module. They have to be enabled in the setup_mbseq_v3.asm file (this is to avoid a short circuit for the case that somebody uploads the .hex file on a MIDIbox where pots are connected to J5)</p>
   <p class="DESC">For those who cannot get enough, 48 additional drum triggers are available in the DOUT chain. They can be controlled with individual key numbers and trigger a pulse of 1 mS. The used DOUT shift registers have to be defined in the setup_mbseq_v3.asm file (DEFAULT_ENABLE_DOUT_GATE_*)</p>
   <p class="DESC">Tracks can be assigned to the outputs in the MIDI event menu. It's also possible to route incoming MIDI events to the AOUT/gate triggers in addition (this replaces a CV interface completely). The AOUT channel and trigger routing is described in the <a href="midibox_seq_manual.html">User Manual</a>.</p>
   <p class="DESC"><a href="midibox_seq/mbseq_aout_interconnections.pdf">AOUT interconnections</a>, <a href="midibox_seq/mbseq_aout_lc_interconnections.pdf">AOUT_LC interconnections</a></p>
  </dd>
</dl>

<dl>
   <dt><h2>  Hardware costs </h2></dt>
   <dd>
   <p class="INFO">Here a list of a common "MIDIbox SEQ V3" setup - you can reduce the costs by choosing cheaper buttons, a cheaper case/panel and by organizing collective orders in the <a href="https://forum.midibox.org" target="_blank">MIDIbox Forum</a>!</p>
   <p class="INFO">Note that premade PCBs can be purchased at <a href="https://www.mikes-elektronikseite.de" target="_blank">www.mikes-elektronikseite.de</a> or <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">https://modularaddict.com/shop-by-brand/midibox-ucapps-de (SmashTV)</a>. They also purchase complete kits for the modules and some of the other parts (like rotary encoders).</p>
   <p class="INFO">Prices and ordering numbers are from <a href="https://www.reichelt.de" target="_blank">Reichelt</a> if not specified. A list of alternative electronic shops outside germany can be found in the <a href="https://www.midibox.org/dokuwiki/doku.php?id=where_to_order_components">Wiki</a></p>
   <dd><table width="550" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Part</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Price</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_core.html">1 MBHP_CORE</a><br>module</td>
      <td class="TABCOLOR2">the brain of MIDIbox SEQ<br><b>It must be stuffed with a PIC18F4620 !!!</b></td>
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
      <td class="TABCOLOR2"><a href="mbhp_iic_midi.html">IIC_MIDI</a><br>module</td>
      <td class="TABCOLOR2">Optional: 1..4 MBHP_IIC_MIDI modules for additional MIDI Out ports<br>Note that the <a href="mbhp/mbhp_iic_midi_out_only.pdf">"OUT only"</a> version is sufficient - this reduces the part costs!</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_iic_midi_orderlist.txt">Parts: ca. n x 5 EUR</a><br>
                          PCB: ca. n x 5 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">LCDs</td>
      <td class="TABCOLOR2">two 2x40 Displaytech "LCD 402A LED"<br><i>Hot tip: such displays are mostly available at <a href="https://www.ebay.com" target="_blank">EBay</a> for less than 10 EUR!</i></td>
      <td class="TABCOLOR2">ca. 50 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">BankSticks</td>
      <td class="TABCOLOR2">at least 3 x 24LC512-I/P for Patterns/Song/Mixer Map, Part #4915665 from <a href="https://www.farnell.com" target="_blank">Farnell</a>, Part #579-24LC512-I/P from <a href="https://www.mouser.com" target="_blank">Mouser</a></td>
      <td class="TABCOLOR2">ca. 9 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">44 buttons</td>
      <td class="TABCOLOR2">for example "DT 6 <i>colour</i>" (<i>colour</i> = BL, GN, GR, RT, SW) - optionally you can add 8 buttons for the new MIDIbox SEQ V3 specific functions, see above</td>
      <td class="TABCOLOR2">ca. 19 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">32 LEDs</td>
      <td class="TABCOLOR2">for example "LED 3mm St <i>colour</i>" - optionally you can add 9 LEDs for the new MIDIbox SEQ V3 specific functions, see above</td>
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
      <td class="TABCOLOR2">Wall adapter (Power supply) 9V / 500 mA "MW 17-GS/6". Note: Higher current (1A, 1.5A) may be required depending on your LCD and LED choice.</td>
      <td class="TABCOLOR2">ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">Case</td>
      <td class="TABCOLOR2">19" 3U rack #460 019 from <a href="https://www.pollin.de" target="_blank">Pollin</a></td>
      <td class="TABCOLOR2">ca. 33 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">Panel</td>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_v3.fpd">mbseq_v3.fpd</a> from <a href="http://www.schaeffer-apparatebau.de" target="_blank">Schaeffer Apparatebau</a><br>Please edit this .fpd file so that the dimensions match with your components!</td>
      <td class="TABCOLOR2">ca. 105 EUR</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<!-- FOOTER -->
