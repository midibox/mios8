<!-- HEADER 3 MBHP AOUT LC Module -->

# MIDIbox Hardware Platform, AOUT LC Module

<div><img src="mbhp/mbhp_aout_lc.jpg" width="378" height="251"></div>

The idea behind the MBHP_AOUT_LC module was to realize control outputs with parts that are easy to get in most countries. I started with this project after a discussion with Karl Dalen about the difficulity to find DIY friendly DACs with a serial interface. He proposed [these circuits](https://www.midibox.org/users/kd/KDdac.pdf), and I selected the discrete solution because of the simplicity. Some people requested to bring a ready made PCB into the MIDIbox Hardware Platform, so here it is!

In difference to the [MBHP_AOUT](mbhp_aout.html) or <a href="">MBHP_AOUT_NG</a> module, this project doesn't require a special (expensive and hard to get) DAC IC, instead resistors are formed to a discrete R-2R ladder network. Building such a circuit means a lot of soldering effort, but as the MBHP is indented as a Do-It-Yourself platform, and not as a commercial product, this argument is very weak. However, the resistor ladder could be replaced by a DAC with parallel interface (see Karl's [schematics](https://www.midibox.org/users/kd/KDdac.pdf)), this would still have the advantage, that the DACs are accessible via a serial chain (-> low number of uC pins are allocated), and that the software driver doesn't need to be adapted for a proprietary interface.

Regarding the quality of the "discrete DAC" outputs it should be mentioned, that it directly depends on the chosen resistors. The tolerance should be 1% or lower (Metalfilm) and stable over the typical temperature range. The results can be dramatically improved by selecting the best matching resistors: just buy a set of 100 pieces (e.g. at <a href="https://www.conrad.com" target="_blank">Conrad</a>: a set of 100 \* 10k metalfilm resistors for 1.33 EUR, part number #408280), measure the resistance and take the ones with the best matching values for the ladder circuit.

Another typical problem of cheap DACs (not only of this circuit, but also for cheap integrated DACs) is, that there is some "zipper noise" each time a new voltage is selected. The intensity of this noise depends on the bits which are toggled when a new voltage is selected - the leftmost bits (most signifigant bits) will produce the highest zipper noise. Even I can see this noise on my scope, I haven't noticed an audible effect with a discrete Moog- and CEM3378 filter, yet. Also CV controlled Korg MS-20 oscillators are working well with it. However, this is an explicit warning for those who expect perfect results! The zipper noise can be completely eliminated by adding a S&H circuit behind the DAC. By using the [NJU7304](mbhp_shx8.html) this would also increase the number of available channels - on the other hand this solution requires once again a special IC or a lot of additional discrete ciruitry - it's a disaster! :-/

For those who don't feel disappointed yet, here two audio examples which demonstrate which results can be expected when the AOUT_LC module is connected between a MIDIbox SID and a CEM3378 filter: <a href="https://forum.midibox.org/t/cem3378-filter-first-impressions/5204" target="_blank">Forum Posting #1</a>, <a href="https://forum.midibox.org/t/cem3378-schematic/8890" target="_blank">Forum Posting #2</a>.
<dl>
   <dt><h2>  Download </h2></dt>
   <dd>
   <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="4" class="TABCOLOR1">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Module</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Schematic</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Layout Data</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Quick-view</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_AOUT_LC_V1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_aout_lc.pdf">mbhp_aout_lc.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_aout_lc_v1.brd">mbhp_aout_lc_v1.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_aout_lc_v1.gif">mbhp_aout_lc_v1.gif</a></td>
    </tr>
  </table></dd>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="4" class="TABCOLOR1"><span class="fs-medium">Additional informations</span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>File</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Size</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_aout_lc_orderlist.txt">mbhp_aout_lc_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/dokuwiki/doku.php?id=bipolar_12v_psu">bipolar_12v_psu</a></td>
      <td class="TABCOLOR2">Wiki</td>
      <td class="TABCOLOR2">Wiki article about bipolar PSUs (required to get a +/- 12V voltage)</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Resolution </h2></dt>
   <dd>
<p class="DESC">In order to increase the flexibility, the MBHP_AOUT_LC PCB provides two different resolution options. The first channel can either be controlled with 12bit or 8bit resolution, the second channel with 4bit or 8bit resolution:</p>
<p></p><div><img src="mbhp/mbhp_aout_lc_res_options.gif" width="548" height="100"></div>
<p class="DESC">The 12/4 bit option is used by <a href="midibox_sid.html">MIDIbox SID</a> (the filter is controlled with 12bit, the resonance with 4bit only).<br>
In the <a href="midibox_cv_v1.html">MIDIbox CV V1</a> firmware the resolution option is selectable. 8/8bit is enough if the module should control V/Oct CV inputs via Note or CC events. 12/4bit should be selected if channel #1 is connected to a Hz/V input, or if high-resolution events (NRPNs, PitchWheel) are desired.</p>
  </dd>
</dl>

<dl>
   <dt><h2>  Pinning </h2></dt>
   <dd>
   <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
<p class="INFO">Following projects support the MBHP_AOUT_LC module - note that the pinning to the Core module is different:<br>
   </p><dl>
     <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
     <tr>
       <td class="TABCOLOR1"><span class="fs-small"><strong>Schematic</strong></span></td>
       <td class="TABCOLOR1"><span class="fs-small"><strong>AOUT_LC:J1:SO</strong></span></td>
       <td class="TABCOLOR1"><span class="fs-small"><strong>AOUT_LC:J1:SC</strong></span></td>
       <td class="TABCOLOR1"><span class="fs-small"><strong>AOUT_LC:J1:RC</strong></span></td>
     </tr>
     <tr>
       <td class="TABCOLOR2"><a href="midibox_cv/mbcv_aout_lc_interconnections.pdf">MIDIbox CV</a></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J10:RC (RC4)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J10:MD (RD5)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J10:SO (RC5)</strong></span></td>
     </tr>
     <tr>
       <td class="TABCOLOR2">MIDIbox FM</td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J6:SC (RC1)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J6:RC (RC0)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J6:SI (RC3)</strong></span></td>
     </tr>
     <tr>
       <td class="TABCOLOR2"><a href="midibox_sid/mbsid_aout_lc_interconnections.pdf">MIDIbox SID (*)</a></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J6:SC (RC1)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J6:RC (RC0)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J6:SI (RC3)</strong></span></td>
     </tr>
     </table><p class="INFO">(*) MIDIbox SID V1.7303 and higher!</p></dd>
   </dl>
  </table></dd>
</dd></dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd><table cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="mbhp/mbhp_aout_lc_1.jpg" width="280" height="182" border="0" alt="Start with soldering the 7 bridges which save you from creating a 2-layer board."></td>
      <td class="TABCOLOR2">Start with soldering the 7 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-)</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_aout_lc_2.jpg" width="280" height="172" border="0" alt="Mount all parts except for the ICs and check the power supply voltages (see schematic)"></td>
      <td class="TABCOLOR2">Mount all parts except for the ICs and check the power supply voltages (see <a href="mbhp/mbhp_aout_lc.pdf">schematic</a>)</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_aout_lc_3.jpg" width="280" height="185" border="0" alt="Add the wire between pin #9 of IC2 and J2 at the bottom."></td>
      <td class="TABCOLOR2">Add the wire between pin #9 of IC2 and J2 at the bottom. Note that this wire is only required if the module should be chained with other MBHP_AOUT_LC modules.)</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_aout_lc_4.jpg" width="280" height="192" border="0" alt="Mount the jumpers and the additional wire at J3 in order to select the resolution."></td>
      <td class="TABCOLOR2">Mount the jumpers and the additional wire at J3 in order to select the resolution.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_aout_lc_5.jpg" width="280" height="180" border="0" alt="Stuff the ICs and check the power again."></td>
      <td class="TABCOLOR2">Stuff the ICs and check the power again. Now you can connect the module to your MIDIbox - the pinning depends on the application, see above.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Setup and Calibration </h2></dt>
   <dd>
<p class="DESC">Each channel provides a separate gain and offset trimmer which allow you to adjust the output voltage range.</p>
<p class="DESC"><a href="midibox_cv_v1.html">MIDIbox CV V1</a> users: just follow the instructions at the MIDIbox CV V1 page.</p>
<p class="DESC"><a href="midibox_cv_v2.html">MIDIbox CV V2</a> users: just follow the instructions at the MIDIbox CV V2 page.</p>
<p class="DESC"><a href="midibox_sid.html">MIDIbox SID V1</a> users: open the "setup_*.asm" file of the application and set the "ENABLE_AOUT" switch to 2. Thereafter <a href="howto_tools_gpasm.html">rebuild</a> the project and upload the new .hex file to the core. Now you can control channel #1 with the filter knob, and channel #2 with the resonance knob. If you haven't built the control surface, then just send CC#46 (CutOff) and CC#47 (Resonance) to the MIDIbox.<br>The fun begins once the filter output voltage is modulated by the envelopes and LFOs! :-)</p>
<p class="DESC"><a href="midibox_fm.html">MIDIbox FM</a> users: open the "setup_*.asm" file of the application and set the "ENABLE_AOUT" switch to 2. Thereafter <a href="howto_tools_gpasm.html">rebuild</a> the project and upload the new .hex file to the core. AOUT channel #1/#2 is assigned to Instrument #1, Channel #3/#4 to Instrument #2, Channel #5/#6 to Instrument #3, Channel #7/#8 to Instrument #4. LFO/Envelope Assignments and the Offset can be configured in the AOUT menu of the Control Surface.</p>
<p class="DESC"><a href="midibox_sid.html">MIDIbox SID V2</a> users: open the "setup_*.asm" file of the application and set the "ENABLE_AOUT" switch to 2. Thereafter <a href="howto_tools_gpasm.html">rebuild</a> the project and upload the new .hex file to the core. You can control channel #1 with the filter knob, and channel #2 with the resonance knob with F2A option enabled (-> Ensemble Menu). With two chained MBHP_AOUT_LC modules, you can control CutOff and Resonance of the right channel SID the same way. With V2A, volume can be handled a similar way (4 chained AOUT_LC modules required for this case). With F2A and V2A option disabled, up to 8 channels can be controlled from the modulation matrix and within the EXT page. All these possibilities are documented in the <a href="midibox_sid_manual.html">MIDIbox SID Users Manual</a>.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Alternative solutions for CV outputs</h2></dt>
  <dd>
    <ul class="CL">
      <li><a href="mbhp_aout.html">MBHP_AOUT_LC module</a></li>
      <li><a href="https://www.midibox.org/dokuwiki/aout_ng">MBHP_AOUT_NG module</a></li>
    </ul>
  </dd>
</dl>

<!-- FOOTER -->
