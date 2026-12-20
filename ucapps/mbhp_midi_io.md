<!-- HEADER 3 MBHP MIDI_IO Module -->

# MIDIbox Hardware Platform, MIDI_IO Module

<div><img src="mbhp/mbhp_midi_io.jpg" width="550" height="241"></div>

MBHP_MIDI_IO is a MIDI breakout board for the [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) module.

It consists of two MIDI IN/OUT pairs and MIDI Activity LEDs which are connected to monoflops.

The input socket J1 has to be connected to J11E of the [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) module. J1 of a second MBHP_MIDI_IO can be connected to J2 in order to get 4 MIDI INs/OUTs in total. More modules can't be chained (4 IN/OUT ports maximum).

This approach has the advantage, that the builder can decide by himself, if - and how many - MIDI IOs he wants to add to his MIDIbox.

Note that the MIDI activity indicators are only an optional feature. The circuit will also work without the circuit around the 74HC00 ICs (see schematic).
<dl>
   <dt><h2>  Download </h2></dt>
   <dd>
   <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Module</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Schematic</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Layout Data</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Quick-view</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_MIDI_IO_V1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_midi_io.pdf">mbhp_midi_io.pdf</a></td>
      <td class="TABCOLOR2" colspan="1">to be published</td>
      <td class="TABCOLOR2" colspan="1"><a href="mbhp/mbhp_midi_io_0.jpg">mbhp_midi_io_0.jpg</a></td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_midi_io_orderlist.txt">mbhp_midi_io_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the MBHP_MIDI_IO module:
  <dd></dd></p><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Name</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>No. of pins</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J1</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">Connection to J11E of the <a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4</a> module, resp. to J2 of a second MBHP_MIDI_IO module (to get 4 MIDI IN/OUT ports)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J2</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">Connection to J2 of the first MBHP_MIDI_IO module in the chain to get 4 MIDI IN/OUT ports in total.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J3-J6</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">Optional MIDI Activity LEDs</td>
    </tr>
  </table></dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide</h2></dt>
  <dd>
  <dd><table cellspacing="2" cellpadding="2">
    <tr>
      <td><img src="mbhp/mbhp_midi_io_1.jpg" width="280" height="124" border="0" alt="It's always a good idea to start with the smallest components to simplify mounting."></td>
      <td class="TABCOLOR2">It's always a good idea to start with the smallest components to simplify mounting.<br>
So, start with the resistors and diodes:
<ul class="CL">
<li>R1, R3, R5, R6, R8, R10, R11, R13, R15, R17 = 220 Ohm
</li><li>R4, R9 = 1k
</li><li>R2, R7 = 4.7k
</li><li>R12, R14, R16, R18, R19, R20 = 100k
</li><li>D1, D2 = 1N4148
<ul>
      </ul></li></ul></td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_midi_io_2.jpg" width="280" height="124" border="0" alt="Continue with caps and LEDs: C1, C2 = 100 nF C3, C4, C5, C6 = 10 uF (El.Caps - polarity!"></td>
      <td class="TABCOLOR2">Continue with caps and LEDs:
<ul class="CL">
<li>C1, C2 = 100 nF
</li><li>C3, C4, C5, C6 = 10 uF (El.Caps - polarity! Plus leg show to border)
</li><li>the 4 LEDs at J3..J6 don't need sockets.<br>
Take care for the polarity! Anode (the long leg) shows to the right side!
</li></ul>
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_midi_io_3.jpg" width="280" height="123" border="0" alt="Mount the IC sockets"></td>
      <td class="TABCOLOR2">Mount the IC sockets
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_midi_io_4.jpg" width="280" height="131" border="0" alt="And then the DIL Headers and MIDI Sockets"></td>
      <td class="TABCOLOR2">And then the DIL Headers and MIDI Sockets
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_midi_io_5.jpg" width="280" height="132" border="0" alt="And finally put the ICs into the sockets: IC1, IC2 = 6N138 IC3, IC4 = 74HC00"></td>
      <td class="TABCOLOR2">And finally put the ICs into the sockets:
<ul class="CL">
<li>IC1, IC2 = 6N138
</li><li>IC3, IC4 = 74HC00
</li></ul>
      </td>
    </tr>
  </table></dd>
  </dd>
</dl>

<div><img src="mbhp/mbhp_midi_io_chain.jpg" width="550" height="174"></div>

Two MBHP_MIDI_IO modules connected to J11E of the [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) module in a chain.
<dl>
  <dt><h2>  Board Modification for 3.3V based MIDI outputs </h2></dt>
  <dd><p class="DESC">If you are planning to use this module for a microcontroller which outputs MIDI OUT at 3.3V level (such as the <a href="mbhp_core_lpc17.html">MBHP_CORE_LPC17</a> module), please change the R3, R5, R8 and R10 resistor values to 47 Ohm, and connect J1:Vd to 3.3V instead of 5V!<br>
This measure is not required for microcontrollers which output 5V, or where MIDI output (Tx) pins can be configured in open drain mode.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Credits </h2></dt>
  <dd><p class="DESC">Thanks to Tim aka. SmashTV for the great idea to chain two MBHP_MIDI_IO modules by using a special J1/J2 pin encoding. He also created the PCB layout. PCBs are available in <a href="https://modularaddict.com/manufacturer/midibox" target="_blank">Modular Addict's MIDIbox Shop</a>.</p><p>
  </p></dd>
</dl>

<!-- FOOTER -->
