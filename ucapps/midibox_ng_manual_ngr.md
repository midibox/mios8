<!-- HEADER 3 MIDIbox NG User Manual --- .NGR Script -->

**[Back to main page...](midibox_ng_manual.html)**

# MIDIbox NG

# User Manual --- .NGR Script

MIDIbox NG provides a (primitive) script language which allows to change values of control elements, to send free definable MIDI events, to output special text strings on LCD and to send debug messages to the MIOS Terminal. It even supports (limited) flowcontrol with if/elsif/else statements.

The idea for this script feature came up with the request to run a sequence of value changes (with delays in between) during power-on, resp. after a [.NGC file](midibox_ng_manual_ngc.html) has been loaded. Over the time it has been enhanced by additional commands to cover other usecases, and meanwhile we even have some kind of flow control!

On a [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html), the .NGR script will loaded from SD Card and then compiled into RAM to allow realtime execution of the commands within less than 1 mS! :-)\
The [MBHP_CORE_LPC17](mbhp_core_lpc17.html) module only allows direct execution from SD Card, which is much slower and therefore only allows sporadic interactive operations like special button functions (typically it will take 5..50 mS on this core!).

The .NGR file has the same name like the .NGC file. After power-on MIDIbox NG will load DEFAULT.NGC, and therefore also DEFAULT.NGR (if available).

<!-- TOC -->

## Usecases

Here a list of intended usecases:
- set values of control elements (LEDs, Buttons, LED Rings, Encoders, etc...) during startup with optional delays (for having some "blink" ;-).\
  E.g. a nice sequence of patterns for LEDs and LED Rings by pushing a button to surprise your friends.
- send an informative message to the MIOS Studio terminal.\
  E.g. to debug your .NGC setup (or the .NGR execution flow).
- set a control element value depending on conditions, which are derived from other control elements.\
  E.g. to implement complex selections (if BUTTON:1 and BUTTON:2 is pressed the same time, do something special...)
- send a fully customizable MIDI messages, even multiple ones triggered by the same event.\
  E.g. to select different patches on synthesizers which are connected to different MIDI ports and listen to different MIDI channels.
- **MBHP_CORE_STM32F4 only (direct execution from RAM):** advanced event processing in realtime

If you know other interesting usecases which are not listed here, please let me know! :-)

## Calling the .NGR script

The .NGR script can be called with following methods:
- it's started automatically with *^section == 0* after the corresponding .NGC file has been loaded. If you want to prevent the execution, please write following lines at the beginning of the .NGR file:
  <div><tt><pre style="margin-left:10px; font-size:8pt">
  if ^section == 0
    exit
  endif
  </pre></tt></div>
- it can be started from a Meta event which is defined in the [.NGC file](midibox_ng_manual_ngc.html), e.g.:
  <div><tt><pre style="margin-left:10px; font-size:8pt">
  # start script with ^section == 1
  EVENT_BUTTON id=1  type=Meta  meta=RunSection:1  button_mode=OnOnly
  </pre></tt></div>

  Some configuration examples can be found under <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/runscr1.ngc" target="_blank">runscr1.ngc</a> (which calls <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/runscr1.ngr" target="_blank">runscr1.ngr</a>) and <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/runscr2.ngc" target="_blank">runscr2.ngc</a> (which calls <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/runscr2.ngr" target="_blank">runscr2.ngr</a>)
- it can be started from the MIOS Terminal with *run &lt;section&gt; &lt;value&gt;*\
  The ^section variable will contain the value of *&lt;section&gt;*\
  And the ^value variable will contain &lt;value&gt;\
  Example:
  <div><tt><pre style="margin-left:10px; font-size:8pt">
  run 1 127
  </pre></tt></div>

## Commands

Here a list of available commands:
<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>LCD &lt;string&gt;</i></td>
    <td>Prints an immediate message on screen while it's executed.<br>
      All string control formats and directives are supported (see description of <a href="midibox_ng_manual_ngc.html">EVENT_* label parameter)</a>, which especially means that it's possible to clear the screen, and to jump to different cursor positions at different displays. %d etc. will print the current ^value<br>
Examples:
<tt><pre>
# clear screen
LCD "%C"
<!---->
# print message on first line of first LCD
LCD "@(1:1:1)Hello World!"
<!---->
# print message on second line of first LCD
LCD "@(1:1:2)Second Line"
<!---->
# print message on first line of second LCD
LCD "@(2:1:1)Second Display"
</pre></tt>
    </td>
  </tr>
  <tr>
    <td><i>LOG &lt;string&gt;</i></td>
    <td>Sends a message to the MIOS Terminal.<br>
                        Currently formatted messages are not supported, only static string (could change in future).
Example:
<tt><pre>
LOG "Hello World!"
</pre></tt>
    </td>
  </tr>
  <tr>
    <td><i>SEND &lt;midi-event&gt;</i></td>
    <td>Sends a MIDI event. The event definition typically contains:
      <ul class="CL">
        <li>the MIDI event type (NoteOff, NoteOn, NoteOnOff, PolyPressure, CC, ProgramChange, Aftertouch, Pitchbend, NRPN, SysEx)
        </li><li>the MIDI port (USB1..USB4, OUT1..OUT4, OSC1..OSC4)
        </li><li>the MIDI channel (1..16)
        </li><li>one or more values depending on the event type
      </li></ul>
Examples:
<tt><pre>
#    type   port chn key  value
send NoteOn USB1   1  36  ^value
send NoteOn USB1   1  36  0
<!---->
#    type         port chn key value
send Polypressure USB1   1  36 ^value
<!---->
#    type port chn key  value
send CC   USB1   1  16  ^value
<!---->
#    type          port chn value
send ProgramChange USB1   1 ^value
<!---->
#    type       port chn value
send Aftertouch USB1   1 ^value
<!---->
#    type      port chn value
send PitchBend USB1   1 ^value
<!---->
#    type port chn number value
send NRPN USB1   1 0x0123 ^value
<!---->
#    type  port stream
send SysEx USB1 0xf0 0x11 0x22 0x33 0x44 ^value 0xf7
</pre></tt>
      Note that the value of a PitchBend event ranges from -8192..8191, 0 is the center position.<br>
      The SysEx stream can also contain ASCII strings. This is a comfortable way to send terminal commands to other MIDIboxes, e.g. to display a message on a MIDIbox SEQ which is connected to OUT1:
<tt><pre>
send SysEx OUT1 0xf0 0x00 0x00 0x7e 0x32 0x00 0x0d 0x00 "lcd Hello!" 0x0a 0xf7
</pre></tt>
      All variables of the <i>stream</i> parameter (see <a href="midibox_ng_manual_ngc.html">.NGC chapter</a>) can be used as well, e.g. ^dev, ^val_h or ^chk. The message has to be shorter than 256 bytes.
    </td>
  </tr>
  <tr>
    <td><i>SEND_SEQ &lt;delay&gt; &lt;length&gt; &lt;type&gt; &lt;port&gt; &lt;chn&gt; &lt;key|cc&gt; &lt;velocity|value&gt;</i></td>
    <td>A very powerful command which allows to sequence MIDI events, e.g. to play tunes or even to create a simple step sequencer!<br>
      <ul class="CL">
        <li><i>&lt;delay&gt;</i> (0..65535): the event will be sent after the given number of clock ticks. 384 ticks are a quarter note, 96 ticks a 16th note.
        </li><li><i>&lt;length&gt;</i> (0..65535): the length of the note in clock ticks. Only relevant for NoteOnOff
        </li><li>the remaining parameters are identical to the <i>SEND</i> command. NRPN and SysEx are not supported.
      </li></ul>
      If the MIDI clock generator isn't running, the event will be sent immediately.<br>
      Example:
<tt><pre>
#        delay length type      port chn key velocity
send_seq     0     48 NoteOnOff USB1   1  36      127
send_seq    96     48 NoteOnOff USB1   1  38      127
</pre></tt>
      Please find examples under:
      <ul class="CL">
        <li><a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/seq1.ngr" target="_blank">seq1.ngr</a>/<a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/seq1.ngc" target="_blank">seq1.ngc</a>: a 16 step note sequencer controlled from 16 rotary encoders
        </li><li><a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/seq2.ngr" target="_blank">seq2.ngr</a>/<a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/seq2.ngc" target="_blank">seq2.ngc</a>: a 8 step note sequencer controlled from 16 rotary encoders (upper row: notes, lower row: velocity)
        </li><li><a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/seq3.ngr" target="_blank">seq3.ngr</a>/<a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/seq3.ngc" target="_blank">seq3.ngc</a>: a 16 step CC sequencer controlled from 16 rotary encoders
      </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>EXEC_META &lt;meta-event&gt; [&lt;value&gt;]</i></td>
    <td>Executes a meta event with an optional value.<br>
      A list of available meta events can be found in the <a href="midibox_ng_manual_ngc.html">.NGC chapter</a>.
Examples:
<tt><pre>
if ^section == 0
  # wait until all values have been scanned (consider 2 seconds startup delay + a little bit margin)
  delay_ms 2500
  <!---->
  # now capture the AINSER values
  exec_meta RetrieveAinserValues
<!---->
  # and dump out values
  exec_meta DumpSnapshot
endif
</pre></tt>
or
<tt><pre>
if ^section == 1
  exec_meta SetSnapshot 1
  exec_meta DumpSnapshot
endif
</pre></tt>
    </td>
  </tr>
  <tr>
    <td><i>TRIGGER &lt;id&gt;</i></td>
    <td>Triggers a control element with the given <i>&lt;id&gt;</i>, so that it sends out it's MIDI event and prints it's label on LCD.<br>
Example:
<tt><pre>
# send the MIDI event of the first three pots connected to the AINSER module
trigger AINSER:1
trigger AINSER:2
trigger AINSER:3
</pre></tt>
    </td>
  </tr>
  <tr>
    <td><i>SET &lt;id&gt; &lt;value&gt;</i><br>
                                  <i>SET ^&lt;variable&gt; &lt;value&gt;</i></td>
    <td>Similar to TRIGGER, but it also changes the value of the control element.<br>
Example:
<tt><pre>
# turn on the first 3 LEDs connected to the DOUT module:
set LED:1 127
set LED:2 127
set LED:3 127
</pre></tt>
    The <i>SET</i> command also allows to change the variables: ^section, ^value, ^bank (will change the EVENT banks). And it allows to change the global variables ^dev, ^pat, ^bnk, ^ins, ^chn.<br>
    Examples:
<tt><pre>
# turn on the first 3 LEDs connected to the DOUT module:
set ^section 1
set ^value 2
set ^bank 3
set ^pat ENC:1
</pre></tt>
    </td>
  </tr>
  <tr>
    <td><i>CHANGE &lt;id&gt; &lt;value&gt;</i></td>
    <td>Similar to <i>SET</i>, but won't trigger a MIDI event.<br>
Example:
<tt><pre>
change BUTTON:1 42
</pre></tt>
will change the button value to 42, but the MIDI event which has been specified for this button won't be generated.
  </td></tr>
  <tr>
    <td><i>SET_RGB &lt;id&gt; &lt;red&gt;:&lt;green&gt;:&lt;blue&gt;</i></td>
    <td>Similar to the <i>rgb</i> parameter in the .NGC file, this command allows to change the brightness levels for the three LED layers of a LED matrix. All three values range from 0..15.<br>
Example:
<tt><pre>
# it's assumed, that a DOUT_MATRIX is configured for all three layers,
# and that led_emu_id_offset is set to 1001, so that the LEDs are
# individually accessible via LED:1001, LED:1002, ...
<!---->
# set the RGB levels for multicolour LEDs connected to a DOUT_MATRIX
<!---->
# Red
set_rgb LED:1001 15:0:0
<!---->
# Green
set_rgb LED:1002 0:15:0
<!---->
# Blue
set_rgb LED:1003 0:0:15
<!---->
# Yellow
set_rgb LED:1004 15:15:0
<!---->
# Cyan
set_rgb LED:1005 0:15:15
<!---->
# Magenta
set_rgb LED:1006 15:0:15
<!---->
# Orange
set_rgb LED:1007 15:8:0
<!---->
# White
set_rgb LED:1008 15:15:15
<!---->
# now turn on the LEDs by setting the maximum value
set LED:1001 127
set LED:1002 127
set LED:1003 127
set LED:1004 127
set LED:1005 127
set LED:1006 127
set LED:1007 127
set LED:1008 127
</pre></tt>
    </td>
  </tr>
  <tr>
    <td><i>SET_HSV &lt;id&gt; &lt;h&gt;:&lt;s&gt;:&lt;v&gt;</i></td>
    <td>Sets the hue/saturation/value colour code of a WS2812 based RGBLED. H ranges from 0..359 (grad); saturation and value (brightness) range from 0..100 (percentage)<br>
Example:
<tt><pre>
# red
set_hsv RGBLED:1 0:100:25
<!---->
# green
set_hsv RGBLED:2 120:100:25
<!---->
# blue
set_hsv RGBLED:3 240:100:25
</pre></tt>
    </td>
  </tr>
  <tr>
    <td><i>SET_LOCK &lt;id&gt; &lt;1|0&gt;</i></td>
    <td>Allows to lock/unlock the MIDI receiver of an EVENT.<br>
    Examples: with
<tt><pre>
      set_lock ENC:1 1
</pre></tt>
    the encoder with hw_id=1 won't change its value on incoming MIDI events anymore (it still can be changed manually when it's moved).<br>
    With:
<tt><pre>
      set_lock ENC:1 0
</pre></tt>
    the encoder will be unlocked, so that it will change the value on a matching incoming MIDI event again (default).
    </td>
  </tr>
  <tr>
    <td><i>SET_ACTIVE &lt;id&gt; &lt;1|0&gt;</i></td>
    <td>Can be alternatively used instead of the bank mechanism to activate/deactivate events, e.g. if the same events should be activated in multiple banks under certain conditions. A usage example can be found under:
     <ul class="CL">
       <li><a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/multibnk.ngc" target="_blank">multibnk.ngc</a>
       </li><li><a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/multibnk.ngr" target="_blank">multibnk.ngr</a>
     </li></ul>
    </td>
  </tr>
  <tr>
    <td><i>SET_NO_DUMP &lt;id&gt; &lt;1|0&gt;</i></td>
    <td>Allows to change the "no_dump" flag which specifies if an EVENT_xxx should be sent during a DumpSnapshot.
     This feature can be used to handle different snapshot setups.</td>
  </tr>
  <tr>
    <td><i>SET_MIN &lt;id&gt; &lt;value&gt;</i><br><i>SET_MAX &lt;id&gt; &lt;value&gt;</i></td>
    <td>Sets the minimal/maximal value of an event (in the .NGC file specified with range=&lt;min&gt;:&lt;max&gt;).<br>
       Example:
<tt><pre>
# let the button toggle between 63 and 65
set_min BUTTON:1 63
set_max BUTTON:1 65
</pre></tt>
    </td>
  </tr>
  <tr>
    <td><i>DELAY_MS &lt;ms&gt;</i></td>
    <td>Delays the execution of the script for the given number of milliseconds (0..65535).<br>
Example:
<tt><pre>
set LED:1 127
delay_ms 100
set LED:1 0
<!---->
set LED:2 127
delay_ms 100
set LED:2 0
<!---->
set LED:3 127
delay_ms 100
set LED:3 0
</pre></tt>
    </td>
  </tr>
  <tr>
    <td><i>SET_KB_TRANSPOSE &lt;KB:1|2&gt; &lt;transpose-value&gt;</i></td>
    <td>Sets the keyboard transpose value.
Example:
<tt><pre>
set_kb_transpose KB:1 ^value
</pre></tt>
will change the transpose according to a given ^value, e.g. from an rotary encoder. See also <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/kb_6.ngr" target="_blank">kb_6.ngr</a>/<a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/kb_6.ngc" target="_blank">kb_6.ngc</a>
  </td></tr>
  <tr>
    <td><i>SET_KB_VELOCITY_MAP &lt;KB:1|2&gt; &lt;velocity-map&gt;</i></td>
    <td>Selects the velocity map of the keyboard (see also <i>kb_velocity_map</i> in the <a href="midibox_ng_manual_ngc.html">.NGC chapter</a>).
Example:
<tt><pre>
set_kb_velocity_map KB:1 3
</pre></tt>
will change the velocity map according to a given value (here: 3), e.g. triggered by a button. See also <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/kb_6.ngr" target="_blank">kb_6.ngr</a>/<a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/kb_6.ngc" target="_blank">kb_6.ngc</a>
  </td></tr>
  <tr>
    <td><i>LOAD &lt;setup&gt;</i></td>
    <td>Switch to another setup (.NGC, .NGS, .NGR, ... files)
    </td>
  </tr>
  <tr>
    <td><i>IF</i><br><i>ELSIF</i><br><i>ELSE</i><br><i>ENDIF</i></td>
    <td>See special flow control chapter below.
    </td>
  </tr><tr>
    <td><i>EXIT</i></td>
    <td>Stops the execution of the .NGR script.
Example:
<tt><pre>
# don't do anything during startup
if ^section == 0
  exit
endif
</pre></tt>
    </td>
  </tr>
</table>

## Expressions

All values specified with the SET/SEND/IF/etc... command are handled as expressions which can be:
- a constant decimal value from -16384..16383
- a constant hexadecimal value from 0x0..0x3fff
- a constant octal value from 0..037777
- a control element *hw_id*, e.g. BUTTON:1, ENC:1, AINSER:1, etc... (see next section about IDs)
- a control element *id*, e.g. (id)BUTTON:1, (id)ENC:1, (id)AINSER:1, etc... (see next section about IDs)
- *^section*: this variable can be passed from the Meta event or "run" terminal command. It's 0 when a .NGC file.
- *^value*: the item value when the script is called from a Meta event.
- *^bank*: the current bank
- *^dev, ^pat, ^bnk, ^ins, ^chn*: the global SysEx variables

More ^ variables can be implemented on request.

## IDs

Whenever a control element is addressed with it's id (e.g. BUTTON:1, LED:1, AINSER:1, ENC:1 (see also [.NGC chapter](midibox_ng_manual_ngc.html)), the parser will search for a matching **hardware id** (*hw_id*) by default.

This means for example, that a
<div><pre style="margin-left:50px; font-size:8pt">
set LED:1 127
</pre></div>

command will change the value of the first LED connected to the first pin of a DOUT shift register (or emulated LED matrix LED if *led_emu_id_offset* is used in the DOUT_MATRIX configuration).

If no EVENT_LED has been defined in the .NGC file, the hardware will be directly accessed via a virtual event like known from *fwd_id*.

If multiple EVENT_LED are assigned to the same *hw_id*, but to different *bank*s, only the EVENT item of the currently selected bank will be accessed.

Sometimes you want to access an element based on it's *id* independent from the current bank selection. Or the specified *id* doesn't match with the assigned *hw_id*. For such cases, it's possible to cast this type with the *(id)*:
<div><pre style="margin-left:50px; font-size:8pt">
# set EVENT_LED id=1 directly without considering the current bank selection
set (id)LED:1 127
</pre></div>

For completeness reasons, it's also possible to cast *(hw_id)*, although this type is used by default:
<div><pre style="margin-left:50px; font-size:8pt">
# set EVENT_LED id=??? hw_id=1
set (hw_id)LED:1 127
<!---->
# is doing the same like:
set LED:1 127
</pre></div>

The casting method is also useful if you want to read a value of a control element independent from the bank selection, such as:
<div><pre style="margin-left:50px; font-size:8pt">
if (id)BUTTON:20 != 0
  log "BUTTON:20 is pressed"
endif
</pre></div>

It's also possible to address a range of ids. This is supported by all commands which change a control element (SET, CHANGE, SET_ACTIVE, ...), but not for reading values:
<div><pre style="margin-left:50px; font-size:8pt">
# deactivate all encoders
set_active (id)ENC:1..4095 0
<!---->
# and activate encoder 1..16 again
set_active (id)ENC:1..16 1
</pre></div>

## Operations

Some basic mathematical operations are supported. They have to be surrounded with square-brackets (\[...\]).

Syntax: *\[&lt;left-operand&gt;&lt;operator&gt;&lt;right-operand&gt;\]*

Examples:
- *set LED:2000 \[LED:2000 + 1\]*\
  will increment the value stored in LED:2000
- *set LED:2000 \[LED:2000 - 1\]*\
  will decrement the value stored in LED:2000

Note that nested operations are supported as well, such as:
- *send CC USB1 1 16 \[LED:2000 + \[LED:2001 + \[LED:2002 + LED:2003\]\]\]*

Please consider that only the right operand can contain a nested operation: *\[LED:2000 + \[LED:2001 + 1\]\]* will work, but *\[\[LED:2000 + LED:2001\] + 1\]* leads to an error message.

More examples can be found in <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/runscr5.ngc" target="_blank">runscr5.ngc</a> and <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/runscr5.ngr" target="_blank">runscr5.ngr</a>

Support operators:
- *+*: addition
- *-*: substraction
- <i>\*</i>: multiplication
- */*: divide
- *%*: modulo
- *&*: logical AND
- *|*: logical OR
- *^*: logical XOR

## Flow Control

With the IF/ELSIF/ELSE/ENDIF commands it's possible to define condition under which blocks of commands are executed. Nested IF conditions are allowed, the max. depth is 16!

A condition consists of a left and right value + a condition in the middle:
- *&lt;left expression&gt; &lt;condition&gt; &lt;right expression&gt;*

Examples:
<div><pre style="margin-left:50px; font-size:8pt">
if ^section == 1
<!---->
  log "Section is 1"
endif
</pre></div>

or:
<div><tt><pre style="margin-left:50px; font-size:8pt">
if ^section == 1
  # initial patches for my synths:
  send CC OUT1 1 0 0
  send ProgramChange OUT1 1 0
<!---->
  send CC OUT1 2 0 0
  send ProgramChange OUT1 2 0
<!---->
  send CC OUT1 3 0 0
  send ProgramChange OUT1 3 0
<!---->
  send CC OUT2 1 0 0
  send ProgramChange OUT2 1 0
<!---->
  exit
endif
<!---->
<!---->
if ^section == 2
  # alternative patches for my synths:
  send CC OUT1 1 0 0
  send ProgramChange OUT1 1 21
<!---->
  send CC OUT1 2 0 0
  send ProgramChange OUT1 2 1
<!---->
  send CC OUT1 3 0 0
  send ProgramChange OUT1 3 75
<!---->
  send CC OUT2 1 0 0
  send ProgramChange OUT2 1 0x10
<!---->
  exit
endif
</pre></tt></div>

or:
<div><tt><pre style="margin-left:50px; font-size:8pt">
if ^section == 1
  if BUTTON:1 > 0
    if BUTTON:2 > 0
      log "BUTTON:1 and BUTTON:2 are pressed"
    endif
  endif
endif
</pre></tt></div>

Supported conditions are: *==, !=, &lt;, &lt;=, &gt;, &gt;=*.\
Logical combinations are not supported.

## Loops (resp. restarting)

Loops are not directly supported. There is neither a "goto"/"jump" command, nor a "do" or "while" loop, to keep the parser algorithm simple.

But with following trick it's possible to restart the .NGR script with the *RunSection:&lt;section&gt;* meta event. As you can see, this even allows to start the .NGR file with a different ^section value.
Usage example:
<div><pre style="margin-left:50px; font-size:8pt">
# don't do anything during startup &amp; patch load
if ^section == 0
  exit
endif
<!---->
# loop this section as long as BUTTON:2000 is active
# Note that this button has been configured for toggle mode!
if ^section == 1
  log "Section 1 called"
<!---->
  # do this
<!---->
  # and that
<!---->
  # maybe with some delays:
  delay_ms 100
<!---->
  # and finally:
  if (id)BUTTON:2000 != 0
    LCD "@(1:1:2)loop running "
    log "Retriggering section 1"
    exec_meta RunSection:1
  else
    LCD "@(1:1:2)loop finished"
    log "Finished."
  endif
  exit
endif
</pre></div>

A running section will always be finished before the next one is started. Up to 8 sections can wait for their execution. A script which starts its own sections endlessly without a *delay_ms* command will be stopped with an error message, therefore please add a delay to such loops.

The files can be found under <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/runscr3.ngc" target="_blank">runscr3.ngc</a> and <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/cfg/tests/runscr3.ngr" target="_blank">runscr3.ngr</a>.

For the case, that you (unintentionally) created an endless loop, it's possible to stop the execution with the "runstop" command in the [MIOS Terminal](midibox_ng_manual_term.html). In addition, it's possible to generate a *RunStop* meta event with a dedicated button.

## Limitations

The capabilities are still limited, mainly caused by RAM size limitations of the [MBHP_CORE_LPC17](mbhp_core_lpc17.html). Following limitations have to be considered:
- please don't expect a script language which is so powerful like for example <a href="https://www.eluaproject.net" target="_blank">eLua</a>! Although it would be possible to run eLua on a LPC1769, the available RAM isn't sufficient to satisfy the needs for MIDIbox NG in parallel!
- It's currently not possible to declare and set customized variables. Limited capabilities could be available in future, but they will consume some RAM!
- It's not possible to combine conditions in an IF statement (e.g. with && or ||) because this would blow up the parser too much. If this is desired, use nested IF statements on an AND condition, or multiple IF statements on an OR condition.

<!-- FOOTER -->
