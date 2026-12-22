<!-- HEADER 3 MIDIbox 64 SEQ -->

# MIDIbox 64 SEQ

### Created 2001-2003

<div><img src="midibox/midibox64_foto.jpg" width="575"></div>

# **Important:** this page describes the old PIC16F based sequencer which was very limited compared to the redesigned "MIDIbox SEQ". If you are planning to build a new sequencer, then please [follow this link](midibox_seq.html)

<a name="features"></a>
<dl>
  <dt><h2>  Feature list <b>of the old PIC16F based version</b>:</h2></dt>
  <ul class="CL" type="DISC">
    <li> Every pot-row controls one track.</li>
    <li>  4 independent tracks are available</li>
    <li> Each track consists of 3 layers which can be assigned to
    <ul class="CL">
       <li> Note Number, Velocity, Gate Length (on Note Events)</li>
       <li> CC Number, CC Value, Gate Length (on Controllers) </li>
    </ul>
    </li>
    <li> available modes for every track: Normal/Transpose/Transpose+Hold/Arpeggiator/Arp.+Hold/Controller</li>
    <li> available directions for every track: Forward/Backward/PingPong/Random</li>
    <li> available clock divider for every track: BPM/1, BPM/2, BPM/4, BPM/8, BPM/16 </li>
    <li> available length for every track: 1-16</li>
    <li> 12 layers can be assigned indiviually</li>
    <li> 48-250 BPM or external sync via MIDI clock</li>
    <li> 8 Presets </li>
    <li> Manual step triggering</li>
    <li> 128 patterns can be saved in every BankStick</li>
    <li> patterns can be looped and chained</li>
  </ul>
</dl>

# **Important:** this page describes the old PIC16F based sequencer which was very limited compared to the redesigned "MIDIbox SEQ". If you are planning to build a new sequencer, then please [follow this link](midibox_seq.html)

<a name="Hardware"></a>
<dl>
   <dt><h2>  Menus </h2></dt>
   <dd>
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
<tr>
  <td><p><img src="mb64seq_tutor/cs01.gif" width="194" height="38" alt="Displaymenu"></p><p class="INFO">Display Submenu</p></td>
  <td>
  <p class="DESC">This is the main screen which provides following views:</p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="mb64seq_tutor/cs30.gif" width="194" height="38" alt="Display View 1"></td>
     <td><p class="INFO">Layer A is selected, pattern A1. Current step: 1/16 of Track 1. All steps are unmuted.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs31.gif" width="194" height="38" alt="Display View 2"></td>
     <td><p class="INFO">Layer B has been selected.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs32.gif" width="194" height="38" alt="Display View 3"></td>
     <td><p class="INFO">A pot of Track #1 has been moved. Layer A has been assigned to the note value, therefore you will see the four notes of one beat.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs33.gif" width="194" height="38" alt="Display View 4"></td>
     <td><p class="INFO">Layer B has been selected which is assigned to velocity. Now you will see bars instead of notes for an better oversight.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs34.gif" width="194" height="38" alt="Display View 5"></td>
     <td><p class="INFO">Layer C has been assigned to the gatelength.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs35.gif" width="194" height="38" alt="Display View 6"></td>
     <td><p class="INFO">Track #2 - Layer C has been assigned to the CC number, all CC numbers are set to 2Eh.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs36.gif" width="194" height="38" alt="Display View 7"></td>
     <td><p class="INFO">Layer B of Track #2 controls the CC value.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs37.gif" width="194" height="38" alt="Display View 8"></td>
     <td><p class="INFO">Layer A of Track #2 controls the gatelength.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs38.gif" width="194" height="38" alt="Display View 9"></td>
     <td><p class="INFO">Sequencer is running, current step: 5/16. Active Track: 1. Track 3 and 4 are muted.</p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="mb64seq_tutor/cs02.gif" width="194" height="38" alt="Patternsmenu"></p><p class="INFO">Patterns Submenu</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <p class="DESC">MIDIbox64seq is the worldwide first MIDI controller with an exchangable, hot plug&amp;playable bank storage device: the <b>BankStick</b>. If you find commercial controllers with the same feature in some years, you know from where the idea comes from. <br>Every BankStick is capable of storing 128 different sequencer patterns. Since a standard 32k IIC EEPROM is used, these sweet little things are really cheap (about 5 EUR), so why not using several sticks for several songs or synthesizers...<br>The simple circuit diagramm for the BankStick can be found <a href="mbhp_bankstick.html">here</a>.</p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox/midibox64_bankstick.jpg" width="161" height="69" alt="The BankStick"></td>
     <td><p class="INFO">An opened BankStick case. I'm using 9 pol SubD plugs, but you can also decide to use another type of plug with at least 4 pins.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs40.gif" width="194" height="38" alt="No Stick found"></td>
     <td><p class="INFO">The LCD shows this message if no BankStick is connected. In this case, only one internal pattern is available.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs41.gif" width="194" height="38" alt="Stick found"></td>
     <td><p class="INFO">This message appears immediately as soon as you plug the BankStick into the socket. Now you are able to select the pattern with the Left/Right Menu buttons or alternatively by the general purpose buttons (the first 8 GP buttons select the pattern group A-H/a-h, the second 8 GP buttons select the pattern number 1-8)</p>
  </td></tr><tr>   
     <td><img src="mb64seq_tutor/cs42.gif" width="194" height="38" alt="BankStick Format"></td>
     <td><p class="INFO">A new BankStick has to be formatted before it can be used. Just select a bank and press the Snapshot Button <i>for 3 seconds</i> in order to write the internal bank into the BankStick. Every bank has to be formatted separately. This procedure is only necessary once!</p></td>
  </tr>
  </table>
<tr>
  <td><p><img src="mb64seq_tutor/cs04.gif" width="194" height="38" alt="TrkEvtMenu"></p><p class="INFO">Track Event Submenu</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <p class="DESC">This menu allows you to assign a MIDI event (Note or CC) to the tracks. The track number has to be selected with the Start/Stop/Select button. </p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="mb64seq_tutor/cs43.gif" width="194" height="38" alt="Select Note"></td>
     <td><p class="INFO">With the Left/Right menu button you can either assign a note to this track...</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs44.gif" width="194" height="38" alt="Select CC"></td>
     <td><p class="INFO">...or a MIDI controller (CC). Also the MIDI channel has to be specified in this menu.</p></td>
  </tr>
  </table>
<tr>
  <td><p><img src="mb64seq_tutor/cs05.gif" width="194" height="38" alt="TrkModeMenu"></p><p class="INFO">Track Mode Submenu</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <p class="DESC">Each track can run in an indivual mode which has to be specified in this menu. The track number has to be selected with the Start/Stop/Select button. </p>
  <tr>   
     <td><img src="mb64seq_tutor/cs45.gif" width="194" height="38" alt="TrkMode View 1"></td>
     <td><p class="INFO">Use this mode to disable the track.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs46.gif" width="194" height="38" alt="TrkMode View 2"></td>
     <td><p class="INFO">Common sequencer mode, notes or CC's are just played.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs47.gif" width="194" height="38" alt="TrkMode View 3"></td>
     <td><p class="INFO">If the track runs in this mode, an external MIDI keyboard can be used to transpose the notes.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs48.gif" width="194" height="38" alt="TrkMode View 4"></td>
     <td><p class="INFO">Same like above, but track will not be reset when no key is pressed.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs49.gif" width="194" height="38" alt="TrkMode View 5"></td>
     <td><p class="INFO">the Arpeggiator mode works similar to the Transpose mode, but up to 4 keys can be transpose up to 4 successive steps with different values</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs50.gif" width="194" height="38" alt="TrkMode View 6"></td>
     <td><p class="INFO">Same like above, but the track will not be reset when no key is pressed.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs51.gif" width="194" height="38" alt="TrkMode View 7"></td>
     <td><p class="INFO">This special mode allows you to disable the sequencer function for the appr. track and to use the 16 pots for sending CC messages - nice for manual filter sweeps, etc. :) </p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="mb64seq_tutor/cs06.gif" width="194" height="38" alt="TrkDirMenu"></p><p class="INFO">Track Direction Submenu</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <p class="DESC">Each track can run in an indivual direction which has to be specified in this menu. The track number has to be selected with the Start/Stop/Select button. </p>
  <tr>   
     <td><img src="mb64seq_tutor/cs52.gif" width="194" height="38" alt="TrkDir View 1"></td>
     <td><p class="INFO">Track runs from the left to the right.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs53.gif" width="194" height="38" alt="TrkDir View 2"></td>
     <td><p class="INFO">Track runs from the right to the left.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs54.gif" width="194" height="38" alt="TrkDir View 3"></td>
     <td><p class="INFO">Track direction alternates.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs55.gif" width="194" height="38" alt="TrkDir View 4"></td>
     <td><p class="INFO">Track direction changes randomly.</p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="mb64seq_tutor/cs07.gif" width="194" height="38" alt="TrkDivMenu"></p><p class="INFO">Track Divider Submenu</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <p class="DESC">A clock divider can be assigned to every track in order to slow down the sequence. The track number has to be selected with the Start/Stop/Select button. </p>
  <tr>   
     <td><img src="mb64seq_tutor/cs56.gif" width="194" height="38" alt="TrkDiv View 1"></td>
     <td><p class="INFO">A divider value from BPM/1 to...</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs57.gif" width="194" height="38" alt="TrkDiv View 5"></td>
     <td><p class="INFO">...BPM/16 is supported.</p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="mb64seq_tutor/cs08.gif" width="194" height="38" alt="TrkLenMenu"></p><p class="INFO">Track Length Submenu</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <p class="DESC">Each track can run with an indivual length which has to be specified in this menu. The track number has to be selected with the Start/Stop/Select button. </p>
  <tr>   
     <td><img src="mb64seq_tutor/cs58.gif" width="194" height="38" alt="TrkLen View 1"></td>
     <td><p class="INFO">A track length from 1 step to 16 steps is supported.</p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="mb64seq_tutor/cs09.gif" width="194" height="38" alt="AssgnMenu"></p><p class="INFO">Layer Assign Submenu</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <p class="DESC">Each layer of a track can be mapped to one of three functions (The layer and track number has to be selected with the Start/Stop/Select button). This feature allows you to configure the layers for your private needs. For example, if you mainly want to change the Notes with Track #1, a filter CC with Track #2, the filter ADSR decay value with Track #3, the slide function with Track #4, you can assign all these parameters to layer A. All other functions like velocity, CC number, gatelength, can be mapped to the other layers.<br>Configuration Example:</p>
  <tr>   
     <td><img src="mb64seq_tutor/cs59.gif" width="194" height="38" alt="Assgn View 1"></td>
     <td><p class="INFO">If track #1 plays notes: assign the note values to layer A<br>If track #1 player CC's: assign the CC numbers to layer A</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs60.gif" width="194" height="38" alt="Assgn View 2"></td>
     <td><p class="INFO">If track #1 plays notes: assign the velocity values to layer B<br>If track #1 player CC's: assign the CC value to layer B</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs61.gif" width="194" height="38" alt="Assgn View 3"></td>
     <td><p class="INFO">Assign the gatelength to layer C</p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="mb64seq_tutor/cs11.gif" width="194" height="38" alt="NextMenu"></p><p class="INFO">Next Pattern Submenu</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <p class="DESC">This menu allows you to chain patterns:</p>
  <tr>   
     <td><img src="mb64seq_tutor/cs62.gif" width="194" height="38" alt="Next View 1"></td>
     <td><p class="INFO">This is the default setup: the pattern will stay selected after it has been finished - it will be played in an endless loop.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs63.gif" width="194" height="38" alt="Next View 2"></td>
     <td><p class="INFO">With the GP or Left/Right buttons the next pattern can be specified to which the sequencer should switch after the current pattern has been finished. You are also able to specify how much times the pattern should be played before it switches to another pattern (press the Start/Stop/Select button to change the number of loops).</p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="mb64seq_tutor/cs12.gif" width="194" height="38" alt="ManualTrigger"></p><p class="INFO">Manual Trigger Submenu</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <p class="DESC">This menu allows you to trigger a single step manually with one of the 16 GP buttons. The note(s) and controller(s) will be played exactly with the original parameters and length. This intention behind this feature is to allow a more relaxed offline editing of the tracks ;-)</p>
  <tr>   
     <td><img src="mb64seq_tutor/cs64.gif" width="194" height="38" alt="Trg View 1"></td>
     <td><p class="INFO">Either all tracks can be triggered at once...</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs65.gif" width="194" height="38" alt="Trg View 2"></td>
     <td><p class="INFO">...or a step of a single track.</p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="mb64seq_tutor/cs13.gif" width="194" height="38" alt="ShiftMenu"></p><p class="INFO">Shift Submenu</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <p class="DESC">This menu allows you to shift the starting point of the sequencer...</p>
  <tr>   
     <td><img src="mb64seq_tutor/cs66.gif" width="194" height="38" alt="Shift View 1"></td>
     <td><p class="INFO">...from step 1 to 2-16</p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="mb64seq_tutor/cs14.gif" width="194" height="38" alt="BPMMenu"></p><p class="INFO">BPM Submenu</p></td>
  <td>
  <p class="DESC">This submenu allows you to setup the speed of the sequencer:</p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="mb64seq_tutor/cs67.gif" width="194" height="38" alt="SEQ BPM Master"></td>
     <td><p class="INFO">BPMs from 48 to 250 can be selected with the Left/Right buttons. In this case, the MIDIbox64 sequencer acts as MIDI clock master and you can synchronize other MIDI sequencers with the MIDIbox.</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs68.gif" width="194" height="38" alt="SEQ BPM Slave"></td>
     <td><p class="INFO">With the leftmost position (below 48 BPM) the Slave Mode is selected. In this case, the MIDIbox64 sequencer acts as MIDI clock slave and can be synchronized to other MIDI sequencers.</p></td>
  </tr></table>
  </td>
</tr>
<tr>
  <td><p><img src="mb64seq_tutor/cs15.gif" width="194" height="38" alt="CopyMenu"></p><p class="INFO">Copy Submenu</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <p class="DESC">Use this menu page to copy (or save) the current pattern to another destination.</p>
  <tr>   
     <td><img src="mb64seq_tutor/cs69.gif" width="194" height="38" alt="Copy View 1"></td>
     <td><p class="INFO">note that you can either use the Left/Right buttons, or the 16 GP buttons to select the target pattern.</p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="mb64seq_tutor/cs16.gif" width="194" height="38" alt="PresetMenu"></p><p class="INFO">Preset Submenu</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <p class="DESC">8 presets are available which can be copied into the current pattern for a fast&amp;easy setup:</p>
  <tr>   
     <td><img src="mb64seq_tutor/cs70.gif" width="194" height="38" alt="Preset View 1"></td>
     <td><p class="INFO">Track 1-4 send notes on MIDI Channel 1, 2, 3, 4</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs71.gif" width="194" height="38" alt="Preset View 2"></td>
     <td><p class="INFO">Track 1-4 send controllers on MIDI Channel 1, 2, 3, 4</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs72.gif" width="194" height="38" alt="Preset View 3"></td>
     <td><p class="INFO">Track1/3 send notes on channel 1/2, track 2/4 send controllers on channel 1/2</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs73.gif" width="194" height="38" alt="Preset View 4"></td>
     <td><p class="INFO">Track 1 sends notes on channel 1, track 2-4 send controllers (Track 4 with Ping Pong effect)</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs74.gif" width="194" height="38" alt="Preset View 5"></td>
     <td><p class="INFO">Track 1-4 trigger drum samples (Bass Drum, Snare, Closed/Opened HiHat) on MIDI Channel 10</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs75.gif" width="194" height="38" alt="Preset View 6"></td>
     <td><p class="INFO">Track 1-4 send CC#7 controllers for a nice gater effect on Channel 1-4</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs76.gif" width="194" height="38" alt="Preset View 7"></td>
     <td><p class="INFO">Track 1-4 send notes on Channel 1 in various sequencer modes (Normal/Transpose/T+Hold/Arpeggiator) at the same time</p></td>
  </tr>
  <tr>   
     <td><img src="mb64seq_tutor/cs77.gif" width="194" height="38" alt="Preset View 8"></td>
     <td><p class="INFO">same like above, but with additional dividers and PingPongs</p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="mb64seq_tutor/cs17.gif" width="194" height="38" alt="MIDIMenu"></p><p class="INFO">MIDI Config. Submenu</p></td>
  <td>
    <p class="DESC">The MIDI merger allows you ie. to plug the MIDIbox and a keyboard to a computer w/o a second MIDI In interface. Just plug the MIDI Out of your keyboard to the MIDI In of MIDIbox and the MIDI Out of the MIDIbox to the MIDI In of your computer. If you connect the MIDI In of the MIDIbox with MIDI Out of your computer, you should disable the MIDI merger in order to avoid endless feedback loops.</p>
    <table align="CENTER" cellspacing="2" cellpadding="3">
    <tr>   
      <td><img src="mb64seq_tutor/cs78.gif" width="194" height="39" alt="Merger Display"></td>
      <td><p class="INFO">In this mode, you are also able to enable the MIDIbox-to-COM option with the Start/Stop/Select Button (4). Find more informations on the <a href="midibox_to_com.html">MIDIbox-to-COM Interface Page</a>!</p></td>
    </tr>
    </table>
  </td>
</tr>
<tr>
  <td><p><img src="mb64seq_tutor/cs18.gif" width="194" height="38" alt="SysExMenu"></p><p class="INFO">SysEx Submenu</p></td>
  <td>
    <table align="CENTER" cellspacing="2" cellpadding="3">
    <tr>   
      <td><img src="mb64seq_tutor/cs79.gif" width="194" height="38" alt="SysEx View 1"></td>
      <td><p class="INFO">This menu allows you to send the pattern setup to another sequencer. In theory. But in praxis the PIC16F firmware of the sequencer is not able to receive a pattern due to memory limitations - this feature will be enabled in the MIOS based implementation.</p></td>
    </tr>
    </table>
  </td>
</tr>
</table>
   </td></tr></table></td></tr></table></dd>
</dl>

<dl>
  <dt><h2>  Limitations of the PIC16F based firmware </h2></dt>
   <p class="INFO">Due to memory limitations the PIC16F based firmware comes with some known imperfections which will be fixed in the <a href="midibox_seq.html">MIOS</a> based implementation:</p>
  <ul class="CL" type="DISC">
    <li> Layer C contains only one value for the whole row (Layer A, B: 16 values). This restriction was necessary due to limited RAM - in the PIC18F452 version this limitation will not exist. Workaround: assign a static sequencer function to Layer C. If the track should play a drum, just assign the note number to layer A, velcoity to layer B and the gatelength to Layer C (-> gatelength never change). Or if you want to sequence a MIDI controller, assign the CC Value to Layer A, the gatelength to Layer B and the CC number to Layer C (-> CC number never change)</li>
    <li> Buttons and LED functions are not free assignable to DIN/DOUT pins. Find the available IO pins in these files: <a href="mbhp/mbhp_dinx4_mb64seq.pdf">mbhp_dinx4_mb64seq.pdf</a> and <a href="mbhp/mbhp_doutx4_mb64seq.pdf">mbhp_doutx4_mb64seq.pdf</a></li>
    <li> SysEx dumps cannot be received</li>
    <li> the 16 "general purpose" LEDs only show the status of the "active track". The MIOS based version will allow to use 64 LEDs for all 64 pots.</li>
    <li> the layer assign function should be enhanced so that track functions can also be mapped to other pot rows, so that all three parameters of one track are controllable without switching to another layer.</li>
    <li> the GP buttons should also be used to select the track mode, track length, clock divider etc. depending on the active submenu.</li>
    <li> a "performance" and "edit" mode. The pattern should be played endless in edit mode, it should not be switched to the "next pattern" like in performance mode</li>
    <li> no Song mode, the "next pattern" feature is very hard to use</li>
    <li> only one pattern can be played at the same time. The <a href="midibox_seq.html">MIOS</a> based implementation allows to play 4 patterns at once -> 16 tracks!</li>
    <li> Groove styles (Shuffle etc...) - a very essential feature for drum patterns - are only supported by the <a href="midibox_seq.html">MIOS</a> based implementation!</li>
    <li> the sequencer core should be reusable for other control surfaces (e.g for a TB303 like user interface)</li>
    <li> the <a href="midibox_seq.html">MIOS</a> based implementation offers an optimized control surface for sequencers with two 2x40 LCDs and 17 rotary encoders. Please keep in mind that controlling so much tracks and layers with common pots makes no fun, once you've to switch between the layers in order to edit an existing sequence!</li>
    <li> note also that this firmware has been discontinued and won't be maintained in the future. The <a href="midibox_seq.html">MIOS</a> based implementation provides an option which allows you to re-use your existing MIDIbox64seq hardware (called MIDIbox SEQ Vintage), you just only have to exchange the PIC and the crystal.</li>
  </ul>
</dl>

<dl>
  <dt><h2>  Download </h2></dt>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Schematics &amp; PCBs</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>File</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Size</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp.html">MBHP</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">see MIDIbox Hardware Platform</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx4_mb64seq.pdf">mbhp_dinx4_mb64seq.pdf</a></td>
      <td class="TABCOLOR2">4k</td>
      <td class="TABCOLOR2">button pin assignments</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx4_mb64seq.pdf">mbhp_doutx4_mb64seq.pdf</a></td>
      <td class="TABCOLOR2">4k</td>
      <td class="TABCOLOR2">LED pin assignments</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Firmware</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="pic16f_firmwares.html">PIC16F Firmwares</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Firmware for PIC16F877 (expired, don't use it for new MIDIboxes!)</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Walkthroughs &amp; Tutorials</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://web.archive.org/web/20070708111034/http://monopole.ph.qmw.ac.uk/~thomas/synthdiy/TBbox1.htm" target="_blank">Report (old copy from archive.org)</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2"><a href="mailto:s.thomas@qmul.ac.uk">Steven Thomas</a> wrote a report about his TB3030+MIDIbox64 Sequencer Project. Check this site if you are searching for an extravagand enclosure!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox64_tutorial.html" target="_blank">Tutorial</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">The MIDIbox64 tutorial</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Misc.</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://web.archive.org/web/20260206081045/http://forum.ucapps.de">MIDIbox Forum (old copy from archive.org)</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Support at the MIDIbox Forum</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://wiki.midibox.org" target="_blank">MIDIbox Wiki</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">A lot of additional informations on MIDIbox</td>
    </tr>
  </table></dd>
</dl>

<dl><dt><h2>  Sequencer Demo Samples </h2></dt>
   <dl> <p class="INFO">These samples are intended for people who want to know more about the advantages of a hardware step sequencer. Note that the parts are mostly played live within one evening regardless of the sound quality. You see: the results come fast and sound interesting :)<br>A Yamaha AN1x Synthesizer and XG card were used as sound source.</p>
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr>
    <td> <a href="http://www.ucapps.de/mp3/midibox/mb64_demo1.mp3">MP3</a> <i>(515k)</i> </td>
    <td> <span class="NORM">A classical step sequencer loop. Four voices are played simultaneously <br>
    <i>(Seq Mode Independent, Loop Mode 1111, Play Mode 1111, Loop Length 16)</i></span></td>
</tr>                                                             
  <tr>
    <td> <a href="http://www.ucapps.de/mp3/midibox/mb64_demo2.mp3">MP3</a> <i>(990k)</i> </td>
    <td> <span class="NORM">This sample demonstrates how fast a gater effect can be realized. One pot track controls the VCA of a saw sound. Only 4 pots are played in a loop, this allows to change the gate times fast and unique for every cycle.<br>
At the beginning, the gate time of pot #1 is gained, thereafter the gate time of pot #3, then pot #2. After 25 seconds, some effects are modified (because the gater effect lives on modulation of parameters) and drums are played.
    <i>(Seq Mode Independent, Loop Mode 1---, Play Mode L111, Loop Length 4)</i></span></td>
  </tr>                                                             
  <tr>
    <td> <a href="http://www.ucapps.de/mp3/midibox/mb64_demo3.mp3">MP3</a> <i>(1550k)</i> </td>
    <td> <span class="NORM">You hear the reason why I built the sequencer. ;-)<br>
    A deep dark sound is played. After 30 seconds, the sequencer is started. It modulates the sync intensity and cutoff frequency of the sound. Later, the pots deticated for the cutoff frequency are moved to get a special rythmic feeling.<br>
    <i>(Seq Mode Independent, Loop Mode 11--, Play Mode 2211, Loop Length 16)</i></span></td>
  </tr>                                                             
  <tr>
    <td> <a href="http://www.ucapps.de/mp3/midibox/mb64_demo4.mp3">MP3</a> <i>(380k)</i> </td>
    <td> <span class="NORM">3 pot tracks and the button track are playing 4 drum samples of a XG sound card. After 12 seconds, the fourth pot track is switched on which additionally modulates the cutoff frequency.<br>
    <i>(Seq Mode Independent, Loop Mode 1111, Play Mode 1112, Loop Length 16)</i></span></td>
  </tr>                                                             
  <tr>
    <td> <a href="http://www.ucapps.de/mp3/midibox/mb64_demo5.mp3">MP3</a> <i>(235k)</i> </td>
    <td> <span class="NORM">Two voices are played simultaneously. Pot track #1 and #2 controlls the cutoff frequency and resonance of the first, pot track #3 and #4 the parameters of the second voice.<br>
    <i>(Seq Mode Independent, Loop Mode 1111, Play Mode 1111, Loop Length 16)</i></span></td>
  </tr>                                                             
  <tr>
    <td> <img src="images/new.gif" alt="NEW"> <a href="http://www.ucapps.de/mp3/midibox/mb64_demo6.mp3">MP3</a> <i>(996k)</i> </td>
    <td> <span class="NORM">A techno-like song, uses the transpose function. Only the lead sound is controlled by the MIDIbox64 sequencer (notes and sync rate), the other sounds are coming from a RM1x groovebox, which is synchronized via MIDI clock.<br>
    <i>(Seq Mode Tranpose, Loop Mode ---1, Play Mode ---2, Loop Length 8)</i></span></td>
  </tr>                                                             
  <tr>
    <td> <img src="images/new.gif" alt="NEW"> <a href="http://www.ucapps.de/mp3/midibox/mb64_demo7.mp3">MP3</a> <i>(540k)</i> </td>
    <td> <span class="NORM">A classical electronic arpeggiator tune. MIDIbox track 1-3 sends the notes, the independent track #4 the cutoff controllers<br>
    <i>(Seq Mode Arpeggiator, Loop Mode ---1, Play Mode ---2, Loop Length 16)</i></span></td>
  </tr>                                                             
  <tr>
    <td> <img src="images/new.gif" alt="NEW"> <a href="http://www.ucapps.de/mp3/midibox/mb64_demo8.mp3">MP3</a> <i>(344k)</i> </td>
    <td> <span class="NORM">Arpeggiator speed increased from 100 BPM to 250 BPM.<br>
    Do you remember the C=64? :-)<br>
    <i>(Seq Mode Arpeggiator, Loop Mode ----, Play Mode ----, Loop Length 4)</i></span></td>
  </tr>                                                             
  <tr>
    <td> <s>LINK</s></td>
    <td> <span class="NORM">Find the Songs 'Floating Sequences' and 'Get Sequenced' at this page. It especially demonstrates the different play modes of the sequencer.</span>
    </td>
  </tr>                                                             
  </table></dl>
</dl>

<div><img src="images/workbench.jpg" width="575"></div>

<span class="MEDIUM">TK in the DIY corner.</span>

<!-- FOOTER -->
