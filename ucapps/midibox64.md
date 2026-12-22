<!-- HEADER 3 MIDIbox 64 -->

# MIDIbox 64

### Created 2001-2002

<div><img src="midibox/midibox64_foto.jpg" width="575" style="display:block;width:100%;height:auto"></div>

<a name="features"></a>
<dl>
  <dt><h2>  Features </h2></dt>
  <ul class="CL">
    <li> up to 64 Pots or Faders, dynamic priorities: latency < 1 ms! :-)</li>
    <li> up to 64 Push-Buttons</li>
    <li> up to 64 LEDs</li>
    <li> one internal bank</li>
    <li> +16 external banks with every BankStick</li>
    <li> sends CC/Note/Aftertouch/PitchBender/ProgramChange</li>
    <li> Min and Max values, scaling over the whole pot range </li>
    <li> Meta Events allow you to define SysEx strings and more</li>
    <li> Normal, Snap (Soft-Takeover), Relative and Parallax Mode for pots</li>
    <li> On/Off, On Only, Toggle Mode for buttons </li>
    <li> integrated MIDI Learn Function </li>
    <li> Setups exchangable via SysEx </li>
    <li> Device IDs to address up to 8 boxes in a MIDI chain </li>
    <li> Menu Buttons </li>
    <li> Snapshot Button with Save/Recall function </li>
    <li> Shortcuts for the buttons (SFB) for faster menu handling</li>
    <li> LC-Display, different Display Modes </li>
    <li> dedicated strings for every pot can be saved in the BankStick</li>
    <li> MIDI-Merger </li>
    <li> MIDI event filter for the merger</li>
    <li> Optional RS232 Interface </li>
  </ul>
</dl>

<dl>
  <dt><h2>  Additional features of the <a href="mios.html">MIOS</a> based version: </h2></dt>
  <ul class="CL">
    <li> runs on a PIC18F452 under <a href="mios.html">MIOS</a></li>
    <li> On-Screen editing of MIDI Events</li>
    <li> On-Screen editing of pot lables</li>
    <li> On-Screen editing of banknames</li>
    <li> up to 8 BankSticks can be connected (-> up to 128 banks)</li>
    <li> banks can be copied</li>
    <li> Remote Control via SysEx</li>
    <li> an optional global MIDI channel</li>
    <li> Morphing function which allows to fade smoothly between two pot scenes</li>
    <li> optional 8 CV outputs with <a href="mbhp_aout.html">MBHP_AOUT</a></li>
    <li> optional 64 CV outputs with <a href="mbhp_shx8.html">MBHP_SHX8</a></li>
  </ul>
</dl>

<a name="Hardware"></a>
<dl>
   <dt><h2>  The Hardware </h2></dt>
   <dd>
<p class="DESC">The MIDIbox64 is based on the <a href="mbhp.html">MIDIbox Hardware Platform</a>. Documentation about the required modules can be found there. It is extremely expandable, you can use it as low-cost controller without display or buttons with just 8 or 16 pots (see <a href="mbhp/mbhp_midibox64_lc.gif">here</a>), or you can build a full-featured controller with LCD, 64 pots/faders, 64 buttons, 64 LEDs, a lot of BankSticks for using external banks (see <a href="mbhp/mbhp_midibox64.gif">here</a>)...</p>
<p class="DESC"><b>Important Note:</b> with the new <a href="mios.html">MIOS</a> based implementation it's possible to run the MIDIbox64 firmware on a PIC18F452. Many features which are listed here are only provided by this version, therefore it's highly recommended to use this processor and not the expired PIC16F877 anymore!</p>
   </dd>
</dl>

<a name="Software"></a>
<dl>
   <dt><h2>  The Firmware </h2></dt>
   <dd>
<p class="DESC">The software has been enriched by a lot of features in the last few years. Many ideas were suggested by MIDIbox users from all of the world, who use the box for the differentest tasks.<br>
The PIC16F firmware (which will not be enhanced in the future anymore) is available as .hex file and can be burned into a PIC with a <a href="mbhp_burner.html">special programmer</a>.<br>
The <a href="mios.html">MIOS</a> based PIC18F firmware is available in the <a href="mios_download.html">MIOS Download</a> section as source code and preassembled .syx file. This firmware can be loaded into the MIDIbox via MIDI.
   </p></dd>
</dl>

<a name="Configuration"></a>
<dl>
   <dt><h2>  Configuration </h2></dt>
   <dd>
<p class="DESC">If your MIDIbox is stuffed with a display, most parameters can be configured directly on the box. The integrated MIDI-Learn function helps you to assign MIDI events to the pots and buttons fast &amp; easy. Optionally you can use the <a href="midibox/mk_syx.zip">mk_syx</a> script to convert a .ini textfile to a .syx binary SysEx dump file, which can be uploaded via MIDI. The script has been written in perl and runs under Windows, Macintosh, Be-OS, Linux, ...<br>
<a href="mailto:serge@programmeert.com">Serge</a> developed a Windows GUI which is available under <a href="https://miostools.midibox.org">miostools.midibox.org</a>.<br>Here are some snapshots:<br>
</p><div><img src="howto_tools/vmb64_1.gif" width="577" height="452"></div>
<div><img src="howto_tools/vmb64_2.gif" width="577" height="452"></div>
<div><img src="howto_tools/vmb64_3.gif" width="577" height="452"></div>
<div><img src="howto_tools/vmb64_4.gif" width="577" height="452"></div>
   </dd>
</dl>

<a name="Sequencer Reference"></a>
<dl>
   <dt><h2>  Want more? </h2></dt>
   <dd>
<p class="DESC">At <a href="midibox64seq.html">this page</a> you will find an alternative firmware which converts the MIDIbox64 into a 16-track analogue style sequencer :-)
   </p></dd>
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
      <td class="TABCOLOR2"><a href="midibox/midibox64_sfb_table.txt">midibox64_sfb_table.txt</a></td>
      <td class="TABCOLOR2">5k</td>
      <td class="TABCOLOR2">This table lists all functions which can optionally assigned to the buttons aside from MIDI and Meta Events</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox64_changelog.html">ChangeLog</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">MIDIbox64 ChangeLog</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>.syx File Generator</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/mk_syx.zip">mk_syx.zip</a></td>
      <td class="TABCOLOR2">11k</td>
      <td class="TABCOLOR2">Creates the configuration dump for MIDIbox64<br>Archive includes also some configuration examples!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox64_sysex_implementation.txt">sysex_implementation.txt</a></td>
      <td class="TABCOLOR2">2k</td>
      <td class="TABCOLOR2">Regarding the SysEx format</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Editor &amp; Download Manager</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://miostools.midibox.org" target="_blank">miostools.midibox.org</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">MIDIbox Editor and Download Manager by <a href="mailto:serge@programmeert.com">Serge</a></td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Walkthroughs &amp; Tutorials</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/users/tor_arne/midibox64_walkthrough/index.html" target="_blank">Walkthrough</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2"><a href="mailto:torarne@utepils.com">Tor Arne Vestbø</a> wrote a superb Walkthrouh for the MIDIbox64. You must see it! :-)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://web.archive.org/web/20070708111034/http://monopole.ph.qmw.ac.uk/~thomas/synthdiy/TBbox1.htm" target="_blank">Report (old copy from archive.org)</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2"><a href="mailto:s.thomas@qmul.ac.uk">Steven Thomas</a> wrote a report about his TB3030+MIDIbox64 Sequencer Project. Check this site if you are searching for an extravagand enclosure!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox64_tutorial.html" target="_blank">Tutorial</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">The MIDIbox64 tutorial</td>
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
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox64_controll_surface.dxf" target="_blank">midibox64_controll_surface.dxf</a></td>
      <td class="TABCOLOR2">45k</td>
      <td class="TABCOLOR2">Front panel for MIDIbox64 <span class="fs-smaller"> in AutoCAD format by <a href="mailto:phatpd@hotmail.com">Peter</a></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/users/tor_arne/midibox_cubase_setup.xml.zip" target="_blank">midibox_cubase_setup.xml.zip</a></td>
      <td class="TABCOLOR2">3k</td>
      <td class="TABCOLOR2">Cubase Remote Control Setup for MIDIbox64 by <a href="mailto:torarne@utepils.com">Tor Arne</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/dokuwiki/cubase" target="_blank">MIDIbox Cubase Setup</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Some descriptions about the Cubase setup by <a href="mailto:d_devil_e@hotmail.com">Dimitris</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_logic_environment.zip" target="_blank">midibox_logic_environment.zip</a></td>
      <td class="TABCOLOR2">18k</td>
      <td class="TABCOLOR2">Sample Logic Audio environment for V4 and higher.</td>
    </tr>
  </table></dd>
</dl>

<div><img src="https://www.midibox.org/midibox_gallery/elektromeier1.jpg" width="575" style="display:block;width:100%;height:auto"></div>

<span class="MEDIUM"><b>Think different:</b> the MIDIbox64 of <a href="mailto:elektromeier@swissonline.ch">Patrick</a><br>More exotic MIDIboxes can be found in the <a href="midibox_gallery.html">MIDIbox Gallery</a>.</span>

<!-- FOOTER -->
