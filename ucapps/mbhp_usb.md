<!-- HEADER 3 MBHP USB Module -->

# MIDIbox Hardware Platform, USB Module

<div><img src="mbhp/mbhp_usb.jpg" width="512" height="384"></div>

Note that meanwhile a better solution has been found: [MBHP_USB_GM5](mbhp_usb_gm5.html)

**This module is [expired](mbhp_expired.html) as USB is natively supported by the [MBHP_CORE_LPC17](mbhp_core_lpc17.html) module!**

The USB module provides 2 MIDI In and 2 MIDI Out ports which are linked to the computer via USB. The driver is based on the official [Device Class Definition](https://www.usb.org/sites/default/files/midi10.pdf) from <a href="https://www.usb.org" target="_blank">www.usb.org</a> and plays together with every operating system which supports this class: WinME, Win2k, WinXP, Mac OS X, Linux, <a href="http://www.pegasosppc.com/" target="_blank">Pegasos</a>, MorphOS and OS4.\
<i>Note: the MIDI-USB device class is **not** supported by Win95, Win98, Win98SE, OS/2 or Mac OS9!</i>

The module has currently only be tested with WinME, WinXP and Linux (v2.4.21), I cannot guarantee that it also works with other operating systems, although they support the same driver class. During the development I noticed some anomalies where the Microsoft driver doesn't comply to the specification or just crashes either the firmware or the complete OS (e.g., if the example descriptors from the Spec are used 1:1, WinME crashes immediately ;-). In the meantime I was able to find workarounds so that the current implementation runs without crashes. But there are still three imperfections which should be considered before starting with this module:
- The Microsoft driver isn't multiclient capable. This means, that only one program can allocate a MIDI port at the same time.
- The Microsoft driver isn't able to send one SysEx string which is distributed over multiple buffers without errors. The complete SysEx string has to be sent from a single buffer (this affects the MIOS download, in the [MIDI-Ox port config menu](mios/bootstrap_sysex1.gif), you have to increase the Low level Output buffer size from 256 to 2048).
- The Microsoft driver doesn't allow the USB module to change the device name. In the german distribution of Windows the ports are just called ["Audiogeraet" (Audio Device)](mbhp/mbhp_usb_proto1_3.gif). Use "regedit" and search for this name and change it to "MBHP_USB"

However, apart from these problems the module is running fine (under WinME and Linux...). If you build this module please don't forget to report me your experiences!

But there are also good news:
- The Linux driver is multiclient capable and has no problems with longer SysEx strings

...just for the records ;-)

The USB firmware is written in C, open source and licensed for non-commercial use only. The source code is released for people who want to improve the driver or just take it as first step into the world of USB. The code has been developed with the free available EZ-USB toolchain which can be downloaded from the <a href="https://www.cypress.com/" target="_blank">Cypress</a> website (Design Resources->Developer Kits->Universal Serial Bus->Full Speed Peripherals->AN2131-DK001 EZ-USB Development Kit->EZ-USB Development Tools V2.61.700 - 62 MB!).\
Note that these tools are not required to get the MBHP USB module running, the control panel which allows to upload the firmware comes with the mbhp_usb_v1_2.zip package!

The heart of the module is the AN2131SC from [Cypress](https://www.cypress.com), a 8051 derivative with integrated USB peripheral. The advantage of this chip is the availability for hobbyists ([Reichelt](https://www.reichelt.de): 10.50 EUR, [DigiKey](https://www.digikey.com/): US $10.50), the embedded 8k SRAM which saves you from attaching an external memory, the IIC bootloader which loads the firmware from a EEPROM (24LC64) into the SRAM during power-on, and of course the free EZ-USB development kit.

Disadvantage of this chip: it's only available in a SMD package! This means that you need:
- some soldering skills (beware of soldering this module when you just started with electronics)
- a good soldering iron or station with a small tip! Best with temperature regulation (soldering temperature should be about 310° Celsius/590 Fahrenheit).
- a desoldering pump for the case that you unintentionally soldered two neighboured pins

These requirements make the USB module **not** to a cheap replacement to a commercial MIDI Interface, although the electronic parts don't cost more than 20 Euro! It's only an alternative for real electronic enthusiasts or for people who finished every MBHP module successfully and looking for a new kick! ;-)\
If you are searching for a cheap alternative, buy a <a href="https://www.m-audio.com" target="_blank">M-Audio MIDIsport 2x2</a> for about 90 EUR, search for a similar device at <a href="https://www.ebay.de" target="_blank">EBay</a> or buy some second-hand soundcards with MIDI interface.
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
      <td class="TABCOLOR2"><i>MBHP_USB_V1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_usb.pdf">mbhp_usb.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_usb_v1b.brd">mbhp_usb_v1b.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_usb_v1b.gif">mbhp_usb_v1b.gif</a></td>
    </tr>
    <tr>
      <td colspan="4" class="TABCOLOR2"><b>Note:</b> the difference between mbhp_usb_v1 and mbhp_usb_v1b: we forgot to enter the "ratsnest" command before saving the file, therefore the ground plane wasn't visible as well as the connection between pin 3 and 4 of IC2. If you've created your own PCB, check that these pins are connected to ground. If you've ordered a premade PCB from Mike, you will notice that this connection is already there.</td></tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_USB mini</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_usb_mini.pdf">mbhp_usb_mini.pdf</a></td>
      <td class="TABCOLOR2">---</td>
      <td class="TABCOLOR2">---</td>
    </tr>
  </table></dd>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="4" class="TABCOLOR1"><span class="fs-medium">Firmware</span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>File</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Size</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_usb_v1_2.zip">mbhp_usb_v1_2.zip</a></td>
      <td class="TABCOLOR2">453k</td>
      <td class="TABCOLOR2">This package contains the precompiled firmware, the source code and the EZ-USB control panel. Note that the EEPROM can only be burned under Windows with the EZ-USB application.<br>New: v1_2 contains a .syx file which can be downloaded via a MIOS core. A description about the various files has been added. Difference between v1_1 and v1_2: each port is buffered with 128 bytes now!</td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_usb_orderlist.txt">mbhp_usb_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_usb_connections_case1.pdf">mbhp_usb_connections_case1.pdf</a></td>
      <td class="TABCOLOR2">5k</td>
      <td class="TABCOLOR2">How to connect 1 core module and one MIDI keyboard</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_usb_connections_case2.pdf">mbhp_usb_connections_case2.pdf</a></td>
      <td class="TABCOLOR2">5k</td>
      <td class="TABCOLOR2">How to connect 2 core modules</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_usb_connections_case3.pdf">mbhp_usb_connections_case3.pdf</a></td>
      <td class="TABCOLOR2">5k</td>
      <td class="TABCOLOR2">How to use the module standalone</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_usb_connections_case4.pdf">mbhp_usb_connections_case4.pdf</a></td>
      <td class="TABCOLOR2">5k</td>
      <td class="TABCOLOR2">How to power a core module via USB</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the USB module:</p>
  <dd><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Name</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>No. of pins</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J1</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">External power supply port. Can either be used to power the USB module from external if the Vout of your computer or especially laptop is not "strong" enough (in this case the Power Supply Jumper near by the USB port should be opened!) or this port can be used to power a core module (in this case the Power Supply Jumper near by the USB port should be closed!)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J2</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">Connection to a Power-LED. Recommented for debugging!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J3</td>
      <td class="TABCOLOR2">4</td>
      <td class="TABCOLOR2">IIC port for future extensions (e.g an Audio Device)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J4</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">MIDI-In indicator LED for port #1</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J5</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">MIDI-Out indicator LED for port #1</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J6</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">MIDI-In indicator LED for port #2</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J7</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">MIDI-Out indicator LED for port #2</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J8</td>
      <td class="TABCOLOR2">4</td>
      <td class="TABCOLOR2">Direct link to J11 of a core module, port #1. Note: the Vd pin (+5V) should not be connected to avoid power problems. If you would like to supply the core module, use J1 instead.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J9</td>
      <td class="TABCOLOR2">4</td>
      <td class="TABCOLOR2">Direct link to J11 of a core module, port #2</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Used Components </h2></dt>
   <dd>
<p class="DESC">Here a list of the used components. A complete orderlist for <a href="https://www.reichelt.de" target="_blank">Reichelt</a> can be found <a href="mbhp/mbhp_usb_orderlist.txt">here</a>, Mouser partlist for the US: see <a href="http://mbhp.coinoptech.com" target="_blank">SmashTV's Website</a>, if you have a orderlist for a distributor on your country, feel free publish it on this page!</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
<p class="DESC">Here are some photos made with the first protype. Note that the final layout "mbhp_usb_v1" looks different. Comments will be added as soon as I've soldered the PCB from Mike.</p>
  <dd><table cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="mbhp/mbhp_usb_1.jpg" width="512" height="384" border="0" alt=""></td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_usb_2.jpg" width="512" height="384" border="0" alt=""></td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_usb_3.jpg" width="512" height="384" border="0" alt=""></td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_usb_4.jpg" width="512" height="384" border="0" alt=""></td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_usb_5.jpg" width="512" height="384" border="0" alt=""></td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_usb_6.jpg" width="512" height="384" border="0" alt=""></td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_usb_7.jpg" width="512" height="384" border="0" alt=""></td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_usb_8.jpg" width="512" height="384" border="0" alt=""></td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_usb_9.jpg" width="512" height="384" border="0" alt=""></td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_usb_10.jpg" width="512" height="384" border="0" alt=""></td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_usb_11.jpg" width="512" height="384" border="0" alt=""></td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_usb_12.jpg" width="512" height="384" border="0" alt=""></td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_usb_13.jpg" width="512" height="384" border="0" alt=""></td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Installation Guide </h2></dt>
  <dd>
<p class="DESC">Not written yet. However, it's fairly easy: connect your Windows PC with the USB module, thereafter you will be asked for the EZ-USB driver which can be found in the mbhp_usb_v1_2 archive. After this driver has been installed, you will be able to upload the firmware with the EZ-USB control panel. You are also able to burn the firmware into the 24LC64 EEPROM. By doing this, the module will start w/o the EZ-USB driver and on other operating systems.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Performance </h2></dt>
  <dd>
<p class="DESC">The performance is no issue ;-) See also <a href="https://www.midibox.org/forum/index.php?topic=2342.0">the Benchmark Results</a></p>
  </dd>
</dl>

<dl>
  <dt><h2>  Credits </h2></dt>
  <dd><p class="DESC">A big thank-you goes to SmashTV who gave me a lot of usefull design tips and created the PCB layout of the USB module - he has also made the two prototype boards for me! :-)</p><p>
  </p></dd>
</dl>

<!-- FOOTER -->
