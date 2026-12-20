<!-- HEADER 3 MBHP USB GM5 Module -->

# MIDIbox Hardware Platform, USB GM5 Module

<div><img src="mbhp/mbhp_usb_gm5_v1_1.jpg" width="500" height="380"></div>

<dl>
   <dt><h2>  Background Infos </h2></dt>
   <dd>
<ul class="CL">
  <li><a href="https://www.midibox.org/forum/index.php/topic,11387.msg90225.html#msg90225" target="_blank">Forum Article</a></li>
  <li><a href="https://www.midibox.org/dokuwiki/tk_gm5_bulkorder" target="_blank">Wiki Page for GM5 and "Small PCB" order</a></li>
  <li><a href="https://www.midibox.org/dokuwiki/gm5x5x5" target="_blank">Wiki Page for order of fully featured GM5 Expansion Board</a></li>
</ul>
  </dd>
</dl>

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
      <td class="TABCOLOR2"><i>MBHP_USB_GM5_V1_1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_usb_gm5.pdf">mbhp_usb_gm5.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_usb_gm5_v1_2.brd">mbhp_usb_gm5_v1_2.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_usb_gm5_v1_2.gif">mbhp_usb_gm5_v1_2.gif</a></td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_usb_gm5_orderlist.txt">mbhp_usb_gm5_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_usb_gm5_4io_board.pdf">mbhp_usb_gm5_4io_board.pdf</a></td>
      <td class="TABCOLOR2">13k</td>
      <td class="TABCOLOR2">Breakout board for 4 additional MIDI INs and 4 additional MIDI OUTs</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the USB GM5 module:</p>
  <dd><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Name</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>No. of pins</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J1, J2, J3</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">Configuration jumpers. See table in schematic</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J4</td>
      <td class="TABCOLOR2">3</td>
      <td class="TABCOLOR2">MIDI In1 Jack (opto isolated)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J5</td>
      <td class="TABCOLOR2">3</td>
      <td class="TABCOLOR2">MIDI Out1 Jack</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J6</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">Digital MIDI IO pins. Can be used for direct digital connections to J11 (MIDI Link port) of the <a href="mbhp_core.html">MBHP_CORE</a> module. Connect a J6:Ox pin to J11:MI, and J6.Ix to J11:MO. Up to 5 cores can be bidirectionally linked this way. Ground (J11:Vs, don't forget it!) is available at J7.<br>
For audio applications like MIDIbox SID, MIDIbox FM or MIDIbox CV it is recommended to use an optocoupler at MIDI In to avoid a ground loop between USB and audio (-> 50 Hz hum!)<br>
For a full featured 2x5 MIDI Interface, line I2-I5 and O2-O5 can be connected to a breakout board with 4 additional opto isolated MIDI INs and 4 additional MIDI Out Jacks.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J7</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">External power supply port. The "Vs" (GND) pin provides the ground for digital MIDI IO connections to J11 (MIDI Link port) of the <a href="mbhp_core.html">MBHP_CORE</a> module. Cores could be USB powered via J7, but this isn't recommended for audio applications like MIDIbox SID, MIDIbox FM or MIDIbox CV since this will lead to a ground loop between USB and audio (-> 50 Hz hum!). Note also, that a USB host limits the max. current drain to 500 mA.<br>
This port can also be used to power a breakout board for 4 additional MIDI IOs + optocoupler.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Windows Driver </h2></dt>
  <dd>
<p class="DESC">All major platforms (Windows/Linux/MacOS) natively support the USB MIDI protocol, so that the 5 MIDI IO ports of GM5 will be available without additional driver installation. However, the Microsoft driver has some flaws (e.g. no multi client capability, corrupted SysEx transfers when large blocks are transfered, 1 mS latency between each event when they are sent over multiple ports) which can only be solved with a dedicated driver.</p>
<p class="DESC"><a href="https://www.ploytec.de" target="_blank">Ploytec</a> (the makers of the GM5 chip) provide a Windows driver, which overcomes all these limitations. The performance is great, and the best: for GM5 buyers it's free!<br>
<b>Download:</b>
  </p><ul class="CL">
    <li><a href="gm5/midibox.org_gm5_WIN32_1.0.10.zip">midibox.org_gm5_WIN32_1.0.10.zip from 2009-11-27</a> (32bit version)
    </li><li><a href="gm5/midibox.org_gm5_X64_1.0.10.zip">midibox.org_gm5_X64_1.0.10.zip from 2009-11-27</a> (64bit version)
  </li></ul>
<p class="DESC"><b>Hint:</b> it's possible to give each MIDI port it's own name by editing the [Strings] section in the midibox.org_gm5.inf file.<br>
Example:
<tt></tt></p><pre>
WDM.MIDI_1.szPname="MIDIbox SID (1)"
WDM.MIDI_2.szPname="MIDIbox FM (2)"
WDM.MIDI_3.szPname="MIDIbox SEQ (3)"
WDM.MIDI_4.szPname="MIDIbox Stribe (4)"
WDM.MIDI_5.szPname="Keyboard (5)"
</pre>
<p class="INFO">This helps you to organize your MIDI ports, so that they are easier to find:
</p><div><img src="gm5/gm5_multi_port.gif" width="658" height="168"></div>
  </dd>
</dl>

<dl>
  <dt><h2>  FAQ </h2></dt>
  <dd>
    <ul class="CL">
       <li><b>Q:</b> the EEPROM is marked as optional in the schematic, what does this mean?<br>
           <b>A:</b> it means, that you don't need to mount an EEPROM to get the module working. It's only a minor feature which helps to separate the modules in the device list if more than 2 devices are connected to a PC, so that they don't appear under the same name. Instead of midibox.org or ploytec.com you could give it the name of your wife/girlfriend or whoever.<br>
              The EEPROM can only be programmed with a special <a href="https://github.com/midibox/mios8/tree/master/mbhp/mbhp_usb_gm5_eeprom">application</a> running on a <a href="mbhp_core.html">MBHP_CORE</a> module.<br>
              My proposal if you are unsure about this option: don't buy an EEPROM, you don't really need it, even when multiple GM5 modules are connected to your PC!</li>
       <li><b>Q:</b> I want to use two GM5 modules for getting 10 MIDI IO ports, how can I give them individual names?<br>
           <b>A:</b> Break the bridge at J8 of the PCB with a small screwdriver, so that IC2:IO4 is not connected to ground anymore. This selects the ploytec.com VID, so that your operating system can differ between two devices (midibox.org and ploytec.com) and installs an individual .inf file.<br>
           If more ports with individual names are required, you could use different IO number configurations (J1..J3), since this results into different PIDs. Alternativeley you can use an EEPROM to define your own IO port configuration and PID - so long VID is assigned to Ploytec range, the Windows driver will find it.<br>
           Note that without individual names, your OS will numerate the ports so that you are still able to differ between them.</li>
       <li><b>Q:</b> Is a dedicated driver planned for MacOS or Linux?<br>
           <b>A:</b> This isn't required, as the legacy drivers are already working great!</li>
    </ul>
  </dd>
</dl>

<!-- FOOTER -->
