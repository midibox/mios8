<!-- HEADER 3 MIDIbox Plus -->

# MIDIbox Plus

### Created 1998-2001

<div><img src="midibox/midibox_plus_foto.jpg" width="575"></div>

<!-- TOC -->

Features:

<a name="features"></a>
<dl>
  <dt><h2>  Features </h2></dt>
  <ul class="CLBIG" type="DISC">
    <li> 8 or 16 Pots, 8 Buttons </li>
    <li> 16 free customable Banks </li>
    <li> sends CC/Note/Aftertouch/PitchBender/ProgramChange </li>
    <li> Min and Max values, scaling over the whole pot range </li>
    <li> MIDI Learn Function </li>
    <li> Setups exchangable via SysEx </li>
    <li> Menu Buttons </li>
    <li> Snapshot Button with Save/Recall function </li>
    <li> LC-Display, different Display Modes </li>
    <li> Normal, Snap, Relative and Parallax Mode </li>
    <li> MIDI-Merger </li>
    <li> Optional RS232 Interface </li>
  </ul>
</dl>

<a name="Hardware"></a>
<dl>
   <dt><h2>  The Hardware </h2></dt>
   <dd>
<p class="DESC">The main part of the MIDIbox is the Microcontroller PIC16F874 (or PIC16F877) by 
<a href="https://www.microchip.com" target="_blank">Microchip</a>. It is clocked
at 20 MHz and offers enough performance to handle the potentiometers and to
send MIDI data. The internal 8 channel AD converter of the PIC is used to measure the voltage from the pots and convert it into digital data. By using external multiplexers, 16 pot channels are available. Also, a HD44780 compatible LCD (industrial standard) is plugged on the PIC.
   </p></dd>
</dl>

<a name="Software"></a>
<dl>
   <dt><h2>  The Firmware </h2></dt>
   <dd>
<p class="DESC">The software was extended by a lot of features in the last few years. Many ideas were suggested by MIDIbox users from all of the world, who use the box for the differentest tasks. The firmware is available as .hex file which can be burned into a PIC with a special programmer. Firmware updates are no problem, because the PIC includes a flash memory.
   </p></dd>
</dl>

<a name="How to build it"></a>
<dl>
   <dt><h2>  Do it yourself </h2></dt>
   <dd>
<p class="DESC">Its easy to build the Box, you can do it by yourself without
much effort, if you know the right end of the soldering iron. To burn
the software into the PIC, you need the PICplus programmer kit or one
of the minimal programmer, which are available at the internet. Find more
informations about this issue <a href="howtoprog.html">here</a>. However, if you see 
no chance to program the PIC, I can do it for you. You only have to send me a PIC 
in a small parcel. This service is free, but don't forget to send me some 
stamps or about US $4 for shipping.
   </p></dd>
</dl>

<dl>
   <dt><h2>  Premade PCB </h2></dt>
   <dd>
<p class="DESC">The cheapest (but maybe most delicate solution for a beginner) is to build the MIDIbox Plus circuit on a vectorboard. There are also some PCB layouts available which can be found in the download section of this site.<br>
Due to a lot of request, I recently created a new single-layer PCB with Eagle-Light (a free available layout tool), which is accepted by most of the PCB manufacturers. Like the <a href="mbhp.html">MBHP</a> modules, this PCB can also be purchased at <a href="https://www.mikes-elektronikseite.de" target="_blank">"Mikes Elektronikseite"</a> for just 6 Euros! :-)
   </p></dd>
</dl>

<a name="Hardware2"></a>
<dl>
   <dt><h2>  PIC16F874-20 or PIC16F877-20? </h2></dt>
   <dd>
<p class="DESC">In the meantime the PIC16F877-20 is recommended, since its availability has been significantly increased in the last months. It costs just one EURO more, but offers the double amount of memory. The MIDIbox Plus firmware is compatible with both chips. Only with a PIC16F877-20 it is possible to save 16 Snapshots, in the internal EEPROM of the PIC16F874-20 only 8 Snapshots can be stored (Snapshot=saved pot positions). And another argument for the PIC16F877-20: it is also used in the MIDIbox64, and a port of the MIDIbox64 firmware for the MIDIbox16 firmware can be downloaded below.</p>
   </dd>
</dl>

<a name="Results"></a>
<dl>
   <dt><h2>  Results </h2></dt>
   <dd>
<i>FUN FUN FUN !!!</i>
<p class="DESC">With the MIDIbox I realized, that keyboard and mouse is
only a handicap when making music. Now I create my own sounds and don't
have to steal it from soundfont archives. Yeah, its really cool. :)
</p><p class="DESC">Demo-Songs, that were made with AWE64, SBLive Value, Yamaha AN1x and the MIDIbox can be found at
<s>https://www.mp3.de/home/frequencies</s>.
   </p></dd>
</dl>

<dl>
  <dt><h2>  Download </h2></dt>
  <dd><table border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Schematics</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>File</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Size</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_8.pdf">midibox_plus_8.pdf</a></td>
      <td class="TABCOLOR2">15k</td>
      <td class="TABCOLOR2">Schematic of 8 pot version</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_test_8.pdf">midibox_plus_test_8.pdf</a></td>
      <td class="TABCOLOR2">8k</td>
      <td class="TABCOLOR2">Testcircuit for 8 pot version</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_16.pdf">midibox_plus_16.pdf</a></td>
      <td class="TABCOLOR217k"></td>
      <td class="TABCOLOR2">Schematic of 16 pot version</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_test_16.pdf">midibox_plus_test_16.pdf</a></td>
      <td class="TABCOLOR2">8k</td>
      <td class="TABCOLOR2">Testcircuit for 16 pot version</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_orderlist.txt">midibox_plus_orderlist.txt</a></td>
      <td class="TABCOLOR2">2k</td>
      <td class="TABCOLOR2">List of Components</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_to_com.html">MIDIbox-to-COM</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Optional MIDIbox-to-COM Interface</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>PCBs</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_pcb_dave_v2.zip">midibox_plus_pcb_dave_v2.zip</a></td>
      <td class="TABCOLOR2">45k</td>
      <td class="TABCOLOR2">PCB Layout made by <a href="mailto:g0gmk@btinternet.com">Dave Wheeler</a>.<br>It is based on the old design; users who already made this board have to add an additional wire between Pin #23 of the PIC and the R/W input of the LCD like shown <a href="midibox/midibox_plus_16_old.pdf">here</a>. Note also that not all components are the same like in the redesigned schematic and in the orderlist!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_pcb_shum.zip">midibox_plus_pcb_shum.zip</a></td>
      <td class="TABCOLOR2">75k</td>
      <td class="TABCOLOR2">PCB Layout made by <a href="mailto:shshum65@hotmail.com">Shum Siew Hung</a>.<br>It is also based on the old design, see notes above!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_pcb_martin3.zip">midibox_plus_pcb_martin3.zip</a></td>
      <td class="TABCOLOR2">203k</td>
      <td class="TABCOLOR2">PCB Layout made by <a href="mailto:ptiger@gmx.de">Martin Voelkel</a> - update 2002-03-28, now with gerber files<br>It is also based on the old design, see notes above!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/mplus_pcb_v1.brd">mplus_pcb_v1.brd</a></td>
      <td class="TABCOLOR2">51k</td>
      <td class="TABCOLOR2">This is the new, redesigned board which is consistent with the final schematic. The PCB can be viewed, modified and converted with <a href="https://www.autodesk.com/de/compare/eagle-vs-eagle-premium" target="_blank">Eagle Light</a></td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Firmwares</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_v1910.zip">midibox_plus_v1910.zip</a></td>
      <td class="TABCOLOR2">50k</td>
      <td class="TABCOLOR2">Contains 4 firmware variants for 8/16 pots. Some words to the "bb" (BankButton) variant: it uses two bank buttons instead of the four bank switches on RB2, RB3. Two additional buttons on RB0 and RB1 enables you to send double note events (great for controlling programs like Cubase, Logic, Cakewalk via MIDI Remote).</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_plus_changelog.html">ChangeLog</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">ChangeLog of MIDIbox Plus Firmware</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>.syx File Generator</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/mk_syx.zip">mk_syx.zip</a></td>
      <td class="TABCOLOR2">11k</td>
      <td class="TABCOLOR2">Creates SysEx Dumps for MIDIbox Plus: midibox16.ini -> midibox16.syx</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_sysex_implementation.txt">sysex_implementation.txt</a></td>
      <td class="TABCOLOR2">2k</td>
      <td class="TABCOLOR2">Regarding the SysEx format</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Editor &amp; Download Manager</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://web.archive.org/web/20260211220754/http://serge.uCApps.de" target="_blank">serge.uCApps.de (old copy from archive.org)</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">MIDIbox Editor and Download Manager by <a href="mailto:serge@programmeert.com">Serge</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/vmbpluspresets.ini">vmbpluspresets.ini</a></td>
      <td class="TABCOLOR2">2k</td>
      <td class="TABCOLOR2">Preset file with for MPlus editor. Has to be copied into the same directory like the program.</td>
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
      <td class="TABCOLOR2"><a href="midibox_tutorial.html">MIDIbox Tutorial</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Getting started...</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/users/heico/midibox_plus_hardware_tutorial.zip">midibox_plus_hardware_tutorial.zip</a></td>
      <td class="TABCOLOR2">6.8MB!</td>
      <td class="TABCOLOR2">This very professional Hardware Beginners Tutorial was created by <a href="mailto:contact@heicoart.de">Heico</a>. It's written in german, but includes some pictures and videos which could also be interesting for people who don't understand this language.<br><b>Note:</b> it is based on the old design; users who already made this board have to add an additional wire between Pin #23 of the PIC and the R/W input of the LCD like shown <a href="midibox/midibox_plus_16_old.pdf">here</a>. Note also that not all components are the same like in the redesigned schematic and in the orderlist! Today for beginners it's maybe easier to order a premade PCB (see below) - it will save your time.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_ext.html">MIDIbox Ext</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">The MIDIbox Extensions Page</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://wiki.midibox.org" target="_blank">MIDIbox Wiki</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">A lot of additional informations on MIDIbox</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midi_thru.gif">midi_thru.gif</a></td>
      <td class="TABCOLOR2">50k</td>
      <td class="TABCOLOR2">Optional MIDI Thru Port</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/users/tor_arne/midibox_cubase_setup.xml.zip" target="_blank">midibox_cubase_setup.xml.zip</a></td>
      <td class="TABCOLOR2">3k</td>
      <td class="TABCOLOR2">Cubase Remote Control Setup for MIDIbox64 by <a href="mailto:torarne@utepils.com">Tor Arne</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_logic_environment.zip" target="_blank">midibox_logic_environment.zip</a></td>
      <td class="TABCOLOR2">18k</td>
      <td class="TABCOLOR2">Sample Logic Audio environment for V4 and higher.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mailto:tk@midibox.org">Source Request</a></td>
      <td class="TABCOLOR2">EMAIL</td>
      <td class="TABCOLOR2">Source Code available on request</td>
    </tr>
  </table></dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
<p class="DESC">Here some instructions for the redesigned <a href="midibox/mplus_pcb_v1.brd">mplus_pcb_v1.brd</a> (<a href="midibox/mplus_pcb_v1.gif">mplus_pcb_v1.gif</a>) board which you can etch by yourself or purchase at <a href="https://www.mikes-elektronikseite.de/midiseite.htm" target="_blank">"Mikes Elektronikseite"</a>. The components from <a href="midibox/midibox_plus_orderlist.txt">this list</a> can be ordered at <a href="https://www.reichelt.de" target="_blank">Reichelt</a> - for component sellers in other countries see this page.</p>
  <dd><table cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="midibox/mplus_pcb_1.jpg" width="280" height="225" border="0" alt="Start with soldering the 7 bridges and 2 isolated cables which save you from creating a 2-layer board."></td>
      <td class="TABCOLOR2">Start with soldering the 7 bridges and 2 isolated cables which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away! :-)<br>The exact location of the bridges can be seen <a href="midibox/mplus_pcb_v1.gif">here</a> in form of red tracks.</td>
    </tr>
    <tr>
      <td><img src="midibox/mplus_pcb_2.jpg" width="280" height="150" border="0" alt="The 20 MHz crystal has to be soldered at the bottom side."></td>
      <td class="TABCOLOR2">The 20 MHz crystal has to be soldered at the bottom side. Take care that the metal case doesn't get in touch with tracks; isolation can be ensured by using an adhesive tape (sticky tape, "tesa film") underneath the crystal.</td>
    </tr>
    <tr>
      <td><img src="midibox/mplus_pcb_3.jpg" width="280" height="167" border="0" alt=""></td>
      <td class="TABCOLOR2"></td>
    </tr>
    <tr>
      <td><img src="midibox/mplus_pcb_4.jpg" width="280" height="249" border="0" alt="Solder the parts except for the ICs."></td>
      <td class="TABCOLOR2">Solder the parts except for the ICs. Take care for the polarity of the diodes and caps (see <a href="midibox/mplus_pcb_v1.gif">PCB layout</a> again)!<br></td>
    </tr>
    <tr>
      <td><img src="midibox/mplus_pcb_5.jpg" width="280" height="193" border="0" alt="Apply power to the module after all parts except the ICs are mounted."></td>
      <td class="TABCOLOR2">Apply power to the module after all parts except the ICs are mounted. Check the voltage levels between the most important pins with a multimeter (analog or digital doesn't matter) before plugging the ICs into the sockets:<br>
IC1:MCLR(1) - IC1:Vss(12) = 5V<br>
IC1:Vdd(11) - IC1:Vss(12) = 5V<br>
IC1:Vdd(32) - IC1:Vss(31) = 5V
    </td></tr>
    <tr>
      <td><img src="midibox/mplus_pcb_6.jpg" width="280" height="173" border="0" alt="If it hasn't been done before: now you should program the firmware into the PIC."></td>
      <td class="TABCOLOR2">If it hasn't been done before: now you should program the firmware into the PIC. Here a picture of the <a href="mbhp_burner.html">PIC</a> programmer in action.</td>
    </tr>
    <tr>
      <td><img src="midibox/mplus_pcb_7.jpg" width="280" height="234" border="0" alt="A picture of a finished board - now it's time to connect the LEDs, buttons, pots, display, ..."></td>
      <td class="TABCOLOR2">A picture of a finished board - now it's time to connect the LEDs, buttons, pots, display, ... (<b>disconnect the power supply when you change anything on the circuit!<b>)</b></b></td>
    </tr>
    <tr>
      <td><img src="midibox/mplus_pcb_8.jpg" width="280" height="212" border="0" alt="This picture shows how the (optional) LCD display has to be connected with a ribbon cable."></td>
      <td class="TABCOLOR2">This picture shows how the (optional) LCD display has to be connected with a ribbon cable. With a "Displaytech 16*2 LCD" it's just a 1:1 connection, for other displays the order of pins may differ (refer to the appr. datasheet!).</td>
    </tr>
    <tr>
      <td><img src="midibox/mplus_pcb_9.jpg" width="280" height="172" border="0" alt="All components mounted - follow this link for the Tutorial"></td>
      <td class="TABCOLOR2">All components mounted - <a href="midibox_tutorial.html">follow this link</a> for the Tutorial</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<div><img src="midibox/midibox_keyboard.jpg" width="575" alt="Reduced MIDIbox Hardware built into a MIDI Keyboard from the Fleamarket (total cost for Keyboard & MIDIbox: about 40 EUR)"></div>

<!-- FOOTER -->
