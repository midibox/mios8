<!-- HEADER 3 MBHP JDM Module (expired) -->

# MIDIbox Hardware Platform, JDM Programmer Module

## NOTE: THIS MODULE HAS BEEN REPLACED BY THE [MBHP_BURNER](mbhp_burner.html)!

<div><img src="mbhp/mbhp_jdm.jpg" width="500" height="620"></div>

The JDM programmer is a low-cost solution for getting a program into the internal flash memory of the PIC. Beside of the original plans by Jens Dyekjær Madsen, which can be found on his <a href="http://www.jdm.homepage.dk/newpic.htm" target="_blank">website</a>, there are also a lot of modified schematics available in the web. R1 and the voltage of D5 are additional modifications which are necessary for all newer PICs which come with the low-voltage-programming capability (which is in fact not used by the JDM programmer and has to be disabled by the 10k pulldown resistor at pin RB3) and a slightly increased value for the Z-diode in order to meet the programming specs of PIC16F87x and PIC18F452 (Note: if you cannot find a 8,7V zener, just take the 8,2V, it will work in most cases).

IC-Prog by [Bonny Gijzen](mailto:bgijzen@ic-prog.com) seems to be the most flexible burning software, because it supports not only the JDM, but also a lot of other programmers. It can be downloaded here: <a href="https://www.ic-prog.com" target="_blank">https://www.ic-prog.com</a>. Configure IC-Prog like descriped in the help file and load the .hex file of the MIDIbox. This file includes the memory dump of the firmware and all necessary settings:
<div><a href="howtoprog/icprog_conf2.gif"><img src="howtoprog/icprog_conf2.gif" width="575" alt="This file includes the memory dump of the firmware and all necessary settings"></a></div>

[Click here for the full size - Note that the data and checksum depends on the firmware (.hex file) you loaded](howtoprog/icprog_conf2.gif)

Before you start to program the chip, please check your programmer circuit in the Hardware Check menu.\
**Important:** don't measure the voltages with a scope or similar instrument, which is grounded to earth like your PC, because this will falsify the measuring results (the JDM uses the ground connection for Vdd). Just use a battery driven multimeter instead. Follow these instructions:
- Go into the Settings->Hardware menu, switch to the "JDM Programmer", select the Port (COM1, COM2, ...?), Select Interface Direct I/O (good for Windows 9x) or API (Windows ME/NT/2000/XP). Start with I/O Delay 0, Don't invert any signal:
  <div><img src="howtoprog/icprog_conf3.gif" width="363" height="304" alt="Start with I/O Delay 0, Don't invert any signal"></div>
- Now select the correct device: Settings->Device->Microchip PIC->**PIC18F452** (or **PIC16F874** or **PIC16F877** for PIC16F MIDIboxes)
- Start Settings->Options, go into the "Programming" submenu
- Enable "Verfiy after programming" and "Verify during programming". The last option ensure that you will be notified about an programming error immediately. The first option is especially required for PIC16F87xA derivatives, since IC-Prog doesn't verify these chips during programming.
  <div><img src="howtoprog/icprog_conf5.gif" width="383" height="319"></div>
- Go into the "Misc" submenu, enable "Vcc control for JDM" and select the "Realtime" Process Priority
  <div><img src="howtoprog/icprog_conf6.gif" width="383" height="319"></div>
- Go into the Settings->Hardware Check menu
- Prepare your multimeter and check the voltages on your programmer.\
  **Note:** when a signal is disabled, the voltage falls to 0V very very slowly, since the caps are not decharged by a load. So, don't keep an eye on the values of disabled signals, just only check enabled signals.\
  **Note2:** the voltages will change to the correct and specified values when a PIC is in the socket. The purpose of the hardware check is not, to see the correct voltages, but to ensure that the signals can be controlled (switched on/off) by your PC. If you want to ensure that the voltage is not too high under load in order to verify if the circuit is wired correctly, temporary connect a 1k resistor between Vss and the "pin under test".
- Ensure **that no PIC** is in the programming socket!!!
- Click On "Enable Data Out": the Data In box should be automatically checked due to the hardware feedback (Data Out->Data In). Switch off "Data out" again. Don't worry if Data In toggles during the next tests, this is the normal behaviour.
- Click on "Enable MCLR", measure voltage between Vss (Pin 12/31) and MCLR# (Pin 1) : ca. 14 V
- Disable all signals
- Click on "Enable Vcc", measure voltage between Vss (Pin 12/31) and Vdd (Pin 11/32): ca. 5 V
- If this test fails, ensure that the "Vcc control for JDM" option is enabled in the "Misc" submenu (Settings->Options)
- Disable all signals
- Click on "Enable clock", measure voltage between Vss (Pin 12/31) and RB6 (Pin 39): ca. 5 V +/- 1 V
- Disable all signals
- Click on "Enable Data Out", measure voltage between Vss (Pin 12/31) and RB7 (Pin 40): ca 5 V +/- 0.5 V
- Now plug the PIC into the programming socket.
- Start Command->Read All
- During the Reading:\
  Measure voltage between Vss (Pin 12/31) and MCLR# (Pin 1) : ca. 13.7 V\
  Measure voltage between Vss (Pin 12/31) and Vdd (Pin 11/32): ca. 5.1 V\
  It makes no sense to measure the voltages on the other pins, since they are toggling too fast.\
  **Note:** the JDM programmer will not work, wenn you probe these pins with a scope (GND->Earth problem)
- If you don't measure 13.7V between Vss and MCLR when the PIC is plugged in, you can increase/decrease the voltage with the I/O Delay in the Hardware menu. Lower delays will increase the voltage, higher delays will decrease the voltage! I noticed, that 13.7V cannot be reached when the JDM is accessed via the Windows API functions
- Start File->Open File: load the firmware (.hex file) into IC-Prog
- Start Command->Program All
- Now it takes about 3 minutes until the PIC is programmed. If writing doesn't work, IC-Prog will notify this as "Verify failed" when the "Verfiy after programming" and "Verify during programming" is checked in the Settings->Options->Programming submenu\
  <b>Note:</b>It seems that with some PCs the programming procedure only passes, when pin 5 (GND) of the SubD-Plug is connected with the metal chassis (shield ground) of the connector.

After programming is done, your PIC is able to groove :)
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
      <td class="TABCOLOR2"><i>MBHP_JDM_V2</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_jdm_v2_sm.gif">mbhp_jdm_v2_sm.gif</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_jdm_v2.brd">mbhp_jdm_v2.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_jdm_v2.gif">mbhp_jdm_v2.gif</a></td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_jdm_orderlist.txt">mbhp_jdm_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Compatibility </h2></dt>
   <dd><p class="DESC">See the <a href="http://www.jdm.homepage.dk/newpic.htm" target="_blank">original page</a> of Jens Dyekjær Madsen</p></dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the JDM module:</p>
  <dd><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Name</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>No. of pins</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J1</td>
      <td class="TABCOLOR2">9</td>
      <td class="TABCOLOR2">This is the interface to the COM-port of your PC. A 9-pole sub-d socket (female) has to be used.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J2</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">This is the in-circuit programming interface to J3 of the MBHP core module.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Used Components </h2></dt>
   <dd>
<p class="DESC"><a href="mbhp/mbhp_jdm_orderlist.txt">Here</a> a list of the used components. A complete orderlist for <a href="https://www.reichelt.de" target="_blank">Reichelt</a> and <a href="https://www.mouser.com" target="_blank">Mouser</a> can be found <a href="mbhp/mbhp_jdm_orderlist.txt">here</a>, Mouser partlist for the US: see <a href="http://mbhp.coinoptech.com" target="_blank">SmashTV's Website</a>, if you have a orderlist for a distributor on your country, feel free publish it on this page!</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd><table width="100%" cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="mbhp/mbhp_jdm_1.jpg" width="280" height="146" border="0" alt="Start with soldering the 2 bridges which save you from creating a 2-layer board."></td>
      <td class="TABCOLOR2">Start with soldering the 2 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-)</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_jdm_2.jpg" width="280" height="142" border="0" alt="Stuff the components: IC-socket, Resistors, Caps, Diodes, Transistors, Connectors..."></td>
      <td class="TABCOLOR2">Stuff the components: IC-socket, Resistors, Caps, Diodes, Transistors, Connectors...</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_jdm_3.jpg" width="280" height="116" border="0" alt="This pictures shows the 2 additional bridges to the in-circuit-programming-connector, realized with isolated cables."></td>
      <td class="TABCOLOR2">This pictures shows the 2 additional bridges to the in-circuit-programming-connector, realized with isolated cables.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_jdm_4.jpg" width="280" height="267" border="0" alt="Connect the programmer to your PC and measure the voltages like described above."></td>
      <td class="TABCOLOR2">Connect the programmer to your PC and measure the voltages like described above.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_jdm_5.jpg" width="280" height="295" border="0" alt="Thereafter plug the PIC into the socket and try to program the chip."></td>
      <td class="TABCOLOR2">Thereafter plug the PIC into the socket and try to program the chip.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_jdm_6.jpg" width="280" height="193" border="0" alt="You can also program the PIC via an In-Circuit-Programming-Adapter."></td>
      <td class="TABCOLOR2">You can also program the PIC via an In-Circuit-Programming-Adapter.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_jdm_7.jpg" width="280" height="206" border="0" alt="Thats a selfmade 1:1 2-row PCB connector, like known from PC components."></td>
      <td class="TABCOLOR2">Thats a selfmade 1:1 2-row PCB connector, like known from PC components.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_jdm_8.jpg" width="280" height="98" border="0" alt="Another view to the selfmade connector."></td>
      <td class="TABCOLOR2">Another view to the selfmade connector. See the <a href="mbhp_lcd.html">LCD</a> page, how to make such a connector.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_jdm_9.jpg" width="280" height="76" border="0" alt="Same circuit on a vectorboard."></td>
      <td class="TABCOLOR2">Same circuit on a vectorboard.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Troubleshooting </h2></dt>
  <dd>
    <ul class="CL">
      <li>Compare your circuit with the schematic and the PCB layout again and again - check especially the polarity of the diodes, the caps, the transistors. Ensure that the solderings are fine (no slack joints)</li>
      <li>IC-Prog sometimes "forgets" an option under some unknown circumstances (e.g. the I/O delay and the COM port number). So, if the burning procedure fails, ensure that your setup hasn't been changed in the meantime.</li>
      <li>Try different I/O delay values - see also <a href="https://www.midibox.org/cgi-bin/yabb/YaBB.cgi?board=troubleshooting;action=display;num=1072037312">this posting</a>.</li>
      <li><a href="https://www.midibox.org/cgi-bin/yabb/YaBB.cgi?board=troubleshooting;action=display;num=1054103454">Follow this link</a> if you are a Windows XP user (thanks Rowan!)</li>
      <li>Use the verify function of IC-Prog to ensure that the firmware has been burned successfully if your PIC doesn't run.</li>
      <li>Don't burn a PIC16F877 firmware into the PIC18F452 - the PIC18F isn't code compatible!<br>All PIC16F firmwares (used by the old projects) are published as .hex file, for the PIC18F you only need to burn the <a href="mios_bootstrap.html">Bootloader</a>, the operating system and the application will be programmed via MIDI.</li>
      <li>Here some success stories (strange problems which have been solved) 
<a href="https://www.midibox.org/cgi-bin/yabb/YaBB.cgi?board=troubleshooting;action=display;num=1040106004;start=2#2" target="_blank">Story #1</a>
<a href="https://www.midibox.org/cgi-bin/yabb/YaBB.cgi?board=troubleshooting;action=display;num=1042977205;start=2#2" target="_blank">Story #2</a>
<a href="https://www.midibox.org/cgi-bin/yabb/YaBB.cgi?board=troubleshooting;action=display;num=1040106004;start=10#10" target="_blank">Story #3</a>
<a href="https://www.midibox.org/cgi-bin/yabb/YaBB.cgi?board=troubleshooting;action=display;num=1056027618;start=1#1" target="_blank">Story #4</a>
</li>
    <li>If the MCLR# voltage isn't high enough (problem has been observed on laptops, but also on newer PCs with a weak COM port), you can supply this voltage from external like shown in the schematic below. Use either two 9V batteries or a PSU which delivers at least 15V. A regulator isn't required, the zener diodes limit the voltage. Don't forget the 220 Ohm resistor - it limits the current and protects the JDM circuit.<br><img src="mbhp/mbhp_jdm_vpp_fix.gif" alt="alternative external power supply for JDM" < img></li>
      <li>Plug the PIC directly into the JDM module socket when you burn it the first time, because an erased PIC requires the pull-down resistor at pin RB3 (PIC18F452: at pin RB5!) which disables the low-voltage programming mode:<br><img src="mbhp/mbhp_jdm_lvp_fix.gif" alt="disable the LVP mode" < img></li>
      <li><a href="http://perso.wanadoo.es/siscobf/descargas/WinPic800.zip" target="_blank">WinPic800</a> is an alternative programming software - it's worth a try if IC-Prog fails. It also supports newer PICs like the PIC18F4620.<br>MTE put some informations into the <a href="https://www.midibox.org/dokuwiki/doku.php?id=jdm_with_winpic800">Wiki</a>.</li>
    </ul>
  </dd>
</dl>

<!-- FOOTER -->
