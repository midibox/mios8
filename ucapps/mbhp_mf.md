<!-- HEADER 3 MBHP MF Module -->

# MIDIbox Hardware Platform, Motorfader Module

<div><img src="mbhp/mbhp_mf.jpg" alt="MBHP MF Module" width="600" height="370"></div>

**This module is [expired](mbhp_expired.html), as a better and less expensive solution has been developed: [MBHP_MF_NG](mbhp_mf_ng.html)**

The MF module allows the [CORE](mbhp_core.html) to control 8 motorfaders (or motorpots) with up to 10-bit resolution. Note that not each type of motorfader is qualified for this module, the details are described below.

<!-- TOC -->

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
      <td class="TABCOLOR2"><i>MBHP_MF_V1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_mf.pdf">mbhp_mf.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_mf_v1.brd">mbhp_mf_v1.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_mf_v1.gif">mbhp_mf_v1.gif</a></td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_mf_orderlist.txt">mbhp_mf_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_mf_interconnections.pdf">mbhp_mf_interconnections.pdf</a></td>
      <td class="TABCOLOR2">8k</td>
      <td class="TABCOLOR2">connection diagram for the MF module</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_din_touchsensors.pdf">mbhp_din_touchsensors.pdf</a></td>
      <td class="TABCOLOR2">4k</td>
      <td class="TABCOLOR2">connection diagram for the touch sensor detection</td>
    </tr>
  </table></dd>
</dd></dl>

[List of components](mbhp/mbhp_mf_orderlist.txt)
<dl>
  <dt><h2>  History </h2></dt>
  <dd>
  <p class="INFO">The development of the MF driver has a long history. Here an overview which should document the progress from a very experimental state to the current solution:</p>
  <ul class="CL">
    <li>first experiments were started in October 2001 by Rasmus and Arne. They used some analog circuirity to realise a feedback control loop.<br>The schematics of this first approach can be downloaded from <a href="mbhp/mf/mf_comp_release2.gif">this location</a>. Note that this unit is not supported by any officially released MIDIbox firmware - it has only be published for learning purposes!<br>Basically it exists of a DAC which receives the target value from the PIC software. The DAC converts this digital value to an analog voltage, which is forwarded to a comparator unit. The comparator compares the reference voltage with the current voltage delivered by the fader wiper, and outputs two signals: one for "fader position too low", and another for "fader position too high". These signals are connected to the TC4427 H-Bridge, which supplies the power and controls the spin direction until the motor reaches the target position, so that both status signals are 0 (see also <a href="https://www.robotroom.com/HBridge.html" target="_blank">David Cook's page</a>, where more informations about H-Bridges can be found).</li>
    <li>disadvantage of this circuit was the complexity. A separate unit was required for each fader, the part costs and area consumption was dramatically high. Early enough, before the first release, we fortunately found out, that the DAC and comparator circuit can be completely replaced by software. The firmware had been changed, so that the comparison was made after the AD conversion. The output signals "fader position too high" and "..too low" were now directly provided by the PIC, so that only the H-Bridges were required anymore. The two signals were shifted out to a 74HC595 register, in theory it was possible to control any number of faders with a single PIC in this way, however, in practice it was limited by the maximum number of analog inputs (64)</li>
    <li>later a hysteresis loop had been added to the firmware in order to prevent the unstable state, where the fader is very close to the target position, but never reaches it exactly, and therefore oscillates around this position. This hysteresis feature has been replaced by the so called "deadband" in the meantime - this is a threshold value which defines the area of a value range where mismatches are ignored. The mathematical term:<br>"target_position_reached = ABS(target_position-current_position) < deadband"</li>
    <li>the next step was the implementation of concurrent motor control, which not only allows to recall snapshots, but to move the faders in realtime when new target positions are sent by the automation engine of the host application (MIDI sequencer). Concurrent movements are very timing critical, since the analog fader values have to be measured and compared consecutively by an interrupt driven timer --- very fast! Therefore it wasn't possible anymore to control more than 8 faders with a single PIC. However, this drawback is acceptable when the price of a PIC is compared to the price of 8 motorfaders.</li>
    <li>the motor control was still not perfect. Sometimes the faders were moved so fast, that they exceeded the deadband, even on multiple "retries" (note that the deadband defines the effective resolution). The solution was to slow down the motors once they reached the deadband. This motor speed control can be achieved with pulse width modulation (PWM): than shorter the distance between current and target position, than lower the duty cycle of the signals which control the H-Bridge.</li>
    <li>the big problem with PWM is, that it produces an additional buzzing noise (it's exactly the same noise which makes commercial (low-quality) motorfader controllers so loud). There are two ways to overcome this problem: either the PWM period frequency has to be increased to a non-audible range, or it has to be decreased, so that the noise doesn't sound so annoying. Faster PWM with higher resolution is not possible with the PIC solution that I've implemented, since it requires a dedicated internal capture &amp; compare peripheral for each motorfader.<br>
Therefore in MIOS V1.8 I choosed the alternative solution - I slowed down the PWM and made the PWM period as well as the duty cycle configurable for the user, so that it can be justified for different fader types and MF voltages:<br>
<div><img src="mbhp/mf/mbmf_pwm_settings.gif" width="320" height="379"></div><br>
The MF driver switches automatically to PWM mode, once the distance between current and target position is less than 10% of the value range (value found during experiments with different fader types). In earlier implementations, the PWM duty cycle was varied depending on the distance, but it turned out that this leads to uncontrollable effects due to an increased number of parameters which influence the motor driver (parameters which are not always transparent to the user).<br>Sidenote: two different Duty Cycles have to be specified, one for upward moves, another for downward moves. The reason is, that I noticed different speeds depending on the fader direction, which can be compensated with these different duty cycles.</li>
   <li>during the development of the overworked MIOS V1.8 driver I had the idea for another interesting improvement of the motor control algorithm: when the width of the deadband is varied depending on the time where the fader is within the deadband, it is possible to slow down the fader very early, so that it (mostly) doesn't "overshoot" the target position. <br>This is a very dynamic process, therefore I've created a diagram based on measuring results which are optionally logged in SRAM when the MF driver is active:<br>
<div><img src="mbhp/mf/mf_dynamic_deadband_dsc.gif" width="320" height="199" alt="This is a very dynamic process, therefore I've created a diagram based on measuring results which are optionally logged in..."></div></li>
   </ul>
   </dd>
</dl>

<dl>
  <dt><h2>  Current State </h2></dt>
  <dd>
  <p class="INFO">The MIOS V1.8 driver is currently the most satisfying implementation thanks to the adjustable low-frequency PWM, and the dynamic deadband feature. However, there is still room for improvements, but I must highlight that they cannot be realized with the CORE/MF hardware:</p>
  <ul class="CL">
    <li>there is a silent, but audible buzz-noise, which gets louder than more faders are moving at the same time. The only measure to reduce this noise is the use of high-frequency PWM (like mentioned above), but this requires a different microcontroller with at least eight high-resolution capture &amp; compare units, or a dedicated microcontroller for each fader.</li>
    <li>I noticed slight differences in the motor response of my ALPS faders, although they have been purchased at the same time (so that it can be assumed that they are from the same "batch"). 5 of 8 faders can be controlled exactly with v_mf = 7.0V, but the response of the remaining 3 faders is better with lower or higher voltages (6.5V..7.5V). A possible solution would be a dedicated voltage regulation for each motorfader.</li>
    <li>motorfaders with "coreless motors" cannot be controlled with this solution. The power consumption of coreless motors is significantly higher, so that the TC4427 will be overloaded (motor voltage drops to less than 5V). Another problem is, that with higher currents the motor gets so fast, that the changing positions cannot be sampled often enough.<br>In other words: the MF driver approach is absolutely unsufficient for this type of motors, and there is no way to overcome this problem with changes in the MF hardware or MIOS driver. Coreless motors require a different concept, which I don't plan to develop by myself (I don't use such faders).</li>
   </ul>
   </dd>
</dl>

<dl>
  <dt><h2>  Qualified Motorfaders </h2></dt>
  <dd>
  <p class="INFO">Another important point which should be highlighted here is that not every motorfader is qualified for the MIOS driver. In fact only three types have been found yet which are working ok, all other tested motorfaders cannot be controlled properly.<br>If you are planning to use a motorfader which is not listed here, please test a sample first (don't buy them all at once!) and inform me, respecively the MIDIbox community, about the results.</p>
  <table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Type Number</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2" rowspan="2"><span class="NORM"><b>ALPS<br>RSAON11M9</b><br><i>OK</i></span></td>
      <td class="TABCOLOR2"><img src="mbhp/mf/final/rsaon11m9.jpg" width="319" height="101" align="left">acceptable noise<br>good response<br>with touch sensor!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><img src="mbhp/mf/final/rsaon11m9.gif" width="319" height="248" align="left">Reaches the target position after ca. 200 mS (worst case).<br>Adequate settings:<br>v_mf = 7.5V,<br>PWM Period: 3,<br>Duty Cycle: 1<br>(<a href="mbhp/mf/final/rsaon11m9.gif">full view</a>)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2" rowspan="2"><span class="NORM"><b>PANASONIC<br>EVANMKP08B14</b><br><i>OK</i></span></td>
      <td class="TABCOLOR2"><img src="mbhp/mf/final/evanmkp08b14.jpg" width="319" height="94" align="left">silent<br>fast response (sometimes too fast), very good value, unfortunately no touch sensors!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><img src="mbhp/mf/final/evanmkp08b14.gif" width="318" height="251" align="left">Reaches the target position after ca. 200 mS (worst case).<br>Adequate settings:<br>v_mf = 7.5V,<br>PWM Period: 3,<br>Duty Cycle: 1<br>(<a href="mbhp/mf/final/evanmkp08b14.gif">full view</a>)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2" rowspan="2"><span class="NORM"><b>ALPS<br>RSAOK11VP</b><br><i>:-/</i></span></td>
      <td class="TABCOLOR2"><img src="mbhp/mf/final/rsaok11vp.jpg" width="321" height="128" align="left">similar to RSAON11M9, but more expensive and<br>very loud!!!<br></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><img src="mbhp/mf/final/rsaok11vp.gif" width="318" height="248" align="left">Reaches the target position after ca. 200 mS (worst case).<br>Adequate settings:<br>v_mf = 7.5V,<br>PWM Period: 6,<br>Duty Cycle: 2<br>(<a href="mbhp/mf/final/rsaok11vp.gif">full view</a>)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2" rowspan="2"><span class="NORM"><b>ALPS<br>RSAOK11W</b><br><i>:-(</i></span></td>
      <td class="TABCOLOR2"><img src="mbhp/mf/final/rsaok11w.jpg" width="321" height="125" align="left">high quality fader, but due to coreless motor not qualified for MBHP_MF module and MIOS driver<br></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><img src="mbhp/mf/final/rsaok11w.gif" width="318" height="251" align="left">Reaches the target position after ca. 500 mS due to overloaded TC4427. Would move much faster with additional MOSFET driver.<br>Used settings:<br>v_mf = 7.5V,<br>PWM Period: 0,<br>Duty Cycle: 0<br>(<a href="mbhp/mf/final/rsaok11w.gif">full view</a>)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2" rowspan="2"><span class="NORM"><b>Penny&amp;Giles<br>PGF6100</b><br><i>:-(</i></span></td>
      <td class="TABCOLOR2"><img src="mbhp/mf/final/pgf6100.jpg" width="320" height="175" align="left">high quality fader, but due to coreless motor not qualified for MBHP_MF module and MIOS driver<br></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">due to high power consumption it wasn't possible to control the motor properly with the MBHP_MF module</td>
    </tr>
  </table>
  <ul class="CL">
  <p class="INFO">Motorpots have also been tested with the MIOS MF driver (ALPS 10KBX2). They are working without problems, since they are very slow compared to faders.</p>
   </ul></dd>
</dl>

<dl>
  <dt><h2>  Availability of Motorfaders</h2></dt>
  <dd>
   <ul>
      <li><a href="http://www.allelectronics.com/cgi-bin/category.cgi?category=search&item=MSP-10K&type=store" target="_blank">PANASONIC #EVANMKP08B14</a> at <a href="http://www.allelectronics.com" target="_blank">All Electronics Corp./USA</a> for around US $7</li>
      <li><a href="http://www.alps.de" target="_blank">ALPS Fader #RSAON11M9</a> at <a href="https://www.albs.de" target="_blank">albs ALLTRONIC/Germany</a> for around EUR 20</li>
      <li><a href="https://www.deltron-emcon.com/jkcm/default.aspx?pg=14" target="_blank">ALPS Fader #RSAON11M9</a> at <a href="https://www.deltron-emcon.com/jkcm/default.aspx?pg=14" target="_blank">Deltron Roxburgh/UK</a> for around £10</li>
      <li><a href="https://www.conrad.com/" target="_blank">ALPS Fader RSAON11M9, ordering number #442081-07</a> at <a href="http://www.conrad.cm/" target="_blank">Conrad</a> for around 23 EUR</li>
   </ul>
   </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd><table cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="mbhp/mbhp_mf_1.jpg" width="280" height="230" border="0" alt="Start with soldering the 13 bridges which save you from creating a 2-layer board."></td>
      <td class="TABCOLOR2">Start with soldering the 13 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules!</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_mf_2.jpg" width="280" height="232" border="0" alt="Mount all components except for the ICs."></td>
      <td class="TABCOLOR2">Mount all components except for the ICs.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_mf_3.jpg" width="280" height="210" border="0" alt="Note that diodes have a direction which has to be taken into account!"></td>
      <td class="TABCOLOR2">Note that diodes have a direction which has to be taken into account!</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_mf_4.jpg" width="280" height="207" border="0" alt="Connect the MF module with the CORE module like described here."></td>
      <td class="TABCOLOR2">Connect the MF module with the CORE module like described <a href="mbhp/mbhp_mf_interconnections.pdf">here</a>.<br>Not shown here: apply power to the modules and check the Vss/Vdd voltage levels before you plug any IC into a socket!</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_mf_5.jpg" width="280" height="210" border="0" alt="MF module connected with CORE and motorfaders."></td>
      <td class="TABCOLOR2">MF module connected with CORE and motorfaders.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Calibration </h2></dt>
  <dd>
    <p class="INFO">Calibration means to find out the best motor voltage (v_mf) and PWM Period/Duty cycle/Deadband settings for your setup. You can get an orientation above ("Qualified Motorfaders"), but it makes sense to optimize the values once the faders are mounted in a case.</p>
    <p class="INFO">The <b>mf_calibration</b> application is available at the <a href="mios_download.html">MIOS download</a> page. Once it has been uploaded, you can use the first fader to move all other faders at once. The calibration values are displayed on the LCD, and they can be changed with button #1-16 (the first 16 buttons which are connected to the first DINX4 module). Once you found the best settings, you can enter them into the main.asm (or main.h) file of the appr. application that you are planning to use with your hardware (like MIDIbox MF, MIDIbox LC, MIDIbox MM, etc...).</p>
    <p class="INFO">Sidenote to the deadband values: than higher the values, than lower the effective resolution.</p>
    <p class="INFO">The AIN deadband limits the resolution of values which are reported to the application (USER_AIN_NotifyPinChange hook). For applications which are working with 7bit MIDI events (e.g. MIDIbox MF), an AIN deadband of 7 <b>must</b> be specified (Note: 7 doesn't stand for 7bit, but for a deadband of +/- 7. Since MIOS works with 10bit internally, it means that changes within the "3bit - 1" range (2^3-1) are ignored).<br>All other motorfader applications are using special protocols which support higher resolutions, therefore a lower AIN deadband makes sense. A deadband of 0 results to jittering values (see also <a href="http://www.avishowtech.com/midibox/wiki/index.php/Question%20and%20Answers#QA19" target="_blank">#QA19 of the MIDIbox FAQ</a>), therefore 1..3 should be preferred.</p>
    <p class="INFO">Details reg. the MF deadband can be found above. Due to the dynamic deadband feature, this value is not so important anymore. It defines the final deadband which is used at the last state before the MF driver doesn't retry to adjust the position anymore. MF Deadband = 1 is a save value!</p>
    <p class="INFO">The <b>mf_direct_control</b> application is a special program which doesn't use the MF driver at all, but allows you to move up/down the faders directly with button #1-16. This helps to debug the connections to the faders.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Touch Sensors </h2></dt>
  <dd>
  <p class="INFO">Most motorfaders have integrated touch sensors, which can be used to send special MIDI events to the host application (e.g. to control the automation), and which are used to suspend the motor driver when a fader is moved manually.</p>
  <p class="INFO">All MIDIbox applications which support motorfaders provide three different touch sensor modes. The mode has to be selected in the main.asm or main.h file:</p>
    <ul class="CL">
      <li><b>Mode 0:</b> touch sensor events (pressed/depressed) are only forwarded to the host program (MIDI events)</li>
      <li><b>Mode 1:</b> like mode 0, but additionally the motors are suspended by MIOS, so that they are not moved so long as the touch sensor is pressed</li>
      <li><b>Mode 2:</b> like mode 0+1, additionally no fader move will be reported to the host application (no MIDI event) so long the touch sensor is <b>not</b> pressed.</li>
    </ul>
  <p class="INFO">Mode 1 is mostly the default setting to avoid circular troubleshooting requests in the MIDIbox forum from people who don't read this information before starting the application - the faders wouldn't send MIDI events if no touch sensors are connected, or if they are not working properly.</p>
  <p class="INFO">Mode 2 should be the preferred setting once the touch sensors are working properly. The big advantage is, that the faders won't send events due to case vibrations or any other jitter source.</p>
  <p class="INFO">Also the touch sensitivity can be specified. Than higher the value, than more sensitive the sensor inputs. 3 is normaly a save setting.</p>
  <p class="INFO">The schematic for touch sensors is located <a href="mbhp/mbhp_din_touchsensors.pdf">here<a></a>. Note that the sensors are connected to a common DINX4 module. The 10k pull-up resistors at the appr. input pins have to be removed (!), and there are 8 additional 47k resistors which are going to J14 of the core module. The J14 pin periodically sends short pulses to probe the capacitance at the sensor. Once the sensor is touched, the capacitance will increase, this stretches the pulses at the DIN pins, and this effect will be determined by the MIOS SRIO driver. More details can be found in <a href="https://www.midibox.org/forum/index.php?topic=1544.0" target="_blank">this forum article</a>.</a></p>
  </dd>
</dl>

<dl>
  <dt><h2>  Credits </h2></dt>
  <dd>
    <p class="DESC">Thanks to Rasmus (<a href="mailto:rasmail@mail.dk">rasmail@mail.dk</a>) and his friend Arne who made most of the preworking stuff. They found the basic concepts and experimented with the analog parts. Especially Rasmus' tests and suggestions were very helpfull during the brainstorming and rapid prototyping phase. :)</p>
    <p class="DESC">Also thanks to <a href="mailto:david@robotroom.com">david@robotroom.com</a> for his excellent course in H-Bridges at <a href="https://www.robotroom.com/HBridge.html" target="_blank">www.robotroom.com/HBridge.html</a>.</p>
    <p class="DESC">Thanks to Steven C. who donated a Panasonic motorfader for testing purposes.</p>
    <p class="DESC">Thanks to <a href="https://www.albs.de" target="_blank">albs.de</a> - they lent me a RSAOK11VP and RSAOK11W sample for testing purposes.</p>
  </dd>
</dl>

**This module is [expired](mbhp_expired.html), as a better and less expensive solution has been developed: [MBHP_MF_NG](mbhp_mf_ng.html)**

<!-- FOOTER -->
