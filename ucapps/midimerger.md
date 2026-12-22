<!-- HEADER 3 MIDImerger -->

# MIDImerger

### Created in January 2002

<div><img src="midimerger/midimerger.jpg" width="575"></div>

<a name="features"></a>
<dl>
  <dt><h2>  Features </h2></dt>
  <ul class="CLBIG" type="DISC">
    <li> Two MIDI INs (one hardware, one software implemented) </li>
    <li> Merged to one MIDI Out </li>
    <li> Best Case Latency: 320 uS </li>
    <li> Worst Case Latency: depends on the incoming data (bytes * 320 uS)</li>
    <li> MIDI In Buffers: 2 * 64 Bytes (PIC18F: 2 * 256 Bytes) </li>
    <li> Priorisation: First come, first serve; alternation when event is finished </li>
    <li> Time Out: 200 mS (avoids hangups if MIDI cable is removed during transfer)</li>
    <li> Optional Power On LED indicates that PIC is running</li>
    <li> Optional Rx/Tx LEDs</li>
    <li> Can run on every PIC16F87x at 20 MHz, or PIC18F452 at 40 MHz (10 MHz crystal)</li>
    <li> Minimal Hardware solution with PIC16F88 available as well</li>
  </ul>
</dl>

<dl>
  <dt><h2>  Hardware Variants </h2></dt>
  <dd><p class="DESC"><b>PIC16F87x based:</b> the initial version of the MIDImerger project was running on a PIC16F874. This chip is still supported (all PIC16F87x devices will work with the firmware), but if you are planning to build a new merger, and don't already own a spare PIC16F87x, the cheaper PIC16F88 variant is recommended instead.</p>
  <p class="DESC"><b>PIC18F452 based:</b> this is another variant for people who own a spare PIC18F452. There are two different .hex files: one which can be burned directly into the PIC, and another which can be downloaded via <a href="mios_bootstrap.html">MIOS Bootstrap Loader</a> the same way like you would do with MIOS (download has to be started within 2 seconds after power-on.</p>
  <p class="DESC"><b>PIC16F88 based:</b> this is the latest variant, which runs on a smaller PIC. An external crystal is not required, so that this solution is not only cheaper, but also easier to build.</p>
<div style="height:5px"></div>
  <p class="DSC">The PIC18F452 based solution allows to upload the firmware via MIDI, which is nice if you don't own a PIC programmer and purchased a preburned chip from <a href="https://www.mikes-elektronikseite.de" target="_blank">Mike</a> or <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV</a>.</p>
  <p class="DESC">For all other variants you either need a PIC programmer like <a href="mbhp_burner.html">MBHP_BURNER</a>, or you can search in the <a href="https://forum.midibox.org" target="_blank">MIDIbox Forum</a> for somebody close to your location, who could burn the PIC for you.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Hardware Options </h2></dt>
  <dd><p class="DESC">All LEDs (and the corresponding 220 Ohm resistors) are optional.</p>
  <p class="DESC">The 78(L)05 based PSU circuit is not required, if the merger should be used in an environment where a stable +5V supply is already available.</p>
  <p class="DESC">The optocoupler circuit(s) can be left out, if the MIDI Out signal is already available at TTL level, and supplied from the same power source (or at least, if the circuits are sharing the same ground connection). <a href="midimerger/midimerger_pic16f88_to_core.pdf">Two interconnection examples</a></p>
  </dd>
</dl>

<dl>
  <dt><h2>  Alternative Solutions </h2></dt>
  <dd><p class="DESC">The <a href="midi_router.html">MIDI Router</a> project allows to merge and process 5 MIDI Inputs before they are forwarded to one or up to 5 MIDI outputs. In theory, more <a href="mbhp_iic_midi.html">MBHP_IIC_MIDI</a> modules could be added for even more IOs, but this would require some (small, but undocumented!) changes in the firmwares (e.g. MBHP_IIC_MIDI module: only 2 jumpers for address selection, an individual firmware for the remaining modules would be required...).</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Download </h2></dt>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Schematic</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>File</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Size</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midimerger/midimerger.pdf">midimerger.pdf</a></td>
      <td class="TABCOLOR2">9k</td>
      <td class="TABCOLOR2">MIDImerger Circuit for PIC16F87x</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midimerger/midimerger_pic18f.pdf">midimerger_pic18f.pdf</a></td>
      <td class="TABCOLOR2">9k</td>
      <td class="TABCOLOR2">MIDImerger Circuit for PIC18F452</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midimerger/midimerger_pic16f88.pdf">midimerger_pic16f88.pdf</a></td>
      <td class="TABCOLOR2">9k</td>
      <td class="TABCOLOR2">MIDImerger Circuit for PIC16F88 (best price)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midimerger/midimerger_pic16f88_to_core.pdf">midimerger_pic16f88_to_core.pdf</a></td>
      <td class="TABCOLOR2">9k</td>
      <td class="TABCOLOR2">Interconnection Examples for MIDImerger to MBHP_CORE</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Firmware</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midimerger/midimerger_v1_5.zip">midimerger_v1_5.zip</a></td>
      <td class="TABCOLOR2">22k</td>
      <td class="TABCOLOR2">MIDImerger Firmware for all hardware variants</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>PCB Layout</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/users/mike/midimerger_pcb_v1.zip">midimerger_pcb_v1.zip</a></td>
      <td class="TABCOLOR2">3.1MB</td>
      <td class="TABCOLOR2">Mike has created a PCB layout for the old MIDImerger hardware, which is also available in his <a href="https://www.mikes-elektronikseite.de" target="_blank">Shop</a>.<br><a href="midimerger/merger_by_smc.jpg">Picture (thanks SMC!)</a>.<br>Note that it has been made for the DIP40 devices, a layout for the newer (and cheaper) PIC16F88 based circuit is not available yet.</td>
    </tr>
  </table></dd>
</dl>

<div><img src="midimerger/midimerger_pic16f88.jpg" width="550" height="442" alt="Complete PIC16F88 variant built on a vectorboard."><br>
  <span class="INFO">Complete PIC16F88 variant built on a vectorboard.</span></div>

<!-- FOOTER -->
