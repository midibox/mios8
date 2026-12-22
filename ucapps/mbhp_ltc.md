<!-- HEADER 3 MBHP LTC Module -->

# MIDIbox Hardware Platform, LED/Thru/COM Module

<div><img class="full" src="mbhp/mbhp_ltc.jpg" width="500" height="361"></div>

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
<div><img src="mbhp/mbhp_ltc_passive.gif" width="454" height="534"></div>

2\) you want to monitor the MIDI In/Out activity with LEDs and want to connect your Core module to the RS232 port of a PC/Mac - in this case the LTC module acts as an **active** MIDI module with a **Tx Input** and a **Rx Output** which supplies the Rx Input of the PIC. You have to stuff one 74HC00 for the LEDs and the MAX232 (beside of the resistors and capacitors), and you have to remove the optocoupler from the Core module in order to avoid a short-circuit (only one driver is allowed for the Rx Input of the PIC, either the 6N138, or the MAX232, or a second Core module)
<div><img src="mbhp/mbhp_ltc_active.gif" width="454" height="534"></div>

Here an additional example to give you an understanding how a serial [MIDIbox Link](midibox_link.html) between two or more CORE modules has to be realized when the To-COM option (MAX232 stuffed) is used:
<div><img src="mbhp/mbhp_ltc_active_mblink.gif" width="450" height="310"></div>

And here an example how the To-COM option works with MIDIbox SID Master/Slave module(s):
<div><img src="mbhp/mbhp_ltc_active_mbsid.gif" width="449" height="306" alt="And here an example how the To-COM option works with MIDIbox SID Master/Slave module(s)"></div>

<dl>
  <dt><h2>  Download </h2></dt>
  <dd>
  <dd><p class="DESC">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</p>

<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data | Quick-view
<i>MBHP_LTC_V1</i> | <a href="mbhp/mbhp_ltc.pdf">mbhp_ltc.pdf</a> | <a href="mbhp/mbhp_ltc_v1.brd">mbhp_ltc_v1.brd</a> | <a href="mbhp/mbhp_ltc.gif">mbhp_ltc.gif</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Additional informations
! File | Size | Description
<a href="mbhp/mbhp_ltc_orderlist.txt">mbhp_ltc_orderlist.txt</a> | 1k | <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist
<a href="midibox_to_com.html">MIDIbox-to-COM</a> | LINK | The MIDIbox-to-COM Interface
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the LTC module:</p>
  <dd>
<!-- TABLE pins -->
! Name | No. of pins | Description
J1 | 4 | Interface to CORE:J11 - power input (0/+5V) and Rx/Tx signals.
J2 | 2 | +/- connection to the MIDI-IN LED.
J3 | 2 | +/- connection to the MIDI-OUT LED.
J4 | 3 | MIDI THRU port. See the schematic, how to connect a MIDI socket to this port.
J5 | 3 | a second MIDI OUT port. See the schematic, how to connect a MIDI socket to this port.
J6 | 9 | This is the interface to the COM-port of your PC. A 9-pole sub-d socket (female) has to be used.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Used Components </h2></dt>
   <dd>
<p class="DESC">Here a list of the used components. A complete orderlist for <a href="https://www.reichelt.de" target="_blank">Reichelt</a> can be found <a href="mbhp/mbhp_ltc_orderlist.txt">here</a>, Mouser partlist for the US: see <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV's Website</a>, if you have a orderlist for a distributor on your country, feel free publish it on this page!</p>
  <dd>
<!-- TABLE pins -->
! Part Name | Value | Description
IC1, IC2 | 74HC00 | 4*NAND gates, used as driver for LEDs and MIDI ports
IC3 | MAX232 | a RS232-port driver which converts 5V to +/- 12 V --- only necessary if MIDIbox-to-COM option should be used.
R1, R2 | 470 | series resistance for the LEDs. Without these resistors the LED would be destroyed!
C5, C6 | 10uF | charging capacitors for the monoflop circuit. If you prefer fast flickering LEDs, lower the values to 1uF
C7, C8 | 100nF | The additional bypass caps have to be placed on the bottom side of the PCB, as close to the +5V power input of the 74HC00 as possible.
R3, R4 | 100k | decharging resistors for the monoflop circuit, value should not be changed in order to avoid high decharging currents.
R5, R6, R7, R8 | 220 | protection resistors for the MIDI ports, they limits the current if the MIDI ports are shortened by fault.
C1, C2, C3, C4 | 100 nF | capacitors for the charge pumps of the MAX232. Not necessary if the to-COM option of the LTC should not be used.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_ltc_1.jpg" width="280" height="234" alt="Start with soldering the 5 bridges which save you from creating a 2-layer board."> | Start with soldering the 5 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-) Note that for one bridge an isolated cable has to be used, since it crosses another bridge
<img src="mbhp/mbhp_ltc_2.jpg" width="280" height="200" alt="Stuff the resistors, capacitors, sockets, connectors."> | Stuff the resistors, capacitors, sockets, connectors.
<img src="mbhp/mbhp_ltc_7.jpg" width="280" height="221" alt="Add also the two additional Bypass Caps between Vdd and ground (Vss) of each 74HC00 on the bottom side of the PCB as close..."> | Add also the two additional Bypass Caps between Vdd and ground (Vss) of each 74HC00 on the bottom side of the PCB as close to the +5V power input of the 74HC00 as possible. They improve the power integrity.
<img src="mbhp/mbhp_ltc_3.jpg" width="280" height="272" alt="Connect the LTC to the Core module and check the voltage levels on the IC sockets: IC1:Vdd(14) - IC1:Vss(7) = 5V IC2:Vdd(14)..."> | Connect the LTC to the Core module and check the voltage levels on the IC sockets:<br> IC1:Vdd(14) - IC1:Vss(7) = 5V<br> IC2:Vdd(14) - IC2:Vss(7) = 5V<br> IC3:Vdd(16) - IC3:Vss(15) = 5V
<img src="mbhp/mbhp_ltc_6.jpg" width="280" height="290" alt="Now stuff the two 74HC00 if you want to use the LTC module like descriped above in option 1)"> | Now stuff the two 74HC00 if you want to use the LTC module like descriped above in option 1)
<img src="mbhp/mbhp_ltc_5.jpg" width="280" height="296" alt="Don't use the optocoupler and the MAX232 at the same time!"> | Don't use the optocoupler and the MAX232 at the same time!
<img src="mbhp/mbhp_ltc_4.jpg" width="280" height="297" alt="Stuff the MAX232 if you want to use the LTC module like descriped above in option 2)"> | Stuff the MAX232 if you want to use the LTC module like descriped above in option 2)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<!-- FOOTER -->
