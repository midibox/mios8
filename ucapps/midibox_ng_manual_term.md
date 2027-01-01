<!-- HEADER 3 MIDIbox NG User Manual --- MIOS Terminal Commands -->

**[Back to main page...](midibox_ng_manual.html)**

# MIDIbox NG

# User Manual --- MIOS Terminal Commands

MIDIbox NG can be controlled with text commands, which are entered in the MIOS Terminal of [MIOS Studio](mios_studio.html). They are especially useful to test a configuration, to search for errors, and to change settings during runtime.

Enter *help* to get a list of all available commands. The values in brackets (e.g. *&lt;name&gt;*) have to be replaced. Names of patches are specified without file extension, they are limited to 8 characters.

Note that most settings which are changed from the terminal will get lost after power-off. Use *save &lt;name&gt;* to store the configuration on SD Card.

<!-- TOC -->

## Patches and Files

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>load &lt;name&gt;</i></td>
    <td>Loads the patch (.NGC file and related files) from SD Card</td>
  </tr>
  <tr>
    <td><i>save &lt;name&gt;</i></td>
    <td>Stores the current configuration on SD Card. <i>save default</i> stores the patch which is loaded after power-on. Note that the .NGC file is completely written from scratch, so that the comments of an existing file with the same name will get lost!</td>
  </tr>
  <tr>
    <td><i>save_ngk &lt;name&gt;</i></td>
    <td>Only stores the keyboard calibration data (.NGK file)</td>
  </tr>
  <tr>
    <td><i>set autoload &lt;on&#124;off&gt;</i></td>
    <td>By default a patch is automatically loaded after one of its files has been uploaded with the MIOS Filebrowser. This can be disabled with <i>set autoload off</i></td>
  </tr>
  <tr>
    <td><i>sdcard</i></td>
    <td>Prints informations about the SD Card and lists the files of the root directory</td>
  </tr>
  <tr>
    <td><i>sdcard_format</i></td>
    <td>Formats the SD Card. <b>All data will be deleted!</b> Therefore you will be asked for a confirmation</td>
  </tr>
  <tr>
    <td><i>msd &lt;on&#124;off&gt;</i></td>
    <td>Enables/disables the Mass Storage Device driver, so that the SD Card can be accessed from your computer like a USB stick. USB MIDI (and therefore also the MIOS Terminal) is not available while it is enabled!</td>
  </tr>
</table>

## Testing a Configuration

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>set debug &lt;on&#124;off&gt;</i></td>
    <td>Enables debug messages: each movement of a control element will be displayed in the terminal. This is the best way to find out if the hardware is working, and which event is assigned to it. Don't forget to switch it off again, because the messages are slowing down the MIDIbox</td>
  </tr>
  <tr>
    <td><i>show file</i></td>
    <td>Shows the current configuration in the format of a .NGC file</td>
  </tr>
  <tr>
    <td><i>show pool</i></td>
    <td>Lists all EVENT items and maps</td>
  </tr>
  <tr>
    <td><i>show id &lt;element&gt;:&lt;id&gt;</i></td>
    <td>Shows informations about all events with the given <i>id</i>, e.g. <i>show id BUTTON:1</i></td>
  </tr>
  <tr>
    <td><i>show hw_id &lt;element&gt;:&lt;hw_id&gt;</i></td>
    <td>dito, but searches for the <i>hw_id</i></td>
  </tr>
  <tr>
    <td><i>show poolbin</i></td>
    <td>Shows the event pool in binary format (for developers)</td>
  </tr>
  <tr>
    <td><i>ngc &lt;command&gt;</i></td>
    <td>Directly executes a command of the <a href="midibox_ng_manual_ngc.html">.NGC file</a>, e.g. <i>ngc AINSER n=1 enabled=0</i></td>
  </tr>
  <tr>
    <td><i>lcd &lt;string&gt;</i></td>
    <td>Prints a string on the LCD. The same format like for labels can be used, e.g. <i>lcd %C@(1:1:1)Hello World!</i></td>
  </tr>
  <tr>
    <td><i>set dout &lt;pin&gt; &lt;0&#124;1&gt;</i><br><i>set dout all &lt;0&#124;1&gt;</i></td>
    <td>Directly sets a DOUT pin (0..255), or all pins. Useful to check the connections of LEDs</td>
  </tr>
  <tr>
    <td><i>show douts</i></td>
    <td>Shows the current DOUT patterns</td>
  </tr>
</table>

## .NGR Script

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>run [&lt;section&gt;] [&lt;value&gt;]</i></td>
    <td>Executes the <a href="midibox_ng_manual_ngr.html">.NGR script</a> with the given ^section (0..255) and ^value. Without parameters the previous values are used again</td>
  </tr>
  <tr>
    <td><i>runstop</i></td>
    <td>Stops the execution of the script, e.g. if it ended up in an endless loop</td>
  </tr>
  <tr>
    <td><i>ngr &lt;command&gt;</i></td>
    <td>Directly executes a single .NGR command, e.g. <i>ngr set LED:1 127</i>. IF, ELSIF, ELSE and ENDIF are not supported here</td>
  </tr>
  <tr>
    <td><i>ngr_section &lt;0..255&gt;</i><br><i>ngr_value &lt;value&gt;</i></td>
    <td>Changes ^section and ^value for the <i>run</i> and <i>ngr</i> command</td>
  </tr>
  <tr>
    <td><i>show ngr_tokens</i></td>
    <td>Shows informations about the compiled script (not for MBHP_CORE_LPC17)</td>
  </tr>
</table>

## MIDI

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>set midimon &lt;on&#124;off&gt;</i></td>
    <td>Enables the MIDI monitor: received MIDI events will be displayed in the terminal</td>
  </tr>
  <tr>
    <td><i>set midimon_filter &lt;on&#124;off&gt;</i></td>
    <td>Enabled by default: the MIDI monitor doesn't show events such as MIDI Clock and Active Sense, which would flood the terminal</td>
  </tr>
  <tr>
    <td><i>set midimon_tempo &lt;on&#124;off&gt;</i></td>
    <td>Displays the tempo of a received MIDI clock</td>
  </tr>
  <tr>
    <td><i>router</i></td>
    <td>Shows the configuration of the MIDI Router and the MIDI clock ports</td>
  </tr>
  <tr>
    <td><i>set router &lt;node&gt; &lt;in-port&gt; &lt;off&#124;channel&#124;all&gt; &lt;out-port&gt; &lt;off&#124;channel&#124;all&gt;</i></td>
    <td>Changes a node of the MIDI Router, e.g. <i>set router 1 IN1 all USB1 all</i></td>
  </tr>
  <tr>
    <td><i>set mclk_in &lt;in-port&gt; &lt;on&#124;off&gt;</i><br><i>set mclk_out &lt;out-port&gt; &lt;on&#124;off&gt;</i></td>
    <td>Enables/disables the MIDI clock for the given port, e.g. <i>set mclk_in IN1 on</i>. See also <i>MidiClkInPorts</i> in the <a href="midibox_ng_manual_ngc.html#midiclkoutports-and-midiclkinports">.NGC chapter</a></td>
  </tr>
</table>

## Keyboard

These commands are related to (hardware) keyboards which are configured with the KEYBOARD command in the [.NGC file](midibox_ng_manual_ngc.html#keyboard).

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>kb &lt;1&#124;2&gt;</i></td>
    <td>Shows the current configuration of the given keyboard</td>
  </tr>
  <tr>
    <td><i>kb &lt;1&#124;2&gt; delays</i></td>
    <td>Shows the measured delays of the key calibration</td>
  </tr>
  <tr>
    <td><i>set kb &lt;1&#124;2&gt; debug &lt;on&#124;off&gt;</i></td>
    <td>Shows the measured delay of each played key. Useful to find the best values for <i>delay_fastest</i> and <i>delay_slowest</i></td>
  </tr>
  <tr>
    <td><i>set kb &lt;1&#124;2&gt; &lt;parameter&gt; &lt;value&gt;</i></td>
    <td>Changes a parameter: <i>note_offset, rows, velocity, optimized, dout_sr1, dout_sr2, din_sr1, din_sr2, din_key_offset, din_inverted, break_inverted, make_debounced, break_is_make, delay_fastest, delay_fastest_black_keys, delay_slowest</i>. Switches are set with <i>on</i> or <i>off</i>. Enter <i>help</i> for the complete list</td>
  </tr>
  <tr>
    <td><i>set kb &lt;1&#124;2&gt; key_calibration &lt;on&#124;off&#124;clean&gt;</i><br><i>set kb &lt;1&#124;2&gt; key_calibration_value &lt;key&gt; &lt;delay&gt;</i></td>
    <td>Key calibration, see below</td>
  </tr>
</table>

## Keyboard Calibration

With the key calibration it's possible to compensate different contact delays of the individual keys. It isn't supported by the MBHP_CORE_LPC17 (not enough memory).
- enter *set kb 1 key_calibration clean* to clear previous data
- enter *set kb 1 key_calibration on*
- press all keys as slowly as possible
- enter *kb 1 delays* to check the results
- enter *set kb 1 key_calibration off* to finish the calibration
- enter *save_ngk &lt;name&gt;* to store the values on SD Card. Use the name of your patch, so that the .NGK file will be loaded together with the .NGC file

## CV and LCD Hardware

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>caliaout &lt;channel&gt; &lt;mode&gt;</i></td>
    <td>Outputs a constant voltage at the given CV channel for the calibration of an AOUT module. Modes: <i>min, middle, max, 1V, 2V, 4V, 8V</i>, or <i>wave</i> for a sawtooth waveform. <i>caliaout off</i> disables the calibration mode</td>
  </tr>
  <tr>
    <td><i>testaoutpin &lt;cs&#124;si&#124;sc&gt; &lt;0&#124;1&gt;</i></td>
    <td>Sets a pin of the AOUT port to a static level, so that it can be measured. Enter <i>testaoutpin reset</i> thereafter</td>
  </tr>
  <tr>
    <td><i>testlcdpin</i></td>
    <td>Changes the state of the LCD control pins. Enter the command without parameters for further informations, see also the <a href="midibox_ng_manual_lcd.html">LCD chapter</a></td>
  </tr>
</table>

## Ethernet and OSC

Further informations about OSC can be found at the [MIDIbox OSC page](midibox_osc.html).

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>network</i></td>
    <td>Shows the network configuration</td>
  </tr>
  <tr>
    <td><i>set dhcp &lt;on&#124;off&gt;</i></td>
    <td>Enables/disables DHCP. The next three commands require that DHCP is disabled</td>
  </tr>
  <tr>
    <td><i>set ip &lt;address&gt;</i><br><i>set netmask &lt;mask&gt;</i><br><i>set gateway &lt;address&gt;</i></td>
    <td>Changes the IP address, netmask and gateway</td>
  </tr>
  <tr>
    <td><i>set osc_remote &lt;1..4&gt; &lt;address&gt;</i><br><i>set osc_remote_port &lt;1..4&gt; &lt;port&gt;</i><br><i>set osc_local_port &lt;1..4&gt; &lt;port&gt;</i></td>
    <td>Changes the remote IP address, the remote port and the local port of an OSC connection. Port numbers range from 1024..65535</td>
  </tr>
  <tr>
    <td><i>set osc_mode &lt;1..4&gt; &lt;mode&gt;</i></td>
    <td>Changes the OSC transfer mode. Enter the command without mode to get a list</td>
  </tr>
  <tr>
    <td><i>set udpmon &lt;0..4&gt;</i></td>
    <td>Enables the UDP monitor, higher levels show more packets. 0 turns it off</td>
  </tr>
</table>

## System

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>system</i></td>
    <td>Shows the firmware version, the allocation of the event pool and the CPU load of the tasks</td>
  </tr>
  <tr>
    <td><i>memory</i></td>
    <td>Shows the memory allocation</td>
  </tr>
  <tr>
    <td><i>reset</i></td>
    <td>Resets the MIDIbox</td>
  </tr>
  <tr>
    <td><i>help</i></td>
    <td>Lists all commands</td>
  </tr>
</table>

## Remote Control

The *ai* commands allow to operate the MIDIbox from a computer, e.g. to test a patch before all buttons and encoders are connected. They can also be used by scripts and AI assistants - hence the name.

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>ai button &lt;name&gt;</i></td>
    <td>Presses and releases a button:
      <ul class="CL">
        <li><i>button1</i>: the EVENT_BUTTON with hw_id=1
        </li><li><i>matrix1_5</i>: pin 5 of the first DIN_MATRIX
        </li><li><i>exit, soft1, soft2, ..., shift</i>: the buttons of the <a href="midibox_ng_manual_scs.html">Standard Control Surface</a>
      </li></ul></td>
  </tr>
  <tr>
    <td><i>ai button &lt;name&gt; press</i><br><i>ai button &lt;name&gt; depress</i></td>
    <td>Holds resp. releases the button</td>
  </tr>
  <tr>
    <td><i>ai enc &lt;name&gt; &lt;-64..64&gt;</i></td>
    <td>Turns an encoder by the given number of steps. <i>enc1</i> stands for the EVENT_ENC with hw_id=1, <i>menu</i> for the encoder of the Standard Control Surface</td>
  </tr>
  <tr>
    <td><i>ai button</i><br><i>ai enc</i></td>
    <td>Without parameter: lists the available names</td>
  </tr>
  <tr>
    <td><i>ai lcd</i></td>
    <td>Shows the content of the display. MBHP_CORE_LPC17 and MBHP_CORE_STM32: only the first 80 characters of larger displays (MBHP_CORE_STM32F4: 320)</td>
  </tr>
  <tr>
    <td><i>ai stack</i></td>
    <td>Shows the stack usage of the tasks and the free heap (for developers)</td>
  </tr>
  <tr>
    <td><i>ai help</i></td>
    <td>Lists the commands</td>
  </tr>
</table>

Example: enter the menu, select the first page, and check the display:
<div><pre style="margin-left:50px; font-size:8pt">
ai button exit
ai button soft1
ai lcd
</pre></div>

<!-- FOOTER -->
