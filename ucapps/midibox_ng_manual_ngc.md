<!-- HEADER 3 MIDIbox NG User Manual --- .NGC Configuration File -->

**[Back to main page...](midibox_ng_manual.html)**

# MIDIbox NG

# User Manual --- .NGC Configuration File

This chapter lists all configuration commands and parameters of the .NGC file. If this format is new to you, please read the [First Steps chapter](midibox_ng_manual_fs.html) first to get a basic understanding.

<!-- TOC -->

## Syntax

The syntax of the .NGC file is tailored around the need to express the processing of MIDI events in an extendable format, so that simple operations can be defined with a small number of parameters, and complex configurations are (hopefully) still human readable. Each parameter has a name which will cause a bit more writing effort, on the other hand this will allow to provide extensions in future firmware versions without compatibility issues.

Each configuration entry begins with a keyword, and is followed by parameters which have to be defined in a single command line. In order to keep the oversight (not everybody is working on a big widescreen display), it's possible to split the command line over multiple lines in the .NGC file by appending them with the \\ (Backslash) character at the end of a line:
<div><pre style="margin-left:50px; font-size:8pt">
COMMAND  parameter1=ABC  parameter2=XxXxX  parameter3=qwertz \
         parameter4=Foo  parameter5=Bar \
         parameter6=42
</pre></div>

The complete command line can consist of up to 1000 characters!
<!-- for techs who read the .html source: up to 1023 chars ;-) -->

It's allowed to add space characters before and after the = (equal) sign, which helps to improve the readability:
<div><pre style="margin-left:50px; font-size:8pt">
EVENT_BUTTON id=  1  type=NoteOn chn= 1 key= 36
EVENT_BUTTON id=  2  type=NoteOn chn=16 key= 37
EVENT_BUTTON id=  3  type=CC     chn= 1 cc = 16
</pre></div>

Values can be defined in decimal or hexadecimal format. Hexadecimal numbers begin with 0x (C-Style):
<div><pre style="margin-left:50px; font-size:8pt">
EVENT_BUTTON id=  1  type=CC  chn= 1 cc=0x10
</pre></div>

Strings could contain intended spaces, therefore they have to be wrapped around single (') or double (") quotation marks. It's allowed to use single quotes inside double quotes and vice versa:
<div><pre style="margin-left:50px; font-size:8pt">
EVENT_BUTTON id=  1  type=CC  chn= 1 cc= 16  label="This is a Test!"
EVENT_BUTTON id=  2  type=CC  chn= 1 cc= 17  label='This is a Test!'
EVENT_BUTTON id=  3  type=CC  chn= 1 cc= 18  label="This is a 'Test'!"
EVENT_BUTTON id=  4  type=CC  chn= 1 cc= 19  label='This is a "Test"!'
EVENT_BUTTON id=  5  type=SysEx  stream="0xf0 0x11 0x22 0x33 0xf7"
</pre></div>

Certain parameters expect ranges or multiple values. These values are concatenated with colons (:)\
**Spaces before/after colons are not allowed!**
<div><pre style="margin-left:50px; font-size:8pt">
EVENT_BUTTON id=  1  type=CC  chn= 1 cc= 16  range=  0:127
EVENT_BUTTON id=  2  type=CC  chn= 1 cc= 17  range=  0:10
EVENT_BUTTON id=  3  type=CC  chn= 1 cc= 18  range=100:127
EVENT_BUTTON id=  4  type=CC  chn= 1 cc= 19  range=  0:127  lcd_pos= 1:1:1 label="First LCD, First Line"
</pre></div>

The parser doesn't disallow to specify a parameter multiple times, but in most cases only the last assignment will be taken:
<div><pre style="margin-left:50px; font-size:8pt">
EVENT_BUTTON id=1  id=2  id=3 type=CC  chn= 1 cc= 16  range=  0:127
# this button will have  ^^^^ ID 3
</pre></div>

Exceptions are mentioned in the tables below. E.g. it's possible to specify multiple meta events:
<div><pre style="margin-left:50px; font-size:8pt">
EVENT_BUTTON id=  1     type=Meta   meta=SetBank      meta=DoAnythingElse:42
#                                   ^^^^ first event  ^^^^ second event
</pre></div>

Last but not least: comments can be added to the .NGC file by starting with a hash (#):
<div><pre style="margin-left:50px; font-size:8pt">
# My first .NGC file
</pre></div>

## IDs and Banks

Several ID values are used to address hardware and software functions.

We mainly differ between the *id* of an EVENT (see next chapter), which can range from 1..4095 for each control element, and the *hw_id* which addresses the actual hardware controller.

Available controllers are:
- *BUTTON*: the first button (1) is connected to the first DIN shift register, pin D0, the second button (2) to the first DIN shift register, pin D1, ... the 9th button to the second DIN shift register, pin D0, etc...\
  Up to 256 buttons can be connected to up to 32 DIN shift registers.\
  The *hw_id* ranges from 1..256
- *LED*: the first LED (1) is connected to the first DOUT shift register, pin D7 (!), the second LED (2) to the first DOUT shift register, pin D6, ... the 9th LED to the second DOUT shift register, pin D7, etc...\
  Up to 256 LEDs can be connected to up to 32 DOUT shift registers.\
  The *hw_id* ranges from 1..256
- *RGBLED*: WS2812 based LED strips are currently only supported for the MBHP_CORE_STM32F4 module. The data input has to be connected to J4B.SC, ground to J4B.VS and +5V to an external PSU (required, since each RGB LED can consume up to 20 mA!)\
  Up to 1024 RGB LEDs can be driven by the core. Please consider the power consumption of long LED strips! The number can be changed with '#define WS2812_NUM_LEDS &lt;number&gt;' in the mios32_config.h file if you are compiling the firmware by yourself.
- *ENC*: rotary encoders allocate two DIN pins, which have to be assigned with the ENC command which is described later in this chapter.\
  Up to 128 rotary encoders are currently supported.
  The *hw_id* ranges from 1..128
- *AIN*: 6 AIN (analog input) pins are directly available on the [MBHP_CORE_STM32](mbhp_core_stm32.html) and [MBHP_CORE_LPC17](mbhp_core_lpc17.html) module at J5A.A0 .. J5B.A5 - conversion values are working at 7bit resolution only due to the reduced voltage range of 0..3.3V. For higher resolutions or more inputs please use the AINSER option!\
  The *hw_id* ranges from 1..6
- *AINSER*: the usage of the [MBHP_AINSER64](mbhp_ainser64.html) or [MBHP_AINSER8](mbhp_ainser8.html) module is the recommended solution for pots and faders. The resultion is up to 11bit without jittering values. Up to 2 MBHP_AINSER\* modules can be handled by the firmware, accordingly up to 128 AINSER based controllers are available with AINSER64, resp. 16 with two AINSER8.\
  The inputs of the first AINSER module are available as AINSER controller 1-64, the inputs of the second module as AINSER controller 65-128.\
  The *hw_id* ranges from 1..128
- *MF*: up to 4 [MBHP_MF_NG](mbhp_mf_ng.html) modules can be connected, which means that up to 32 motorfaders can be used as controllers. The modules are configured with the MF command which is described later in this chapter.\
  The faders of the first MBHP_MF_NG module are available as MF controller 1-8, the faders of the second module as MF controller 9-16, etc.\
  The *hw_id* ranges from 1..32
- *CV*: up to 4 [MBHP_AOUT](mbhp_aout.html) or 4 [MBHP_AOUT_LC](mbhp_aout_lc.html) or 4 <a href="https://www.midibox.org/dokuwiki/aout_ng" target="_blank">MBHP_AOUT_NG</a> modules can be connected, which means that up to 32 CV channels can be controlled. The modules are configured with the AOUT command which is described later in this chapter.\
  The *hw_id* ranges from 1..32
- *KB*: up to 2 [MIDI Keyboards with (or without) velocity](midibox_kb.html) can be scanned. The same driver as for MIDIbox KB is used.\
  The *hw_id* ranges from 1..2

The separation of these ids is important for banking (new: and for conditional events). By default, the *hw_id* will be identical to the *id* if not further specified, but by changing the *hw_id* in an EVENT definition it's possible to assign the same hardware to multiple software functions, and to select the function with the *bank* parameter.

The bank can then be switched with control elements which are assigned to the *SetBank*, *IncBank*, *DecBank* or *CycleBank* meta event. Either dedicated buttons could be used for such a purpose, or a rotary encoder, or MIDI events sent from external. Alternatively it will be possible to select a bank from the SCS.

Configuration Example:
<div><pre style="margin-left:50px; font-size:8pt">
# decrement/increment bank
EVENT_BUTTON id=2001  type=Meta  meta=DecBank  button_mode=OnOnly  lcd_pos=1:17:1 label="Bnk%q"
EVENT_BUTTON id=2002  type=Meta  meta=IncBank  button_mode=OnOnly  lcd_pos=1:17:1 label="Bnk%q"
</pre></div>

With the *SetBankOfHwId*, *IncBankOfHwId*, *DecBankOfHwId* or *CycleBankOfHwId* events it's even possible to select only the EVENT definition for a specific (or multiple) hardware controllers, selected with their *hw_id*, e.g.:
<div><pre style="margin-left:50px; font-size:8pt">
# the two leftmost encoders (hw_id=1 and 2) select the bank for the remaining upper/lower encoders
EVENT_ENC    id=101  hw_id =  1  fwd_id=LED_MATRIX:1  fwd_to_lcd=1  type=Meta  range=  1:4 \
             meta=SetBankOfHwId:3 \
             meta=SetBankOfHwId:5 \
             meta=SetBankOfHwId:7 \
             meta=SetBankOfHwId:9 \
             meta=SetBankOfHwId:11 \
             meta=SetBankOfHwId:13 \
             meta=SetBankOfHwId:15 \
             lcd_pos=1:17:1 label="Bnk%d"
<!---->
EVENT_ENC    id=102  hw_id =  2  fwd_id=LED_MATRIX:2  fwd_to_lcd=1  type=Meta  range=  1:4 \
             meta=SetBankOfHwId:4 \
             meta=SetBankOfHwId:6 \
             meta=SetBankOfHwId:8 \
             meta=SetBankOfHwId:10 \
             meta=SetBankOfHwId:12 \
             meta=SetBankOfHwId:14 \
             meta=SetBankOfHwId:16 \
             lcd_pos=1:17:2 label="Bnk%d"
</pre></div>

Following examples are worth to gather more informations about this topic:
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/encbanks.ngc" target="_blank">encbanks.ngc</a>.
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/bnk_2sel.ngc" target="_blank">bnk_2sel.ngc</a>.
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/bnk_8sel.ngc" target="_blank">bnk_8sel.ngc</a>.

Please note that it's also possible to assign only a subset of controllers to banks, and to use the remaining hardware elements for dedicated functions outside the bank: <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/ebnkpart.ngc" target="_blank">Link to a configuration example</a>.

Buttons and LEDs which are connected to a DIN/DOUT matrix can be used in banks by emulating BUTTON/LED controllers, see the *button_emu_id_offset* and *led_emu_id_offset* of the *DIN_MATRIX* and *DOUT_MATRIX* configuration command.

## IDs and Conditional Events

Whenever a control element (e.g. a button, or an encoder) is moved, the EVENT with a matching *hw_id* (resp. *id* if no *hw_id* specified) and *bank* will be triggered.

It's also possible to trigger multiple events in the same *bank* from the same control element if they are all assigned to the same *hw_id*.\
Example:
<div><pre style="margin-left:50px; font-size:8pt">
# the first encoder should send CC#16 over channel 1
EVENT_ENC  id=1    hw_id=1  type=CC cc=16 chn=1
# and CC#32 over channel 2
EVENT_ENC  id=101  hw_id=1  type=CC cc=32 chn=2
</pre></div>

Maybe you would like to switch between the two events with a button independent from the bank selection? Here conditions come into the game: a condition allows to enable the event depending on the event value, or the value of another event!

Example where the condition depends on the "own" event value:
<div><pre style="margin-left:50px; font-size:8pt">
# the first encoder should send CC#16 over channel 1 if the value is <64
EVENT_ENC  id=1    hw_id=1  if_less_stop_on_match=64  type=CC cc=16 chn=1
# and CC#32 over channel 2 if the previous condition didn't stop the processing
EVENT_ENC  id=101  hw_id=1                            type=CC cc=32 chn=2
</pre></div>

Example where the condition depends on the value of another event:
<div><pre style="margin-left:50px; font-size:8pt">
# this toggle button switches between two CC modes
EVENT_BUTTON  id=1  type=meta  meta=UpdateLcd  range=0:1  button_mode=Toggle
<!---->
# the first encoder should send CC#16 over channel 1 if the toggle button is deactivated
EVENT_ENC  id=1    hw_id=1  if_equal=Button:1:0  type=CC cc=16 chn=1
# and CC#32 over channel 2 if the toggle button is activated
EVENT_ENC  id=101  hw_id=1  if_equal=Button:1:1  type=CC cc=32 chn=2
</pre></div>

Here are some more examples from the repository:
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/conev_1.ngc" target="_blank">conev_1.ngc</a>.
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/conev_2.ngc" target="_blank">conev_2.ngc</a>.
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/conev_3.ngc" target="_blank">conev_3.ngc</a>.
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/conev_4.ngc" target="_blank">conev_4.ngc</a>.
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/conev_5.ngc" target="_blank">conev_5.ngc</a>.

All available conditions and options are described in the <i>if\_\*</i> description of the next chapter.

## EVENT\_\*

The EVENT\_\* commands confgure "virtual control elements" which will act as a MIDI event source and/or destination:
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>EVENT Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>EVENT_BUTTON</i></td>
    <td>A button can send a MIDI event whenever it's pressed or depressed. If pressed, the maximum value of the specified range will be sent (typically 127), if depressed the minimum value (typically 0). In toggle mode, the on/off state will be updated when it receives the same event.
  </td></tr>
  <tr>
    <td><i>EVENT_LED</i></td>
    <td>A LED can receive a MIDI event. It's turned on if the received value is >= the mid value of the specified range, otherwise it's turned off.
    </td>
  </tr>
  <tr>
    <td><i>EVENT_RGBLED</i></td>
    <td>A WS2812 based RGB LED can receive a MIDI event. By default the received velocity controls the brightness of a pre-configured colour, but it's also possible to control the colour instead. Configuration examples can be found in <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/rgbled_1.ngc" target="_blank">rgbled_1.ngc</a>
    </td>
  </tr>
  <tr>
    <td><i>EVENT_BUTTON_MATRIX</i></td>
    <td>A button matrix is a hardware option where one or more DIN/DOUT shift registers scan a network of buttons. The corresponding EVENT_BUTTON_MATRIX command sends a value from the specified key or CC number upwards. Toggle mode is not supported! If this is desired, or if individual MIDI events should be sent from the matrix, the events have to be configured with <i>BUTTON_MATRIX button_emu_id_offset=&lt;offset&gt;</i> instead. In this case, the button matrix won't react on EVENT_BUTTON_MATRIX anymore, but on EVENT_BUTTON instead!<br>
      In order to avoid conflicts with buttons which are directly connected to DIN pins (and which are accessed with BUTTON:1 .. BUTTON:256), it's recommended specify emulated ids outside this range, e.g. <i>button_emu_id_offset=1001</i>.
    </td>
  </tr>
  <tr>
    <td><i>EVENT_LED_MATRIX</i></td>
    <td>A LED matrix is a hardware option where multiple DOUT shift registers scan a network of LEDs. The corresponding EVENT_LED_MATRIX command allows to assign a MIDI event to control individual LEDs of the matrix, or to set a row in the LED matrix to a specified pattern:
      <ul class="CL">
        <li>MIDI events from <i>key/cc=&lt;value&gt;</i> upwards will turn on/off the LEDs of the matrix
        </li><li>if <i>led_matrix_pattern</i> is specified, MIDI events will set a whole LED row of a matrix with the incoming MIDI event value (for LED Rings, Meters, etc...)
      </li></ul>
      This works as long as the <i>LED_MATRIX</i> hardware has been configured with <i>led_emu_id_offset=0</i> (default). With <i>led_emu_id_offset=1 (or greater)</i> the LED matrix will react on individual MIDI events instead, specified with <i>EVENT_LED</i> events.<br>
      In order to avoid conflicts with LEDs which are directly connected to DOUT pins (and which are accessed with LED:1 .. LED:256), it's recommended specify emulated ids outside this range, e.g. <i>led_emu_id_offset=1001</i>.
    </td>
  </tr>
  <tr>
    <td><i>EVENT_ENC</i></td>
    <td>An encoder can send and receive MIDI events. In "absolute mode" it will handle a value internally, in incremental modes it will just send an inc/dec event and expects the handling of the resulting value at the host site. In conjunction with a LED Ring (specified via DOUT_MATRIX) it can display the handled value. It's possible to specify individual <i>led_matrix_pattern</i> for each encoder event.
    </td>
  </tr>
  <tr>
    <td><i>EVENT_AIN</i></td>
    <td>An AIN (core baed analog input) can send and receive MIDI events. Various modes are available, such as "Snap" and "Parallax" to avoid jumping values if a host has notified a value change.
    </td>
  </tr>
  <tr>
    <td><i>EVENT_AINSER</i></td>
    <td>Similar to EVENT_AIN, the AINSER event can send and receive MIDI events. Various modes are available, such as "Snap" and "Parallax" to avoid jumping values if a host has notified a value change.
    </td>
  </tr>
  <tr>
    <td><i>EVENT_MF</i></td>
    <td>A MF (motorfader) event can send and receive MIDI events, and forward them to a <a href="mbhp_mf_ng.html">MBHP_MF_NG</a> module via MIDI.
    </td>
  </tr>
  <tr>
    <td><i>EVENT_CV</i></td>
    <td>A CV channel can receive a MIDI event and forward the value to the <a href="mbhp_aout.html">MBHP_AOUT</a>, <a href="mbhp_aout_lc.html">MBHP_AOUT_LC</a> or <a href="https://www.midibox.org/dokuwiki/aout_ng">MBHP_AOUT_NG</a> module(s). Up to 4 modules are supported, which means that up to 32 channels are available!<br><b>Note:</b> it isn't possible to mix the module types - so, either 4 MBHP_AOUT, or 4 MBHP_AOUT_LC, or 4 MBHP_AOUT_NG modules can be used!<br>There is a special handling for note events: they are processed through note stacks (each channel has its own) so that MBNG can also be used to play synths from a MIDI keyboard.
    </td>
  </tr>
  <tr>
    <td><i>EVENT_RECEIVER</i></td>
    <td>A receiver is a generic destination which can receive MIDI events and process them according to the specified parameters. It's especially useful as a "forwarding device" to pass received MIDI event values to any other component.<br>
    A receiver won't send MIDI events.
    </td>
  </tr>
  <tr>
    <td><i>EVENT_SENDER</i></td>
    <td>A sender is a generic source which can send MIDI events when it gets a forwarded event from any other device. This one is especially useful in conjunction with <i>EVENT_RECEIVER</i> for converting or just 1:1 forwarding incoming MIDI event values.<br>
    A sender won't react on incoming MIDI events.
    </td>
  </tr>
</table>

Each EVENT\_\*:
- has an individual ID from id=1 .. id=4095
- can be assigned to a MIDI event such as Note (7bit), CC (7bit), Aftertouch, PitchBend (14bit), NRPN (14bit), SysEx with the *type* parameter
- can forward the received value to another EVENT\_\* definition with the *fwd* parameter
- can listen/send to specified MIDI ports with the *ports* parameter
- can convert the value to a specified range with the *range* parameter
- can display a value on the LCD with the *lcd_pos* and *label* parameter
- etc... etc...

List of parameters:
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>EVENT_* Parameter
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>id=&lt;1..4095&gt;</i></td>
    <td>Specifies the ID of the event which can range from 1..4095.<br>
       Each EVENT_* element requires a unique ID in the configuration file!<br>
       The EVENT_&lt;type&gt; is part of the ID, which means that BUTTON, LED, ENC, AINSER can have the same id number.
    </td>
  </tr>
  <tr>
    <td><i>hw_id=&lt;1..4095&gt;</i></td>
    <td>Optionally specifies the <i>hw_id</i> (hardware controller) to which the EVENT definition is assigned.<br>
       If not specified, the <i>hw_id</i> will match with the <i>id</i><br>
       It's possible to trigger multiple events from the same control element (e.g. button or encoder) by assigning them to the same <i>hw_id</i>. The <i>bank</i> and <i>if_*</i> conditions allow to filter the processing.
    </td>
  </tr>
  <tr>
    <td><i>bank=&lt;0..255&gt;</i></td>
    <td>Specifies the bank to which the <i>hw_id</i> is assigned. See also the detailed description in the previous chapter.<br>
       With <i>bank=0</i> the controller won't be assigned to any bank, with <i>bank=1..255</i> it will be assigned, so that the EVENT definition is only active if the selected bank matches with the given number.
    </td>
  </tr>
  <tr>
    <td><i>if_*=&lt;value&gt;</i><br>
                                  <i>if_*=&lt;element&gt;:&lt;id&gt;:&lt;value&gt;</i></td>
    <td>Specifies a conditional event which either compares the "own" event value, or the event value of another event, with a constant (0..4095). Note that the other event is searched by its <i>id</i> and not by its <i>hw_id</i>!<br>
      Following conditional checks are available:
      <ul class="CL">
         <li><i>if_equal</i>: event will be processed if the specified constant is matching
         </li><li><i>if_unequal</i>: event will be processed if the specified constant is not matching
         </li><li><i>if_less</i>: event will be processed if the event value is less than the specified constant
         </li><li><i>if_lessequal</i>: event will be processed if the event value is less or equal the specified constant
      </li></ul>
      Usage examples:
      <ul class="CL">
         <li><i>if_equal=64</i>: event will only be processed if the event value is 64
         </li><li><i>if_less=64</i>: event will be processed if the event value is &lt;64
         </li><li><i>if_less=Enc:1:64</i>: event will be processed if the value of the EVENT_ENC with id=1 is &lt;64
      </li></ul>
      The conditions will be checked for all events assigned to the same <i>hw_id</i>.<br>
      In some usecases it's required to stop the search for events when a condition matched.<br>
      Just add the <i>_stop_on_match</i> flag in such cases:
<tt><pre>
# the first encoder should send CC#16 over channel 1 if the value is <64
EVENT_ENC  id=1    hw_id=1  if_less_stop_on_match=64  type=CC cc=16 chn=1
# and CC#32 over channel 2 if the previous condition didn't stop the processing
EVENT_ENC  id=101  hw_id=1                            type=CC cc=32 chn=2
</pre></tt>
      Complete list:
      <ul class="CL">
         <li><i>if_equal_stop_on_match</i>
         </li><li><i>if_unequal_stop_on_match</i>
         </li><li><i>if_less_stop_on_match</i>
         </li><li><i>if_lessequal_stop_on_match</i>
      </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>fwd_id=&lt;target:id&gt;</i><br><i>fwd_id=&lt;target:id:value&gt;</i></td>
    <td>Whenever an matching MIDI event has been received, the value can be forwarded to another EVENT element with a specific <i>hw_id</i>:
      <ul class="CL">
        <li><i>BUTTON:&lt;1..4095&gt;</i>
        </li><li><i>LED:&lt;1..4095&gt;</i>
        </li><li><i>BUTTON_MATRIX:&lt;1..4095&gt;</i>
        </li><li><i>LED_MATRIX:&lt;1..4095&gt;</i>
        </li><li><i>ENC:&lt;1..4095&gt;</i>
        </li><li><i>AIN:&lt;1..4095&gt;</i>
        </li><li><i>AINSER:&lt;1..4095&gt;</i>
        </li><li><i>CV:&lt;1..4095&gt;</i>
        </li><li><i>RECEIVER:&lt;1..4095&gt;</i>
        </li><li><i>SENDER:&lt;1..4095&gt;</i>
        </li><li><i>MF:&lt;1..4095&gt;</i>
        </li><li><i>KB:&lt;1..4095&gt;</i>
        </li><li><i>RGBLED:&lt;1..4095&gt;</i>
      </li></ul>
      There are many usecases for this function. E.g. it allows to pass the received value of a button to the corresponding LED, or the value of an encoder to a LED_MATRIX based LED Ring.<br>
      In conjunction with EVENT_RECEIVER and EVENT_SENDER it's also possible to convert MIDI events, even from "simple" to SysEx and vice versa. Some examples can be found in the <a href="midibox_ng_manual_fs.html">First Steps</a> chapter.<br>
      Multiple events can be chained this way, but the maximum chain length is limited to 5 forwards!<br>
      If a value is passed to an unspecified EVENT id (because you want to avoid unnecessary writing effort), it's assumed that it will have the same parameters like the EVENT which forwards the value. E.g.:
<tt><pre>EVENT_ENC id=1 fwd_id=LED_MATRIX:1 led_matrix_pattern=1</pre></tt>
      will forward the received value to an EVENT_LED_MATRIX entry with id=1. If this entry hasn't been specified, then it will inherit the parameters of the ENC element. Since the ENC element specified led_matrix_pattern=1, the LED Ring will display the value with pattern #1<br>
      Alternatively, it's also possible to forward a constant value. A typical usecase for this option: multiple EVENTs forward to a single, central event to send a specific MIDI command.<br>
      Example:
<tt><pre>
# whenever CC#16, CC#17 or CC#18 is received, we want to send CC#1 with value 101, 102 or 103 via SENDER:1
EVENT_RECEIVER id=1  fwd_id=SENDER:1:101  type=CC chn= 1  cc= 16
EVENT_RECEIVER id=2  fwd_id=SENDER:1:102  type=CC chn= 1  cc= 17
EVENT_RECEIVER id=3  fwd_id=SENDER:1:103  type=CC chn= 1  cc= 18
<!---->
EVENT_SENDER   id=1                       type=CC chn= 1  cc=  1
</pre></tt>
    </td>
  </tr>
  <tr>
    <td><i>fwd_to_lcd=&lt;1|0&gt;</i></td>
    <td>Whenever an matching MIDI event has been received, and a label is assigned to the EVENT, and the EVENT is not part of a bank, or the bank is selected, the label will be print on screen.<br>Use this option to display value changes from external on the LCD.
    </td>
  </tr>
  <tr>
    <td><i>type=&lt;event-type&gt;</i></td>
    <td>Specifies the MIDI event type which should be sent and/or received.<br>
       <ul class="CL">
         <li><i>NoteOff</i>: will send/receive a Note Off event with the specified key value
         </li><li><i>NoteOn</i>: will send/receive a Note On event with the specified key value. Please consider that the MIDI protocol handles a NoteOn with value 0 like a Note Off event, therefore <i>type=NoteOff</i> is actually redundant.
         </li><li><i>NoteOnOff</i>: will send a NoteOn, and immediately a NoteOff event.
         </li><li><i>PolyPressure</i>: will send/receive a Poly Pressure event with the specified key value
         </li><li><i>CC</i>: will send/receive a CC event with the specified cc value
         </li><li><i>ProgramChange</i>: will send/recieve a Program Change event
         </li><li><i>Aftertouch</i>: will send/recieve an Aftertouch (Channel Pressure) event
         </li><li><i>PitchBend</i>: will send/recieve a Pitch Bender event with the specified 14bit (!) value
         </li><li><i>SysEx</i>: will send/recieve SysEx values with the specified stream
         </li><li><i>Clock</i>: will send/receive a MIDI clock event (0xf8), e.g. to trigger a .NGR script from an EVENT_RECEIVER - see <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/seq1.ngc" target="_blank">seq1.ngc</a>
         </li><li><i>Start</i>: will send/receive a MIDI start event (0xfa)
         </li><li><i>Stop</i>: will send/receive a MIDI stop event (0xfc)
         </li><li><i>Cont</i>: will send/receive a MIDI continue event (0xfb)
         </li><li><i>NRPN</i>: will send/recieve NRPN values with the specified nrpn number and format
         </li><li><i>Meta</i>: will perform the specified Meta command with the specified meta event
       </li></ul>
      <b>Notes for Clock, Start, Stop and Cont:</b>
      <ul class="CL">
         <li>these events can be sent since V1.038 (before they could only be received), e.g. to control a DAW or a sequencer with buttons:<br>
         <tt>EVENT_BUTTON id=1 type=Start ports=10001000000000000000</tt><br>
         <tt>EVENT_BUTTON id=2 type=Stop ports=10001000000000000000</tt>
         </li><li>buttons and button matrices send the event once when they are pressed, nothing is sent when they are released. A MIDI channel isn't required
         </li><li>they are received from the ports which are enabled with <a href="#midiclkoutports-and-midiclkinports">MidiClkInPorts</a>. An EVENT_RECEIVER always gets them from port USB1, regardless of the input port; if <i>ports</i> is specified, USB1 has to be included
         </li><li>the <i>SEND</i> command of .NGR scripts doesn't support these events
         </li><li>the internal MIDI clock generator of MIDIbox NG isn't started or stopped by sending these events: use the meta events <i>MClkPlay</i>, <i>MClkStop</i>, etc. for this purpose
         </li><li>they aren't sent on a snapshot dump by default (see <i>no_dump</i>)
       </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>chn=&lt;1..16&gt;</i></td>
    <td>Specifies the MIDI channel number (1..16) for <i>NoteOff, NoteOn, PolyPressure, CC, ProgramChange, Aftertouch, PitchBend and NRPN</i> events
    </td>
  </tr>
  <tr>
    <td><i>key=&lt;0..127&gt;</i><br><i>key=any</i></td>
    <td>Specifies the key number (0..127) for <i>type=NoteOff, NoteOn, NoteOnOff and PolyPressure</i> events.<br>
    With <i>key=any</i> the event will take any key number. In combination with the <i>use_key_number</i> flag it's possible to process the received key number instead of the velocity value.
    </td>
  </tr>
  <tr>
    <td><i>kb_transpose=&lt;-128..127&gt;</i></td>
    <td>Only valid for <i>EVENT_KB</i>: specifies the transpose value for the played key from -128..127
    </td>
  </tr>
  <tr>
    <td><i>kb_velocity_map=map&lt;1..255&gt;</i></td>
    <td>Allows to convert the velocity of a <i>EVENT_KB</i> with a map which consists of 128 values.<br>
    A usage example can be found in <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/kb_2.ngc" target="_blank">cfg/tests/kb_2.ngc</a>.
    </td>
  </tr>
  <tr>
    <td><i>cc=&lt;0..127&gt;</i><br><i>cc=any</i></td>
    <td>Specifies the CC number (0..127) for <i>type=CC</i> events.<br>
    With <i>cc=any</i> the event will take any CC number. In combination with the <i>use_cc_number</i> flag it's possible to process the received CC number instead of the CC value.
    </td>
  </tr>
  <tr>
    <td><i>use_key_number=&lt;0|1&gt;</i><br><i>use_cc_number=&lt;0|1&gt;</i></td>
    <td>By default, a Note or CC event will process the velocity or CC value.<br>
    With <i>use_key_number=1</i> or <i>use_cc_number=1</i> the key/CC number will be processed instead.<br>
    This is especially useful for EVENT_CV to handle the note stack:
<tt><pre>
# these two events listen to any key on channel 1
# the first event uses the "key" as value, sets CV Channel #1 and the CV Gate #1 (at J5A.A0)
# the second event uses velocity as value (default) and sets CV Channel #2
EVENT_CV  id= 1  type=NoteOn  chn= 1 key=any use_key_number=1  fwd_gate_to_dout_pin=1.D7
EVENT_CV  id= 2  type=NoteOn  chn= 1 key=any use_key_number=0
</pre></tt>
    </td>
  </tr>
  <tr>
    <td><i>fwd_gate_to_dout_pin=&lt;1..32&gt;.D&lt;7..0&gt;</i></td>
    <td>Only supported by EVENT_CV: sets the given DOUT pin on Note events.<br>
      The first number specifies the DOUT shift register (1..32), and the second number the data pin (D7..D0).<br>
      Example: <i>fwd_gate_to_dout_pin=2.D4</i> will forward the gate to the D4 pin of the second shift register.
    </td>
  </tr>
  <tr>
    <td><i>nrpn=&lt;0..16383&gt;</i></td>
    <td>Specifies the NRPN number (0..16383) for <i>type=NRPN</i> events
    </td>
  </tr>
  <tr>
    <td><i>nrpn_format=&lt;Unsigned|Signed|MsbOnly&gt;</i></td>
    <td>Specifies the NRPN format for a <i>type=NRPN</i> event: <i>Unsigned</i>, <i>Signed</i> or <i>MsbOnly</i>.
    </td>
  </tr>
  <tr>
    <td><i>stream=&lt;...&gt;</i></td>
    <td>Specifies the SysEx stream of a <i>type=SysEx</i> event. The stream is specified as a string with decimal and/or hexadecimal numbers. It can also contain variables which are identified with a Caret (^):<br>
<tt><pre>stream="0xf0 0x11 0x22 0x33 ^dev 0x00 ^val 0xf7"</pre></tt>
        This example sends and receives a SysEx string starting with "0xf0 0x11 0x22 0x33", then we send/expect the device number, 0x00, the value (which will be passed or send to/from the control element) and 0xf7.<br>
        Following SysEx variables are available:
        <ul class="CL">
          <li><i>^dev</i>: the device number which can be specified with <i>SysExDev</i> or from the Control Surface (SCS)
          </li><li><i>^pat</i>: the patch number which can be specified with <i>SysExPat</i> or from the Control Surface (SCS)
          </li><li><i>^bnk</i>: the bank number which can be specified with <i>SysExBnk</i> or from the Control Surface (SCS)
          </li><li><i>^ins</i>: the instrument number which can be specified with <i>SysExIns</i> or from the Control Surface (SCS)
          </li><li><i>^chn</i>: the channel number which can be specified with <i>SysExChn</i> or from the Control Surface (SCS)
          </li><li><i>^chk_start</i>: starts the calculation of a checksum (this is a control word, it doesn't send/receive a byte)
          </li><li><i>^chk</i>: sends the checksum over all bytes between the last ^chk_start and ^chk
          </li><li><i>^chk_inv</i>: sends the inverted checksum over all bytes between the last ^chk_start and ^chk_inv
          </li><li><i>^chk_roland</i>: sends the checksum in the format which is expected by Roland devices over all bytes between the last ^chk_start and ^chk_roland
          </li><li><i>^val</i>: sends the lower 7bit of the EVENT value
          </li><li><i>^val_h</i>: sends bit 13..7 of the EVENT value
          </li><li><i>^val_n1</i>: sends the first nibble of the EVENT value (bit 0..3)
          </li><li><i>^val_n2</i>: sends the second nibble of the EVENT value (bit 4..7)
          </li><li><i>^val_n3</i>: sends the third nibble of the EVENT value (bit 8..11)
          </li><li><i>^val_n4</i>: sends the fourth nibble of the EVENT value (bit 12..15)
          </li><li><i>^ignore</i>: ignores an incoming byte, doesn't send a byte
          </li><li><i>^dump</i>: starts the SysEx dump mapping: EVENTs with <i>syxdump_pos</i> will get the received values at the specified positions.
          </li><li><i>^cursor</i>: allows to directly set the LCD cursor from a SysEx dump. This is used when text messages should be received via SysEx.<br>Value 0..63 will set the cursor at the first line, value 64..127 at the second line.<br> If the text is longer than 40 characters, and a second 2x40 LCD is connected, it will be automatically continued there.<br>
          Normaly ^cursor should always be part of the SysEx stream. If it's omitted, ^txt and ^txt56 will start at the position specified with <i>lcd_pos=&lt;device&gt;:&lt;x&gt;:&lt;y&gt;</i>
          </li><li><i>^txt</i>: outputs the received text to the LCD until F7 is received
          </li><li><i>^txt56</i>: outputs the received text to the LCD until F7 is received. Automatically jumps to the next line if the cursor has exceeded the 56th column.<br>
          ^txt and ^txt56 also allow to map incoming characters to different cursor positions. An example can be found in the <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/templates/logictrl.ngc" target="_blank">logictrl.ngc template</a>.<br>
          Independent from this map feature, ^txt and ^txt56 now also take lcd_pos=... and label=... into account to set the initial LCD and cursor position, at which the message will start. The label can be used to change the GLCD font before the characters will be print. An example can be found in the <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/templates/logictrl.ngc" target="_blank">logictrl.ngc template</a> as well.
          </li><li><i>^label</i>: inserts the ASCII code of a label string into a SysEx stream. An example can be found in the <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/syxlabel.ngc" target="_blank">syxlabel.ngc file</a>.
        </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>meta=&lt;...&gt;</i></td>
    <td>Specifies an operation for <i>type=Meta</i> event:
      <ul class="CL">
        <li><i>SetBank</i>: sets the bank according to the EVENT value (1..16). If buttons are used to select the bank, please specify <i>meta=SetBank range=1:1 button_mode=OnOnly</i> to select the first bank. If an encoder, pot, etc... is used, please specify <i>meta=SetBank range=1:16</i>.
        </li><li><i>IncBank</i>: increments the bank number
        </li><li><i>DecBank</i>: decrements the bank number
        </li><li><i>CycleBank</i>: increments the bank number, resets to 1 if last bank reached
        </li><li><i>SetBankOfHwId:&lt;hw_id&gt;</i>: sets the bank number only for the EVENTs which are matching with the given <i>hw_id</i>
        </li><li><i>IncBankOfHwId:&lt;hw_id&gt;</i>: increments the bank number number only for the EVENTs which are matching with the given <i>hw_id</i>
        </li><li><i>DecBankOfHwId:&lt;hw_id&gt;</i>: decrements the bank number number only for the EVENTs which are matching with the given <i>hw_id</i>
        </li><li><i>CycleBankOfHwId:&lt;hw_id&gt;</i>: increments the bank number, resets to 1 if last bank reached for the EVENTs which are matching with the given <i>hw_id</i>
        </li><li><i>SetSnapshot</i>: sets the snapshot number according to the EVENT value (0..127). If buttons are used to select the snapshot, please specify <i>meta=SetSnapshot range=0:0 button_mode=OnOnly</i> to select the first snapshot, <i>meta=SetSnapshot range=1:1 button_mode=OnOnly</i> for the second snapshot, etc.<br>
If an encoder, pot, etc... is used, please specify <i>meta=SetSnapshot range=0:127</i>.<br>
<b>Note that snapshots can also be accessed from the <a href="midibox_ng_manual_scs.html">SCS menu</a>.</b>
        </li><li><i>IncSnapshot</i>: increments the snapshot number
        </li><li><i>DecSnapshot</i>: decrements the snapshot number, stops at 0
        </li><li><i>CycleSnapshot</i>: increments the snapshot number, resets to 0 if last snapshot reached
        </li><li><i>LoadSnapshot</i>: loads a snapshot with the currently selected number from the .NGS file
        </li><li><i>SaveSnapshot</i>: stores a snapshot with the currently selected number into the .NGS file
        </li><li><i>SaveDelayedSnapshot:&lt;seconds&gt;</i>: this command will request to store the currently selected snapshot after at least the given seconds.<br>Usage should be prefered over SaveSnapshot whenever multiple EVENTs could trigger the store operation to avoid unwanted delays.
        </li><li><i>DumpSnapshot</i>: dumps the values of all control elements which haven't specified no_dump=1.<br>
        Note that multiple meta commands can be assigned to an event, e.g. to set, auto-load and dump a snapshot from an encoder write:
<tt><pre>
EVENT_ENC ... type=Meta meta=SetSnapshot meta=LoadSnapshot meta=DumpSnapshot
</pre></tt>
        It's also possible to use DumpSnapshot independent from the values stored in a .NGS file:
<tt><pre>
EVENT_BUTTON ... type=Meta meta=DumpSnapshot
</pre></tt>
        will just dump the current values without a load operation.
        </li><li><i>RetrieveAinValues</i>: the values of AIN EVENTs will be updated according to the current analog values (pot positions)
        </li><li><i>RetrieveAinserValues</i>: the values of AINSER EVENTs will be updated according to the current analog values (pot positions)
        </li><li><i>EncFast</i>: speeds up encoder movements according to the EVENT value. E.g. if <i>meta=EncFast:1 range=0:5</i> is assigned to a BUTTON_EVENT, encoder #1 will increment 5 times faster if the button is pressed.
        </li><li><i>MidiLearn</i>: can be used to enable MIDI Learn mode from a dedicated button (instead of the <a href="midibox_ng_manual_scs.html">SCS</a>).<br>
        E.g. if <i>meta=MidiLearn range=0:1</i> is assigned to a BUTTON_EVENT, Learn Mode will be enabled when the button is pressed, and disabled once it has been released.<br>
        With <i>meta=MidiLearn range=0:2</i> NRPNs can be learned as well - in the case, CC#6/38/98/99 will be transformed into a NRPN event.
        </li><li><i>UpdateLcd</i>: allows to force a refresh of the complete LCD content.<br>
        This is especially useful in conjunction with conditional events: whenever a source value has been changed (e.g. a button state), all events which have this value in their condition will print out the label if the specified condition matches.
        </li><li><i>ResetMeters</i>: resets the meters of the Logic/Mackie Control emulation (see also <i>lc_meter_port</i> in the DOUT_MATRIX chapter)
        </li><li><i>SwapValues</i>: swaps the primary and secondary value of an event.<br>
           E.g. on a note event, velocity can be swapped with the key value.<br>
           A usage example can be found in <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/kb_4.ngc" target="_blank">cfg/tests/kb_4.ngc</a>, where the key and velocity value should be output by separate CV channels.
        </li><li><i>RunSection:&lt;section&gt;</i>: executes the <a href="midibox_ng_manual_ngr.html">.NGR script</a> with ^section set to the specified value.
        </li><li><i>RunStop</i>: stops the execution of a currently running <a href="midibox_ng_manual_ngr.html">.NGR script</a>.
        </li><li><i>MClkPlay</i>: starts the internal MIDI Clock Generator
        </li><li><i>MClkStop</i>: stops the internal MIDI Clock Generator
        </li><li><i>MClkPause</i>: pauses the internal MIDI Clock Generator
        </li><li><i>MClkPlayStop</i>: toggles between Play and Stop
        </li><li><i>MClkDecTempo</i>: decrements the current tempo by 1 BPM
        </li><li><i>MClkIncTempo</i>: increments the current tempo by 1 BPM
        </li><li><i>MClkSetTempo</i>: sets the BPM value of the current tempo. The tempo is limited by the <i>range</i> of the EVENT, e.g. specify <i>range=40:300</i>, because with the default range the maximum is 127 BPM! The same has to be considered for MClkDecTempo and MClkIncTempo.
        </li><li><i>MClkDecDivider</i>: decrements the MIDI clock divider
        </li><li><i>MClkIncDivider</i>: increments the MIDI clock divider
        </li><li><i>MClkSetDivider</i>: sets the MIDI clock divider (6 by default)
        </li><li><i>CvPitchBend14Bit:&lt;cv-channel&gt;</i>: sets the pitch (within the given pitchrange) of a CV channel in 14bit resolution, e.g. forwarded from a PitchBend event. See <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/cvtransp.ngc" target="_blank">cvtransp.ngc example</a>.
        </li><li><i>CvPitchBend7Bit:&lt;cv-channel&gt;</i>: sets the pitch (within the given pitchrange) of a CV channel in 7bit resolution, e.g. forwarded from a CC event. See <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/cvtransp.ngc" target="_blank">cvtransp.ngc example</a>.
        </li><li><i>CvPitchRange:&lt;cv-channel&gt;</i>: sets the pitch range of a CV channel in semitones. The range is taken from the EVENT value. Example: <i>meta=CvPitchRange:1</i> with <i>range=0:24</i> assigned to an encoder allows to change the pitch range of CV channel #1 between 0 and +/- 24 semitones (default: +/- 2 semitones).
        </li><li><i>CvTransposeOctave:&lt;cv-channel&gt;</i>: transposes the given CV channel octave-wise. Value 64 stands for "no transpose", 63 for -1 octave, 65 for +1 octave, etc. See <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/cvtransp.ngc" target="_blank">cvtransp.ngc example</a>.
        </li><li><i>CvTransposeSemitones:&lt;cv-channel&gt;</i>: transposes the given CV channel semitone-wise. Value 64 stands for "no transpose", 63 for -1 semitone, 65 for +1 semitone, etc. See <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/cvtransp.ngc" target="_blank">cvtransp.ngc example</a>.
        </li><li><i>KbBreakIsMake:&lt;keyboard-number&gt;</i>: this command changes the behaviour of a keyboard (EVENT_KB): with value > 0 the keyboard will already trigger a note event when the break contact is activated (nice for playing organ style).<br>
      Trigger it from a toggle button function as shown in <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/kb_5.ngc" target="_blank">kb_5.ngc</a><br>
      Can be optionally set from the terminal as well with following
      command: <i>set kb &lt;keyboard-number&gt; break_is_make &lt;on|off&gt;</i> (e.g. <i>set kb 1 break_is_make on</i>).
        </li><li><i>SendEvent:&lt;controller&gt;:&lt;id&gt;:&lt;min&gt;:&lt;max&gt;</i>: allows to remote control one or more events from a single event within a given value range and direction.<br>
           Usage Examples:
           <tt><pre>
# MetaA sends EVENT_ENC id=3, 4, 5, 6 in different ranges
EVENT_ENC    id=  1  hw_id =  1          fwd_id=LED_MATRIX:1    fwd_to_lcd=1  \
             type=Meta \
             meta=SendEvent:ENC:3:64:127 \
             meta=SendEvent:ENC:4:127:64 \
             meta=SendEvent:ENC:5:10:117 \
             meta=SendEvent:ENC:6:117:10 \
             range=  0:127 offset=  0  lcd_pos=1:1:1  label="ENC MetaA   %3d@(1:1:2)%B"
<!---->
# MetaB sends EVENT_ENC id=7, 8, 9, 10 in different ranges
EVENT_ENC    id=  2  hw_id =  2          fwd_id=LED_MATRIX:2    fwd_to_lcd=1  \
             type=Meta \
             meta=SendEvent:ENC:7:64:127  \
             meta=SendEvent:ENC:8:127:64  \
             meta=SendEvent:ENC:9:10:117  \
             meta=SendEvent:ENC:10:117:10 \
             range=  0:127 offset=  0  lcd_pos=1:1:1  label="ENC MetaB   %3d@(1:2:2)%B"
           </pre></tt>
       See also <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/metalrn.ngc" target="_blank">metalrn.ngc</a> for further information</li>
        <li><i>LearnEvent:&lt;controller&gt;:&lt;id&gt;</i>: allows to learn SendEvent based controller assignments during runtime.<br>
       See also <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/metalrn.ngc" target="_blank">metalrn.ngc</a> for further information</li>
        <li><i>RgbLedClearAll</i>: (clears all LEDs)
        </li><li><i>RgbLedSetRgb:&lt;led&gt;:&lt;r&gt;:&lt;g&gt;:&lt;b&gt;</i>: (led=1..255, r/g/b=0..255)
        </li><li><i>RgbLedSetHsv:&lt;led&gt;:&lt;h&gt;:&lt;s&gt;:&lt;v&gt;</i>: (led=1..255, h=0..255, s=0..100, v=0..100)<br>
           Note that meta parameters are limited to 255. For the full hue range (0..359) and for the remaining LEDs please use EVENT_RGBLED, or the SET_HSV command of the <a href="midibox_ng_manual_ngr.html">.NGR script</a>.
        </li><li><i>RgbLedRainbow:&lt;speed&gt;:&lt;brightness&gt;</i>: (speed=1..255, brightness=0..100)<br>
           Most simple way to test a LED strip: enter following command in MIOS Terminal:
           <tt><pre>
              ngr exec_meta RgbLedRainbow:9:100
           </pre></tt>
           (don't forget to wear sunglasses, or start with brightness 20!!! ;-)</li>
        <li><i>ScsEnc</i>: emulates a SCS encoder movement. This Meta event can either be issued from EVENT_ENC or EVENT_BUTTON events. A usage example is given below.
        </li><li><i>ScsSoft1</i>: emulates the SOFT1 button of the SCS
        </li><li><i>ScsSoft2</i>: emulates the SOFT2 button of the SCS
        </li><li><i>ScsSoft3</i>: emulates the SOFT3 button of the SCS
        </li><li><i>ScsSoft4</i>: emulates the SOFT4 button of the SCS
        </li><li><i>ScsSoft5</i>: emulates the SOFT5 button of the SCS (only relevant for 2x25 screen size)
        </li><li><i>ScsSoft6</i>: emulates the SOFT6 button of the SCS (only relevant for 2x30 screen size)
        </li><li><i>ScsSoft7</i>: emulates the SOFT7 button of the SCS (only relevant for 2x35 screen size)
        </li><li><i>ScsSoft8</i>: emulates the SOFT8 button of the SCS (only relevant for 2x40 screen size)
        </li><li><i>ScsShift</i>: emulates the SHIFT button of the SCS
        </li><li><i>ScsMenu</i>: emulates the MENU button of the SCS<br>
           Here a complete configuration example for 8 emulated SCS buttons:
<tt><pre>
EVENT_BUTTON id=  1  type=Meta   meta=ScsSoft1 range=0:1
EVENT_BUTTON id=  2  type=Meta   meta=ScsSoft2 range=0:1
EVENT_BUTTON id=  3  type=Meta   meta=ScsSoft3 range=0:1
EVENT_BUTTON id=  4  type=Meta   meta=ScsSoft4 range=0:1
EVENT_BUTTON id=  5  type=Meta   meta=ScsShift range=0:1
EVENT_BUTTON id=  6  type=Meta   meta=ScsMenu  range=0:1
# if dec/inc buttons should be used:
# DEC:
EVENT_BUTTON id=  7  type=Meta   meta=ScsEnc   range=63:63 button_mode=OnOnly
# INC:
EVENT_BUTTON id=  8  type=Meta   meta=ScsEnc   range=65:65 button_mode=OnOnly
</pre></tt>
           Here a complete configuration example for 6 emulated SCS buttons + 1 SCS encoder:
<tt><pre>
EVENT_BUTTON id=  1  type=Meta   meta=ScsSoft1 range=0:1
EVENT_BUTTON id=  2  type=Meta   meta=ScsSoft2 range=0:1
EVENT_BUTTON id=  3  type=Meta   meta=ScsSoft3 range=0:1
EVENT_BUTTON id=  4  type=Meta   meta=ScsSoft4 range=0:1
EVENT_BUTTON id=  5  type=Meta   meta=ScsShift range=0:1
EVENT_BUTTON id=  6  type=Meta   meta=ScsMenu  range=0:1
# if a rotary encoder should be used:
ENC n=  1   sr= 15 pins=0:1   type=detented3
EVENT_ENC    id=  1  type=Meta   meta=ScsEnc   range=0:127 enc_mode=40Speed
</pre></tt>
      </li></ul>
      It's allowed to specify multiple <i>meta=&lt;...&gt;</i> parameters for a single EVENT element, e.g.:
<tt><pre>meta=SetBank  meta=DoAnythingElse:42</pre></tt>
      This is just a starting point, much more meta events will be available in future!<br>
    </td>
  </tr>
  <tr>
    <td><i>range=&lt;min-value&gt;:&lt;max-value&gt;</i><br><i>range=map&lt;1..255&gt;</i></td>
    <td>The received/sent value will be scaled to the specified, colon separated, range.<br>
      For 7bit types such as <i>NoteOn, CC, ...</i> it typically ranges from 0..127<br>
      For 14bit types such as <i>PitchBend, NRPN but also SysEx</i> it can also range between -16384..16383 -&gt; try it out! ;-)<br>
      It's also allowed to specify an ranges such as <i>range=127:0</i> to invert values.<br>
      In addition, it's possible to use a MAP for the range (<i>range=map1 .. map255</i>). This powerful feature is described
      in a separate chapter (search for the MAP command)
    </td>
  </tr>
  <tr>
    <td><i>value=&lt;0..16383&gt;</i></td>
    <td>Specifies the initial value of the event.</td>
  </tr>
  <tr>
    <td><i>no_dump=&lt;0 or 1&gt;</i></td>
    <td>Specifies if the current value of the control element should be sent during DumpSnapshot.<br>
     <i>no_dump=1</i> is set automatically for EVENT_RECEIVER and EVENT_KB and events which are using type=Meta, Clock, Start, Stop or Cont by default. If such events should be part of the dump, set <i>no_dump=0</i>.<br>
     For all other events/types <i>no_dump=0</i> is set by default, set <i>no_dump=1</i> if they shouldn't send MIDI events on a snapshot dump.
     </td>
  </tr>
  <tr>
    <td><i>offset=&lt;-16384..16383&gt;</i></td>
    <td>Specifies the value offset at which the received value will be displayed in the range of -16384..16383<br>
       Only relevant in conjunction with LCD <i>label</i>.<br>
       Usage example: the received CC value ranges from 0:127, but it should be displayed from -64..63: in this case specify <i>offset=-64</i>
    </td>
  </tr>
  <tr>
    <td><i>syxdump_pos</i></td>
    <td><i>type=SysEx</i> events are able to start a ^dump for starting the collection of incoming values. The syxdump_pos parameter selects the value position within the ^dump.<br>
       Syntax: <i>syxdump_pos=&lt;receiver-id&gt;:&lt;syxdump-pos&gt;</i>. A usage example can be found under <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/templates/blofeld.ngc" target="_blank">cfg/templates/blofeld.ngc</a>.
    </td>
  </tr>
  <tr>
    <td><i>button_mode=&lt;mode&gt;</i></td>
    <td>Following button modes are supported for EVENT_BUTTON:
      <ul class="CL">
        <li><i>OnOff</i> (default): the button will send the maximum value of the specified <i>range</i> when pressed, and the mimimum value when depressed
        </li><li><i>OnOnly</i>: the button will only send the maximum value of the specified <i>range</i> when pressed, it won't send a value when depressed
        </li><li><i>Toggle</i>: toggles between on/off state whenever the button is pressed. The maximum/minimum value of the <i>range</i> will be sent according to the on/off state.
      </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>radio_group=&lt;0..63&gt;</i></td>
    <td><i>EVENT_BUTTON</i>, <i>EVENT_LED</i>, <i>EVENT_SENDER</i> and <i>EVENT_RECEIVER</i> elements can be assigned to groups, which handle the same value over multiple elements.<br>
      E.g. let's say, that 8 buttons should send different CC#16 values, and the related LEDs should display the button state. Only one LED should turn on depending on the value which has been sent:
<pre>
EVENT_BUTTON id=1  fwd_id=LED:1  type=CC chn=1 cc=16  button_mode=OnOnly range= 0:0 radio_group=1
EVENT_BUTTON id=2  fwd_id=LED:2  type=CC chn=1 cc=16  button_mode=OnOnly range= 1:1 radio_group=1
EVENT_BUTTON id=3  fwd_id=LED:3  type=CC chn=1 cc=16  button_mode=OnOnly range= 2:2 radio_group=1
EVENT_BUTTON id=4  fwd_id=LED:4  type=CC chn=1 cc=16  button_mode=OnOnly range= 3:3 radio_group=1
EVENT_BUTTON id=5  fwd_id=LED:5  type=CC chn=1 cc=16  button_mode=OnOnly range= 4:4 radio_group=1
EVENT_BUTTON id=6  fwd_id=LED:6  type=CC chn=1 cc=16  button_mode=OnOnly range= 5:5 radio_group=1
EVENT_BUTTON id=7  fwd_id=LED:7  type=CC chn=1 cc=16  button_mode=OnOnly range= 6:6 radio_group=1
EVENT_BUTTON id=8  fwd_id=LED:8  type=CC chn=1 cc=16  button_mode=OnOnly range= 7:7 radio_group=1
</pre>
      This also works if only LEDs are used, and it's allowed to use larger ranges:
<pre>
EVENT_LED    id=  9                type=CC chn=1 cc= 1  range= 0:9  radio_group=2
EVENT_LED    id= 10                type=CC chn=1 cc= 1  range=10:19 radio_group=2
EVENT_LED    id= 11                type=CC chn=1 cc= 1  range=20:29 radio_group=2
EVENT_LED    id= 12                type=CC chn=1 cc= 1  range=30:39 radio_group=2
EVENT_LED    id= 13                type=CC chn=1 cc= 1  range=40:49 radio_group=2
EVENT_LED    id= 14                type=CC chn=1 cc= 1  range=50:59 radio_group=2
EVENT_LED    id= 15                type=CC chn=1 cc= 1  range=60:69 radio_group=2
EVENT_LED    id= 16                type=CC chn=1 cc= 1  range=70:79 radio_group=2
</pre>
  <p class="DESC">More usage examples:
    </p><ul class="CL">
      <li><a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/radiogrp.ngc" target="_blank">radiogrp.ngc</a>: demonstrates the usage of radio groups as shown above
      </li><li><a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/bnkled.ngc" target="_blank">bnkled.ngc</a>: using a radio group to display the selected bank with LEDs
      </li><li><a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/bnkledcc.ngc" target="_blank">bnkledcc.ngc</a>: same as above, but in additional a MIDI event is sent with EVENT_SENDER assigned to the same radio group
    </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>ain_mode=&lt;mode&gt;</i></td>
    <td>Following ain modes are supported for EVENT_AIN and EVENT_AINSER:
      <ul class="CL">
        <li><i>Direct</i>: the output value jumps directly to the new conversion value whenever the pot/fader is moved
        </li><li><i>Switch</i>: Can be used if buttons are connected to analog inputs. The event will send the min value if a 30% threshold is reached, and the max value if a 70% threshold is reached (hysteresis behaviour).
           <tt><pre>Schematic:  Ground |----o Button o-----> analog input + 10k Pull-Up resistor to 3.3V (AIN) resp. 5V (AINSER)</pre></tt>
        </li><li><i>Toggle</i>: Similar to Switch it can be used if buttons are connected to analog inputs. The event will toggle between the min and max value.
        </li><li><i>Snap</i>: (in literature also called "Soft-Takeover") whenever a new value is received from external, pot/fader movements won't generate MIDI events until it passed beyond the new position.
        </li><li><i>Relative</i>: whenever a new value is received from external, pot/fader movements will increment the received value instead of setting it to the absolute position
        </li><li><i>Parallax</i>: this name is cool, isn't it? ;-) A description can be found in <a href="http://www.ucapps.de/midibox/midibox_plus_parallax.gif">this history document from the year 1999</a>.
      </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>ain_sensor_mode=&lt;mode&gt;</i></td>
    <td>Following sensor modes are supported for EVENT_AIN and EVENT_AINSER:
      <ul class="CL">
        <li><i>None</i>: (default if no sensor mode specified): Note events will be generated as continuous stream like CCs
        </li><li><i>NoteOnOff</i>: AIN and AINSER events, which are assigned to Note events, send velocity 0 before a new Note is sent with velocity > 0 to avoid hanging notes.
      </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>ain_filter_delay_ms=&lt;delay&gt;</i></td>
    <td>Experimental option for sensors. See also <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/ain_fsr.ngc" target="_blank">ain_fsr.ngc</a>
    </td>
  </tr>
  <tr>
    <td><i>enc_mode=&lt;mode&gt;</i></td>
    <td>Following encoder modes are supported for EVENT_ENC:
      <ul class="CL">
        <li><i>Absolute</i>: the encoder will send/receive an absolute value in the specified <i>range</i>
        </li><li><i>40Speed</i>: the encoder will send 0x40+&lt;speed&gt; when moved clockwise, and 0x40-&lt;speed&gt; when moved counter-clockwise
        </li><li><i>00Speed</i>: the encoder will send 0x00+&lt;speed&gt; when moved clockwise, and 0x7f-&lt;speed&gt; when moved counter-clockwise
        </li><li><i>Inc00Speed_Dec40Speed</i>: the encoder will send 0x00+&lt;speed&gt; when moved clockwise, and 0x40+&lt;speed&gt; when moved counter-clockwise
        </li><li><i>Inc41_Dec3F</i>: the encoder will send 0x41 when moved clockwise, and 0x3f when moved counter-clockwise
        </li><li><i>Inc01_Dec7F</i>: the encoder will send 0x01 when moved clockwise, and 0x7f when moved counter-clockwise
        </li><li><i>Inc01_Dec41</i>: the encoder will send 0x01 when moved clockwise, and 0x41 when moved counter-clockwise
      </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>enc_speed_mode=&lt;mode:par&gt;</i></td>
    <td>The encoder speed mode allows to modify the speed response of an EVENT_ENC:
      <ul class="CL">
        <li><i>Auto</i>: speed automatically adapted according to the value <i>range</i>. It isn't required to specify a value after Auto
        </li><li><i>Slow:0 .. Slow:7</i>: divides the increments
        </li><li><i>Normal</i>: no special measure, increments will be passed 1:1
        </li><li><i>Fast:0 .. Fast:7</i>: accelerates the increments
      </li></ul>
      <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/encspeed.ngc" target="_blank">Link to test application for all modes</a>
    </td>
  </tr>
  <tr>
    <td><i>emu_enc_mode=&lt;mode&gt;</i></td>
    <td>Encoder events can also be emulated from external via MIDI by using an EVENT_RECEIVER, and setting the <i>emu_enc_mode</i> and <i>emu_enc_hw_id</i>. See also following configuration example: <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/emu_enc.ngc" target="_blank">emu_enc.ngc</a>.<br>
      Following encoder modes can be emulated by a EVENT_RECEIVER:
      <ul class="CL">
        <li><i>Absolute</i>: just forwards the received value to the EVENT_ENC
        </li><li><i>40Speed</i>: increments the target EVENT_ENC value when 0x40+&lt;speed&gt; is received, decrements with 0x40-&lt;speed&gt;
        </li><li><i>00Speed</i>: increments the target EVENT_ENC value when 0x00+&lt;speed&gt; is received, decrements with 0x7f-&lt;speed&gt;
        </li><li><i>Inc00Speed_Dec40Speed</i>: increments the target EVENT_ENC value when 0x00+&lt;speed&gt; is received, decrements with 0x40+&lt;speed&gt;
        </li><li><i>Inc41_Dec3F</i>: increments the target ENC value when 0x41 (or higher) is received, decrements with 0x3f (or lower)
        </li><li><i>Inc01_Dec7F</i>: increments the target ENC value when 0x01..0x3f is received, decrements with 0x40..0x7f. Ignores 0x00
        </li><li><i>Inc01_Dec41</i>: increments the target ENC value when 0x01..0x3f is received, decrements with 0x41..0x7f. Ignores 0x00 and 0x40
      </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>emu_enc_hw_id=&lt;1..128&gt;</i></td>
    <td>Specifies the encoder hw_id which should be incremented by a EVENT_RECEIVER. See also <i>emu_enc_mode</i>.
    </td>
  </tr>
  <tr>
    <td><i>led_matrix_pattern=&lt;pattern-number&gt;</i></td>
    <td>LED patterns can be specified if an event should forward its value to a LED_MATRIX element:
      <ul class="CL">
        <li><i>1</i>: the first LED pattern specified with <i>LED_MATRIX_PATTERN n=1</i> commands
        </li><li><i>2</i>: the second LED pattern specified with <i>LED_MATRIX_PATTERN n=2</i> commands
        </li><li><i>3</i>: the third LED pattern specified with <i>LED_MATRIX_PATTERN n=3</i> commands
        </li><li><i>4</i>: the fourth LED pattern specified with <i>LED_MATRIX_PATTERN n=4</i> commands
        </li><li><i>Digit1</i>: outputs the first (rightmost) BCD digit of the value. See also <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/leddig1.ngc" target="_blank">cfg/test/leddig1.ngc</a>
        </li><li><i>Digit2</i>: outputs the second BCD digit of the value: (value / 10) % 10
        </li><li><i>Digit3</i>: outputs the third BCD digit of the value: (value / 100) % 10
        </li><li><i>Digit4</i>: outputs the fourth BCD digit of the value: (value / 1000) % 10
        </li><li><i>Digit5</i>: outputs the fith BCD digit of the value: (value / 10000) % 10
        </li><li><i>LcDigit</i>: converts the value directly into a BCD digit as used for the Logic Control protocol. See also <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/leddig2.ngc" target="_blank">cfg/test/leddig2.ngc</a>
        </li><li><i>LcAuto</i>: to handle the Logic Control protocol correctly, this pattern type will set the pattern number (1..4) according bit 5..4 of the received MIDI event value. Bit 3..0 will select the pattern position, and the 6th bit will set the "Center LED". See also <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/templates/logictrl.ngc" target="_blank">cfg/test/logictrl.ngc</a> for the usage
    </li></ul></td>
  </tr>
  <tr>
    <td><i>colour=&lt;0..2&gt;</i></td>
    <td>Specifies the color layer of the LED_MATRIX:
      <ul class="CL">
        <li><i>colour=0</i>: (default) the first "red" layer
        </li><li><i>colour=1</i>: the second "green" layer
        </li><li><i>colour=2</i>: the third "blue" layer
      </li></ul>
      A typical usage example can be found in <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/blm16x4.ngc" target="_blank">cfg/test/blm16x4.ngc</a>.
    </td>
  </tr>
  <tr>
    <td><i>dimmed=&lt;0 or 1&gt;</i></td>
    <td>LEDs can now be dimmed with 16 brightness levels over the value range. This feature has to be enabled with <i>dimmed=1</i> in the EVENT_* definition.<br>
     Configuration example: <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/dimled.ngc" target="_blank">cfg/test/dimled.ngc</a>.<br>
     LEDs in a matrix configuration can be dimmed as well. The dim range is the same (0..15), but the effective dim level is limited by the number of scanned rows:
     <ul class="CL">
       <li><b>4  rows:</b> only 8 levels (0..1, 2..3, 4..5, 6..7, 8..9, 10..11, 12..13, 14..15)
       </li><li><b>8  rows:</b> only 4 levels (0..3, 4..7, 8..11, 12..15)
       </li><li><b>16 rows:</b> only 2 levels (0..7, 8..15)
     </li></ul>
     Configuration example: <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/dimled_m.ngc" target="_blank">cfg/test/dimled_m.ngc</a>.<br>
    </td>
  </tr>
  <tr>
    <td><i>rgb=&lt;red&gt;:&lt;green&gt;:&lt;blue&gt;</i></td>
    <td>In distance to the <i>dimmed</i> option, the <i>rgb</i> parameter allows to set preconfigured brightness levels for the three LED layers of a LED matrix.<br>
    All three values range from 0..15.<br>
     Configuration Examples:
     <ul class="CL">
       <li><a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/rgb_1.ngc" target="_blank">rgb_1.ngc</a>: individual brightness levels for RGB LEDs
       </li><li><a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/rgb_2.ngc" target="_blank">rgb_2.ngc</a>: individual brightness levels for RGB LEDs forwarded from EVENT_BUTTON
       </li><li><a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/rgb_3.ngc" target="_blank">rgb_3.ngc</a>: different RGB brightness levels are used in different banks
     </li></ul>
     <b>Note:</b> <i>rgb</i> also works with "normal" LEDs directly connected to DOUT pins. In this case the <i>&lt;red&gt;</i> value will statically set the brightness level of the single-colour LED. The remaining <i>&lt;green&gt;</i> and <i>&lt;blue&gt;</i> levels have no effect in this case.<br>
     <b>Note2:</b> <i>rgb</i> will also work for WS2812 based RGBLEDs, but due to the higher resolution the hsv parameter described below is prefered.
    </td>
  </tr>
  <tr>
    <td><i>hsv=&lt;hue&gt;:&lt;saturation&gt;:&lt;brightness&gt;</i></td>
    <td>This command will only work for WS2812 based RGBLEDs!<br>
                        Sets the hue/saturation/value colour code of a WS2812 based RGBLED. H ranges from 0..359 (grad); saturation and value (brightness) range from 0..100 (percentage)<br>
     Configuration Example:
     <ul class="CL">
       <li><a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/rgbled_1.ngc" target="_blank">rgbled_1.ngc</a>: various usage examples for WS2812 based RGBLEDs
     </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>rgbled_pattern=&lt;0..15&gt;</i></td>
    <td>Only relevant for WS2812 based RGBLEDs: displays the value with a predefined pattern on 32 consecutive LEDs, e.g. on a RGB LED Ring. The first LED is selected with the <i>hw_id</i>, the colour with <i>hsv</i> or <i>rgb</i>.
      <ul class="CL">
        <li><i>rgbled_pattern=0</i>: (default) only a single LED is controlled
        </li><li><i>rgbled_pattern=1</i>: thermometer
        </li><li><i>rgbled_pattern=2</i>: moving dot
        </li><li><i>rgbled_pattern=3</i>: thermometer with rainbow colours (the hue value is ignored)
        </li><li><i>rgbled_pattern=4..15</i>: spare patterns, currently all 32 LEDs will get the same colour
      </li></ul>
      The pattern can also be passed from a control element, e.g.:
<tt><pre>
EVENT_ENC id=1  fwd_id=RGBLED:1   rgbled_pattern=1  hsv=0:100:10    type=CC chn=1 cc=16
EVENT_ENC id=2  fwd_id=RGBLED:33  rgbled_pattern=2  hsv=100:100:10  type=CC chn=1 cc=17
</pre></tt>
      Configuration Example: <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/rgbled_3.ngc" target="_blank">rgbled_3.ngc</a>
    </td>
  </tr>
  <tr>
    <td><i>inverted=&lt;0|1&gt;</i></td>
    <td>Only relevant for EVENT_BUTTON and EVENT_LED: with <i>inverted=1</i> the DIN input resp. DOUT output will be inverted.</td>
  </tr>
  <tr>
    <td><i>cv_inverted=&lt;0|1&gt;</i></td>
    <td>Only relevant for EVENT_CV: with <i>cv_inverted=1</i> the CV output will be inverted.</td>
  </tr>
  <tr>
    <td><i>cv_hz_v=&lt;0|1&gt;</i></td>
    <td>Only relevant for EVENT_CV:
    <ul class="CL">
      <li><i>cv_hz_v=0</i>: (default) the CV output will change with 1V per octave (if correctly calibrated)
      </li><li><i>cv_hz_v=1</i>: The V/Hz scaling is suitable for synths like the Korg MS-20.
    </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>cv_gate_inverted=&lt;0|1&gt;</i></td>
    <td>Only relevant for EVENT_CV: with <i>cv_gate_inverted=1</i> the CV gate output (specified with <i>fwd_gate_to_dout_pin</i> will be inverted.</td>
  </tr>
  <tr>
    <td><i>ports=&lt;port-selections&gt;</i></td>
    <td>Expects a 20 digit binary value (0|1) to select the MIDI ports over which the event should send and receive:
       <ul class="CL">
          <li>the first 4 digits enable/disable USB1..USB4
          </li><li>the next 4 digits enable/disable MIDI1..MIDI4
          </li><li>the next 4 digits are reserved, don't use!
          </li><li>the next 4 digits enable/disable OSC1..OSC4
          </li><li>the last 4 digits enable/disable SPI1..SPI4 (requires that the spi_midi flag has been enabled in the <a href="mios32_bootstrap_newbies.html">MIOS32 Bootloader configuration</a>.
       </li></ul>
       Example: following binary value (which is the default value)
<tt><pre>ports=10001000000010000000</pre></tt>
       will enable USB1, MIDI1 (IN1 and OUT1) and OSC1, and following binary:
<tt><pre>ports=00001100000000000000</pre></tt>
       will only enable MIDI1 and MIDI2
<tt><pre>ports=00000000000000001000</pre></tt>
       will enable SPI1
    </td>
  </tr>
  <tr>
    <td><i>lcd_pos=&lt;lcd&gt;:&lt;X&gt;:&lt;Y&gt;</i></td>
    <td>Each event can output a label whenever a value has been received via MIDI, or the control element has been moved (e.g. button has been pushed, encoder/motorfader/pot has been moved).<br>
      <i>lcd</i> specifies the LCD number which should be used to output the label, <i>X</i> the column and <i>Y</i> the line. E.g.:
<tt><pre>lcd_pos=1:1:1</pre></tt>
        will output the label on the first LCD, first character in the first line. And:
<tt><pre>lcd_pos=1:1:2</pre></tt>
        will output the label on the first LCD, first character in the second line.
    </td>
  </tr>
  <tr>
    <td><i>label=&lt;string&gt;</i></td>
    <td>Specifies the label (string) which should be output at the specified <i>lcd_pos</i>. The string can contain printf-linke control characters to output formatted values or strings, and it can contain references to globally defined labels of the <a href="midibox_ng_manual_ngl.html">.NGL file</a>.
      <ul class="CL">
        <li><i>%d</i>: will output the value (plus specified <i>offset</i>) in decimal format
        </li><li><i>%u</i>: same like %d, but value always in unsigned format
        </li><li><i>%x</i>: will output the value (plus specified <i>offset</i>) in hexadecimal format
        </li><li><i>%X</i>: same like %x, but with capital letters
        </li><li><i>%c</i>: will output the value as character
        </li><li><i>%s</i>: will output an empty string. In conjunction with padding values it could save some memory, e.g. "%20s" will output 20 spaces
        </li><li><i>%i</i>: the ID of the EVENT
        </li><li><i>%p</i>: for EVENT_BUTTON_MATRIX only: the pin number of the matrix
        </li><li><i>%e</i>: the MIDI event of the EVENT (up to 3 hexadecimal values, always 6 characters)
        </li><li><i>%L</i>: displays logic control digits (MTC and status digits). See <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/templates/logictrl.ngc" target="_blank">cfg/templates/logictrl.ngc</a>for an example
        </li><li><i>%m</i>: the minimum value of the EVENT which has been specified with <i>range</i>
        </li><li><i>%M</i>: the maximum value of the EVENT which has been specified with <i>range</i>
        </li><li><i>%n</i>: print note name (C-1, C#1, D-1, D#1, ...) based on the EVENT value
        </li><li><i>%N</i>: print note name (C-1, C#1, D-1, D#1, ...) based on the MIDI event which is sent
        </li><li><i>%b</i>: a binary digit: * if value >= (range/2), o if value < (range/2)
        </li><li><i>%B</i>: a vertical bar which works like a meter.<br>In conjunction with various fonts (selected with <i>&amp;&lt;font&gt;</i>) alternative icons will be output instead.
        </li><li><i>%q</i>: current selected bank (q is a rotated b - do you see it? ;-)
        </li><li><i>%S</i>: current snapshot number (0..127)
        </li><li><i>%t</i>: displays MIDI clock state ("Play" or "Stop")
        </li><li><i>%T</i>: displays the current tempo in BPM (recommended usage: %3T to display tempos from 0..999 BPM)
        </li><li><i>%C</i>: clear all LCDs
        </li><li><i>%%</i>: outputs the % character
        </li><li><i>^^</i>: outputs the ^ character
        </li><li><i>^&lt;label&gt;</i>: outputs a globally defined, conditional or unconditional label. See the <a href="midibox_ng_manual_ngl.html">.NGL chapter</a> for details.
        </li><li><i>^#</i>: is doing nothing - this "terminator" is used if text should follow a label, e.g. label="^clr^#MyText" will print the ^clr label, and thereafter "MyText".
      </li></ul>
      It's possible to format the output by adding following specifiers after the percent (%) character. In following example the %d (decimal value) is used, but this works with any format type:
      <ul class="CL">
        <li><i>%3d</i>: the value will be padded with spaces to 3 characters, and it will be output right-aligned, e.g. "  1", " 10", "100"
        </li><li><i>%-3d</i>: the value will be padded with spaces to 3 characters, and it will be output left-aligned, e.g. "1  ", "10 ", "100"
        </li><li><i>%03d</i>: the value will be padded with zeroes to 3 characters, and it will be output right-aligned, e.g. "001", "010", "100"
      </li></ul>
      Examples:
<tt><pre>lcd_pos=1:1:1  label="ENC #%3i    %3d%B"</pre></tt>
      will output at the first LCD, first column, first line a string with 20 characters. It starts with "ENC #", followed by the ID of the EVENT_ENC (3 digits), some spaces, the EVENT value (3 digits right-aligned) and a vertical bar.
<tt><pre>lcd_pos=1:1:1  label="FIL1 Type ^fil_type"</pre></tt>
      will output "FIL1 Type " and then a conditional label called ^fil_type which has been specified in the <a href="midibox_ng_manual_ngl.html">.NGL file</a>.<br>
      GLCDs can output different fonts which are selected with the ampersant (&amp;) character:
      <ul class="CL">
        <li><i>&amp;&amp;</i>: outputs the &amp; character
        </li><li><i>&amp;&lt;font&gt;</i>: selects a font for graphical LCDs:
          <ul class="CL">
            <li><i>&amp;n</i>: selects the "normal" 6x8 font
            </li><li><i>&amp;i</i>: selects the inverted 6x8 font
            </li><li><i>&amp;s</i>: selects the "small" 4x8 font
            </li><li><i>&amp;t</i>: selects the "tiny" 4x8 font
            </li><li><i>&amp;b</i>: selects the "big" 24x16 font
            </li><li><i>&amp;k</i>: selects "knob icons", a 24x32 font. Values can be output with %B
            </li><li><i>&amp;h</i>: selects a meter with horizontal orientation, a 32x8 font. Values can be output with %B
            </li><li><i>&amp;v</i>: selects a meter with vertical orientation, a 8x32 font. Values can be output with %B
          </li></ul>
      </li></ul>
      And finally it's also possible to change the output LCD and position within a label:
      <ul class="CL">
        <li><i>@(&lt;lcd&gt;:&lt;X&gt;:&lt;Y&gt;)</i>: changes to the given lcd, X and Y position.
      </li></ul>
      Example:
<tt><pre>lcd_pos=1:1:1  label="Enc%3i&amp;k@(1:1:2)%B&amp;n@(1:18:1)%3d"</pre></tt>
      No, this is not an encrypted message, because the processing rules are well documented! ;-) - it will output "ENC" + the ID number. Then it will select the "knob" icon, jump to position X=1 Y=2 and output the knob icon based on the EVENT value. Thereafter it will select the normal font, jump to position X=18 Y=1 and output the MIDI value in decimal format.
    </td>
  </tr>
</table>

## MAP&lt;n&gt;

This command creates a map of values which can be used by EVENTs for alternative value ranges without continuous values.

E.g., consider that an encoder should only send following values:
<div><pre style="margin-left:50px; font-size:8pt">
MAP1   1 2 4 8 16 32 64
</pre></div>

Then select this map with:
<div><pre style="margin-left:50px; font-size:8pt; font-size:8pt">
EVENT_ENC    id=  1  fwd_id=LED_MATRIX:1  fwd_to_lcd=1 \
                     type=CC chn= 1 cc= 16  range=map1  lcd_pos=1:1:1  label="^std_enc"
</pre></div>

Up to 255 maps can be defined (*MAP1* .. *MAP255*).
Four different types are available:
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>MAP
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>MAP&lt;n&gt; or MAP&lt;n&gt;/BYTE</i></td>
    <td>Up to 256 values can be specified, the value range is 0..255 (8bit)<br>
Example:
<tt><pre>
MAP1/BYTE 1 2 4 8 32 64
</pre></tt>
</td>
  </tr>
  <tr>
    <td><i>MAP&lt;n&gt;/HWORD</i></td>
    <td>Up to 128 values can be specified, the value range is -16384..16383 (16bit)<br>
Example:
<tt><pre>
MAP1/HWORD 1 2 4 8 32 64 128 256 512 1024 4096 8192
</pre></tt>
</td>
  </tr>
  <tr>
    <td><i>MAP&lt;n&gt;/BYTEI</i></td>
    <td>Applies linear interpolation between data points. This allows to quickly define curves without the need to enter the values for the complete range. E.g. with MAP/BYTE it is required to enter 256 values to create a curve for a CC controller, with MAP/BYTEI it's mostly sufficient to define the same with 3..4 data points. MBNG will interpolate the values between these points. Up to 128 datapoints can be specified, the value range is 0..255 (8bit).<br>
Example:
<tt><pre>
# using an interpolation map to define the velocity curve
MAP1/BYTEI  0:0  64:30  96:80  127:127
</pre></tt>
</td>
  </tr>
  <tr>
    <td><i>MAP&lt;n&gt;/HWORDI</i></td>
    <td>Applies linear interpolation between data points. Up to 64 datapoints can be specified, the value range is -16384..16383 (16bit).<br>
Example:
<tt><pre>
# pot is working at 12bit resolution (0..4095)
# 0..2048 should send CC value 127..0 downwards,
# and 2049..4095 (the second half) should send 0..127 upwards.
MAP1/HWORDI 0:127  2048:0    4095:127
</pre></tt>
</td>
  </tr>
</table>

The various control elements use maps the following way:
- *EVENT_ENC*: send a mapped value with *enc_mode=Absolute* - <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/mapenc.ngc" target="_blank">configuration example</a>
- *EVENT_AIN* and *EVENT_AINSER*: send a mapped value - <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/mapain.ngc" target="_blank">configuration example</a>
- *EVENT_MF*: send a mapped value - <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/mapmf.ngc" target="_blank">configuration example</a>
- *EVENT_BUTTON*: with *button_mode=Toggle* a single button can cycle between the map values - <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/mapbtn.ngc" target="_blank">configuration example</a>
- *EVENT_SENDER* and *EVENT_RECEIVER*: the sent/received value will be mapped - <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/mapmidi.ngc" target="_blank">configuration example</a>

## SYSEX_VAR

This command specifies the default values of various SysEx variables, which are available for *EVENT\_\* stream="..."*:
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>SYSEX_VAR Parameter
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>dev=&lt;0..127&gt;</i></td>
    <td>the Device ID (<i>^dev</i>)</td>
  </tr>
  <tr>
    <td><i>pat=&lt;0..127&gt;</i></td>
    <td>the Patch number (<i>^pat</i>)</td>
  </tr>
  <tr>
    <td><i>bnk=&lt;0..127&gt;</i></td>
    <td>the Bank number (<i>^bnk</i>)</td>
  </tr>
  <tr>
    <td><i>ins=&lt;0..127&gt;</i></td>
    <td>the Instrument number (<i>^ins</i>)</td>
  </tr>
  <tr>
    <td><i>chn=&lt;0..127&gt;</i></td>
    <td>the Channel number (<i>^chn</i>)</td>
  </tr>
</table>

The variables could also be used for other purposes of course, they are only placeholders for typical usecases.

## ENC

The ENC command configures rotary encoders which are connected to a [MBHP_DIN](mbhp_din.html) module:
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>ENC Parameter
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>n=&lt;1..128&gt;</i></td>
    <td>Specifies the encoder number which should be configured; it can range from 1..128</td>
  </tr>
  <tr>
    <td><i>sr=&lt;1..32&gt;</i></td>
    <td>Sets the DIN shift register to which the encoder is connected. 1 stands for the first DIN in the chain, 2 for the second, etc...</td>
  </tr>
  <tr>
    <td><i>pins=&lt;pin-a&gt;:&lt;pin-b&gt;</i></td>
    <td>Sets the pair of digital input pins of the DIN shift register to which the encoder is connected. The allowed pinning is restricted to following combinations:
      <ul class="CL">
        <li><i>0:1</i> encoder connected to input pin D0 and D1
        </li><li><i>2:3</i> encoder connected to input pin D2 and D3
        </li><li><i>4:5</i> encoder connected to input pin D4 and D5
        </li><li><i>6:7</i> encoder connected to input pin D6 and D7
      </li></ul>
      If you notice that the encoder increments in the wrong direction, just swap the two numbers: <i>1:0</i>, <i>3:2</i>, <i>5:4</i> resp. <i>7:6</i>. It isn't required to change the wiring!
    </td>
  </tr>
  <tr>
    <td><i>type=&lt;name&gt;</i></td>
    <td>Sets the encoder type: <i>non_detented</i>, <i>detented1</i>, <i>detented2</i>, <i>detented3</i>, <i>detented4</i> or <i>detented5</i>.<br>
      A documentation about these types can be found in <a href="https://www.midibox.org/dokuwiki/doku.php?id=encoders" target="_blank">this Wiki article</a>.
    </td>
  </tr>
</table>

## DIN_MATRIX

The DIN_MATRIX command configures button matrices which are connected between DIN/DOUT shift registers. Please note that all assigned shift registers can't be used for common button or LED functions anymore:
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>DIN_MATRIX Parameter
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>n=&lt;1..16&gt;</i></td>
    <td>Specifies the matrix number which should be configured; it can range from 1..16</td>
  </tr>
  <tr>
    <td><i>rows=&lt;4|8|16&gt;</i></td>
    <td>Sets the number of rows which should be scanned:
      <ul class="CL">
        <li><i>rows=4</i>: 4 selection pulses are output by the DOUT register specified with <i>sr_dout_sel1</i>. The pulses are available twice: at D7:D4 and D3:D0.<br>This configuration allows to scan up to 4x8 buttons with a single DIN, or 4x16 buttons with two DINs.
        </li><li><i>rows=8</i>: 8 selection pulses are output by the DOUT register specified with <i>sr_dout_sel1</i>. The pulses are available at D7:D0<br>This configuration allows to scan up to 8x8 buttons with a single DIN, or 8x16 buttons with two DINs.
        </li><li><i>rows=16</i>: 16 selection pulses are output by the DOUT registers specified with <i>sr_dout_sel1</i> and <i>sr_dout_sel2</i>. The pulses are available at D7:D0 of each register.<br>This configuration allows to scan up to 16x8 buttons with a single DIN, or 16x16 buttons with two DINs.
      </li></ul>
  </td></tr>
  <tr>
    <td><i>inverted=&lt;1|0&gt;<br>inverted_sel=&lt;1|0&gt;</i></td>
    <td>DOUT selection lines will be inverted with <i>inverted=1</i> or <i>inverted_sel=1</i>. This is required if the diodes of the button matrix have been connected in the opposite order:
       <ul class="CL">
          <li><i>inverted=0</i>: Cathodes are connected to the DOUT selection lines, see also <a href="midio128/midio128_v3_scanmatrix.pdf" target="_blank">this schematic</a>.
          </li><li><i>inverted=1</i>: Inverting sink drivers have been added to the DOUT register.
          </li><li><i>inverted_sel=1 and inverted_row=1</i>: Anodes are connected to the DOUT selection lines (not standard, but sometimes required if already existing hardware should be re-used).
       </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>inverted_row=&lt;1|0&gt;</i></td>
    <td>DIN row patterns can be inverted with <i>inverted_row=1</i>
  </td></tr>
  <tr>
    <td><i>sr_dout_sel1=&lt;0..32&gt;</i></td>
    <td>Sets the first DOUT shift register which should output the row selection signals.</td>
  </tr>
  <tr>
    <td><i>sr_dout_sel2=&lt;0..32&gt;</i></td>
    <td>Sets the second DOUT shift register which should output the row selection signals in a <i>row=16</i> setup.<br>Set this parameter to 0 if a second DOUT is not required.</td>
  </tr>
  <tr>
    <td><i>sr_din1=&lt;0..32&gt;</i></td>
    <td>Sets the first DIN shift register of the button matrix.</td>
  </tr>
  <tr>
    <td><i>sr_din2=&lt;0..32&gt;</i></td>
    <td>Sets the (optional) second DIN shift register of the button matrix.</td>
  </tr>
  <tr>
    <td><i>mirrored_row=&lt;1|0&gt;</i></td>
    <td>The pins of a DIN row can be mirrored. This happens only for the shift register value itself. Means: if two DIN shift registers are assigned to the row, they won't be swapped. If this is desired, just change the <i>sr_din1</i>/<i>sr_din2</i> assignments.
  </td></tr>
  <tr>
    <td><i>button_emu_id_offset=&lt;1..4095&gt;</i></td>
    <td>With a value &gt;0, the button matrix will trigger EVENT_BUTTON events instead of EVENT_BUTTON_MATRIX, starting with the specified ID. A matrix of 8x8 buttons can emulate 64 buttons with individual event assignments this way.<br>
      In order to avoid conflicts with buttons which are directly connected to DIN pins (and which are accessed with BUTTON:1 .. BUTTON:256), it's recommended specify emulated ids outside this range, e.g. <i>button_emu_id_offset=1001</i>.
  </td></tr>
</table>

## DOUT_MATRIX

The DOUT_MATRIX command configures LED matrices which are connected between multiple DOUT shift registers.

Usecases:
- Already with 2 DOUT shift registers it's possible to control 64 LEDs. One DOUT is used to select the column, the second DOUT to set the row pattern. By using the *led_emu_id_offset* parameter they behave like common EVENT_LED elements and can be controlled individually. This saves some hardware! (only 2 DOUT shift registers instead of 8 to drive 64 LEDs).\
  Other useful hardware configurations: with 1 DOUT assigned to the column, and two assigned to the row, up to 128 LEDs can be controlled from 3 DOUT shift registers. With two DOUTs assigned to the column, and two assigned to the row, up to 256 LEDs can be controlled from 4 DOUT shift registers.
- Actually each matrix provides three separate "row layers", called r, g, b (red, green, blue). You get the message: this allows you to control multicolour LEDs!
- LED Rings and Meters - see also the LED_MATRIX_PATTERN configuration below. The *led_matrix_pattern* can be passed from a control element (e.g. EVENT_ENC) to the LED matrix in order to output a pattern based on the event value.
- LED Digits (7-segment displays) are controlled from a DOUT_MATRIX as well. Here are some interconnection diagrams with the appr. .NGC configuration examples:
  - [Interconnections for 5 7bit displays](midibox_ng/mbng_led_digits_5x7bit.pdf) (<a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/leddig1.ngc" target="_blank">cfg/test/leddig1.ngc</a>)
  - [Interconnections for MTC and Status LED Digits of a Logic Control Emulation](midibox_ng/mbng_led_digits_mtc.pdf) (<a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/leddig2.ngc" target="_blank">cfg/test/leddig2.ngc</a>)

Available configuration parameters:
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>DOUT_MATRIX Parameter
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>n=&lt;1..16&gt;</i></td>
    <td>Specifies the matrix number which should be configured; it can range from 1..16</td>
  </tr>
  <tr>
    <td><i>rows=&lt;4|8|16&gt;</i></td>
    <td>Sets the number of rows which should be scanned:
      <ul class="CL">
        <li><i>rows=4</i>: 4 selection pulses are output by the DOUT register specified with <i>sr_dout_sel1</i>. The pulses are available twice: at D7:D4 and D3:D0.<br>This configuration allows to scan up to 4x8 LEDs with two DOUTs, or 4x16 LEDs with three DOUTs.
        </li><li><i>rows=8</i>: 8 selection pulses are output by the DOUT register specified with <i>sr_dout_sel1</i>. The pulses are available at D7:D0<br>This configuration allows to scan up to 8x8 LED with two DOUTs, or 8x16 LEDs with three DOUTs.
        </li><li><i>rows=16</i>: 16 selection pulses are output by the DOUT registers specified with <i>sr_dout_sel1</i> and <i>sr_dout_sel2</i>. The pulses are available at D7:D0 of each register.<br>This configuration allows to scan up to 16x8 LEDs with three DOUTs, or 16x16 LEDs with four DOUTs.
      </li></ul>
  </td></tr>
  <tr>
    <td><i>inverted=&lt;1|0&gt;</i></td>
    <td>DOUT selection lines will be inverted with <i>inverted=1</i>. This is required if the LEDs of the matrix have been connected in the opposite order:
       <ul class="CL">
          <li><i>inverted=0</i>: Cathodes are connected to the DOUT selection lines, see also <a href="mbhp/mbhp_blm_map.pdf" target="_blank">this schematic</a>.
          </li><li><i>inverted=1</i>: Inverting sink drivers have been added to the DOUT register.
          </li><li><i>inverted_sel=1 and inverted_row=1</i>: Anodes are connected to the DOUT selection lines (swapped polarity)
       </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>inverted_row=&lt;1|0&gt;</i></td>
    <td>DOUT row patterns can be inverted with <i>inverted_row=1</i>
  </td></tr>
  <tr>
    <td><i>sr_dout_sel1=&lt;0..32&gt;</i></td>
    <td>Sets the first DOUT shift register which should output the row selection signals.</td>
  </tr>
  <tr>
    <td><i>sr_dout_sel2=&lt;0..32&gt;</i></td>
    <td>Sets the second DOUT shift register which should output the row selection signals in a <i>row=16</i> setup.<br>Set this parameter to 0 if a second DOUT is not required.</td>
  </tr>
  <tr>
    <td><i>sr_dout_r1=&lt;0..32&gt;</i></td>
    <td>Sets the first DOUT shift register of the LED matrix row.</td>
  </tr>
  <tr>
    <td><i>sr_dout_r2=&lt;0..32&gt;</i></td>
    <td>Sets the (optional) second DOUT shift register of the LED matrix row.</td>
  </tr>
  <tr>
    <td><i>sr_dout_g1=&lt;0..32&gt;</i><br><i>sr_dout_g2=&lt;0..32&gt;</i></td>
    <td>These parameters allow to drive duo-colour or RGB LEDs by using a second set of DOUTs connected to the green LEDs.</td>
  </tr>
  <tr>
    <td><i>sr_dout_b1=&lt;0..32&gt;</i><br><i>sr_dout_b2=&lt;0..32&gt;</i></td>
    <td>These parameters allow to drive RGB LEDs by using a third set of DOUTs connected to the blue LEDs.</td>
  </tr>
  <tr>
    <td><i>mirrored_row=&lt;1|0&gt;</i></td>
    <td>The pins of the DOUT rows can be mirrored. This happens only for the shift register value itself. Means: if two DOUT shift registers are assigned to the row, they won't be swapped. If this is desired, just change the <i>sr_dout_r1</i>/<i>sr_dout_r2</i> assignments.
  </td></tr>
  <tr>
    <td><i>led_emu_id_offset=&lt;1..4095&gt;</i></td>
    <td>With a value &gt;0, the LED matrix will listen on EVENT_LED events instead of EVENT_LED_MATRIX, starting with the specified ID. A matrix of 8x8 LED can emulate 64 LEDs with individual event assignments this way.<br>
      In order to avoid conflicts with LEDs which are directly connected to DOUT pins (and which are accessed with LED:1 .. LED:256), it's recommended specify emulated ids outside this range, e.g. <i>led_emu_id_offset=1001</i>.
  </td></tr>
  <tr>
    <td><i>lc_meter_port=&lt;USB1..USB4|IN1..IN4&gt;</i></td>
    <td>Special option for the Logic/Mackie Control emulation. It allows to transfer incoming Poly Preasure events (which are used by the protocol to trigger the meters) to LED bars. An usage example can be found in following template (search for "meter"):  <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/templates/logictrl.ngc" target="_blank">logictrl.ngc</a>
  </td></tr>
  <tr>
    <td><i>max72xx_enabled=&lt;1|0&gt;</i><br><i>max72xx_cs=&lt;0|1&gt;</i></td>
    <td>With <i>max72xx_enabled=1</i> the LEDs are controlled from a chain of MAX72xx devices at port J19 instead of DOUT shift registers. Each device drives 64 LEDs, up to 16 devices can be chained.<br>
      Set <i>rows</i> to 8*&lt;number-of-devices&gt;, e.g. <i>rows=24</i> for 3 devices. The <i>sr_*</i> parameters are not relevant in this case.<br>
      <i>max72xx_cs=0</i>: CS line connected to J19.RC1, <i>max72xx_cs=1</i>: CS line connected to J19.RC2. Please take care that the CS line doesn't conflict with the AINSER and AOUT configuration!<br>
      Only a single MAX72xx chain is supported. Configuration example: <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/max72xx.ngc" target="_blank">max72xx.ngc</a></td>
  </tr>
</table>

Please note that all assigned shift registers can't be used for other purposes anymore! E.g. if only 4 rows are scanned, and accordingly only 4 pins are used to select the columns, the remaining 4 pins of the shift register can't be used to control 4 LEDs directly!

## LED_MATRIX_PATTERN

The LED_MATRIX_PATTERN command is used in conjunction with LED Rings to configure the output based on an incoming value for EVENT_LED_MATRIX elements with the *led_matrix_pattern* parameter. Optionally the pattern can also be selected by a EVENT_ENC element if no EVENT_LED_MATRIX event has been defined.

Each pattern-set consists of 17 entries. 16 entries are scaled over the specified min/max range of incoming value. The 17th entry is called 'M' and is used when the middle of the value range has been reached.
Examples for a typical patterns for a LED Ring with 11 LEDs, and a 12th "center" LED (see also <a href="http://www.ucapps.de/mbhp/mbhp_doutx4_ledrings.pdf" target="_blank">this schematic</a>):
<div><pre style="margin-left:50px; font-size:8pt">
# LED_MATRIX_PATTERNs
LED_MATRIX_PATTERN n= 1  pos= 0  pattern=1000000000000000
LED_MATRIX_PATTERN n= 1  pos= 1  pattern=1100000000000000
LED_MATRIX_PATTERN n= 1  pos= 2  pattern=1100000000000000
LED_MATRIX_PATTERN n= 1  pos= 3  pattern=1110000000000000
LED_MATRIX_PATTERN n= 1  pos= 4  pattern=1110000000000000
LED_MATRIX_PATTERN n= 1  pos= 5  pattern=1111000000000000
LED_MATRIX_PATTERN n= 1  pos= 6  pattern=1111000000000000
LED_MATRIX_PATTERN n= 1  pos= 7  pattern=1111100000000000
LED_MATRIX_PATTERN n= 1  pos= M  pattern=1111110000010000
LED_MATRIX_PATTERN n= 1  pos= 8  pattern=1111111000000000
LED_MATRIX_PATTERN n= 1  pos= 9  pattern=1111111100000000
LED_MATRIX_PATTERN n= 1  pos=10  pattern=1111111100000000
LED_MATRIX_PATTERN n= 1  pos=11  pattern=1111111110000000
LED_MATRIX_PATTERN n= 1  pos=12  pattern=1111111110000000
LED_MATRIX_PATTERN n= 1  pos=13  pattern=1111111111000000
LED_MATRIX_PATTERN n= 1  pos=14  pattern=1111111111000000
LED_MATRIX_PATTERN n= 1  pos=15  pattern=1111111111100000
<!---->
LED_MATRIX_PATTERN n= 2  pos= 0  pattern=1111110000000000
LED_MATRIX_PATTERN n= 2  pos= 1  pattern=0111110000000000
LED_MATRIX_PATTERN n= 2  pos= 2  pattern=0111110000000000
LED_MATRIX_PATTERN n= 2  pos= 3  pattern=0011110000000000
LED_MATRIX_PATTERN n= 2  pos= 4  pattern=0001110000000000
LED_MATRIX_PATTERN n= 2  pos= 5  pattern=0001110000000000
LED_MATRIX_PATTERN n= 2  pos= 6  pattern=0000110000000000
LED_MATRIX_PATTERN n= 2  pos= 7  pattern=0000010000000000
LED_MATRIX_PATTERN n= 2  pos= M  pattern=0000111000010000
LED_MATRIX_PATTERN n= 2  pos= 8  pattern=0000010000000000
LED_MATRIX_PATTERN n= 2  pos= 9  pattern=0000011000000000
LED_MATRIX_PATTERN n= 2  pos=10  pattern=0000011000000000
LED_MATRIX_PATTERN n= 2  pos=11  pattern=0000011100000000
LED_MATRIX_PATTERN n= 2  pos=12  pattern=0000011110000000
LED_MATRIX_PATTERN n= 2  pos=13  pattern=0000011110000000
LED_MATRIX_PATTERN n= 2  pos=14  pattern=0000011111000000
LED_MATRIX_PATTERN n= 2  pos=15  pattern=0000011111100000
<!---->
LED_MATRIX_PATTERN n= 3  pos= 0  pattern=1000000000000000
LED_MATRIX_PATTERN n= 3  pos= 1  pattern=0100000000000000
LED_MATRIX_PATTERN n= 3  pos= 2  pattern=0100000000000000
LED_MATRIX_PATTERN n= 3  pos= 3  pattern=0010000000000000
LED_MATRIX_PATTERN n= 3  pos= 4  pattern=0010000000000000
LED_MATRIX_PATTERN n= 3  pos= 5  pattern=0001000000000000
LED_MATRIX_PATTERN n= 3  pos= 6  pattern=0000100000000000
LED_MATRIX_PATTERN n= 3  pos= 7  pattern=0000010000000000
LED_MATRIX_PATTERN n= 3  pos= M  pattern=0000111000010000
LED_MATRIX_PATTERN n= 3  pos= 8  pattern=0000010000000000
LED_MATRIX_PATTERN n= 3  pos= 9  pattern=0000001000000000
LED_MATRIX_PATTERN n= 3  pos=10  pattern=0000000100000000
LED_MATRIX_PATTERN n= 3  pos=11  pattern=0000000100000000
LED_MATRIX_PATTERN n= 3  pos=12  pattern=0000000010000000
LED_MATRIX_PATTERN n= 3  pos=13  pattern=0000000001000000
LED_MATRIX_PATTERN n= 3  pos=14  pattern=0000000001000000
LED_MATRIX_PATTERN n= 3  pos=15  pattern=0000000000100000
</pre></div>

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>LED_MATRIX_PATTERN Parameter
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>n=&lt;1..4&gt;</i></td>
    <td>Specifies the pattern-set number; it can range from 1..4</td>
  </tr>
  <tr>
    <td><i>pos=&lt;0..15|M&gt;</i></td>
    <td>Specifies the position for the following pattern (0..15, or M for middle position)
  </td></tr><tr>
  </tr><tr>
    <td><i>pattern=&lt;16-bit-binary&gt;</i></td>
    <td>Sets the pattern for the given position. It consists of 16 binary digits (0 or 1 for LED off/on)
  </td></tr><tr>
</tr></table>

## LC_METER_PATTERN

Similar to LED_MATRIX_PATTERN, but this command changes the pattern of the Logic/Mackie Control meters (see *lc_meter_port* in the DOUT_MATRIX chapter):
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>LC_METER_PATTERN Parameter
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>pos=&lt;0..15|O&gt;</i></td>
    <td>Specifies the meter level for the following pattern (0..15), or O (the letter, not the number) for the overload LED</td>
  </tr>
  <tr>
    <td><i>pattern=&lt;16-bit-binary&gt;</i></td>
    <td>Sets the pattern for the given position. It consists of 16 binary digits (0 or 1 for LED off/on)</td>
  </tr>
</table>

A complete configuration can be found in the <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/templates/logictrl.ngc" target="_blank">logictrl.ngc template</a>.

## SRIO

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>SRIO Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>num_sr=&lt;1..32&gt;</i></td>
    <td>By default 32 DIN and DOUT shift registers are scanned, which result into an update rate of ca. 420 uS on a STM32F4 based core.<br>
    With (for example) <i>SRIO num_sr=8</i> only up to 8 DIN and 8 DOUT SRs will be scanned anymore, but the update rate is reduced to ca. 110..120 uS (a little bit more than a quarter due to SR handling overhead).</td>
  </tr>
  <tr>
    <td><i>debounce_cycles=&lt;0..65535&gt;</i></td>
    <td>This command allows to enable a debouncing mechanism for digital inputs (buttons). The number specifies the dead time in SRIO cycles at which button events will be rejected.<br>
The time of a SRIO cycle depends on the num_sr configuration, typically it's around 420 uS for 32 SRs, which means that with debounce_cycles=20 the debouncing dead time is 8.4 mS.</td>
  </tr>
</table>

## DIO

The DIO command has been added for [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) users who want to start with a very simple MIDIbox NG setup and only need a small number of digital inputs and outputs (e.g. for buttons, encoders and/or LEDs), and don't want to connect serial shift registers (MBHP_DINX4, MBHP_DOUTX4, MBHP_DIO_MATRIX). In this case, J10A and J10B can be used for up to 16 digital pins, and J5A/J5B for 8 additional pins. Each port can overrule a DIN and/or DOUT shift register.
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>DIO Parameter
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>port=&lt;port-name&gt;</i></td>
    <td>Specifies the IO port which should be configured:
<ul class="CL">
  <li><b>STM32F4:</b> <i>port=&lt;J10A, J10B or J5AB&gt;</i><br>
  </li><li><b>LPC17:</b> <i>port=&lt;J10, J28 or J5AB&gt;</i>
</li></ul></td>
  </tr>
  <tr>
    <td><i>emu_din_sr=&lt;1..32&gt;</i></td>
    <td>The selected port will overrule a DIN shift register position, so that 8 inputs are available. Note that internal pull-up devices will be enabled, which means that buttons could be connected directly between J10 pins and ground.<br>
If <i>emu_dout_sr</i> is specified for the same port as well, the <i>output_mask</i> parameter selects which pins are used as inputs.</td>
  </tr>
  <tr>
    <td><i>emu_dout_sr=&lt;1..32&gt;</i></td>
    <td>The selected port will overrule a DOUT shift register position, so that 8 outputs at 3.3V are available.<br>
If <i>emu_din_sr</i> is specified for the same port as well, the <i>output_mask</i> parameter selects which pins are used as outputs.</td>
  </tr>
  <tr>
    <td><i>output_mask=&lt;8-bit-binary&gt;</i></td>
    <td>Allows to mix inputs and outputs at the same port. It consists of 8 binary digits which stand for D0..D7: 0 selects an input, 1 selects an output. If this parameter isn't specified, all pins are used as outputs once <i>emu_dout_sr</i> is set. Example:
<tt><pre>
# D0..D3 used as inputs, D4..D7 used as outputs
DIO  port=J10B  emu_din_sr=1  emu_dout_sr=1  output_mask=00001111
</pre></tt>
    If analog inputs should be used at J5 as well, the AIN command has to be located before the DIO command.</td>
  </tr>
</table>

Configuration examples:
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/diocfg_1.ngc" target="_blank">diocfg_1.ngc</a>: use J10A and J10B for up to 16 buttons
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/diocfg_2.ngc" target="_blank">diocfg_2.ngc</a>: use J10A for 8 buttons, and J10B for 8 LEDs
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/diocfg_3.ngc" target="_blank">diocfg_3.ngc</a>: use J10B for 4 buttons and 4 LEDs
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/diocfg_4.ngc" target="_blank">diocfg_4.ngc</a>: mixes digital inputs, outputs and analog inputs at J5A/J5B

## KEYBOARD

The KEYBOARD command configures (hardware) keyboards. The same driver like for [MIDIbox KB](midibox_kb.html) is used, but the scan frequency is slower (10 times!). Each row is scanned in 320 uS (instead of 32 uS). This has to be considered in the velocity delay configuration: delay_slowest should be 100 (instead of 1000), and delay_fastest should be 5 (instead of 50)

Here a typical keyboard configuration for a Fatar DF type with 61 keys:
<div><pre style="margin-left:10px; font-size:8pt; font-size:8pt">
KEYBOARD n=1   rows=8  dout_sr1=1  dout_sr2=2  din_sr1=1  din_sr2=2 \
               din_inverted=0  break_inverted=0  din_key_offset=32 \
               make_debounced=0 \
               scan_velocity=1  scan_optimized=0  note_offset=28 \
               delay_fastest=5  delay_fastest_black_keys=0  delay_slowest=100
<!---->
EVENT_KB id=1  type=NoteOn chn=1 key=any use_key_number=1 range=0:127  lcd_pos=1:1:1 label="Note %n"
</pre></div>

List of parameters:
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>KEYBOARD Parameter
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>n=&lt;1..2&gt;</i></td>
    <td>Specifies the keyboard which should be configured</td>
  </tr>
  <tr>
    <td><i>rows=&lt;0..16&gt;</i></td>
    <td>Number of rows which should be scanned (0 disables the keyboard)</td>
  </tr>
  <tr>
    <td><i>dout_sr1=&lt;0..32&gt;</i><br><i>dout_sr2=&lt;0..32&gt;</i></td>
    <td>DOUT shift registers which select the rows (0: not used)</td>
  </tr>
  <tr>
    <td><i>din_sr1=&lt;0..32&gt;</i><br><i>din_sr2=&lt;0..32&gt;</i></td>
    <td>DIN shift registers which scan the contacts (0: not used)</td>
  </tr>
  <tr>
    <td><i>din_key_offset=&lt;0..127&gt;</i></td>
    <td>Key offset between the first and the second DIN: 32 (default) for keyboards with 61 and 76 keys, 40 for 88 keys</td>
  </tr>
  <tr>
    <td><i>din_inverted=&lt;0|1&gt;</i></td>
    <td>Set to 1 if the DIN signals are inverted</td>
  </tr>
  <tr>
    <td><i>break_inverted=&lt;0|1&gt;</i></td>
    <td>Set to 1 if only the break contacts are inverted</td>
  </tr>
  <tr>
    <td><i>make_debounced=&lt;0|1&gt;</i></td>
    <td>If set to 1, the make contacts will be debounced</td>
  </tr>
  <tr>
    <td><i>break_is_make=&lt;0|1&gt;</i></td>
    <td>If set to 1, the break contact will already trigger the note. Can also be changed with the <i>KbBreakIsMake</i> meta event</td>
  </tr>
  <tr>
    <td><i>scan_velocity=&lt;0|1&gt;</i></td>
    <td>Set to 1 (default) if the keyboard has break and make contacts for velocity</td>
  </tr>
  <tr>
    <td><i>scan_optimized=&lt;0|1&gt;</i></td>
    <td>If set to 1, make contacts will only be scanned if at least one break contact is activated</td>
  </tr>
  <tr>
    <td><i>note_offset=&lt;0..127&gt;</i></td>
    <td>Note number of the first key: 21 for 88 keys, 28 for 76 keys, 36 (default) for 61 and 49 keys, 48 for 25 keys</td>
  </tr>
  <tr>
    <td><i>delay_fastest=&lt;0..65535&gt;</i></td>
    <td>Fastest delay for the velocity calculation (default: 5)</td>
  </tr>
  <tr>
    <td><i>delay_fastest_black_keys=&lt;0..65535&gt;</i></td>
    <td>Optional fastest delay for the black keys. With 0 (default) the value of <i>delay_fastest</i> is taken</td>
  </tr>
  <tr>
    <td><i>delay_slowest=&lt;0..65535&gt;</i></td>
    <td>Slowest delay for the velocity calculation (default: 100)</td>
  </tr>
</table>

Configuration examples:
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/kb_1.ngc" target="_blank">kb_1.ngc</a>: simple configuration
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/kb_2.ngc" target="_blank">kb_2.ngc</a>: usage of a velocity map
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/kb_3.ngc" target="_blank">kb_3.ngc</a>: splitting keyboard into two zones
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/kb_4.ngc" target="_blank">kb_4.ngc</a>: forwarding to CV outputs
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/kb_5.ngc" target="_blank">kb_5.ngc</a>: using the KbBreakIsMake option
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/kb_6.ngc" target="_blank">kb_6.ngc</a>/<a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/kb_6.ngr" target="_blank">kb_6.ngr</a>: selectable transpose and velocity map

Please note, that the configuration commands are identical "set kb..." as documented at the [MIDIbox KB page](http://www.ucapps.de/midibox_kb.html). This means, that the keyboard parameters can also be changed during runtime to determine the best matching values, before they are written into the .NGC file.

Optionally the delay_slowest values can be calibrated for each individual key of the keyboard. The values are stored in the .NGK file, and can be edited with the MIOS Filebrowser. The procedure is described in the [MIOS Terminal chapter](midibox_ng_manual_term.html#keyboard-calibration). Key calibration isn't supported by the MBHP_CORE_LPC17.

## AIN

The AIN command allows to enable/disable core based analog inputs with the *enable_mask* parameter. It consists of 6 binary digits which stand for J5A.A0..J5B.A5, resp. 8 binary digits which stand for J5A.A0..J5B.A7 on a [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) module.

Example:
<div><pre style="margin-left:50px; font-size:8pt">
# AIN hardware
# MBHP_CORE_LPC17:
AIN enable_mask=110000
# MBHP_CORE_STM32F4:
AIN enable_mask=11000000
</pre></div>

will enable the J5A.A0 and J5A.A1 inputs.

The resolution at which changes are notified can be specified with *resolution=&lt;4..12bit&gt;*, e.g. *AIN resolution=7bit*. Please note that higher resolutions reduce the jitter rejection, with 12bit there won't be any.

In addition, it's possible to specify the physical min/max limits for each individual input pin with this command, example:
<div><pre style="margin-left:50px; font-size:8pt">
AIN pinrange=1:18:4065
AIN pinrange=2:18:4065
</pre></div>

Syntax: *pinrange=&lt;pin&gt;:&lt;min&gt;:&lt;max&gt;\[&lt;:spread_center&gt;\]*

Purpose: under certain circumstances, a connected potentiometer doesn't output 0V on the min position, and/or 3.3V on the max position due to physical limitations. The *pinrange* parameter allows to overcome this by scaling the received conversion values to the full 0..4095 range.\
In order to find out the value range of a pot, please activate the debug mode by entering **set debug on** in the MIOS Terminal. This mode will output the original conversion values whenever the pot is moved. The minimum/maximum displayed values are the ones which have to be specified with the *pinrange* parameter.

If a Pitchwheel (a pot which snaps to the center position) is connected, you may notice that the middle value won't always be reached due to mechanical reasons.\
In order to solve this issue, the *:spread_center* option can be used:
<div><pre style="margin-left:50px; font-size:8pt">
AIN pinrange=1:18:4065:spread_center
</pre></div>

It spreads the deadband around the center position by +/- 40 (in 12bit resolution) to ensure a reliable middle value when the Pitchwheel snaps back.

**Please note:** unconnected analog inputs which haven't been disabled will generate random MIDI event values! It's strongly recommended to disable unused pins in the *enable_mask*, or to connect these pins to ground!

## AINSER

The AINSER command configures the [MBHP_AINSER64](mbhp_ainser64.html) resp. [MBHP_AINSER8](mbhp_ainser8.html) module:
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>AINSER Parameter
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>n=&lt;1..2&gt;</i></td>
    <td>Specifies the AINSER module which should be configured (1 or 2)</td>
  </tr>
  <tr>
    <td><i>enabled=&lt;0|1&gt;</i></td>
    <td>Enables the module with 1, disables the module with 0 so that it doesn't generate EVENT_AINSER events.</td>
  </tr>
  <tr>
    <td><i>muxed=&lt;0|1&gt;</i></td>
    <td>Enables the multiplexers of a AINSER64 module with muxed=1 (default).<br>
                        Use muxed=0 for the AINSER8 module.<br>
                        Please note that regardless of the muxed setting, the pin number (and accordingly hw_id) of the second module always starts at offset 65.</td>
  </tr>
  <tr>
    <td><i>cs=&lt;0|1&gt;</i></td>
    <td>Specifies the "chip select" line which is jumpered with J4 of the module. Each module has to be configured for a dedicated chip select line!<br><i>cs=0</i> selects CS1, <i>cs=1</i> selects CS2 (sorry for the confusion...)</td>
  </tr>
  <tr>
    <td><i>resolution=&lt;4..12bit&gt;</i></td>
    <td>Specifies the resolution at which the analog inputs should be scanned.<br>
    By default the pins are scanned at 7bit resolution. Up to 12bit is supported, but in this case there won't be any (deadband based) jitter rejection.<br>
    So, the recommended values are:
      <ul class="CL">
        <li><i>7bit</i> for sending common MIDI events
        </li><li><i>11bit</i> for sending high-resolution MIDI events
      </li></ul>
      The 11bit setting requires a clean pot wiring! Ground and +5V should be wired star-like, and the middle pins of the pots should be wired with shielded cables.<br>
      If you should still notice jittering values with this resolution, try lower options such as 10bit or 9bit first - maybe this already satisies your needs before you've to spend a lot of effort into hardware improvements.<br>
      Please note that the resolution setting is independent from the resolution sent by a MIDI event. This one will be scaled automatically to the target resolution depending on the specified range!
  </td></tr>
  <tr>
    <td><i>num_pins=&lt;1..64&gt;</i></td>
    <td>Specifies the number of scanned analog input pins.<br>
      By default all 64 pins of the MBHP_AINSER module will be scanned. It makes sense to specify a lower number of the upper analog inputs are not connected (even not to ground) to avoid the generation of random values due to the floating inputs.</td>
  </tr>
  <tr>
    <td><i>pinrange=&lt;pin&gt;:&lt;min&gt;:&lt;max&gt;[&lt;:spread_center&gt;]</i></td>
    <td>Specifies the physical min/max limits for each individual input pin with this command, example:
<tt><pre>
AINSER pinrange=1:18:4065
AINSER pinrange=2:18:4065
</pre></tt>
    Purpose: under certain circumstances, a connected potentiometer doesn't output 0V on the min position, and/or 3.3V on the max position due to physical limitations. The <i>pinrange</i> parameter allows to overcome this by scaling the received conversion values to the full 0..4095 range.<br>
In order to find out the value range of a pot, please activate the debug mode by entering <b>set debug on</b> in the MIOS Terminal. This mode will output the original conversion values whenever the pot is moved. The minimum/maximum displayed values are the ones which have to be specified with the <i>pinrange</i> parameter.<br>
If a Pitchwheel (a pot which snaps to the center position) is connected, you may notice that the middle value won't always be reached due to mechanical reasons.<br>
In order to solve this issue, the <i>:spread_center</i> option can be used:
<tt><pre>
AINSER pinrange=1:18:4065:spread_center
</pre></tt>
It spreads the deadband around the center position by +/- 40 (in 12bit resolution) to ensure a reliable middle value when the Pitchwheel snaps back.
  </td></tr>
</table>

## MF

The MF command configures the [MBHP_MF_NG](mbhp_mf_ng.html) module. The module has to be configured for "Motormix" emulation, because this protocol allows to send and receive fader movements over dedicated MIDI channels with 14bit resolution. It's allowed to connect multiple modules in a MIDI chain, in such a case the MIDI merger has to be configured as "MIDIbox Link Endpoint" for the last module, and as "MIDIbox Link Forwarding Point" for the remaining modules in the MBHP_MF_NG configuration tool which is part of [MIOS Studio](mios_studio.html):
<div><img src="mios_studio/mios_studio_mbhp_mf_ng_tool.png" width="702" height="680"></div>

List of parameters:
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>MF Parameter
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>n=&lt;1..4&gt;</i></td>
    <td>Specifies the MF module which should be configured (1..4)</td>
  </tr>
  <tr>
    <td><i>enabled=&lt;0|1&gt;</i></td>
    <td>Enables the module with 1, disables the module with 0 so that it doesn't generate EVENT_MF events.</td>
  </tr>
  <tr>
    <td><i>midi_in_port=&lt;IN1..IN4&gt;</i></td>
    <td>Sets the MIDI IN port to which the module is connected (IN1..IN4)<br>Please ensure that this port is not used by the <i>MIDI_ROUTER.</i></td>
  </tr>
  <tr>
    <td><i>midi_out_port=&lt;OUT1..OUT4&gt;</i></td>
    <td>Sets the MIDI OUT port to which the module is connected (OUT1..OUT4)<br>Please ensure that this port is not used by the <i>MIDI_ROUTER.</i></td>
  </tr>
  <tr>
    <td><i>config_port=&lt;USB1..USB4&gt;</i></td>
    <td>Sets the USB port over which the MBHP_MF_NG module should be configured (with the MIOS Studio based tool described above). It's recommended not to use USB1 for SysEx accesses (including firmware updates), since MIOS32 listens to the same port for firmware updates if it's assigned to the same SysEx Device ID. Any other USB port (USB2..USB4) will work without such potential collisions.</td>
  </tr>
  <tr>
    <td><i>chn=&lt;1..16&gt;</i></td>
    <td>Sets the MIDI channel over which the MBHP_MF_NG module will send and receive fader movements</td>
  </tr>
  <tr>
    <td><i>ts_first_button_id=&lt;0..4095&gt;</i></td>
    <td>With a value &gt;0, touch sensor events generated by the MBHP_MF_NG module will trigger EVENT_BUTTON elements with the specified ID upwards. This allows to convert these events into any over MIDI output (and/or to display them on the LCD)</td>
  </tr>
</table>

## AOUT

This command configures the AOUT module:

List of parameters:
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>AOUT Parameter
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>type=&lt;aout-type&gt;</i></td>
    <td>Specifies the AOUT module which is connected to port J19 of the <a href="mbhp_core_lpc17.html">MBHP_CORE_LPC17</a> module:
      <ul class="CL">
        <li><i>type=none</i>: disables the AOUT modules -&gt; no CV channels available!
        </li><li><i>type=AOUT</i>: selects the <a href="mbhp_aout.html">MBHP_AOUT</a> module
        </li><li><i>type=AOUT_LC</i>: selects the <a href="mbhp_aout_lc.html">MBHP_AOUT_LC</a> module
        </li><li><i>type=AOUT_NG</i>: selects the <a href="https://www.midibox.org/dokuwiki/aout_ng" target="_blank">MBHP_AOUT_NG</a> module
      </li></ul>
  </td></tr>
  <tr>
    <td><i>cs=&lt;0|1&gt;</i></td>
    <td>Specifies the "chip select" line which to which the AOUT module is connected:
      <ul class="CL">
        <li><i>cs=0</i>: CS line connected to J19.RC1
        </li><li><i>cs=1</i>: CS line connected to J19.RC2
      </li></ul>
      Please take care that the CS line doesn't conflict with the AINSER configuration, which uses the same serial port!
  </td></tr>
  <tr>
    <td><i>num_channels=&lt;1..32&gt;</i></td>
    <td>Specifies the number of channels which should be controlled via EVENT_CV events. The channel number corresponds with the EVENT id
  </td></tr>
</table>

Configuration example:
<div><pre style="margin-left:50px; font-size:8pt">
# initialize the AOUT module
AOUT  type=AOUT_NG  cs=0  num_channels=8
</pre></div>

Complete examples:
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/cv.ngc" target="_blank">Simple configuration</a>
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/cvhires.ngc" target="_blank">High-Res configuration</a>
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/cvnotes.ngc" target="_blank">Handling Note, Gate and Velocity</a>

## SCS

SCS stands for "Standard Control Surface" which is explained in the [SCS chapter](midibox_ng_manual_scs.html).

The SCS command allows to define the emulated button and encoder IDs which are used when the SCS is in the main page.

List of parameters:
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>SCS Parameter
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>soft1_button_emu_id=&lt;0..4095&gt;</i><br>
                                  <i>soft2_button_emu_id=&lt;0..4095&gt;</i><br>
                                  <i>soft3_button_emu_id=&lt;0..4095&gt;</i><br>
                                  <i>soft4_button_emu_id=&lt;0..4095&gt;</i><br>
                                  <i>soft5_button_emu_id=&lt;0..4095&gt;</i><br>
                                  <i>soft6_button_emu_id=&lt;0..4095&gt;</i><br>
                                  <i>soft7_button_emu_id=&lt;0..4095&gt;</i><br>
                                  <i>soft8_button_emu_id=&lt;0..4095&gt;</i><br>
                                  <i>shift_button_emu_id=&lt;0..4095&gt;</i></td>
    <td>A SCS button will emulate the specified BUTTON ID if the SCS is in the main page.<br>If the id is set to 0, the button function won't have any effect!</td>
  </tr>
  <tr>
    <td><i>enc_emu_id=&lt;0..4095&gt;</i></td>
    <td>A SCS encoder will emulate the specified ENC ID if the SCS is in the main page.<br>If the id is set to 0, the encoder function won't have any effect!</td>
  </tr>
  <tr>
    <td><i>lcd_pos=&lt;lcd&gt;:&lt;X&gt;:&lt;Y&gt;</i></td>
    <td>Specifies the LCD position at which the SCS menu page will be print when the MENU button is pressed.
                        The SCS allocates two lines on the LCD.<br>
                        The width of the SCS page depends on the number of items: each item consumes 5 characters.<br>
                        With the default value num_items=4 the page spans over a 2x20 screen.</td>
  </tr>
  <tr>
    <td><i>num_items=&lt;1..8&gt;</i></td>
    <td>Specifies the number of items which are handled in a SCS page. This also defines the screen size which is alloctated by the SCS when the menu system is active (MENU button pressed).<br>
                        Meaningful values:
                        <ul class="CL">
                          <li><i>num_items=3</i>: for a 2x16 LCD (15 characters allocated)
                          </li><li><i>num_items=4</i>: for a 2x20 LCD (default and recommended)
                          </li><li><i>num_items=8</i>: for a 2x40 LCD.<br>Potential problem with this configuration: only 4 soft buttons can be connected to J10 of the core module. The 4 remaining soft buttons (to select and change item 5..8) have to be connected to a MBHP_DIN module, and have to generate following meta events:
<tt><pre>
# define 4 addtional SCS soft buttons which can't be connected to J10:
EVENT_BUTTON id=  5  type=Meta   meta=ScsSoft5 range=0:1
EVENT_BUTTON id=  6  type=Meta   meta=ScsSoft6 range=0:1
EVENT_BUTTON id=  7  type=Meta   meta=ScsSoft7 range=0:1
EVENT_BUTTON id=  8  type=Meta   meta=ScsSoft8 range=0:1
</pre></tt>
                        </li></ul>
    </td>
  </tr>
</table>

Configuration example:
<div><pre style="margin-left:50px; font-size:8pt; font-size:8pt">
# the SCS should emulate button/enc functions in main page
SCS soft1_button_emu_id=2000 \
    soft2_button_emu_id=2001 \
    soft3_button_emu_id=2002 \
    soft4_button_emu_id=2003 \
    shift_button_emu_id=2004 \
    enc_emu_id=2000
<!---->
<!---->
# Controlled from SCS buttons at J10 in main page
EVENT_BUTTON id=2000  type=Meta   meta=SetBank   button_mode=OnOnly range=1:1  lcd_pos=1:17:1 label="Bnk%q"
EVENT_BUTTON id=2001  type=Meta   meta=SetBank   button_mode=OnOnly range=2:2  lcd_pos=1:17:1 label="Bnk%q"
EVENT_BUTTON id=2002  type=Meta   meta=SetBank   button_mode=OnOnly range=3:3  lcd_pos=1:17:1 label="Bnk%q"
EVENT_BUTTON id=2003  type=Meta   meta=SetBank   button_mode=OnOnly range=4:4  lcd_pos=1:17:1 label="Bnk%q"
EVENT_BUTTON id=2004  type=Meta   meta=EncFast:4 button_mode=OnOff  range=0:2
<!---->
# the SCS encoder at J10 just increments/decrements the bank
# redundant function - could be changed in future
EVENT_ENC    id=2000  type=Meta   meta=SetBank   range=1:4
</pre></div>

## ROUTER

The integrated MIDI router consists of 16 "nodes". Each node can be connected to an individual source and destination port. A node is activated by selecting a source MIDI channel != "--", e.g. 1..16 or All (for all channels). The node will forward a MIDI event to the destination port. Either to the original channel ("All"), or to a changed channel (1..16).

List of parameters:
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>ROUTER Parameter
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>n=&lt;1..16&gt;</i></td>
    <td>Specifies the ROUTER node which should be configured (1..16)</td>
  </tr>
  <tr>
    <td><i>src_port=&lt;port&gt;</i></td>
    <td>Specifies the source port from which MIDI events should be forwarded:
      <ul class="CL">
        <li><i>USB1..USB4</i>: for USB ports
        </li><li><i>IN1..IN4</i>: for MIDI ports
        </li><li><i>OSC1..OSC4</i>: for Ethernet based OSC ports
      </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>src_chn=&lt;0..17&gt;</i></td>
    <td>Allows to select a dedicated channel which should be forwarded:
      <ul class="CL">
        <li><i>0 or Off</i>: no channel will be forwarded (node disabled)
        </li><li><i>1..16</i>: only the specified MIDI channel will be forwarded, all others will be filtered
        </li><li><i>17 or All</i>: all MIDI channels will be forwarded
      </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>dst_port=&lt;port&gt;</i></td>
    <td>Specifies the destination port to which MIDI events should be forwarded:
      <ul class="CL">
        <li><i>USB1..USB4</i>: for USB ports
        </li><li><i>OUT1..OUT4</i>: for MIDI ports
        </li><li><i>OSC1..OSC4</i>: for Ethernet based OSC ports
      </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>dst_chn=&lt;0..17&gt;</i></td>
    <td>Allows to convert the incoming MIDI channel:
      <ul class="CL">
        <li><i>0 or Off</i>: no channel will be forwarded (node disabled)
        </li><li><i>1..16</i>: the incoming MIDI channel(s) will be changed to the specified channel
        </li><li><i>17 or All</i>: no conversion will take place
      </li></ul>
    </td>
  </tr>
</table>

**Please note:** the MIDI router can also be configured during runtime in the MIOS Terminal with the "set router" command. "router" will output an oversight over the complete configuration. See also the [MIOS Terminal chapter](midibox_ng_manual_term.html).

## ETH

The ETH command allows to configure the ethernet interface of the MBHP_CORE_LPC17 module:
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>ETH Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>dhcp=&lt;0|1&gt;</i></td>
    <td>if enabled (default), the Host IP, Network Mask and Gateway address will be requested from a DHCP Daemon (e.g. your wireless router) automatically whenever the ethernet cable is connected. The configuration could take some seconds depending on the responsiveness of your router.</td>
  </tr>
  <tr>
    <td><i>local_ip=&lt;ip&gt;</i></td>
    <td>Sets the IP address of your MIDIbox NG directly if <i>dhcp=0</i></td>
  </tr>
  <tr>
    <td><i>netmask=&lt;mask&gt;</i></td>
    <td>Sets the netmask of your MIDIbox NG directly if <i>dhcp=0</i></td>
  </tr>
  <tr>
    <td><i>gateway=&lt;ip&gt;</i></td>
    <td>Sets the IP address of the gateway (typically your router) directly if <i>dhcp=0</i></td>
  </tr>
</table>

## OSC

The OSC command configures the OSC ports. More details about the MIOS32 based OSC implementation can be found [at this page](midibox_osc.html).\
List of parameters:
Each OSC port has an individual remote IP, a remote port (to which OSC packets will be sent) and a local port (from which OSC packets will be received):
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>OSC Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>n=&lt;1..4&gt;</i></td>
    <td>Specifies the OSC port which should be configured (1..4)</td>
  </tr>
  <tr>
    <td><i>remote_ip=&lt;ip&gt;</i></td>
    <td>Sets the remote IP assigned to the OSC port (e.g. the IP of your iPad)</td>
  </tr>
  <tr>
    <td><i>remote_port=&lt;ip&gt;</i></td>
    <td>Sets the remote port to which OSC packets will be sent</td>
  </tr>
  <tr>
    <td><i>local_port=&lt;ip&gt;</i></td>
    <td>Sets the local port from which OSC packets will be received</td>
  </tr>
  <tr>
    <td><i>transfer_mode=&lt;format&gt;</i></td>
    <td>Following transfer formats are currently supported:
      <ul class="CL">
        <li><i>MIDI</i>: MIDI events are bundled into MIDI elements
        </li><li><i>Int</i>: uses human readable pathes, values are in integer format
        </li><li><i>Flt</i>: uses human readable pathes, values are in float format
        </li><li><i>MPP</i>: selects format which is used by <a href="http://moocowmusic.com/PianistPro/index.html" target="_blank">Pianist Pro</a>
        </li><li><i>TOSC</i>: selects format which is used by <a href="https://hexler.net/software/touchosc" target="_blank">TouchOSC</a>
      </li></ul>
      Additional modes can be added in future on request:
      </td>
  </tr>
</table>

## MidiClkOutPorts and MidiClkInPorts

*MidiClkOutPorts &lt;ports&gt;*: sets the MIDI clock output ports

*MidiClkInPorts &lt;ports&gt;*: sets the MIDI clock input ports. By default all inputs are disabled to avoid feedback loops, therefore this command is required if MIDIbox NG should follow an external MIDI clock!

The ports are specified with the same binary digits like for the *ports* parameter of EVENT\_\* definitions, e.g.:
<div><pre style="margin-left:50px; font-size:8pt">
# receive MIDI clock from USB1 and IN1, send it to OUT1 and OUT2
MidiClkInPorts  10001000000000000000
MidiClkOutPorts 00001100000000000000
</pre></div>

**Note:** before V1.038, *MidiClkInPorts*, *MidiClkOutPorts*, *BPM_Preset* and *BPM_Mode* got lost when a patch was stored by MIDIbox NG (SCS menu or terminal command *save*). Please check your .NGC file if the MIDI clock doesn't work as expected.

## BPM_Preset and BPM_Mode

*BPM_Preset &lt;1..1000&gt;*: sets the tempo of the internal MIDI clock generator in BPM (120 by default)

*BPM_Mode &lt;0..2&gt;*: selects the mode of the MIDI clock generator:
- *0*: Auto - MIDIbox NG generates the clock by itself, and switches to slave mode when it receives a MIDI clock
- *1*: Master - MIDIbox NG always generates the clock by itself
- *2*: Slave - MIDIbox NG always follows the received MIDI clock

## TokenizedNgr

*TokenizedNgr &lt;0|1&gt;*: if set to 0, the [.NGR script](midibox_ng_manual_ngr.html) won't be executed from RAM, but directly from SD Card. This is much slower and only intended for compatibility checks. Only relevant for the MBHP_CORE_STM32F4, which uses 1 by default.

## GlobalChannel

*GlobalChannel &lt;0..16&gt;*: if set to a value &gt;0, all MIDI events generated with EVENT\_\* commands will be forced to the given MIDI channel. SysEx events aren't changed.

## AllNotesOffChannel

*AllNotesOffChannel &lt;0..16&gt;*: if set to a value &gt;0, the CC#123 event will turn off all LEDs when received over the specified channel

## ConvertNoteOffToOn0

*ConvertNoteOffToOn0 &lt;0|1&gt;*: if set to 1, incoming NoteOff events will be converted to NoteOn with velocity 0. This option is enabled by default to simplify the configuration of receivers (e.g. LEDs) which should be turned off on any NoteOff event, including NoteOn with velocity 0 which has the same purpose (according to the MIDI spec).

If set to 0, this simplification doesn't take place, so that NoteOn and NoteOff events can be handled separately.

## RESET_HW

The *RESET_HW* command can be set at the top of a .NGC file to reset the complete configuration. This is especially useful if your file only specifies a small number of settings, so that the remaining hardware is in a "known state".

This command shouldn't be specified in files which contain partial setups, e.g. an alternative <i>EVENT\_\*</i> configuration for your hardware, or different *ROUTER* and *OSC* settings which you could load during runtime without overwriting the actual controller setup.

## LCD

The *LCD* command prints an immediate message on screen while it's executed.

It can be used to initialize the LCDs with static text, or just to display the purpose of your file before an EVENT\_\* based label overwrites the message.

All string control formats and directives are supported (see description of *EVENT\_\* label* parameter), which especially means that it's possible to clear the screen, and to jump to different cursor positions at different displays.
Example:
<div><pre style="margin-left:50px; font-size:8pt">
LCD "%C@(1:1:1)Hello World!"
</pre></div>

<!-- FOOTER -->
