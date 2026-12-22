<!-- HEADER 3 MIDIbox SID V1 -->

# MIDIbox SID V1

### Created 2002/2003

<div><img src="midibox_sid/midibox_sid_cs2.jpg" width="575" height="502"></div>

**NOTE:** This design is expired! In 2007 MIDIbox SID V2 has been developed which replaced the old version. See [this page](midibox_sid.html) for more details.

Are you tired of virtual synthesizers, samplers and wavetable machines? Are you seeking for the unique sound of the vintage homecomputer days. Did you know that the sound device from one of the most popular computers of the 80's - the C64 - can produce awesome sounds like a modern synth? Did you ever build a low-budget synthesizer by your own? Well, maybe the MIDIbox SID could be interesting for you. :-)

MIDIbox SID allows you to control the SID sound chip over MIDI. This isn't a revolutionary idea, some people realized something similar some years before:
- <a href="https://web.archive.org/web/20070309055445/http://stud1.tuwien.ac.at/~e9426444/index.html" target="_blank">SID Homepage</a> by Andreas Varga with some interesting technical background informations
- <a href="https://hct.ece.ubc.ca/research/sidgroove/indexold.html" target="_blank">SIDgroove</a> a DIY SID synthesizer, Master/Slave design, well documented
- <a href="https://web.archive.org/web/20230129022929/http://www.buchi.de/" target="_blank">Parallel SID (old copy from archive.org)</a> - another DIY SID synthesizer - thanks to Buchi for the warning regarding the Audio Out of the SID!
- <a href="https://web.archive.org/web/20090206141936/https://catchpole.net/sidrack.html" target="_blank">SIDrack (old copy from archive.org)</a> by Christian Catchpole
- <a href="https://www.funet.fi/pub/cbm/schematics/computers/c64/" target="_blank">C64 schematics</a> gives usefull informations for the filter caps and the output amplifier
- <a href="https://web.archive.org/web/20081220141012/https://sidstation.com/" target="_blank">SidStation (old copy from archive.org)</a> - a commercial product with SID inside
- <a href="http://www.hardsid.com/" target="_blank">HardSID</a> - another commercial product with SID inside

MIDIbox SID is a non-commercial & "DIY-only" project. Beside of the common SID functions (three oscillators, triangle/saw/pulse/noise and mixed waveforms, independent envelope generators for the amplitudes, sync & ringmodulation, 12db multistate low/band/highpass/notch filter) it features:
- 2 additional envelopes with optional non-linear curve which can be assigned to Pitch, Pulsewidth and Filters
- 6 additional LFOs with different waveforms which can be assigned to Pitch, Pulsewidth and Filters
- Fine Tuning
- Pitch Bender
- Portamento/Glide function
- Delays
- optional Oscillator Synchronization
- Arpeggiator (a SID \*must\* have an arpeggiator ;-)
- Poly, Mono and Legato Mode
- separate keyboard zones for each voice (key splitting) allows to play voices separately
- Free controller assignments to Modulation Wheel, Velocity and Aftertouch
- wave and CC sequences which allow more percussive sounds (Wavetables)
- the wavetable sequencer can be combined with the arpeggiator in order to realize complex textures
- LFOs, Envelopes, Wavetables, Arpeggios optionally syncable via external MIDI clock
- LFOs can be combined for Sample&Hold effect
- up to 6 CV ins with 8 bit resolution which are forwarded to the LFOs (6th waveform) and can control the OSC frequency, pulsewidth and filter
- up to 8 CV outs with 12 bit resolution - [MBHP_AOUT_LC](mbhp_aout_lc.html) and [MBHP_AOUT](mbhp_aout.html) are supported
- OS independent SysEx editor based on [JSynthLib](jsynthlib.html)
- [BankStick](mbhp_bankstick.html) support (128 sound patches per stick, up to 8 can be connected)
- Bassline (303) Mode
- optional filter CutOff frequency interpolation
- optional "Constant Time Slide"
- can be used as .sid file player (see [MIOS Download](mios_download.html) section)
- optional [minimal control unit](midibox_sid_cs.html) (Step A)
- the possibility to control up to [4 SIDs](midibox_sid_csB.html) (Step B)
- a complete [control surface](midibox_sid_csC.html) (Step C)

Following features are planned:
- see the plans for [MIDIbox SID V2](midibox_sid_v2_wishlist.html)

*Addendum: Due to never-ending questions regarding the advantages of this microcontroller based project, I'm forced to write more explicitely:* The MIDIbox SID has been designed to get sounds out of the SID which cannot be achieved with other solutions. In difference to programs that are running on the C64 like the <a href="https://web.archive.org/web/20110714140409/http://www.df.lth.se/~triad/triad/ftp/MIDI/" target="_blank">Triad MIDIslave (old copy from archive.org)</a>, <a href="https://web.archive.org/web/20120606191050/http://gallium.prg.dtu.dk/anyware/" target="_blank">AnyWare M64 (old copy from archive.org)</a> or the <a href="http://www.prophet64.com/" target="_blank">Prophet64</a>, MIDIbox SID features more software implemented high-resolution modulation sources (LFOs, EGs), independent sound engines for all 3 voices and a low-latency MIDI interface (no note drops...) - these capabilities can only be realized with a CPU that runs much faster than the 6502. In difference to the PC based <a href="http://www.hardsid.com" target="_blank">HardSID</a>, MIDIbox SID features a higher refresh rate (from the HardSID functional description: "up to 500Hz refresh rate - very low latency. No other SID synth can compare to the HardSID Synth" they oversaw that the non-PC solution MIDIbox SID has an update rate of 1220 Hz! ;-). In addition, MIDIbox SID provides real live playing feeling and unique add-ons like the modulation matrix, complex, chord based arpeggiator textures, CV outputs for analog extensions and the subtle control surface of course.
<div><img src="midibox_sid/midibox_sid.jpg" width="575" height="347"></div>

The picture above shows the minimum hardware requirements to get the SID synthesizer running. In this low-cost configuration, the parameters are only accessible via MIDI - a list of available CC's can be found [here](midibox_sid/sid_cc_implementation_chart.txt). How to manage so much settings??? Although it would be possible to change them all with a common MIDI controller, this solution isn't be very usefull (ca. 90 pots and 130 buttons are required - most commercial controllers don't support LCD messages or only provide a LED digit display which makes the controlling even more difficult). So, a MIDI controller is only usefull to change the most important parameters of the oscillators, the filters, the envelopes and the LFOs, other CCs cannot be handled ergonomically.\
With a computer the possibilities are better. I created a nice [control panel](midibox_sid/mbsid_environment_v1_1.gif) for Logic Audio, which gives me access over the complete MIDIbox SID engine :-) - Note that such panels can also be realized with Cubase and Cakewalk Sonar (feel free to publish your creation here!).\
Since V1.2, the MIDIbox SID can also interact with a JSynthLib based editor which runs on every OS which supports java (Windows/Mac OS/Linux/Solaris/...):
<div><a href="midibox_sid/mbsid_editor_preview2.gif"><img src="midibox_sid/mbsid_editor_preview2_pre.gif" width="540" height="323" alt="Since V1.2, the MIDIbox SID can also interact with a JSynthLib based editor which runs on every OS which supports java..."></a></div>

<div><a href="midibox_sid/mbsid_editor_preview2.gif">Click here for full size view</a></div>

However - nothing is better than a physical interface. These additional info pages describe how the MIDIbox SID can be enriched by a lot of LEDs, buttons and rotary encoders: [Step A](midibox_sid_cs.html), [Step B](midibox_sid_csB.html), [Step C](midibox_sid_csC.html).
<dl><dt><h2> MIDIbox SID Demo Samples </h2></dt>
   <dl>
 <p class="INFO">Following samples don't reflect the typical C64 sound (see the links above for raw SID examples), but should demonstrate the possibilites of the MIDIbox SID in conjunction with external Fx gear. All samples were recorded via overdub and enriched with effects under Logic. Drums are supplied by a Yamaha RM1x.<br>The used sound patches can also be found in the download section.</p>
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsid_demo_random_patches.mp3"#dddddd**<br>
    <span class="NORM">The bad sounds first - some random patches which have been created with the mk_sid_random.pl script (4096 premade random patches are part of the preset library). They demonstrate the possibilities of the mighty MIDIbox SID sound engine</span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_sid/Auf_Wiedersehen_Monty_(MIDIbox_SID_Remix).mp3"#dddddd**<br>
    <span class="NORM">The final demo song - a Remix of the famous C64 tune "Auf Wiedersehen Monty" from Rob Hubbard and Ben Daglish. All sounds except for the drums are played with the SID. Internal Effects from Logic Audio have been added</span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsid_moog_demo.mp3"#dddddd**<br>
    <span class="NORM">This is the "Delta Theme" from Rob Hubbard played with an external Moog filter, which is controlled by the AOUT module. See also <a href="https://forum.midibox.org/t/sid-aout-moog-filter-sid-meets-moog/2952" target="_blank">this forum article</a> for more informations and samples. </span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsid_demo2.mp3"#dddddd**<br>
    <span class="NORM">three oscillators, 3 LFOs, 1 envelope generator &amp; dynamically controlled portamento in action - an interesting brass sound! :-)<br>
I was asked how many voices have been overlapped for this sample - well, only <b>one</b> monophonic voice with static LFO settings has been used. I recorded it two times - for the left and for the right audio channel. The portamento is switched on/off by the sequencer - I created this example with my MIDIbox64 sequencer &amp; the MIDIbox SID within 15 minutes after I had the intention to make "something with brass" ;-) </span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsid_demo3.mp3"#dddddd**<br>
    <span class="NORM">three pulse waveforms, slightly detuned &amp; pulse wide modulated - do you know this melody from somewhere? </span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsid_demo4.mp3"#dddddd**<br>
    <span class="NORM">a sync sound with an extreme envelope modulation rate - play it with low volume if you don't want to destroy your loudspeakers! ;-)</span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsid_demo5.mp3"#dddddd**<br>
    <span class="NORM">a ring modulated sound with activated portamento</span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsid_demo6.mp3"#dddddd**<br>
    <span class="NORM">three independent arpeggiator generators which are clocked with extreme frequencies </span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsid_demo8.mp3"#dddddd**<br>
    <span class="NORM">A demonstration of the new wavetable feature which allows to create sequences of waveforms and CC controllers for more percussive sounds. Note that all sounds have been created with the MIDIbox SID. The sounds have been enriched with external effects from Logic Audio, this makes the noise so exciting! :-)</span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsid_demo9_4.mp3"#dddddd**<br>
    <span class="NORM">3 x MIDIbox SID with some external echo delays and chorus effects can sound like a Virus ;-)</span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsid_v1_5_wt_plus_arp.mp3"#dddddd**<br>
    <span class="NORM">This example demonstrates the new possibilities which are provided with firmware V1.5: the arpeggiator can be combined with the wavetable sequencer in order to realize complex polyphonic arpeggiator textures. </span>
  </td></tr>                                                             
  <tr><td colspan="2">
    **MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsid_v1_5_filter.mp3"#dddddd**<br>
    <span class="NORM">This example demonstrates the new filter driver of software engine v1.5 which improves the quality of the 8580 significantly. First you will hear the 6581, thereafter the 8580!</span>
  </td></tr>                                                             
  <tr>
    <td> <a href="howto_sid_bassline.html">LINK</a></td>
    <td> <span class="NORM">Examples for MIDIbox SID in 303 (Bassline) mode
    </span>
    </td>
  </tr>                                                             
  <tr>
    <td> <s>LINK</s></td>
    <td> <span class="NORM">Find the Song 'Lovesong for my SIDs' at this page :-)</span>
    </td>
  </tr>                                                             
  <tr>
    <td> <a href="http://www.monome.de" target="_blank">LINK</a></td>
    <td> <span class="NORM">Two pro tracks made by Julian</span>
    </td>
  </tr>                                                             
  </table></dl>
</dl>

<dl>
   <dt><h2>  Hardware options </h2></dt>
   <dd>
   <p class="INFO">The MIDIbox SID can be extended successively from the minimal configuration to the complete control surface with up to 4 SIDs.</p>
   <dd>
    <table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Minimal requirements</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>PIC16F</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong><a href="mios.html">PIC18F</a></strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><img src="images/bullet.gif" alt=""></td>
      <td class="TABCOLOR2"><img src="images/bullet.gif" alt=""></td>
      <td class="TABCOLOR2">See <a href="midibox_sid/midibox_sid.jpg">this picture</a>.<br>
      Required modules:
      <ul class="CL">
        <li>a <a href="mbhp_core.html">MBHP_CORE</a> module which controls the SID and provides the MIDI interface, plus</li>
        <li>a <a href="mbhp_sid.html">MBHP_SID</a> module which is stuffed with the SID and includes an audio amplifier and the serial bus interface to the core.</li>
        <li>a power supply unit - either AC or DC, ca. 12V for the 8580 or 15V for the 6501, ca. 300 mA. Although normaly 6-9V are recommended for the core module, it can be supplied from the same source like the SID due to the low power consumption (the 7805 doesn't get too hot). See also the <a href="mbhp_sid.html">MBHP_SID</a> page how to re-use the original C64 PSU.</li>
      </ul>
      Costs:
      <ul class="CL">
         <li>all parts for the core and SID module (without the SID itself): ca. 25 EUR + shipping</li>
         <li>one vectorboard: ca. 3 EUR, or premade PCBs (available at <a href="https://www.mikes-elektronikseite.de" target="_blank">www.mikes-elektronikseite.de</a> and <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">https://modularaddict.com/shop-by-brand/midibox-ucapps-de</a>): 12 EUR/US $14 + shipping</li>
         <li>a power supply unit (of C64 PSU not re-used): ca. 6 EUR</li>
      </ul>
      Optional ("nice-to-have") extensions:
      <ul class="CL">
        <li>a <a href="mbhp_burner.html">MBHP_BURNER</a> module which allows you to burn the PIC by yourself (note: the PIC18F452 has only to be burned once with the <a href="mios_bootstrap.html">Bootstraploader</a>, thereafter firmware updates are possible via MIDI - SmashTV offers a burning service at <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">his site</a>)</li>
        <li>one or more <a href="mbhp_bankstick.html">BankSticks</a> to store the sound patches.</li>
        <li>a <a href="mbhp_ltc.html">MBHP_LTC</a> module which provides MIDI In/Out LEDs and a RS232 interface.</li>
        <li>a <a href="mbhp_usb.html">MBHP_USB</a> module which provides a connection to the USB (only recommended for soldering experts!)</li>
        <li>a <a href="mbhp_lcd.html">2x20 LCD</a> to display the current patch name, patch number and MIDI channel.</li>
        <li>a nice case</li>
      </ul>
</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Control Unit (Step A)</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>PIC16F</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong><a href="mios.html">PIC18F</a></strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">no</td>
      <td class="TABCOLOR2"><img src="images/bullet.gif" alt=""></td>
      <td class="TABCOLOR2">See also <a href="midibox_sid_cs.html">this page</a>.<br>
      Additional parts and modules:
      <ul class="CL">
        <li>a 2x20 LCD (or larger)</li>
        <li>a <a href="mbhp_core.html">MBHP_DINX1</a> module - premade PCBs are not available for this small circuit, so you have to build it on a vectorboard. Alternatively you could use a DINX4 module.</li>
        <li>a rotary encoder (datawheel, endless pot)<br>A detented encoder is recommended for precise data entry</li>
        <li>an improved PSU (ca. 500 mA)
        </li><li>6 buttons (or more if larger LCD is used)</li>
      </ul>
      Costs: ca. 20-25 EUR for a backlit 2x20 LCD, 1..2 EUR for the rotary encoder, 1..6 EUR for all buttons (depends on the quality)
      </td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Multi SID solution (Step B)</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>PIC16F</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong><a href="mios.html">PIC18F</a></strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">no</td>
      <td class="TABCOLOR2"><img src="images/bullet.gif" alt=""></td>
      <td class="TABCOLOR2">See also <a href="midibox_sid_csB.html">this page</a>.<br>
      Additional parts and modules:
      <ul class="CL">
        <li>n x core modules</li>
        <li>n x SID modules</li>
        <li>the control unit (see above)</li>
        <li>an improved PSU (ca. 800 mA) - the C64 PSU should be preferred due to the separate +5V output for the core modules
        </li><li>7 additional buttons</li>
        <li>7 LEDs</li>
      </ul>
      </td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Complete Control Surface (Step C)</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>PIC16F</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong><a href="mios.html">PIC18F</a></strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">no</td>
      <td class="TABCOLOR2"><img src="images/bullet.gif" alt=""></td>
      <td class="TABCOLOR2">See also <a href="midibox_sid_csC.html">this page</a>.<br>
      Additional parts and modules:
      <ul class="CL">
        <li>n x core modules</li>
        <li>n x SID modules</li>
        <li>the minimal control unit (see above)</li>
        <li>an improved PSU (ca. 1A) - the C64 PSU should be preferred due to the separate +5V output for the core module(s)
        </li><li>3 <a href="mbhp_din.html">DINX4</a> modules</li>
        <li>2 <a href="mbhp_dout.html">DOUTX4</a> modules</li>
        <li>14 additional rotary encoders (in difference to the datawheel, non-detented encoders are recommended here, but detented will also work fine, for example M-SW-ROT from <a href="https://www.voti.nl/winkel/producten.html#M-SW-ROT" target="_blank">Voti</a> or the Bourns encoders from <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV's Shop</a>)</li>
        <li>32 additional buttons</li>
        <li>99 LEDs</li>
        <li>a nice frontpanel</li>
      </ul>
      Costs: most expensive parts are the rotary encoders (ca. 15 EUR) and especially the frontpanel (selfmade ca. 25 EUR + a lot of time, premade ca. 100..150 EUR!)
      </td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Questions &amp; Answers </h2></dt>
  <dd>
    <p class="DESC">This addendum is now part of the <a href="https://wiki.midibox.org" target="_blank">MIDIbox Wiki</a>. Search for MIDIboxSIDFAQ</p>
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
      <td class="TABCOLOR2">see MIDIbox Hardware Platform. A CORE and a SID module is required</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_sid_cs.html">MBSID CS</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Control Unit</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_sid_csB.html">MBSID CS B</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Control Unit, Step B</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_sid_csC.html">MBSID CS C</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Control Unit, Step C</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_sid_walkthrough_v1.html">Walkthrough</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Walkthrough</td>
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
      <td class="TABCOLOR2"><a href="pic16f_firmwares.html">PIC16F Firmwares</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Firmware for PIC16F877 (expired, don't use it for new MIDIboxes!)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_sid/sid_cc_implementation_chart.txt">sid_cc_implementation_chart.txt</a></td>
      <td class="TABCOLOR2">25k</td>
      <td class="TABCOLOR2">all available sound parameters</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_sid/midibox_sid_sysex_implementation.txt">sysex_implementation.txt</a></td>
      <td class="TABCOLOR2">2k</td>
      <td class="TABCOLOR2">the SysEx format</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_sid_changelog.html">ChangeLog</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">MIDIbox SID ChangeLog</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Preset Patches</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_sid/preset_patches_20060820.zip">preset_patches_20060820.zip</a></td>
      <td class="TABCOLOR2">400k</td>
      <td class="TABCOLOR2">128+55 Preset Patches for MIDIbox SID + 4096 Random Patches + Random Generator. Please read the README.txt for further informations</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.automatic-brain.de/midibox/" target="_blank">www.automatic-brain.de/midibox</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">TL's MIDIbox SID Patch Manager for Windows</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>SysEx Editor</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="jsynthlib.html">JSynthLib</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">JSynthLib based MIDIbox SID editor</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Blogs (a lot of pictures of the creation process!)</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://forum.midibox.org/t/a-fully-diy-mbsid/5679" target="_blank">Forum Article</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Blog by Wisefire</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><s>Forum Article</s></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">German Blog by Dimi</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/forum/index.php?topic=5955.0" target="_blank">Forum Article</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">German Blog by Mesak</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Tutorials</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="howto_sid_wavetables_1.html">#1</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Wavetable Tutorial #1</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="howto_sid_wavetables_2.html">#2</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Wavetable Tutorial #2</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="howto_sid_wavetables_3.html">#3</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Wavetable Tutorial #3</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="howto_sid_bassline.html">#303</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Bassline Tutorial</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Misc.</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://wiki.midibox.org" target="_blank">MIDIbox Wiki</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">A lot of additional informations on MIDIbox, MIOS and MIDIbox SID</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://forum.midibox.org">MIDIbox Forum</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Support at the MIDIbox Forum</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_sid/SIDEnvironment_V1_1.zip">SIDEnvironment_V1_1.zip</a></td>
      <td class="TABCOLOR2">34k</td>
      <td class="TABCOLOR2">a Logic Audio Environment for the MIDIbox SID V1.1 and higher (<a href="midibox_sid/mbsid_environment_v1_1.gif">Snapshot</a>)</td>
    </tr>
  </table></dd>
</dl>

<a name="constructions"></a>
<dl>
  <dt><h2>  Construction examples</h2></dt>
  <p class="INFO"><img src="midibox_sid/mbsid_stereo.jpg" width="575" height="431"><br>Two MIDIbox SID without control surface - the low-cost solution</p>
  <p class="INFO"><img src="midibox_sid/midibox_sid_crazy.jpg" width="575" height="431"><br><b>SID Crazy:</b> A view on Ian Hurlock's floor after he cannibalized some old C64s ;-)</p>
  <p class="INFO"><img src="https://www.midibox.org/midibox_gallery/thomas4.jpg" width="575" height="431"><br>Thomas's MIDIbox SID</p>
  <p class="INFO"><img src="https://www.midibox.org/midibox_gallery/arto1.jpg" width="575" height="431"><br>Arto's MIDIbox SID</p>
  <p class="INFO"><img src="https://www.midibox.org/midibox_gallery/dan_sid1.jpg" width="320" height="240"><br>d2k's MIDIbox SID</p>
  <p class="INFO"><img src="https://www.midibox.org/midibox_gallery/pay_c9.jpg" width="575" height="431"><br>PayC's MIDIbox SID (it's the upper one ;-)</p>
  <p class="INFO"><img src="https://www.midibox.org/midibox_gallery/paul1.jpg" width="575" height="431"><br>Trapstate's MIDIbox SID</p>
  <p class="INFO"><img src="https://www.midibox.org/midibox_gallery/michele1.jpg" width="575" height="316"><br>Majo's MIDIbox SID</p>
  <p class="INFO"><img src="https://www.midibox.org/midibox_gallery/chriss2.jpg" width="575" height="431"><br>Chriss' MIDIbox SID</p>
  <p class="INFO"><img src="https://www.midibox.org/midibox_gallery/matteo9.jpg" width="575" height="375"><br>Matteo's MIDIbox SID</p>
  <p class="INFO"><img src="https://www.midibox.org/midibox_gallery/seppoman2.jpg" width="575" height="204"><br>Seppoman's MIDIbox SID</p>
  <p class="INFO"><img src="https://www.midibox.org/midibox_gallery/steven1.jpg" width="575" height="431"><br>Steven's MIDIbox SID</p>
  <p class="INFO"><img src="https://www.midibox.org/midibox_gallery/jurbo2.jpg" width="575" height="431"><br>Jurbo's MIDIbox SID</p>
  <p class="INFO">more pictures can be found in the <a href="midibox_gallery.html">MIDIbox Gallery</a></p>
</dl>

**NOTE:** This design is expired! In 2007 MIDIbox SID V2 has been developed which replaced the old version. See [this page](midibox_sid.html) for more details.

<!-- FOOTER -->
