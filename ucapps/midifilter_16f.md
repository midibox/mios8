<!-- HEADER 3 MIDIfilter/Processor (PIC16F) -->

# MIDIfilter/Processor

### Created in April 2002

<div><img src="midifilter/midifilter.jpg" width="575"></div>

---

This is an older page which describes the PIC16F based MIDIfilter. In the meantime MIDI events can be processed on a much easier way by using the C wrapper of MIOS -> see [this page](midifilter.html).

---

This small but powerful application allows you to create a **really** full-customable MIDI filter and processor for just 10-20 Euros (or less, if you are able to get a cheaper PIC). Only disadvantage: some basic programming skills are required, because this circuit doesn't come with buttons and LCD fuer the configuration or with a SysEx dump mechanism. On the other hand, take this project as a chance to learn how to program microcontrollers, and don't hesitate to play with the code - enhance the routines and watch the results.

In fact, this project is a MIDI processing environment. The MIDI handler which analyses the incoming MIDI datastreams is already programmed, and it branches to several routines when a complete event like Note On or CC has been received. These routines can be changed without the knowledge, what the rest of the program is doing. You are able just to send out the received event, to change bytes within the event, to toggle output pins of the PIC or whatever you can imagine :)

<a name="examples"></a>
<dl>
  <dt><h2>  Coding examples </h2></dt>
  <ul class="CLBIG" type="DISC">
    <li> <a href="midifilter_16f_example1.html">Example1: Only forward Volume controllers</a> </li>
    <li> <a href="midifilter_16f_example2.html">Example2: Only forward events of Channel 0</a> </li>
    <li> <a href="midifilter_16f_example3.html">Example3: Convert CC to NRPN</a> </li>
    <li> <a href="midifilter_16f_example4.html">Example4: Drive pins with MIDI</a> </li>
  </ul>
</dl>

<a name="hardware"></a>
<dl>
  <dt><h2>  Some words to the Hardware </h2></dt>
  <dd> <p class="DESC">Well, since all my MIDI applications are based on PIC processors, I just used this microcontroller once more for this project. <i>My advantage:</i> the code was ready for use in within one hour ;-)  --- <i>your advantage:</i> many people are using the same processor and could give you support - regarding the hardware realisation, burner, software tips&amp;tricks. Ok, there are a lot of cheaper PIC processors which are able for doing the same job, but their memory is limited (not good for enhancements) or they don't contain a flash memory, but only an one-time-programmable memory (OTP), or they are not available for quantities below 1000 :-/<br>So I decided to use the PIC16F874 again, the availability is great (worldwide!), it costs just 10 EUR (ca. US $10) and it is programmable with the MBHP_BURNER programmer.</p></dd>
</dl>

<a name="software"></a>
<dl>
  <dt><h2>  How to change the Software </h2></dt>
  <ul class="CLBIG" type="DISC">
    <li> Download and unzip the source code </li>
    <li> Download the free available MPLAB environment from the <a href="https://www.microchip.com" target="_blank">Microchip</a> site </li>
    <li> Start MPLAB after the installation </li>
    <li> Open the filter.pjt project </li>
    <li> Open the proc.inc file </li>
    <li> Change it for your needs </li>
    <li> Start "make project" or just press the F10 button </li>
    <li> After that, a new main.hex file has been created </li>
    <li> Burn the new code into the PIC (see the <a href="howtoprog.html">HowToProg</a> page) </li>
    <li> Test the program with <a href="https://www.midiox.com" target="_blank">MIDI-OX</a> or your MIDI gear </li>
    <li> See the <a href="https://web.archive.org/web/20080906101435/http://www.piclist.com" target="_blank">PIClist (old copy from archive.org)</a> for some further coding examples </li>
  </ul>
</dl>

<a name="download"></a>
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
      <td class="TABCOLOR2"><a href="midifilter/midifilter.pdf">midifilter.pdf</a></td>
      <td class="TABCOLOR2">8k</td>
      <td class="TABCOLOR2">MIDIfilter Circuit</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp.html">MBHP</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">see also the MIDIbox Hardware Platform</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Source Code</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midifilter/filter_v1.4.zip">filter_v1.4.zip</a></td>
      <td class="TABCOLOR2">8k</td>
      <td class="TABCOLOR2">Source Code of MIDI Filter for PIC16F87x-20</td>
    </tr>
  </table></dd>
</dl>

---

This is an older page which describes the PIC16F based MIDIfilter. In the meantime MIDI events can be processed on a much easier way by using the C wrapper of MIOS -> see [this page](midifilter.html).

---

<!-- FOOTER -->
