<!-- HEADER 3 MIDIbox KB -->

# MIDIbox KB

## Keyboard Controller with MIDI, USB-MIDI and Ethernet interface

This page collects some preliminary informations about the MIDIbox KB project.

MIDIbox KB utilizes the new [MBHP_CORE_LPC17](mbhp_core_lpc17.html) and [MBHP_DIO_MATRIX](mbhp_dio_matrix.html) modules.

Currently following features are already implemented:
- up to 2 keyboard matrices can be scanned separately at a very high scan rate (around 200 uS)
- optional support for velocity!
- 8 analog inputs of the core module can be used to connect pitchwheels, modulation wheel, sustain and expression pedal (or aftertouch).\
  Alternatively a [MBHP_AINSER8](mbhp_ainser8.html) module can be connected for higherer quality signal conversion without jitter.
- analog inputs can be calibrated
- two MIDI IN and two MIDI OUT ports
- USB MIDI port with much higher transfer rate (ca. 100x faster!) than common MIDI
- Ethernet port to send/receive events via [OSC](midibox_osc.html)
- support for DHCP - connect the module to a wireless router without additional configuration
- different OSC modes are prepared for popular PC/Mac/iPhone/iPad apps, extensions can be added on request
- integrated MIDI router with 16 configurable nodes
- can also be used as USB/MIDI interface, or even as OSC/MIDI interface
- configuration done via the MIOS Terminal of [MIOS Studio](mios_studio.html)
- configuration is stored in on-board EEPROM of LPCXPRESSO module

Please note: the same keyboard driver is also available in [MIDIbox NG](midibox_ng.html). If you are searching for more capabilities (e.g. integrated controller with many pots, encoders, buttons, leds), consider to use the MBNG firmware instead of MBKB.

The main difference between the two applications is, that MIDIbox KB is optimized for high scan speeds! MIDIbox NG scans the keyboard 10 times slower to give the core more processing time for other tasks. However, with MBNG the latency to scan the whole keyboard is still lower than 3 mS (MBKB: 260 uS)!

## Schematics

All schematics are subject to change without notice!
<table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="2" class="TABCOLOR1"><span class="fs-medium">Supported Keyboard Types</span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Schematic</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_kb/midibox_kb_scanmatrix_type1.pdf">midibox_kb_scanmatrix_type1.pdf</a></td>
      <td class="TABCOLOR2">Type #1 Keyboard without velocity</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_kb/midibox_kb_scanmatrix_type2.pdf">midibox_kb_scanmatrix_type2.pdf</a></td>
      <td class="TABCOLOR2">Type #2 Keyboard with Velocity (e.g. Fatar DR type)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_kb/midibox_kb_scanmatrix_type3.pdf">midibox_kb_scanmatrix_type3.pdf</a></td>
      <td class="TABCOLOR2">Type #3 Keyboard with Velocity (alternating switch)</td>
    </tr>
    <tr>
      <td colspan="2" class="TABCOLOR1"><span class="fs-medium">Fatar DR Adapters to <a href="mbhp_dio_matrix.html">MBHP_DIO_MATRIX</a> module</span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_kb/midibox_kb_fatar_df_61_interconnections.pdf">midibox_kb_fatar_df_61_interconnections.pdf</a></td>
      <td class="TABCOLOR2">Fatar DF Type with 61 keys</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_kb/midibox_kb_fatar_df_76_interconnections.pdf">midibox_kb_fatar_df_76_interconnections.pdf</a></td>
      <td class="TABCOLOR2">Fatar DF Type with 76 keys</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_kb/midibox_kb_fatar_df_88_interconnections.pdf">midibox_kb_fatar_df_88_interconnections.pdf</a></td>
      <td class="TABCOLOR2">Fatar DF Type with 88 keys</td>
    </tr>
  </table>

## Terminal Commands

MIDIbox KB can be completely configured from the MIOS Terminal of [MIOS Studio](mios_studio.html).

Enter 'help' to get a list of available commands.\
Here a more detailed description of most commands:
<table class="BOX" width="700" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr>
    <td width="200"> <span class="NORM"><i>help</i></span></td>
    <td width="500"> <span class="NORM">Lists all available commands (some of them are maybe not listed here)
    </span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>store</i></span></td>
    <td width="475"> <span class="NORM">Stores the complete configuration (not only keyboard parameters, but also router, etc...) into the EEPROM of the LPCXPRESSO module, so that they will be restored during startup.<br>
    Usually a firmware update doesn't overwrite the stored parameters if not noticed in the ChangeLog.<br>
    Please enter the <i>store</i> command once you've adapted the parameters for your keyboard setup.
    </span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>restore</i></span></td>
    <td width="475"> <span class="NORM">Restores the complete configuration from EEPROM. This command could become useful if you messed up the configuration, just type <i>restore</i> to undo the changes.
    </span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>system</i></span></td>
    <td width="475"> <span class="NORM">Prints some system informations, such as the name and version number of the application.
    </span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>reset</i></span></td>
    <td width="475"> <span class="NORM">Restarts the application remotely. Mainly intended for development.
    </span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set srio_num &lt;1..16&gt;</i></span></td>
    <td width="475"> <span class="NORM">Selects the number of DIN/DOUT shift registers (resp. 74HC165 and 74HC595) which should be scanned.<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set srio_num 2</i>: two DIN and two DOUTs should be scanned<br>
         <i>set srio_num 4</i>: four DIN and four DOUTs should be scanned<br>
         <i>set srio_num 6</i>: e.g. if six DIN and four DOUTs should be scanned - more DINs than DOUTs, therefore the number of DINs is relevant here!<br>
      </span>
      <span class="NORM">Than more shift registers are scanned, than higher the latency of your keyboards. Therefore the minimum value is desired.<br>
      <i>2</i> is typically a good choice if only one keyboard should be scanned, and <i>4</i> if two keyboard should be scanned.
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>kb &lt;1|2&gt;</i><br><i>keyboard &lt;1|2&gt;</i></span></td>
    <td width="475"> <span class="NORM">Prints a list of all keyboard parameters. MIDIbox KB can handle up to 2 keyboards in parallel, please specify the keyboard number with:<br>
      <i>kb 1</i> or <i>kb 2</i>
      </span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; debug &lt;on|off&gt;</i></span></td>
    <td width="475"> <span class="NORM">Enables some useful debugging messages for troubleshooting the hardware. This switch is not stored in EEPROM. Means: on each reset/power-on MIDIbox KB starts with debug mode disabled, and you have to enable it again.<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 debug on</i>: print some useful debugging messages for keyboard 1<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; midi_ports &lt;ports&gt;</i></span></td>
    <td width="475"> <span class="NORM">Each keyboard can send to one or multiple MIDI ports. They are currently (unfortunately) entered via a hexadecimal number, which is a nice short cut for techies, but probably difficult to understand for normal users. A more comfortable solution will be available once I found the time to improve the parser.<br>
      Coding:</span>
      <ul class="CL">
        <li><b>Bit 0:</b> USB1</li>
        <li><b>Bit 1:</b> USB2</li>
        <li><b>Bit 2:</b> USB3</li>
        <li><b>Bit 3:</b> USB4</li>
        <li><b>Bit 4:</b> MIDI OUT1</li>
        <li><b>Bit 5:</b> MIDI OUT2</li>
        <li><b>Bit 12:</b> OSC1</li>
        <li><b>Bit 13:</b> OSC2</li>
        <li><b>Bit 14:</b> OSC3</li>
        <li><b>Bit 15:</b> OSC4</li>
      </ul>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 midi_ports 0x1011</i>: keyboard 1 will send to USB1, OUT1 and OSC1<br>
         <i>set kb 1 midi_ports 0x0020</i>: keyboard 1 will only send to OUT2<br>
         <i>set kb 2 midi_ports 0x0030</i>: keyboard 2 will send to OUT1 and OUT2
      </span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; midi_chn &lt;channel&gt;</i></span></td>
    <td width="475"> <span class="NORM">Each keyboard can send to a dedicated MIDI channel.<br>
       Select 1..16 for MIDI Channel 1..16. 0 will disable MIDI (no events will be sent to any channel)<br></span>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 midi_chn 1</i>: keyboard 1 will send MIDI Channel 1<br>
         <i>set kb 2 midi_chn 5</i>: keyboard 2 will send MIDI Channel 5
      </span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; note_offset &lt;0-127&gt;</i></span></td>
    <td width="475"> <span class="NORM">Sets the starting note of the leftmost key of your keyboard. The value is entered in decimal format.<br>
      Most important values:</span>
      <ul class="CL">
        <li><b>21:</b> a-1 for Fatar DF Type with 88 keys
        </li><li><b>28:</b> E-0 for Fatar DF Type with 76 keys
        </li><li><b>36:</b> C-1 for Fatar DF Type with 61 and 49 keys
        </li><li><b>48:</b> C-2 for Fatar DF Type with 25 keys
      </li></ul>
      <span class="NORM"><b>Example:</b><br>
         <i>set kb 1 note_offset 36</i>: a Fatar 61 keys will start with C-1<br>
      </span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; rows &lt;0-16&gt;</i></span></td>
    <td width="475"> <span class="NORM">Specifies how many rows of the keyboard matrix have to be scanned.<br>
       If rows &lt; 9, and a second DOUT is specified, the selection signal will be available on both DOUTs (perfect for 1:1 connection to a Fatar Keyboard with 61 keys)<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 rows 8</i>: keyboard 1 will scan 8 rows of the matrix -&gt; up to 128 inputs = 64 break/make contacts (keys)<br>
         <i>set kb 1 rows 16</i>: for a different hardware: keyboard 1 will scan 16 rows of the matrix -&gt; up to 256 inputs = 128 break/make contacts (keys)<br>
         <i>set kb 2 rows 12</i>: keyboard 2 will scan 12 rows of the matrix -&gt; up to 192 inputs = 96 break/make contacts (keys)<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; velocity &lt;on|off&gt;</i></span></td>
    <td width="475"> <span class="NORM"><b>off:</b> each row will send a MIDI event with maximum velocity. Has to be used for keyboard with only one contact per key<br>
      <b>on:</b> one row is connect to "make" contacts, the next row to "break" contacts; period. This allows to measure the delay between contact activation in order to generate a velocity between 1 and 127 (see Fatar keyboard configuration examples below)<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 velocity on</i>: keyboard 1 provides two contacts to measure velocity<br>
         <i>set kb 1 velocity off</i>: keyboard 1 provides only one contact, resp. a common button matrix is used<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; release_velocity &lt;on|off&gt;</i></span></td>
    <td width="475"> <span class="NORM"><b>off:</b> when a key is released, a "Note On" event with velocity 0 will be sent.<br>
      <b>on:</b> when a key is released, a "Note Off" event with a velocity value which has been determined with the <i>delay_fastest_release</i>, <i>delay_fastest_release_black_keys</i> and <i>delay_slowest_release</i> parameters will be sent.<br>
      Example configuration:
      <ul class="CL">
       <li><i>set kb 1 release_velocity on</i>
       </li><li><i>set kb 1 delay_fastest_release 100</i>
       </li><li><i>set kb 1 delay_fastest_release_black_keys 80</i>
       </li><li><i>set kb 1 delay_slowest_release 1000</i>
      </li></ul>
      </span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; optimized &lt;on|off&gt;</i></span></td>
    <td width="475"> <span class="NORM">Only valid in velocity mode.<br>
      <b>off:</b> break and make contacts are always scanned. This is the default configuration and should be used for debugging!<br>
      -&gt; The resulting scan latency of a complete Fatar 63 keys keyboard is ca. <b>260 uS</b><br>
      <b>on:</b> make contacts will only be scanned if break contacts are active. This reduces the scan latency in most cases (no or only some keys are played). Won't work with <a href="midibox_kb/midibox_kb_scanmatrix_type3.pdf">Keyboard Type #3!</a><br>
      -&gt; The resulting scan latency of a complete Fatar 63 keys keyboard is ca. <b>130 uS</b><br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 optimized off</i>: keyboard 1 should be debugged because it doesn't send notes (e.g. type <i>set kb 1 debug on</i> thereafter).<br>
         <i>set kb 1 optimized on</i>: keyboard 1 should run in low-latency mode. Type <i>store</i> thereafter if the keyboard works as expected!<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; dout_sr1 &lt;0-16&gt;</i></span></td>
    <td width="475"> <span class="NORM">Selects the first DOUT shift register which is used to select the keyboard matrix rows.<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 dout_sr1 1</i>: row selection lines 1..8 of keyboard 1 are connected to first DOUT shift register.<br>
         <i>set kb 2 dout_sr1 3</i>: row selection lines 1..8 of keyboard 2 are connected to third DOUT shift register.<br>
         <i>set kb 1 dout_sr1 0</i>: disable this function for keyboard 1 (use DOUT for other purposes)<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; dout_sr2 &lt;0-16&gt;</i></span></td>
    <td width="475"> <span class="NORM">Selects the second DOUT shift register which is used to select the keyboard matrix rows.<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 dout_sr2 2</i>: row selection lines 9..16 of keyboard 1 are connected to the second DOUT shift register (if rows &lt; 9, this DOUT will output the same pattern as dout_sr1)<br>
         <i>set kb 2 dout_sr2 4</i>: row selection lines 9..16 of keyboard 2 are connected to the fourth DOUT shift register (if rows &lt; 9, this DOUT will output the same pattern as dout_sr1)<br>
         <i>set kb 1 dout_sr2 0</i>: disable this function for keyboard 1 (use DOUT for other purposes)<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; din_sr1 &lt;0-16&gt;</i></span></td>
    <td width="475"> <span class="NORM">Selects the first DIN shift register which is used to scan a keyboard matrix row.<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 din_sr1 1</i>: left side of keyboard 1 is connected to first DIN shift register.<br>
         <i>set kb 2 din_sr1 3</i>: left side of keyboard 2 is connected to third DIN shift register.<br>
         <i>set kb 1 din_sr1 0</i>: disable this function for keyboard 1 (use DIN for other purposes)<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; din_sr2 &lt;0-16&gt;</i></span></td>
    <td width="475"> <span class="NORM">Selects the second DIN shift register which is used to scan a keyboard matrix row.<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 din_sr2 2</i>: right side of keyboard 1 is connected to second DIN shift register.<br>
         <i>set kb 2 din_sr2 4</i>: right side of keyboard 2 is connected to fourthDIN shift register.<br>
         <i>set kb 1 din_sr1 0</i>: disable this function for keyboard 1 (use DIN for other purposes)<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; din_key_offset &lt;0-127&gt;</i></span></td>
    <td width="475"> <span class="NORM">Selects the offset which is added to the keys of the right half. Typically 32 for velocity keyboards (64 contacts), and 64 for non-velocity keyboards.<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 din_key_offset 32</i>: key number starts at 32 for the right side of keyboard 1 (velocity sensitive), e.g. suitable for Fatar 61 and 76 keys<br>
         <i>set kb 1 din_key_offset 40</i>: key number starts at 40 for the right side of keyboard 1 (velocity sensitive), e.g. suitable for Fatar 88 keys<br>
         <i>set kb 1 din_key_offset 64</i>: key number starts at 64 for the right side of keyboard 1 (no velocity)<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; din_inverted &lt;on|off&gt;</i></span></td>
    <td width="475"> <span class="NORM">This option should be enabled if diodes are used with the opposite polarity, and pull-downs are connected to DINs.<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 din_inverted off</i>: diodes with "normal" direction and pull-up resistors at 74HC165<br>
         <i>set kb 1 din_inverted on</i>: diodes with opposite direction and pull-down resistors at 74HC165<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; break_inverted &lt;on|off&gt;</i></span></td>
    <td width="475"> <span class="NORM">This option should be enabled for velocity keyboards with single switches (instead of break/make swicthes).<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 break_inverted off</i>: we have a break and make switch per key -&gt; <a href="midibox_kb/midibox_kb_scanmatrix_type2.pdf">Type #2</a><br>
         <i>set kb 1 break_inverted on</i>: we have only a single switch per key -&gt; <a href="midibox_kb/midibox_kb_scanmatrix_type3.pdf">Type #3</a><br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; break_is_make &lt;on|off&gt;</i></span></td>
    <td width="475"> <span class="NORM">This option allows to trigger a note when the break contact is activated (nice for playing organ style)
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 break_is_make off</i>: normal behaviour: MIDI note will be played when make contact is activated.<br>
         <i>set kb 1 break_is_make on</i>: MIDI note already send when the break contact is activated.<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; make_debounced &lt;on|off&gt;</i></span></td>
    <td width="475"> <span class="NORM">This option has to be enabled for certain keyboard architectures, such as Fatar TP400. Note Off will be played when the Break contact has been released, and not when the Make contact has been released.<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 make_debounced off</i>: for usual keyboard architectures<br>
         <i>set kb 1 make_debounced on</i>: for unusual keyboard architectures such as Fatar TP400<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; delay_fastest &lt;0-65535&gt;</i></span></td>
    <td width="475"> <span class="NORM">Only relevant for velocity sensitive keyboards: selects the minimum delay value at which the maximum velocity (=127) should be sent. Use <i>debug</i> mode to display the minimum delay when keys are hit strongly!<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 delay_fastest 100</i>: send maximum velocity when delay is &lt;= 100<br>
         <i>set kb 1 delay_fastest 200</i>: send maximum velocity when delay is &lt;= 200<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; delay_fastest_release &lt;0-65535&gt;</i></span></td>
    <td width="475"> <span class="NORM">The same for the <i>release_velocity</i> option.</span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; delay_fastest_black_keys &lt;0-65535&gt;</i></span></td>
    <td width="475"> <span class="NORM">Optionally it's possible to specify a different delay value for the black keys (if 0: the value of <i>delay_fastest</i> will also be used for black keys - default!).<br>
    Background: it turned out, that black keys reach the make contact faster than white keys. By specifying a different delay value it's possible to compensate this.</span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; delay_fastest_release_black_keys &lt;0-65535&gt;</i></span></td>
    <td width="475"> <span class="NORM">The same for the <i>release_velocity</i> option.</span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; delay_slowest &lt;0-65535&gt;</i></span></td>
    <td width="475"> <span class="NORM">Only relevant for velocity sensitive keyboards: selects the maximum delay value at which the minimum velocity (=1) should be sent. Use <i>debug</i> mode to display the maximum delay when keys are hit softly!<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 delay_slowest 1000</i>: send maximum velocity when delay is &gt;= 1000<br>
         <i>set kb 1 delay_slowest 2000</i>: send maximum velocity when delay is &gt;= 2000<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; delay_slowest_release &lt;0-65535&gt;</i></span></td>
    <td width="475"> <span class="NORM">The same for the <i>release_velocity</i> option.</span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; ain_pitchwheel &lt;0-7, 128-135 or off&gt;</i></span></td>
    <td width="475"> <span class="NORM">A number from 0..7 selects the J5.Ax input to which the PitchWheel pot is connected. A number of 128..135 selects the AINSER8 located Ax input. Use <i>off</i> if no PitchWheel is used to avoid that the unconnected analog input will send random MIDI events!<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 ain_pitchwheel 0</i>: PitchWheel of keyboard 1 connected to J5.A0 of the core module<br>
         <i>set kb 2 ain_pitchwheel 3</i>: PitchWheel of keyboard 2 connected to J5.A3 of the core module<br>
         <i>set kb 1 ain_pitchwheel 128</i>: PitchWheel of keyboard 1 connected to A0 of an AINSER8 module<br>
         <i>set kb 2 ain_pitchwheel 131</i>: PitchWheel of keyboard 2 connected to A3 of an AINSER8 module<br>
         <i>set kb 1 ain_pitchwheel off</i>: no PitchWheel connected<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt;<br>ain_pitchwheel_inverted<br>&lt;on|off&gt;</i></span></td>
    <td width="475"> <span class="NORM">Inverts the output of the PitchWheel.<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 ain_pitchwheel_inverted off</i>: (default) PitchWheel outputs -8192..8191<br>
         <i>set kb 1 ain_pitchwheel_inverted on</i>: PitchWheel outputs 8191..-8192<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; ctrl_pitchwheel &lt;0-129&gt;</i></span></td>
    <td width="475"> <span class="NORM">What kind of MIDI events should be sent by the PitchWheel?
      <ul class="CL">
        <li><b>0..127:</b> CC#0 .. CC#127
        </li><li><b>128:</b> PitchBend (default)
        </li><li><b>129:</b> Aftertouch
      </li></ul>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 ctrl_pitchwheel 128</i>: the PitchWheel of keyboard 1 sends PitchBend MIDI events<br>
         <i>set kb 1 ctrl_pitchwheel 129</i>: the PitchWheel of keyboard 2 sends Aftertouch MIDI events<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; ain_modwheel &lt;0-7, 128-135 or off&gt;</i></span></td>
    <td width="475"> <span class="NORM">A number from 0..7 selects the J5.Ax input to which the ModWheel pot is connected. A number of 128..135 selects the AINSER8 located Ax input. Use <i>off</i> if no ModWheel is used to avoid that the unconnected analog input will send random MIDI events!<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 ain_modwheel 1</i>: ModWheel of keyboard 1 connected to J5.A1 of the core module<br>
         <i>set kb 2 ain_modwheel 4</i>: ModWheel of keyboard 2 connected to J5.A4 of the core module<br>
         <i>set kb 1 ain_modwheel 129</i>: ModWheel of keyboard 1 connected to A1 of an AINSER8 module<br>
         <i>set kb 2 ain_modwheel 132</i>: ModWheel of keyboard 2 connected to A4 of an AINSER8 module<br>
         <i>set kb 1 ain_modwheel off</i>: no ModWheel connected<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt;<br>ain_modwheel_inverted<br>&lt;on|off&gt;</i></span></td>
    <td width="475"> <span class="NORM">Inverts the output of the ModWheel.<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 ain_modwheel_inverted off</i>: (default) ModWheel outputs 0..127<br>
         <i>set kb 1 ain_modwheel_inverted on</i>: ModWheel outputs 127..0<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; ctrl_modwheel &lt;0-129&gt;</i></span></td>
    <td width="475"> <span class="NORM">What kind of MIDI events should be sent by the ModWheel?
      <ul class="CL">
        <li><b>0..127:</b> CC#0 .. CC#127 (default: CC#1)
        </li><li><b>128:</b> PitchBend
        </li><li><b>129:</b> Aftertouch
      </li></ul>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 ctrl_modwheel 1</i>: the ModWheel of keyboard 1 sends CC#1 (CC Modulation)<br>
         <i>set kb 2 ctrl_modwheel 7</i>: the ModWheel of keyboard 2 sends CC#7 (CC Volume)<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; ain_sustain &lt;0-7, 128-135 or off&gt;</i></span></td>
    <td width="475"> <span class="NORM">A number from 0..7 selects the J5.Ax input to which a Sustain Pedal is connected. A number of 128..135 selects the AINSER8 located Ax input. Use <i>off</i> if no Pedal is used to avoid that the unconnected analog input will send random MIDI events!<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 ain_sustain 2</i>: Sustain Pedal of keyboard 1 connected to J5.A2 of the core module<br>
         <i>set kb 2 ain_sustain 5</i>: Sustain Pedal of keyboard 2 connected to J5.A5 of the core module<br>
         <i>set kb 1 ain_sustain 130</i>: Sustain Pedal of keyboard 1 connected to A2 of an AINSER8 module<br>
         <i>set kb 2 ain_sustain 133</i>: Sustain Pedal of keyboard 2 connected to A5 of an AINSER8 module<br>
         <i>set kb 1 ain_sustain off</i>: no Sustain Pedal connected<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt;<br>ain_sustain_inverted<br>&lt;on|off&gt;</i></span></td>
    <td width="475"> <span class="NORM">Inverts the output of the Sustain Pedal.<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 ain_sustain_inverted off</i>: (default) Pedal outputs 0..127<br>
         <i>set kb 1 ain_sustain_inverted on</i>: Pedal outputs 127..0<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt;<br>ain_sustain_switch<br>&lt;on|off&gt;</i></span></td>
    <td width="475"> <span class="NORM">Changes the Sustain Pedal behaviour:<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 ain_sustain_switch off</i>: (default) the pedal will output continuous controllers like a pot.
         <i>set kb 1 ain_sustain_switch on</i>: the pedal will only send 0 or 127 like a switch.
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; ctrl_sustain &lt;0-129&gt;</i></span></td>
    <td width="475"> <span class="NORM">What kind of MIDI events should be sent by the Sustain Pedal?
      <ul class="CL">
        <li><b>0..127:</b> CC#0 .. CC#127 (default: CC#64)
        </li><li><b>128:</b> PitchBend
        </li><li><b>129:</b> Aftertouch
      </li></ul>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 ctrl_sustain 64</i>: the Sustain Pedal of keyboard 1 sends CC#64 (CC Sustain)<br>
         <i>set kb 2 ctrl_sustain 65</i>: the Sustain Pedal of keyboard 2 sends CC#65 (CC Portamento On)<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; ain_expression &lt;0-7, 128-135 or off&gt;</i></span></td>
    <td width="475"> <span class="NORM">A number from 0..7 selects the J5.Ax input to which the Expression pedal is connected. A number of 128..135 selects the AINSER8 located Ax input. Use <i>off</i> if no Expression pedal is used to avoid that the unconnected analog input will send random MIDI events!<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 ain_expression 6</i>: Expression pedal of keyboard 1 connected to J5.A6 of the core module<br>
         <i>set kb 2 ain_expression 7</i>: Expression pedal of keyboard 2 connected to J5.A7 of the core module<br>
         <i>set kb 1 ain_expression 134</i>: Expression pedal of keyboard 1 connected to A6 of an AINSER8 module<br>
         <i>set kb 2 ain_expression 135</i>: Expression pedal of keyboard 2 connected to A7 of an AINSER8 module<br>
         <i>set kb 1 ain_expression off</i>: no Expression connected<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt;<br>ain_expression_inverted<br>&lt;on|off&gt;</i></span></td>
    <td width="475"> <span class="NORM">Inverts the output of the Expression pedal.<br>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 ain_expression_inverted off</i>: (default) Expression outputs 0..127<br>
         <i>set kb 1 ain_expression_inverted on</i>: Expression outputs 127..0<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; ctrl_expression &lt;0-129&gt;</i></span></td>
    <td width="475"> <span class="NORM">What kind of MIDI events should be sent by the Expression pedal?
      <ul class="CL">
        <li><b>0..127:</b> CC#0 .. CC#127 (default: CC#1)
        </li><li><b>128:</b> PitchBend
        </li><li><b>129:</b> Aftertouch
      </li></ul>
      <span class="NORM"><b>Examples:</b><br>
         <i>set kb 1 ctrl_expression 1</i>: the Expression pedal of keyboard 1 sends CC#1 (CC Modulation)<br>
         <i>set kb 2 ctrl_expression 7</i>: the Expression pedal of keyboard 2 sends CC#7 (CC Volume)<br>
      </span></span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt;<br>ain_bandwidth_ms &lt;delay&gt;</i></span></td>
    <td width="475"> <span class="NORM">Allows to reduce the bandwidth for analog events. With 0 the default (very high) bandwidth will be used, which can send multiple MIDI events per milliseconds over USB. If this stresses your DAW too much, use higher values. E.g. with <i>set kb 1 ain_bandwidth_ms 5</i> MIDI events will only be sent each 5 mS (on value changes).
      </span></td>
  </tr>
  <tr>
    <td width="100"> <span class="NORM"><i>set kb &lt;1|2&gt; calibration &lt;off|pitchwheel|modwheel|expression|sustain&gt;</i></span></td>
    <td width="475"> <span class="NORM">Starts the calibration of PitchWheel/ModWheel/Expression/Sustain potentiometers (or switches) to determine the minimum/maximum value.<br>
       After the calibration, just enter 'set kb 1 calibration off' to stop the calibration (and to test the behaviour), thereafter type 'store' to save the new values.
  </span></td></tr>
</table>

## Recommended Configurations

Configuration examples for various keyboards - this list will be enhanced whenever new configurations have been tested:
<table class="BOX" width="700" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr>
    <td width="300"> <span class="NORM">Fatar DF Type with 61 keys (<a href="midibox_kb/midibox_kb_fatar_df_61_interconnections.pdf">schematic</a>)
    </span></td><td width="400">
      <ul class="CL">
        <li><i>set kb 1 note_offset 36</i>
        </li><li><i>set kb 1 rows 8</i>
        </li><li><i>set kb 1 velocity on</i>
        </li><li><i>set kb 1 optimized on</i>
        </li><li><i>set kb 1 dout_sr1 1</i>
        </li><li><i>set kb 1 dout_sr2 2</i>
        </li><li><i>set kb 1 din_sr1 1</i>
        </li><li><i>set kb 1 din_sr2 2</i>
        </li><li><i>set kb 1 din_key_offset 32</i>
        </li><li><i>set kb 1 din_inverted off</i>
        </li><li><i>set kb 1 break_inverted off</i>
        </li><li><i>set kb 1 delay_fastest 50</i>
        </li><li><i>set kb 1 delay_slowest 1000</i>
        </li><li><i>store</i>
      </li></ul>
    </td>
  </tr>
  <tr>
    <td width="300"> <span class="NORM">Fatar DF Type with 76 keys (<a href="midibox_kb/midibox_kb_fatar_df_76_interconnections.pdf">schematic</a>)
    </span></td><td width="400">
      <ul class="CL">
        <li><i>set kb 1 note_offset 28</i>
        </li><li><i>set kb 1 rows 12</i>
        </li><li><i>set kb 1 velocity on</i>
        </li><li><i>set kb 1 optimized on</i>
        </li><li><i>set kb 1 dout_sr1 1</i>
        </li><li><i>set kb 1 dout_sr2 2</i>
        </li><li><i>set kb 1 din_sr1 1</i>
        </li><li><i>set kb 1 din_sr2 2</i>
        </li><li><i>set kb 1 din_key_offset 32</i>
        </li><li><i>set kb 1 din_inverted off</i>
        </li><li><i>set kb 1 break_inverted off</i>
        </li><li><i>set kb 1 delay_fastest 50</i>
        </li><li><i>set kb 1 delay_slowest 1000</i>
        </li><li><i>store</i>
      </li></ul>
    </td>
  </tr>
  <tr>
    <td width="300"> <span class="NORM">Fatar DF Type with 88 keys (<a href="midibox_kb/midibox_kb_fatar_df_88_interconnections.pdf">schematic</a>)
    </span></td><td width="400">
      <ul class="CL">
        <li><i>set kb 1 note_offset 21</i>
        </li><li><i>set kb 1 rows 12</i>
        </li><li><i>set kb 1 velocity on</i>
        </li><li><i>set kb 1 optimized on</i>
        </li><li><i>set kb 1 dout_sr1 1</i>
        </li><li><i>set kb 1 dout_sr2 2</i>
        </li><li><i>set kb 1 din_sr1 1</i>
        </li><li><i>set kb 1 din_sr2 2</i>
        </li><li><i>set kb 1 din_key_offset 40</i>
        </li><li><i>set kb 1 din_inverted off</i>
        </li><li><i>set kb 1 break_inverted off</i>
        </li><li><i>set kb 1 delay_fastest 50</i>
        </li><li><i>set kb 1 delay_slowest 1000</i>
        </li><li><i>store</i>
      </li></ul>
    </td>
  </tr>
  <tr>
    <td width="300"> <span class="NORM">Two "Refurbished Organ" keyboards with 63 keys (<a href="midibox_kb/midibox_kb_scanmatrix_type3.pdf">schematic</a>)
    </span></td><td width="400">
      <ul class="CL">
        <li><i>set srio_num 4</i>
        </li><li><i>set kb 1 note_offset 36</i>
        </li><li><i>set kb 1 rows 8</i>
        </li><li><i>set kb 1 velocity on</i>
        </li><li><i>set kb 1 optimized off</i>
        </li><li><i>set kb 1 dout_sr1 1</i>
        </li><li><i>set kb 1 dout_sr2 2</i>
        </li><li><i>set kb 1 din_sr1 1</i>
        </li><li><i>set kb 1 din_sr2 2</i>
        </li><li><i>set kb 1 din_key_offset 32</i>
        </li><li><i>set kb 1 din_inverted off</i>
        </li><li><i>set kb 1 break_inverted on</i>
        </li><li><i>set kb 1 delay_fastest 50</i>
        </li><li><i>set kb 1 delay_slowest 1000</i>
        </li><li><i>set kb 2 note_offset 36</i>
        </li><li><i>set kb 2 rows 8</i>
        </li><li><i>set kb 2 velocity on</i>
        </li><li><i>set kb 2 optimized off</i>
        </li><li><i>set kb 2 dout_sr1 3</i>
        </li><li><i>set kb 2 dout_sr2 4</i>
        </li><li><i>set kb 2 din_sr1 3</i>
        </li><li><i>set kb 2 din_sr2 4</i>
        </li><li><i>set kb 2 din_key_offset 32</i>
        </li><li><i>set kb 2 din_inverted off</i>
        </li><li><i>set kb 2 break_inverted on</i>
        </li><li><i>set kb 2 delay_fastest 50</i>
        </li><li><i>set kb 2 delay_slowest 1000</i>
        </li><li><i>store</i>
      </li></ul>
    </td>
  </tr>
  <tr>
    <td width="300"> <span class="NORM">Adding a Pitch Wheel to J5.A0<br>and a Modulation Wheel to J5.A1<br>and a Sustain Pedal to J5.A2<br>(no schematic yet)
    </span></td><td width="400">
      <ul class="CL">
        <li><i>set kb 1 ain_pitchwheel 0</i>
        </li><li><i>set kb 1 ctrl_pitchwheel 128</i>
        </li><li><i>set kb 1 ain_modwheel 1</i>
        </li><li><i>set kb 1 ctrl_modwheel 1</i>
        </li><li><i>set kb 1 ain_sustain 2</i>
        </li><li><i>set kb 1 ctrl_sustain 64</i>
        </li><li><i>set kb 1 ain_expression 6</i>
        </li><li><i>set kb 1 ctrl_expression 11</i>
        </li><li><i>store</i>
      </li></ul>
      Use following commands to calibrate the potentiometers (resp. switches):
      <ul class="CL">
        <li><i>set kb 1 calibration pitchwheel</i><br>-&gt; move the PitchWheel to min/max position
        </li><li><i>set kb 1 calibration modwheel</i><br>-&gt; move the PitchWheel to min/max position
        </li><li><i>set kb 1 calibration expression</i><br>-&gt; move the Expression Pedal to min/max position
        </li><li><i>set kb 1 calibration sustain</i><br>-&gt; turn on/off the Sustain Pedal
        </li><li><i>set kb 1 calibration off</i>
        </li><li><i>store</i>
      </li></ul>
    </td>
  </tr>
</table>

## Wishlist

- support for triple sensor keyboards (allow to measure the key release velocity) - needs somebody who owns such a keyboard and can help testing

## Firmware Download

The precompiled application can be downloaded from the [MIOS32 Download](mios32_download.html) page.

<!-- FOOTER -->
