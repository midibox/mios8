<!-- HEADER 3 MBHP MF_NG Module -->

# MIDIbox Hardware Platform, Motorfader NG Module

The MF_NG module is the successor of the [MBHP_MF](mbhp_mf.html) module and has following design targets:
- find a solution to handle high-quality faders like Alps K faders with "coreless" motors
- find a solution for [MBHP_CORE_LPC17](mbhp_core_lpc17.html) which doesn't deliver stable enough ADC conversion results due to the reduced 3.3V voltage range
- find a solution for [MBHP_CORE_LPC17](mbhp_core_lpc17.html) which cannot handle touch sensors properly without heavy CPU load (resp. without an additional external device or microcontroller)
- find a solution which is compatible with PIC based projects for best usability
- find a solution which is DIY friendly and doesn't require additional gear for something which isn't part of the MBHP yet
- find a solution which can be easily tested and troubleshooted (no need to learn new processes)

And this module is the result:
<div><img src="http://www.ucapps.de/mbhp/mbhp_mf_ng_final1.jpg" width="550"></div>

- a dedicated PIC controller controls the motorfaders directly.
- the firmware can be updated via MIDI!
- motorfaders are accessed via MIDI - this allows standalone usage, cascading (to chain multiple modules), and the re-use of existing infrastructure such as [MIOS](mios.html), [MIOS Studio](mios_studio.html) and [MIOS Bootloader](mios_bootstrap.html)
- the module can either be connected to a PC directly, or controlled from a second PIC or STM32 or LPC17 (note that [MBHP_CORE_LPC17](mbhp_core_lpc17.html) has a third and even a fourth MIDI IO port at TTL level so that the available two MIDI IO pairs are still free)
- native support of various protocols (e.g. PitchBender, CCs, even Logic Control and Mackie Control Emulation)
- support for 8 touch sensors
- instead of TC4427 I'm using L293D now - not at least because of the integrated diodes.
- due to the direct motor control connections, the PIC is now able to generate PWM with 50 uS steps for improved motor speed control while a motor is moved
- since the firmware is dedicated for this task, there was enough memory free to integrate advanced features, such as runtime-calibration and motor position tracing which are supported by [MIOS Studio](mios_studio.html):

<div><img src="http://www.ucapps.de/mbhp/mbhp_mf_v3_calib.png" width="702" height="680"></div>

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
      <td class="TABCOLOR2"><i>MBHP_MF_NG</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_mf_ng.pdf">mbhp_mf_ng.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_mf_ng_v1.brd">mbhp_mf_ng_v1.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_mf_ng.png">mbhp_mf_ng.png</a></td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_mf_ng_v1_005.zip">mbhp_mf_ng_v1_005.zip</a></td>
      <td class="TABCOLOR2">49k</td>
      <td class="TABCOLOR2">This package contains the precompiled MIOS application and the source code for PIC18F452<br>
                          Please <a href="mios_bootstrap_newbies.html">install</a> <a href="mios_download.html">MIOS</a> before downloading this app via <a href="mios_studio.html">MIOS Studio</a>!</td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_mf_ng_orderlist.txt">mbhp_mf_ng_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/MF_NG_connection_diagram.pdf">MF_NG_connection_diagram.pdf</a></td>
      <td class="TABCOLOR2">406k</td>
      <td class="TABCOLOR2">Connection Diagram for ALPS RASON11M9 faders</td>
    </tr>
  </table></dd>
</dd></dl>

More informations (e.g. recommended motor voltages and fader comparison) will follow soon.

<a href="https://forum.midibox.org/t/upcoming-mbhp-mf-ng-module/14832" target="_blank">Link to Forum Thread</a>
<dl>
  <dt><h2>  Credits </h2></dt>
  <dd><p class="DESC">Thank-you goes to SmashTV who created the PCB layout. PCBs are available in <a href="https://modularaddict.com//mf-motorfader-ng-pcb-midibox" target="_blank">Modular Addict's MIDIbox Shop</a>.
  </p></dd>
</dl>

<!-- FOOTER -->
