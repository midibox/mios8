<!-- HEADER 3 MBHP LTC Module -->

# MIDIbox Hardware Platform, LED/Thru/COM Module

<center><img src="mbhp/mbhp_ltc.jpg" width="500" height="361"></center>

**This module is [expired](mbhp_expired.html) as the RS232 port isn't useful for modern PCs anymore.\
An alternative PCB for MIDI IN/OUT LEDs and 2nd MIDI Out + MIDI Thru doesn't exist, but the circuit can be easily built on a veroboard.**

The LTC (LED/Thru/COM) module is a multi-purpose board which provides:
- a MIDI IN LED driver
- a MIDI OUT LED driver
- a MIDI THRU port driver
- a 2nd MIDI OUT port driver
- a MIDIbox-to-COM port (see [MIDIbox-to-COM page](midibox_to_com.html))

Mostly not all chips have to be mounted. Following two configurations are useful:

1\) you want to monitor the MIDI In/Out activity with LEDs and you need a second MIDI Out and/or a MIDI Thru for a particular MIDI device (i.E for a second PC) - in this case the LTC module acts as a **passive** MIDI module with a **Tx Input** and a **Rx Input**. You have to stuff the two 74HC00 which drive the LEDs and the additional MIDI ports (beside of the resistors and capacitors)
<center><img src="mbhp/mbhp_ltc_passive.gif" width="454" height="534"></center>

2\) you want to monitor the MIDI In/Out activity with LEDs and want to connect your Core module to the RS232 port of a PC/Mac - in this case the LTC module acts as an **active** MIDI module with a **Tx Input** and a **Rx Output** which supplies the Rx Input of the PIC. You have to stuff one 74HC00 for the LEDs and the MAX232 (beside of the resistors and capacitors), and you have to remove the optocoupler from the Core module in order to avoid a short-circuit (only one driver is allowed for the Rx Input of the PIC, either the 6N138, or the MAX232, or a second Core module)
<center><img src="mbhp/mbhp_ltc_active.gif" width="454" height="534"></center>

Here an additional example to give you an understanding how a serial [MIDIbox Link](midibox_link.html) between two or more CORE modules has to be realized when the To-COM option (MAX232 stuffed) is used:
<center><img src="mbhp/mbhp_ltc_active_mblink.gif" width="450" height="310"></center>

And here an example how the To-COM option works with MIDIbox SID Master/Slave module(s):
<center><img src="mbhp/mbhp_ltc_active_mbsid.gif" width="449" height="306"></center>

<dl>
  <dt><h2>  Download </h2></dt>
  <dd>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="4" class="TABCOLOR1">PCB data, can be viewed, modified and converted with <a href="http://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="http://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><font size="2"><strong>Module</strong></font></td>
      <td class="TABCOLOR1"><font size="2"><strong>Schematic</strong></font></td>
      <td class="TABCOLOR1"><font size="2"><strong>Layout Data</strong></font></td>
      <td class="TABCOLOR1"><font size="2"><strong>Quick-view</strong></font></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_LTC_V1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_ltc.pdf">mbhp_ltc.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_ltc_v1.brd">mbhp_ltc_v1.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_ltc.gif">mbhp_ltc.gif</a></td>
    </tr>
  </table></dd>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="4" class="TABCOLOR1"><font size="3">Additional informations</font></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><font size="2"><strong>File</strong></font></td>
      <td class="TABCOLOR1"><font size="2"><strong>Size</strong></font></td>
      <td nowrap class="TABCOLOR1"><font size="2"><strong>Description</strong></font></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_ltc_orderlist.txt">mbhp_ltc_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="http://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_to_com.html">MIDIbox-to-COM</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">The MIDIbox-to-COM Interface</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the LTC module:</p>
  <dd><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><font size="2"><strong>Name</strong></font></td>
      <td class="TABCOLOR1"><font size="2"><strong>No. of pins</strong></font></td>
      <td nowrap class="TABCOLOR1"><font size="2"><strong>Description</strong></font></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J1</td>
      <td class="TABCOLOR2">4</td>
      <td class="TABCOLOR2">Interface to CORE:J11 - power input (0/+5V) and Rx/Tx signals.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J2</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">+/- connection to the MIDI-IN LED.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J3</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">+/- connection to the MIDI-OUT LED.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J4</td>
      <td class="TABCOLOR2">3</td>
      <td class="TABCOLOR2">MIDI THRU port. See the schematic, how to connect a MIDI socket to this port.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J5</td>
      <td class="TABCOLOR2">3</td>
      <td class="TABCOLOR2">a second MIDI OUT port. See the schematic, how to connect a MIDI socket to this port.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J6</td>
      <td class="TABCOLOR2">9</td>
      <td class="TABCOLOR2">This is the interface to the COM-port of your PC. A 9-pole sub-d socket (female) has to be used.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Used Components </h2></dt>
   <dd>
<p class="DESC">Here a list of the used components. A complete orderlist for <a href="http://www.reichelt.de" target="_blank">Reichelt</a> can be found <a href="mbhp/mbhp_ltc_orderlist.txt">here</a>, Mouser partlist for the US: see <a href="http://mbhp.coinoptech.com" target="_blank">SmashTV's Website</a>, if you have a orderlist for a distributor on your country, feel free publish it on this page!</p>
  <dd><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><font size="2"><strong>Part Name</strong></font></td>
      <td class="TABCOLOR1"><font size="2"><strong>Value</strong></font></td>
      <td nowrap class="TABCOLOR1"><font size="2"><strong>Description</strong></font></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">IC1, IC2</td>
      <td class="TABCOLOR2">74HC00</td>
      <td class="TABCOLOR2">4*NAND gates, used as driver for LEDs and MIDI ports</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">IC3</td>
      <td class="TABCOLOR2">MAX232</td>
      <td class="TABCOLOR2">a RS232-port driver which converts 5V to +/- 12 V --- only necessary if MIDIbox-to-COM option should be used.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">R1, R2</td>
      <td class="TABCOLOR2">470</td>
      <td class="TABCOLOR2">series resistance for the LEDs. Without these resistors the LED would be destroyed!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">C5, C6</td>
      <td class="TABCOLOR2">10uF</td>
      <td class="TABCOLOR2">charging capacitors for the monoflop circuit. If you prefer fast flickering LEDs, lower the values to 1uF</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">C7, C8</td>
      <td class="TABCOLOR2">100nF</td>
      <td class="TABCOLOR2">The additional bypass caps have to be placed on the bottom side of the PCB, as close to the +5V power input of the 74HC00 as possible.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">R3, R4</td>
      <td class="TABCOLOR2">100k</td>
      <td class="TABCOLOR2">decharging resistors for the monoflop circuit, value should not be changed in order to avoid high decharging currents.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">R5, R6, R7, R8</td>
      <td class="TABCOLOR2">220</td>
      <td class="TABCOLOR2">protection resistors for the MIDI ports, they limits the current if the MIDI ports are shortened by fault.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">C1, C2, C3, C4</td>
      <td class="TABCOLOR2">100 nF</td>
      <td class="TABCOLOR2">capacitors for the charge pumps of the MAX232. Not necessary if the to-COM option of the LTC should not be used.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd><table cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="mbhp/mbhp_ltc_1.jpg" width="280" height="234" border="0" alt=""></td>
      <td class="TABCOLOR2">Start with soldering the 5 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-) Note that for one bridge an isolated cable has to be used, since it crosses another bridge</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ltc_2.jpg" width="280" height="200" border="0" alt=""></td>
      <td class="TABCOLOR2">Stuff the resistors, capacitors, sockets, connectors.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ltc_7.jpg" width="280" height="221" border="0" alt=""></td>
      <td class="TABCOLOR2">Add also the two additional Bypass Caps between Vdd and ground (Vss) of each 74HC00 on the bottom side of the PCB as close to the +5V power input of the 74HC00 as possible. They improve the power integrity.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ltc_3.jpg" width="280" height="272" border="0" alt=""></td>
      <td class="TABCOLOR2">Connect the LTC to the Core module and check the voltage levels on the IC sockets:<br>
IC1:Vdd(14) - IC1:Vss(7) = 5V<br>
IC2:Vdd(14) - IC2:Vss(7) = 5V<br>
IC3:Vdd(16) - IC3:Vss(15) = 5V</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ltc_6.jpg" width="280" height="290" border="0" alt=""></td>
      <td class="TABCOLOR2">Now stuff the two 74HC00 if you want to use the LTC module like descriped above in option 1)</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ltc_5.jpg" width="280" height="296" border="0" alt=""></td>
      <td class="TABCOLOR2">Don't use the optocoupler and the MAX232 at the same time!</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ltc_4.jpg" width="280" height="297" border="0" alt=""></td>
      <td class="TABCOLOR2">Stuff the MAX232 if you want to use the LTC module like descriped above in option 2)</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<!-- FOOTER -->
