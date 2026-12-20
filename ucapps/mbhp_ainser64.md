<!-- HEADER 3 MBHP_AINSER64 Module -->

# MIDIbox Hardware Platform, AINSER64 Module

<div><img src="mbhp/mbhp_ainser64.jpg" width="550" height="448"></div>

MBHP_AINSER64 is the successor of the [MBHP_AIN](mbhp_ain.html) module and only supported by [MIOS32](mios.html)!

[MBHP_AINSER8](mbhp_ainser8.html) is a reduced version without 1-to-8 multiplexers and on-board VR.

It is based on the 8-channel ADC MCP3208 from <a href="https://www.microchip.com" target="_blank">Microchip</a> and 8 4051 multiplexers so that up to 64 analog inputs are available. They can be used to scan pots and/or faders with 12bit resolution between 0 and 5V.

The accuracy and especially the signal/noise ratio is much better compared to the internal ADCs of STM32 or LPC17 for insignificantly higher costs (+ 3 EUR).

Another advantage is the improved scalability. While with the previous [MBHP_AIN](mbhp_ain.html) module the maximum number of scannable inputs was limited by the number of on-chip ADC channels, the new approach allows to access multiple MBHP_AINSER64 and MBHP_AINSER8 modules from the same microcontroller.

The ADC is accessed via SPI (e.g. J19 of the [MBHP_CORE_LPC17](mbhp_core_lpc17.html) or [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) module). An additional 74HC595 is accessed via SPI as well to control the 4051 multiplexers and the "link status" LED which is helpful for troubleshooting the module connections.

Multiple MBHP_AINSER64 (or MBHP_AINSER8) modules are connected to J19 in parallel, and accessed by strobing dedicated chip select lines. J19 provides two chip selects (called "RC1" and "RC2"), if more modules should be scanned, common IO pins could be used for the same purpose (e.g. available at J5). To programmers: alternatively, AINSER64 modules could be chained, or a 3-to-8 MUX could be used for accessing 8 modules via 3 IO pins of the microcontroller.

Accuracy: if directly powered from the [MBHP_CORE_LPC17](mbhp_core_lpc17.html) module, values are jittering by ca. +/-1..2 LSBs (for comparison: the on-chip ADCs of STM32 and LPC17 are jittering by at least +/- 16). Accordingly, the effective resolution which can be used for MIDI controller purposes is 10 bit. Such a high resolution is especially useful for PitchBender and NRPN messages.

The jitter is around +/- 1 LSB if the module is externally powered via J1, on the other hand this option is only interesting for applications where a slightly higher resolution does really matter, or if multiple MBHP_AINSER64 modules are used with low resistance pots (1k) so that the power can't be supplied by an USB (hub) anymore.

Usually powering the module via USB (provided at J19 by the core module) is sufficient. It's recommended to use a "selfpowered" USB Hub like <a href="https://www.reichelt.de/USB-Hubs/MAXXTRO-MX-UAP/index.html?;ACTION=3;LA=444;GROUP=EU3;GROUPID=4831;ARTICLE=99781;START=0;SORT=artnr;OFFSET=16;SID=11TVLbZ38AAAIAAG9MIgIec1e46ae3eb4fc2fe4e011f269170227" target="_blank">this one from Reichelt</a>. It also decouples the power from the (noisy) PC supply, and allows to run the MIDIbox without a PC connection.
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
      <td class="TABCOLOR2"><i>MBHP_AINSER64_V1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_ainser64.pdf">mbhp_ainser64.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_ainser64_v1.brd">mbhp_ainser64_v1.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_ainser64_v1.png">mbhp_ainser64_v1.png</a></td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_ainser64_orderlist.txt">mbhp_ainser64_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_ainser64_interconnections.pdf">mbhp_ainser64_interconnections.pdf</a></td>
      <td class="TABCOLOR2">18k</td>
      <td class="TABCOLOR2">Interconnection diagram between MBHP_CORE_LPC17 and two MBHP_AINSER64 modules</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the AINSER64 module:
  <dd></dd></p><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Name</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>No. of pins</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J1</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">Optional connection to a powersupply unit (PSU). A 7V-10V transformer, or a wall adapter could be used. At least 500 mA is recommended if 1k pots are used, and 50 mA if 10k pots are used.<br>
       Jumper J5 has to select the "Ext." routing if the analog domain should be powered by the external source.<br>
       Note that the prefered solution is to power the module via J2 (resp. via the USB supply of the MBHP_CORE_LPC17 or MBHP_CORE_STM32F4 module). The external supply option is only provided for the case that the USB based power source is too weak to supply the module.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J2</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">Serial input which is usually connected to J19 of the MBHP_CORE_LPC17 module.<br>
    </td></tr>
    <tr>
      <td class="TABCOLOR2">J3</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">Serial output which could be used to chain multiple MBHP_AINSER* modules.<br>
      <b>Please note: the standard AINSER driver for MIOS32 doesn't support this method!</b> Instead it expects that multiple modules are connected to J19 in parallel, and that they are using dedicated chip select lines (selected via jumper J4)!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J4</td>
      <td class="TABCOLOR2">3</td>
      <td class="TABCOLOR2">A jumper has to be connected to this port to select the first or second chip select line of J2 for accessing the ADC.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J5</td>
      <td class="TABCOLOR2">3</td>
      <td class="TABCOLOR2">A jumper has to be connected to this port to select the voltage source for the analog domain (ADC, 4051 multiplexers and pots). With "dig." power will be supplied via the serial port J2, with "ext." power can be supplied via J1</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J6..J13</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">8 * 8 analog inputs and 5V (=Vd) / Ground (=Vs) connections.<br>
      <b>Please note:</b> all unused analog inputs have to be clamped to ground (Vss), otherwise your MIDIbox will send out a lot of random MIDI events!</td>
    </tr>
  </table></dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide</h2></dt>
  <dd>
  <dd><table cellspacing="2" cellpadding="2">
    <tr>
      <td><img src="mbhp/mbhp_ainser64_1.jpg" width="280" height="347" border="0" alt="It's always a good idea to start with the smallest components to simplify mounting, So: start with the sockets!"></td>
      <td class="TABCOLOR2">
It's always a good idea to start with the smallest components to simplify mounting, So: start with the sockets!
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ainser64_2.jpg" width="280" height="342" border="0" alt="Thereafter solder following components: R1 = 10 Ohm R2, R3, R4 = 470 Ohm C4, C6, C7 = 100 nF C5 = 10 uF (check the..."></td>
      <td class="TABCOLOR2">
Thereafter solder following components:
<ul class="CL">
  <li>R1 = 10 Ohm
  </li><li>R2, R3, R4 = 470 Ohm
  </li><li>C4, C6, C7 = 100 nF
  </li><li>C5 = 10 uF (check the polarity!)
  </li><li>Yellow "Analog Supply" LED (polarity! Long leg is + (Anode))
  </li><li>Red "Digital Supply" LED (polarity! Long leg is + (Anode))
  </li><li>Green "Link" LED (polarity! Long leg is + (Anode))
</li></ul>
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ainser64_3.jpg" width="280" height="336" border="0" alt="Now mount the 2x5 DIL Headers, 3-pin SIL headers for chip select and analog supply, and put the ICs into the sockets."></td>
      <td class="TABCOLOR2">
Now mount the 2x5 DIL Headers, 3-pin SIL headers for chip select and analog supply, and put the ICs into the sockets.<br>
Important: the jumpers have to be stuffed to get the module working!<br>
Usually J4 selects Chip Select line 1, and J5 selects the "Dig." option for analog supply.<br>
If the "Ext." supply option is desired (normaly not), solder the additional caps, voltage regulator and the rectifier.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ainser64_4.jpg" width="280" height="210" border="0" alt="Before testing the module, it's very important that all unusued analog inputs are clamped to ground!."></td>
      <td class="TABCOLOR2">
Before testing the module, it's very important that <b>all unusued analog inputs are clamped to ground!</b>.<br>
This could be done with "dummy plugs" as shown in this picture. It connects the A0..A7 pins with Vs (Ground). Vd is open (never connected it to Vs, because it will cause a short circuit!)
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ainser64_5.jpg" width="280" height="210" border="0" alt="Alternatively the 4051 of an unusued ADC channel could be removed, and a cable between Pin #3 and #8 could connect all 8..."></td>
      <td class="TABCOLOR2">
Alternatively the 4051 of an unusued ADC channel could be removed, and a cable between Pin #3 and #8 could connect all 8 multiplexed channels to ground.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ainser64_6.jpg" width="280" height="210" border="0" alt="The cable could also be soldered at the bottom of the board if you don't plan to use the appr. inputs."></td>
      <td class="TABCOLOR2">
The cable could also be soldered at the bottom of the board if you don't plan to use the appr. inputs.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ainser64_7.jpg" width="280" height="235" border="0" alt="Finally connect your finished AINSER64 module to J19 of the core module with a ribbon cable."></td>
      <td class="TABCOLOR2">
Finally connect your finished AINSER64 module to J19 of the core module with a ribbon cable.<br>
This can be done during runtime ("hot plug&amp;play"), a reboot isn't required.
      </td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Testing</h2></dt>
  <dd>
<p class="DESC">After J2 of the AINSER64 module has been connected to J19 of the core module, the red "digital supply" LED should turn on. If it stays off, check the voltage between the Vs and Vd pin of J2 with a multimeter, it should be ca. 5V. Yes: check that the LED has been soldered with the right polarity (the long leg is anode and should be soldered with the pin which is marked with +).</p>
<p class="DESC">The yellow "analog supply" LED is turned on as well independent from J5 jumper selection. It will turn off if there is a short circuit in the analog voltage domain (e.g. caused by a badly connected pot).</p>
<p class="DESC">If the green "link" LED is permanently on or off, it signals, that the application which is running on the core module doesn't access the module. The LED should slowly flash (cheap PWM modulated) with an application which supports the AINSER64 module.</p>
<p class="DESC">So, the next step is to upload an application for testing the analog inputs. <a href="midio128.html">MIDIO128</a> is well suitable for this, as it supports two AINSER64 modules and sends CC events for each analog pin by default without further configuration! The application can be downloaded from <a href="mios32_download.html">this page</a>. Upload it to the core module with <a href="mios_studio.html">MIOS Studio</a> as usual.</p>
<p class="DESC">The green "link" LED should flash now, and CC events should be visible in the MIDI IN monitor of MIOS Studio whenever a pot/fader connected to an analog input is moved.</p>
<p class="DESC">Sidenote (for the case this isn't obvious to you): the outer pins of a pot have to be connected to +5V (Vd) and Ground (Vs) - this voltage is available at each J6..J13 port. The middle pin of the pot has to be connected to one of the A0/A1/...A7 pins of J6..J13.</p>
<p class="DESC">Please keep also in mind that all unusued analog inputs have to be clamped to ground, otherwise the application will flood the MIDI monitor with random CC values!</p>
<p class="DESC">At the <a href="mios32_download.html">MIOS32 Download Page</a> you will also find a diagnosis application which measures the jitter for each analog input. It allows to check the quality of the power supply that you are using. After the upload of "ainser_jitter_mon" the MIOS Terminal will periodically output the minimum and maximum value which has been converted in between 1 second (1000 samples) + the difference (-> the jitter):
</p><p></p><div><img src="mbhp/mbhp_ainser64_jittermon.png" width="802" height="456"></div>
<p class="DESC">The monitor displays the 8 conversion results of a given 4051 multiplexer.<br>
Most important terminal commands:
</p><ul class="CL">
  <li><i>check_module:</i> type "check_module 1" to check the first module, or "check_module 2" to check the second module
  </li><li><i>check_mux:</i> type "check_mux 1" ... "check_mux 8" to select the 4051 multiplexer:<br>
1=J6, 2=J7, 3=J8, 4=J9, 5=J10, 6=J11, 7=J12, 8=J13
  </li><li><i>help:</i> to display all available commands
  </li></ul></dd>
</dl>

<!-- FOOTER -->
