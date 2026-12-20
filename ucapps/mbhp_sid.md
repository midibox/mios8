<!-- HEADER 3 MBHP SID Module -->

# MIDIbox Hardware Platform, SID Module

<div><img src="mbhp/mbhp_sid_v3.jpg" width="550" height="388"></div>

More informations regarding the SID module can be read on the [MIDIbox SID](midibox_sid.html) page, here just only the technical informations are listed.

Unlike the common SID synthesizer implementations I decided to connect the SID with a serial link to port J10 of the [Core](mbhp_core.html) module via shiftregisters. The latency for every access is below 50 uS, so differences to a parallel bus connection cannot be regognized. The advantage of this method is an easier handling for the (still) unexperienced user and the high reliability.

The module requires a second power supply which delivers clean and stable 12V for the audio section of the 6581 chip. The current drain is below 100 mA, so the smaller "lite"-version of the 7812, the 78L12 can be optionally used as voltage regulator. If you plan to utilise a 8580 instead of the 6581, 9V are required instead - so replace the 78L12 by a 78L09 (or 7809...) in that case. Note that the original C=64 power supply unit can be used for the SID module, although it only delivers 9V AC - the 5V DC which is are also delivered this PSU shifts the voltage to 14V (see schematics below). If you don't want to use the C64 PSU, you can power both modules with the same transformer or wallwart for both modules. 14-15V AC (!!!before!!! the regulation unit) are required for a good and noiseless sound.

The SID has to be clocked at 1 MHz. As clock source **the PWM output of the PIC has to be used (Core::J7:SO/PIC Pin #17)**. The usage of the oscillator found in older pictures is not recommended anymore, since it can lead to problems (details are described in <a href="https://www.midibox.org/forum/index.php?topic=5748.0" target="_blank">this forum article</a>).\
Note that only the redesigned layout of the MBHP_SID module provides a terminal for this connection. If you've built a module based on the \_v2 layout, you need to solder an additional cable between the CLK input of the SID and Core::J7:SO/PIC Pin #17.

An Audio Out and In can be found on the module. The function of the small transistor behind the SID Output isn't to amplify the signal, but to save the SID chip from any damage - so, never bypass this protection! If you are not able to find a BC547, just take any other "general purpose NPN" transistor - take care for the pinning! The SID also provides an Audio IN which allows external audio signals to be mixed with the SID output and to be processed through the 12db multimode filter.

The two caps between Pin 1/2 and 3/4 of the SID are required for the filter. The ideal values may differ with the SID version you are using, so it's possibly a good idea not only to purchase the recommended 470 pF caps for 6581, 22nF caps for 8580 (which have been taken from the original schematics), but also some other pairs: 1nF, 2.2nF, 4.7nF, 6.8nF - just to check for any better results.

The printed circuit board has been designed in a way which allows to stack CORE and SID module, so that both boards don't require much more place than a cigarette packet (just for the case that you plan to use multiple modules for a stereo or quattro SID system :)

If you are interested: here an <a href="http://interview.sonikmatter.com/data/bob_yannes.php" target="_blank">Interview with Bob Yannes</a> who created the SID chip 20 years ago and later co-founded the synthesizer company Ensoniq can be found.
<dl>
   <dt><h2>  MBHP_SID_V2 </h2></dt>
   <dd>
<p class="DESC">In the meantime, the SID module has reached it's third version. There are some minor improvements in the circuit and layout. However, the old modules can still be used. For the convenience of users who haven't populated an old board yet, a <a href="mbhp_sid_old.html">special webpage</a> has been created which contains the old documentation.</p>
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
      <td class="TABCOLOR2"><i>MBHP_SID_V3</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_sid_v3.pdf">mbhp_sid_v3.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_sid_v3.brd">mbhp_sid_v3.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_sid_v3.gif">mbhp_sid_v3.gif</a></td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_sid_orderlist.txt">mbhp_sid_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_sid_c64_psu.pdf">mbhp_sid_c64_psu.pdf</a></td>
      <td class="TABCOLOR2">5k</td>
      <td class="TABCOLOR2">How to connect the C64 power supply unit with the core and SID module</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_4xsid_c64_psu_optimized.pdf">mbhp_4xsid_c64_psu_optimized.pdf</a></td>
      <td class="TABCOLOR2">5k</td>
      <td class="TABCOLOR2">How to connect the C64 power supply unit to <a href="midibox_sid_csB.html">MIDIbox SID V1 CS Step B</a> (optimized version for best signal/noise ratio)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_8xsid_c64_psu_optimized.pdf">mbhp_8xsid_c64_psu_optimized.pdf</a></td>
      <td class="TABCOLOR2">5k</td>
      <td class="TABCOLOR2">Same for MIDIbox SID V2 (stereo SIDs, optimized version for best signal/noise ratio)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.waitingforfriday.com/index.php/Commodore_SID_6581_Datasheet" target="_blank">Commodore_SID_6581_Datasheet</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Link to 6581 datasheet. It has been reproduced by Simon Inns based on an original copy and is much better readable than PDF files that you can find in the net.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the SID module:</p>
  <dd><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Name</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>No. of pins</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J1</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">Connection to the powersupply. Either the output of a 15V transformer, or a wall adapter can be used. 100 mA is recommended. AC or DC doesn't matter, since the rectifier behind J1 converts to DC anyhow. Also the polarity has not to be taken into account. </td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J2</td>
      <td class="TABCOLOR2">8</td>
      <td class="TABCOLOR2">J2 supplies the SID module with 5V from the core module and receives the serial signals. Please note that for best signal-noise ratio, it makes sense to connect the +5V/Ground pins directly to J2 of the core module like shown in these schematics: <a href="mbhp/mbhp_sid_c64_psu.pdf">mbhp_sid_c64_psu.pdf</a> and <a href="mbhp/mbhp_4xsid_c64_psu_optimized.pdf">mbhp_4xsid_c64_psu_optimized.pdf</a>
. </td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J3</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">The Audio Out of the SID module (see description above).</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J4</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">The Audio In of the SID module (see description above).</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Used Components </h2></dt>
   <dd>
<p class="DESC">Here a list of the used components. A complete orderlist for <a href="https://www.reichelt.de" target="_blank">Reichelt</a> can be found <a href="mbhp/mbhp_sid_orderlist.txt">here</a>, Mouser partlist for the US: see <a href="http://mbhp.coinoptech.com" target="_blank">SmashTV's Website</a>, if you have a orderlist for a distributor on your country, feel free publish it on this page!</p>
  <dd><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Part Name</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Value</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">IC1</td>
      <td class="TABCOLOR2">6581 or 8580</td>
      <td class="TABCOLOR2">The famous SID, which unfortunately has been discontinued, but can be cannibalized from any C64. If you don't already own a C64 homecomputer, you will possibly find one on the fleamarket or at <a href="https://www.ebay.com" target="_blank">EBay</a> for some bucks :-)<br>Personally I prefer the 8580 because of the better filter capabilities!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">IC2/IC3</td>
      <td class="TABCOLOR2">74HC595</td>
      <td class="TABCOLOR2">Serial output registers for the reset, address and data inputs of the SID.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">R2</td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2">This source resistor is required for the open-drain output of the SID.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">all others</td>
      <td class="TABCOLOR2">see schematic</td>
      <td class="TABCOLOR2">see schematic</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">DIL</td>
      <td class="TABCOLOR2">SOCKETS</td>
      <td class="TABCOLOR2">Don't forget to buy sockets for the shift registers. 1*28 DIL and 2 * 16 pin DIL sockets are required.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd><table cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="mbhp/mbhp_sid_v3_1.jpg" width="280" height="368" border="0" alt="Start with soldering the 3 bridges which save you from creating a 2-layer board."></td>
      <td class="TABCOLOR2">Start with soldering the 3 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-)</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sid_v3_2.jpg" width="280" height="270" border="0" alt="Mount all the parts with the exception of the three ICs."></td>
      <td class="TABCOLOR2">Mount all the parts with the exception of the three ICs. Apply power to the module and check the voltage level between pin IC1:Vdd(28) and IC1:Vss(14) - it must be 12V for the 6581 SID, 9V for the 8580 SID.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sid_v3_3.jpg" width="280" height="313" border="0" alt="Now connect port J2 of the SID module with port J10 of the core module like described in mbhp_sid_c64_psu.pdf and..."></td>
      <td class="TABCOLOR2">Now connect port J2 of the SID module with port J10 of the core module like described in <a href="mbhp/mbhp_sid_c64_psu.pdf">mbhp_sid_c64_psu.pdf</a> and <a href="mbhp/mbhp_4xsid_c64_psu_optimized.pdf">mbhp_4xsid_c64_psu_optimized.pdf</a><br>Ensure the following voltage levels:<br>
IC1:Vcc(25) - IC1:Vss(14) = 5V<br>
IC2:Vdd(16) - IC2:Vss(8) = 5V<br>
IC3:Vdd(16) - IC3:Vss(8) = 5V<br>
<br>Program <a href="mios.html">MIOS</a> and the <a href="midibox_sid.html">MIDIbox SID firmware</a> into the PIC like described <a href="mios_bootstrap.html">here</a>, stuff the 3 ICs, connect the Audio Out (J3) with your amplifier or mixer and connect your MIDI keyboard, MIDIbox or your computer with the core module.<br>Feel prepared for a long-night/day/week/month jam session with your new friend, the SID! :-)</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Testing </h2></dt>
  <dd>
    <p class="DESC">Most of the details are described in the <a href="midibox_sid_walkthrough.html">MIDIbox SID Walkthrough</a>. Here a summary in short words: once you've uploaded the <a href="midibox_sid.html">MIDIbox SID</a> application, you can play some notes over MIDI channel #1.<br>If you don't hear a sound, upload the sid_testtone application in order to ensure that the core can access the SID module. If you still don't hear a sound, try the mbsid_interconnection_test in order to check if all interconnections between CORE and SID module are working.<br>These three programs can be downloaded from the <a href="mios_download.html">MIOS Download</a> page.</p>
  </dd>
</dl>

<!-- FOOTER -->
