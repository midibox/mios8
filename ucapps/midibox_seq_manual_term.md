<!-- HEADER 3 MIDIbox SEQ V4 User Manual --- MIOS Terminal Commands -->

**[Back to main page...](midibox_seq_manual.html)**

# MIDIbox SEQ V4

# User Manual --- MIOS Terminal Commands

MIDIbox SEQ V4 can be controlled with text commands, which are entered in the MIOS Terminal of [MIOS Studio](mios_studio.html). They are especially useful to manage sessions, to check the configuration, to search for errors, and to change settings which are not available in the menu pages.

Enter *help* to get a list of all available commands. The values in brackets (e.g. *&lt;name&gt;*) have to be replaced. Commands and port names have to be written like shown here: commands in lower case, ports in upper case (e.g. *USB1, IN1, OUT1*).

Note that settings which are changed with a *set* command will get lost after power-off, unless you store them on SD Card with the *store* command.

The commands are also available for [MIDIbox SEQ V4 Lite](midibox_seq_lite.html), except for *lcd*, *screen_saver* and *ai lcd*.

<!-- TOC -->

## Sessions

Session names are limited to 8 characters: letters, numbers, "_" and "-". See also the [Sessions chapter](midibox_seq_manual_sessions.html).

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>session</i></td>
    <td>Shows the name of the current session</td>
  </tr>
  <tr>
    <td><i>sessions</i></td>
    <td>Lists all available sessions</td>
  </tr>
  <tr>
    <td><i>store</i></td>
    <td>Stores the current session: the four selected patterns, the mixer map, the session configuration and the global configuration. <i>save</i> without name does the same</td>
  </tr>
  <tr>
    <td><i>restore</i></td>
    <td>Loads the current session from SD Card again. <b>Changes which haven't been stored will get lost!</b></td>
  </tr>
  <tr>
    <td><i>open &lt;name&gt;</i><br><i>load &lt;name&gt;</i></td>
    <td>Changes to another session</td>
  </tr>
  <tr>
    <td><i>saveas &lt;name&gt;</i><br><i>save &lt;name&gt;</i></td>
    <td>Stores the current session, and copies it into a new one with the given name. An existing session won't be overwritten, it has to be deleted before</td>
  </tr>
  <tr>
    <td><i>new &lt;name&gt;</i></td>
    <td>Creates a new session with default settings. The sequencer will be stopped, and changes of the current patterns which haven't been stored will get lost!</td>
  </tr>
  <tr>
    <td><i>delete &lt;name&gt;</i></td>
    <td>Deletes a session <b>without asking for a confirmation!</b> The current session and the DEFAULT session can't be deleted</td>
  </tr>
</table>

*new* and *saveas* are executed in background, this can take a while. Further session commands are rejected with "Ongoing session creation - please wait!" until the files have been created.

## SD Card

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>sdcard</i></td>
    <td>Prints informations about the SD Card, lists the files of the root directory, and checks the files of the current session</td>
  </tr>
  <tr>
    <td><i>backup</i></td>
    <td>Creates a .tar file of the entire SD Card in the root directory (BAK1.TAR, BAK2.TAR, ...), which can be downloaded with the MIOS Filebrowser. This can take some minutes</td>
  </tr>
  <tr>
    <td><i>sdcard_format</i></td>
    <td>Formats the SD Card. <b>All data will be deleted!</b> Therefore you will be asked for a confirmation. Thereafter upload your MBSEQ_HW.V4 file with the MIOS Filebrowser, and enter <i>reset</i></td>
  </tr>
</table>

Hint: some configuration files are automatically loaded after they have been uploaded (or edited) with the MIOS Filebrowser: MBSEQ_HW.V4, MBSEQ_GC.V4 and MBSEQ_BM.V4 in the root directory.

## Sequencer

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>play</i><br><i>start</i></td>
    <td>Same function as the PLAY button</td>
  </tr>
  <tr>
    <td><i>stop</i></td>
    <td>Same function as the STOP button: stops the sequencer. If it is already stopped, the song position will be reset</td>
  </tr>
  <tr>
    <td><i>set rec_quantisation &lt;1..100&gt;</i></td>
    <td>Changes the record quantisation in percent (default: 10). Same function like "Quantize" in the <a href="midibox_seq_manual_m.html#jam-page">Jam page</a></td>
  </tr>
  <tr>
    <td><i>lcd &lt;text&gt;</i></td>
    <td>Displays a message on the LCD for 2 seconds</td>
  </tr>
  <tr>
    <td><i>tpd &lt;text&gt;</i></td>
    <td>Displays a scrolled text on the Track Position Display</td>
  </tr>
  <tr>
    <td><i>screen_saver</i></td>
    <td>Enables the screen saver immediately. It has to be activated in the <a href="midibox_seq_manual_m.html#options-page">Options page</a> (delay of at least 1 minute)</td>
  </tr>
</table>

## Displaying Tracks and Configuration

These commands only print informations, they don't change anything.

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>tracks</i></td>
    <td>Overview of all tracks: event mode, number of layers, instruments and steps, length, MIDI port, channel and mute status. Ports which are not available are marked with *</td>
  </tr>
  <tr>
    <td><i>track &lt;1..16&gt;</i></td>
    <td>Shows all parameters of a track</td>
  </tr>
  <tr>
    <td><i>mixer</i></td>
    <td>Shows the current mixer map</td>
  </tr>
  <tr>
    <td><i>song</i></td>
    <td>Shows the current song (as hex dump)</td>
  </tr>
  <tr>
    <td><i>grooves</i></td>
    <td>Shows the groove templates</td>
  </tr>
  <tr>
    <td><i>bookmarks</i></td>
    <td>Shows the global bookmarks and the bookmarks of the session</td>
  </tr>
  <tr>
    <td><i>config</i></td>
    <td>Shows the configuration of the session (MBSEQ_C.V4)</td>
  </tr>
  <tr>
    <td><i>global</i></td>
    <td>Shows the global configuration (MBSEQ_GC.V4)</td>
  </tr>
</table>

## MIDI

See also the [MIDI page](midibox_seq_manual_m.html#midi-page).

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>router</i></td>
    <td>Shows the configuration of the MIDI Router and the MIDI clock ports</td>
  </tr>
  <tr>
    <td><i>set router &lt;node&gt; &lt;in-port&gt; &lt;off&#124;channel&#124;all&gt; &lt;out-port&gt; &lt;off&#124;channel&#124;all&#124;trk&#124;seltrk&gt;</i></td>
    <td>Changes a node (1..16) of the MIDI Router, e.g. <i>set router 1 IN1 all USB1 all</i>.<br>With <i>trk</i> the events are sent to the port and channel of the track which matches with the incoming MIDI channel, with <i>seltrk</i> to the port and channel of the selected track</td>
  </tr>
  <tr>
    <td><i>set mclk_in &lt;in-port&gt; &lt;on&#124;off&gt;</i><br><i>set mclk_out &lt;out-port&gt; &lt;on&#124;off&gt;</i></td>
    <td>Enables/disables the MIDI clock for the given port, e.g. <i>set mclk_in IN1 on</i> or <i>set mclk_out OUT1 on</i></td>
  </tr>
  <tr>
    <td><i>set blm_port &lt;in-port&#124;off&gt;</i></td>
    <td>Selects the MIDI port of the <a href="midibox_seq_manual_blm.html">BLM16x16+X Extension</a>, <i>off</i> disables it. The same port is used for input and output</td>
  </tr>
</table>

## Ethernet and OSC

These settings are also available in the [Ethernet page](midibox_seq_manual_m.html#ethernet-osc-page). Further informations about OSC can be found at the [MIDIbox OSC page](midibox_osc.html).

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

## Testing the Hardware

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>set din_testmode &lt;on&#124;off&gt;</i></td>
    <td>Each button and encoder movement will be displayed in the terminal, buttons with their shift register and pin number. This is the best way to find the right assignments for the <a href="midibox_seq_manual_in.html">MBSEQ_HW.V4</a> file</td>
  </tr>
  <tr>
    <td><i>caliaout &lt;channel&gt; &lt;mode&gt;</i></td>
    <td>Outputs a constant voltage at the given CV channel (1..32) for the calibration of an AOUT module. Modes: <i>min, middle, max, 1V, 2V, 4V, 8V</i>, or <i>wave</i> for a sawtooth waveform. <i>caliaout off</i> disables the calibration mode. See also the <a href="midibox_seq_manual_m.html#cv-configuration-page">CV Configuration page</a></td>
  </tr>
  <tr>
    <td><i>testaoutpin &lt;cs&#124;si&#124;sc&gt; &lt;0&#124;1&gt;</i></td>
    <td>Sets a pin of the AOUT port to a static level, so that it can be measured. Enter <i>testaoutpin reset</i> thereafter</td>
  </tr>
  <tr>
    <td><i>testlcdpin &lt;pin&gt; &lt;0&#124;1&gt;</i></td>
    <td>Sets a LCD pin to a static level, so that it can be measured. Enter the command without parameters to get a list of the pins, and <i>testlcdpin reset</i> thereafter</td>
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
    <td>Shows the firmware version, the available MIDI ports, the CPU load, the number of allocated and dropped MIDI events and the load of the tasks</td>
  </tr>
  <tr>
    <td><i>memory</i></td>
    <td>Shows the memory allocation</td>
  </tr>
  <tr>
    <td><i>set seq_pattern_log_load_time &lt;on&#124;off&gt;</i></td>
    <td>Displays how long it takes to load a pattern from SD Card. Useful to compare the speed of SD Cards</td>
  </tr>
  <tr>
    <td><i>dbg_record</i></td>
    <td>Shows the notes which are currently active in the record function (for developers)</td>
  </tr>
  <tr>
    <td><i>reset</i></td>
    <td>Resets the MIDIbox. <b>Changes which haven't been stored will get lost!</b></td>
  </tr>
  <tr>
    <td><i>help</i></td>
    <td>Lists all commands</td>
  </tr>
</table>

## Composing with AI

The *ai* commands allow to read and change the steps, settings and effects of a track from a computer. They have been made for AI assistants, so that you can describe with words what a track should play (e.g. "a simple bassline in A minor, 2 bars"), but they can also be used by your own scripts.

The changes are done in the current pattern like if you would edit the steps with buttons and encoders. Nothing will be written on SD Card until the session is stored.

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>ai info [&lt;track&gt;]</i></td>
    <td>Shows the tempo, the selected patterns, and the settings and layers of a track</td>
  </tr>
  <tr>
    <td><i>ai get &lt;track&gt; [par&#124;trg &lt;layer&gt;] [&lt;from&gt;-&lt;to&gt;]</i></td>
    <td>Shows the values of the steps, e.g. <i>ai get 1 par A 1-16</i>. Parameter and trigger layers are specified with letters (A..P)</td>
  </tr>
  <tr>
    <td><i>ai set &lt;track&gt; par&#124;trg &lt;layer&gt; &lt;step&gt; &lt;value&gt; ...</i></td>
    <td>Writes the values into the given step and the following ones</td>
  </tr>
  <tr>
    <td><i>ai clear &lt;track&gt; [par&#124;trg &lt;layer&gt;]</i></td>
    <td>Sets the layers to their initial values</td>
  </tr>
  <tr>
    <td><i>ai cfg &lt;track&gt; &lt;key&gt;=&lt;value&gt; ...</i></td>
    <td>Changes track settings, e.g. <i>ai cfg 1 length=32 dir=pingpong</i></td>
  </tr>
  <tr>
    <td><i>ai fx &lt;track&gt; [&lt;key&gt;=&lt;value&gt; ...]</i></td>
    <td>Shows or changes the effects and the groove of a track</td>
  </tr>
  <tr>
    <td><i>ai global [&lt;key&gt;=&lt;value&gt; ...]</i></td>
    <td>Shows or changes the tempo and the global scale, e.g. <i>ai global bpm=128</i></td>
  </tr>
  <tr>
    <td><i>ai list &lt;topic&gt;</i></td>
    <td>Lists the names of <i>scales, grooves, delays, waves, chords1, chords2</i> or <i>chords3</i></td>
  </tr>
  <tr>
    <td><i>ai begin &lt;track&gt;</i><br><i>ai undo</i></td>
    <td>Saves a track before it will be changed, and restores it. Not available for MBHP_CORE_LPC17 and MIDIbox SEQ V4 Lite</td>
  </tr>
  <tr>
    <td><i>ai help</i></td>
    <td>Lists the commands</td>
  </tr>
</table>

All parameters and values, the setup of an AI assistant and many examples are described in <a href="https://github.com/midibox/mios32/blob/master/apps/sequencers/midibox_seq_v4/doc/AI_COMPOSE.md" target="_blank">Composing with AI on the MIDIbox SEQ V4</a>.

Example: write a C major scale into track 1 and start the sequencer (assumed that the track has the default layer assignments: notes in parameter layer A, gates in trigger layer A):
<div><pre style="margin-left:50px; font-size:8pt">
ai cfg 1 length=8
ai set 1 par A 1 60 62 64 65 67 69 71 72
ai set 1 trg A 1 1 1 1 1 1 1 1 1
play
</pre></div>

## Remote Control

These commands operate the MIDIbox like its own buttons and encoders, e.g. to test functions before the frontpanel is connected.

<table class="ref" width="100%" border cellspacing="0" cellpadding="0">
  <tr>
    <th>Command
    </th><th>Description
  </th></tr>
  <tr>
    <td><i>ai button &lt;name&gt;</i></td>
    <td>Presses and releases a button. The names are the same as in the MBSEQ_HW.V4 file (without BUTTON_), e.g. <i>play, edit, gp1, track2, par_layer_a</i></td>
  </tr>
  <tr>
    <td><i>ai button &lt;name&gt; press</i><br><i>ai button &lt;name&gt; depress</i></td>
    <td>Holds resp. releases the button</td>
  </tr>
  <tr>
    <td><i>ai enc &lt;name&gt; &lt;-64..64&gt;</i></td>
    <td>Turns an encoder by the given number of steps: <i>datawheel, gp1, ..., gp16</i> or <i>bpm</i> (MIDIbox SEQ V4 Lite: only <i>bpm</i>)</td>
  </tr>
  <tr>
    <td><i>ai button</i><br><i>ai enc</i></td>
    <td>Without parameter: lists the available names</td>
  </tr>
  <tr>
    <td><i>ai lcd</i></td>
    <td>Shows the content of the display</td>
  </tr>
  <tr>
    <td><i>ai stack</i></td>
    <td>Shows the stack usage of the tasks and the free heap (for developers)</td>
  </tr>
</table>

Example: hold the MENU button, press GP Button #2 to enter the Event page, and check the display:
<div><pre style="margin-left:50px; font-size:8pt">
ai button menu press
ai button gp2
ai button menu depress
ai lcd
</pre></div>

Please note that buttons can also overwrite patterns or delete sessions, *ai undo* can't restore this!

<!-- FOOTER -->
