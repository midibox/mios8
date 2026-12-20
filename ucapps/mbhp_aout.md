<!-- HEADER 3 MBHP AOUT Module -->

# MIDIbox Hardware Platform, AOUT Module

<div><img src="mbhp/mbhp_aout_main.jpg" width="600" height="390"></div>

The AOUT module provides 8 control voltage (CV) outputs with 12 bit resolution and 2 gate outputs. It is used by various MIDIbox projects to control analog synthesizers and/or FX gear.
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
      <td class="TABCOLOR2"><i>MBHP_AOUT_V1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_aout.pdf">mbhp_aout.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_aout_v1.brd">mbhp_aout_v1.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_aout_v1.gif">mbhp_aout_v1.gif</a></td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_aout_orderlist.txt">mbhp_aout_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/dokuwiki/doku.php?id=bipolar_12v_psu">bipolar_12v_psu</a></td>
      <td class="TABCOLOR2">Wiki</td>
      <td class="TABCOLOR2">Wiki article about bipolar PSUs (required to get a +/- 12V voltage)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_aout_balanced_cv.pdf">mbhp_aout_balanced_cv.pdf</a></td>
      <td class="TABCOLOR2">2k</td>
      <td class="TABCOLOR2">Balanced output extension, e.g. for a CV range of -5V/+5V</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Pinning </h2></dt>
   <dd>
   <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
<p class="INFO">Following projects support the MBHP_AOUT module - in general the MAX525 has to be connected to J10 of the core module, some applications require a different pinning if J10 is shared with other modules:<br>
   </p><dl>
     <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
     <tr>
       <td class="TABCOLOR1"><span class="fs-small"><strong>Schematic</strong></span></td>
       <td class="TABCOLOR1"><span class="fs-small"><strong>AOUT:J1:CS</strong></span></td>
       <td class="TABCOLOR1"><span class="fs-small"><strong>AOUT:J1:SI</strong></span></td>
       <td class="TABCOLOR1"><span class="fs-small"><strong>AOUT:J1:SC</strong></span></td>
     </tr>
     <tr>
       <td class="TABCOLOR2"><a href="midibox_cv/mbcv_aout_interconnections.pdf">AOUT Example</a></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J10:SO (RC5)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J10:RC (RC4)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J10:MD (RD5)</strong></span></td>
     </tr>
     <tr>
       <td class="TABCOLOR2"><a href="midibox_cv/mbcv_aout_interconnections.pdf">MIDIbox CV</a></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J10:SO (RC5)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J10:RC (RC4)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J10:MD (RD5)</strong></span></td>
     </tr>
     <tr>
       <td class="TABCOLOR2"><a href="midibox_sid/mbsid_aout_interconnections.pdf">MIDIbox SID</a></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J6:SI (RC3)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J6:SC (RC1)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J6:RC (RC0)</strong></span></td>
     </tr>
     <tr>
       <td class="TABCOLOR2"><a href="midibox_fm/mbfm_aout_interconnections.pdf">MIDIbox FM</a></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J6:SI (RC3)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J6:SC (RC1)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J6:RC (RC0)</strong></span></td>
     </tr>
     <tr>
       <td class="TABCOLOR2"><a href="midibox_seq/mbseq_aout_interconnections.pdf">MIDIbox SEQ</a></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J10:SO (RC5)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J14 (RD4)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J10:MD (RD5)</strong></span></td>
     </tr>
     <tr>
       <td class="TABCOLOR2"><a href="midibox/mb64_aout_interconnections.pdf">MIDIbox64 (*)</a></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J10:SO (RC5)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J10:RC (RC4)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J8:SO (RD0)</strong></span></td>
     </tr>
     <tr>
       <td class="TABCOLOR2"><a href="midibox16e.html">MIDIbox64E</a></td>
       <td class="TABCOLOR2" colspan="3"><span class="fs-small">planned</span></td>
     </tr>
     </table><p class="INFO">(*) MIDIbox64 supports also the <a href="mbhp_shx8.html">MBHP_SHX8</a> extension for up to 64 CV outputs.</p></dd>
   </dl>
  </table></dd>
</dd></dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd><table cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="mbhp/mbhp_aout_1.jpg" width="280" height="213" border="0" alt="Start with soldering the 3 bridges which save you from creating a 2-layer board."></td>
      <td class="TABCOLOR2">Start with soldering the 3 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-)</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_aout_2.jpg" width="280" height="210" border="0" alt="Mount the MAX6007B shunt at the backside of the PCB."></td>
      <td class="TABCOLOR2">Mount the MAX6007B shunt at the backside of the PCB. The side with the single leg goes to the single copper square on your PCB. The two legs on the other side of the 6007 connect to the copper trace and the ground plane. Make sure that you heat up the ground plane with a little bit of solder before you put the 6007 in place. The ground plane will absorb an awful lot of heat, and if your 6007 is already there when you are trying to heat it up it will be fried.
</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_aout_3.jpg" width="280" height="219" border="0" alt="Mount all the parts except for the ICs and check the power supply voltages (see schematic)."></td>
      <td class="TABCOLOR2">Mount all the parts except for the ICs and check the power supply voltages (see <a href="mbhp/mbhp_aout.pdf">schematic</a>).<br>Thereafter put the ICs into the socket and measure the voltages again.<br>Connect the PCB to your MIDIbox - the pinning depends on the application, see above. It's a good idea to start with the <a href="midibox_cv_v1.html">MIDIbox CV</a> application in order to test the module before using another application, since the calibration is easier.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Setup and Calibration </h2></dt>
   <dd>
<p class="DESC">Each channel provides a separate gain trimmer which allow you to adjust the output voltage range.</p>
<p class="DESC"><a href="midibox_cv_v1.html">MIDIbox CV V1</a> users: just follow the instructions at the MIDIbox CV V1 page.</p>
<p class="DESC"><a href="midibox_cv_v2.html">MIDIbox CV V2</a> users: just follow the instructions at the MIDIbox CV V2 page.</p>
<p class="DESC"><a href="midibox_sid.html">MIDIbox SID V1</a> users: open the "setup_*.asm" file of the application and set the "ENABLE_AOUT" switch to 1. Thereafter <a href="howto_tools_gpasm.html">rebuild</a> the project and upload the new .hex file to the core. Now you can control channel #1 with the filter knob, and channel #2 with the resonance knob. Channel #3..#5 output the Pulsewidth modulation path, channel #6..8 the pitch modulation path. If you haven't built the control surface, then just send CC#46 (CutOff) and CC#47 (Resonance) to the MIDIbox.<br>The fun begins once the filter output voltage is modulated by the envelopes and LFOs! :-)</p>
<p class="DESC"><a href="midibox_fm.html">MIDIbox FM</a> users: open the "setup_*.asm" file of the application and set the "ENABLE_AOUT" switch to 1. Thereafter <a href="howto_tools_gpasm.html">rebuild</a> the project and upload the new .hex file to the core. AOUT channel #1/#2 is assigned to Instrument #1, Channel #3/#4 to Instrument #2, Channel #5/#6 to Instrument #3, Channel #7/#8 to Instrument #4. LFO/Envelope Assignments and the Offset can be configured in the AOUT menu of the Control Surface.</p>
<p class="DESC"><a href="midibox_sid.html">MIDIbox SID V2</a> users: open the "setup_*.asm" file of the application and set the "ENABLE_AOUT" switch to 1. Thereafter <a href="howto_tools_gpasm.html">rebuild</a> the project and upload the new .hex file to the core. You can control channel #1 with the filter knob, and channel #2 with the resonance knob with F2A option enabled (-> Ensemble Menu). CutOff and Resonance of the right channel SID are available at Channel #3 and #4. With V2A, volume can be handled a similar way (a second MAX525 required for this case). With F2A and V2A option disabled, up to 8 channels (-> 2 x MAX525) can be controlled from the modulation matrix and within the EXT page. All these possibilities are documented in the <a href="midibox_sid_manual.html">MIDIbox SID Users Manual</a>.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Alternative solutions for CV outputs</h2></dt>
  <dd>
    <ul class="CL">
      <li><a href="mbhp_aout_lc.html">MBHP_AOUT_LC module</a></li>
      <li><a href="https://www.midibox.org/dokuwiki/aout_ng">MBHP_AOUT_NG module</a></li>
    </ul>
  </dd>
</dl>

<!-- FOOTER -->
