<!-- HEADER 3 MIDIbox Plus Tutorial -->

# MIDIbox Plus Tutorial

MIDIbox is built, the power supply is switched on, the MIDI cable is connected - and now? This lesson shows you, how to operate with the Box.

For a first test you should get a MIDI monitor with MIDI Thru function for the PC to look for the incoming MIDI signals. Most MIDI monitors provide the possibility to forward MIDI data to another MIDI device like your soundcard or software synthesizer. I recommend the <a href="https://www.midiox.com" target="_blank">MIDI-OX</a> tool from Jamie O'Connell and Jerry Jorgenrud which is really great!
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
<tr>
<th rowspan="13"> <img src="midibox/midibox_plus_intro.jpg" width="320" height="631"> 
</th><th> <span class="MEDIUM">No#</span> </th>
<th> <span class="MEDIUM">Description</span> </th>
</tr>
<tr>
<td> <p class="INFO">(1,2,3)</p> </td>
<td>
<p class="DESC"><b>Menu Exec/Right/Left:</b>
Navigation through the menus</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(4)</p> </td>
<td>
<p class="DESC"><b>Snapshot/Special Function Button:</b>
Press it shortly to recall the last settings, press it long to save the current pot settings.<br>In some submenus, this button offers special functions:<br>
<i>In MIDI Learn Menu:</i> set Button Mode<br>
<i>In Merger menu:</i> switch between MIDI and MIDIbox-to-COM interface<br>
<i>In SysEx Menu:</i> Send SysEx Dump</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(5)</p> </td>
<td>
<p class="DESC"><b>LC Display:</b>
for the visualization of pot values and for the configuration.</p>
</td>
</tr>                                                             
<tr>
<td> <p class="INFO">(6)</p> </td>
<td>
<p class="DESC"><b>Pots:</b>
Knobs, Pots... take your favourite name for these things. ;-)<br>Note that Faders can also be used.</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(7)</p> </td>
<td>
<p class="DESC"><b>MIDI Trigger Buttons:</b>
to trigger MIDI events like Note On/Off, Controller, Program Change... free assignable via MIDI Learn or SysEx Dump</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(8)</p> </td>
<td>
<p class="DESC"><b>MIDI-IN LED:</b>
flashes when MIDI events are received through the MIDI IN port. Optional - the second half of the 74HC00 has to be used to drive this LED.</p></td>
</tr>
<tr>
<td> <p class="INFO">(9)</p> </td>
<td>
<p class="DESC"><b>Init Value LED:</b>
is lit when the last turned pot is on the same position like the saved value. In Snap mode, this LED is lit when the value is "snapped" (see description below).</p></td>
</tr>
<tr>
<td> <p class="INFO">(a)</p> </td>
<td>
<p class="DESC"><b>MIDI-OUT LED:</b>
flashes when MIDI events are sent through the MIDI OUT port.</p></td>
</tr>
<tr>
<td> <p class="INFO">(b)</p> </td>
<td>
<p class="DESC"><b>MIDI-IN Port:</b>
For receiving MIDI events. Has to be connected with the OUT port of another MIDI device, e.g. for the MIDI Learn and Snap function.</p></td>
</tr>
<tr>
<td> <p class="INFO">(c)</p> </td>
<td>
<p class="DESC"><b>MIDI-OUT Port:</b>
For sending MIDI events. Has to be connected with the IN port of another MIDI device.</p></td>
</tr>
<tr>
<td> <p class="INFO">(d)</p> </td>
<td>
<p class="DESC"><b>Bank Switches:</b>
four switches to select one of 16 banks (binary coding).</p></td>
</tr>
<tr>
<td> <p class="INFO">(e)</p> </td>
<td>
<p class="DESC"><b>Power Supply:</b>
input for a wall adapter.</p></td>
</tr>
</table>

After switching on the box the MIDI monitor should show the controller messages like this: *bC 1P XX* (C=channel, P=pot 0-7, XX=value). The green LED should flush. If not: check the circuit, the cable, your Wintendo installation. If this doesnt help, curse Wintendo and your soundcard!\
**A Debug HowTo can be found [here](howto_debug_midi_pic16f.html).**

## The Banks concept

Sixteen Knobs are available, but this is not enough for modifing complex sounds. For instance the AWE soundcard provides over 32 soundparameters. Normaly you don't need to change it at the same time. So you can spread it on some banks and just switch between the parameters by changing the bank. MIDIbox provides sixteen full customizable banks. The bank setups can be saved and exchanged via SysEx Dumps.

## Menu Handling

The menu handling is quite simple. The menu page is selected by the Menu-Left/Right Button, and with the Menu-Exec Button the submenu can be invoked and leaved.\
Below an introduction of the different submenus:
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
<tr>
  <td><p><img src="midibox_tutor/mb_m_display.jpg" width="161" height="47" alt="Displaymenu"></p><p class="INFO">Display Submenu</p></td>
  <td>
  <p class="DESC">In this submenu five different display modes are selectable by the Menu-Left/Right buttons:</p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox_tutor/mb_d0.jpg" width="161" height="47" alt="Display Mode0"></td>
     <td><p class="INFO">The normal mode. At the left upper corner the selected bank is displayed. The N stands for "normal pot behaviour" (see below). The circles at the right upper corner are for the MIDI buttons. They will be filled on a pushed button. At the lower line, a bar for every pot is displayed.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_d1.jpg" width="161" height="47" alt="Display Mode1"></td>
     <td><p class="INFO">In Hex mode, the last two sent Pot MIDI events will be displayed.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_d2.jpg" width="161" height="47" alt="Display Mode2"></td>
     <td><p class="INFO">In Dec mode, the number of the turned pot and the sent value will be displayed.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_d3.jpg" width="161" height="47" alt="Display Mode3"></td>
     <td><p class="INFO">A mix between normal and hex mode.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_d4.jpg" width="161" height="47" alt="Display Mode4"></td>
     <td><p class="INFO">A mix between normal and dec mode.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_d5.jpg" width="161" height="47" alt="Display Mode5"></td>
     <td><p class="INFO">In MTC mode, the received MIDI Time Code will be displayed.</p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="midibox_tutor/mb_m_learn.jpg" width="161" height="47" alt="MIDI Learn"></p><p class="INFO">MIDI Learn Submenu</p></td>
  <td>
  <p class="DESC">The MIDI Learn function allows to customize the pots and buttons for your own needs. How does it work: plug a MIDI cable from the MIDI IN port of the MIDIbox to the MIDI Out port of your keyboard or PC. Enter the MIDI Learn Mode. Now, the box waits for a message from MIDI IN:</p>
  <p><img src="midibox_tutor/mb_l0.jpg" width="161" height="47" alt="MIDI Learn 0"></p>
  <p class="DESC">Send a controller to the MIDIbox (just use your Synth or MIDI-OX for this). The MIDIbox regogninzes all MIDI events and displays the last received one:</p>
  <p><img src="midibox_tutor/mb_l1.jpg" width="161" height="47" alt="MIDI Learn 1"></p>
  <p class="DESC">If you want to assign the event to a pot, just turn it "total right" and to "total left". If a button should learn the event, just push the button.</p>
  <p class="DESC">"Learn Single" means, that the controller will be learned from one Pot or Button, only. But sometimes, it is usefull to assign all pots or buttons with the same controller but for different channels. MIDIbox offers a special function for this, just select it with the menu buttons:</p>
  <p><img src="midibox_tutor/mb_l2.jpg" width="161" height="47" alt="MIDI Learn 2"></p>
  <p class="DESC">It is also possible to add the controller value automatically. This is favorable, if all pots or buttons should be quickly assigned to unique numbers:</p>
  <p><img src="midibox_tutor/mb_l3.jpg" width="161" height="47" alt="MIDI Learn 3"></p>
  <p class="DESC">A special feature is implemented for the buttons: the behaviour of every button can be specified with the Snapshot Button before a event will be assigned to it:</p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox_tutor/mb_l4.jpg" width="161" height="47" alt="MIDI Learn 4"></td>
     <td><p class="INFO">Send learned value when button pressed, send zero when button released.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_l5.jpg" width="161" height="47" alt="MIDI Learn 5"></td>
     <td><p class="INFO">Send learned value only when button pressed, don't send a zero value when button released.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_l6.jpg" width="161" height="47" alt="MIDI Learn 6"></td>
     <td><p class="INFO">Send learned value with the first keypress, send zero value with the second keypress.</p></td>
  </tr>
  </table>
  <p class="DESC">Beside of controller events, Note On/Off, Program Change, PitchBender, ... can be learned:</p>
  <p>
    <img src="midibox_tutor/mb_l7.jpg" width="161" height="47" alt="MIDI Learn 7">
    <img src="midibox_tutor/mb_l8.jpg" width="161" height="47" alt="MIDI Learn 8">
    <img src="midibox_tutor/mb_l9.jpg" width="161" height="47" alt="MIDI Learn 9">
  </p>
  </td>
</tr>
<tr>
  <td><p><img src="midibox_tutor/mb_m_sysex.jpg" width="161" height="47" alt="SysEx"></p><p class="INFO">Save and Restore of Bank Setups via SysEx Dump</p></td>
  <td>
    <p class="DESC">See the <a href="howto_tools_mbsyx.html">SysEx HowTo</a> for further informations. Note that some functions like Min/Max values for the pots can only be configured via SysEx.
    </p>
  </td>
</tr>
<tr>
  <td><p><img src="midibox_tutor/mb_m_potmode.jpg" width="161" height="47" alt="PotMode"></p><p class="INFO">Normal, Snapper and Relative Mode</p></td>
  <td>
    <p class="INFO">(Ideas to this modes were originated by <a href="mailto:frankgl@cyberway.com.sg">Frank</a> and <a href="mailto:klive@smug.adelaide.edu.au">Kieran</a>. The Descriptions are partly quoted from the Access Virus Synthesizer Manual. Copyright 2001 by <a href="http://www.access-music.de" target="_blank">Access Music GmbH</a>. See the <a href="https://web.archive.org/web/20260206081045/http://forum.ucapps.de">MIDIbox Forum (old copy from archive.org)</a> for further details)</p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox_tutor/mb_pm0.jpg" width="161" height="47" alt="PotMode 0"></td>
     <td><p class="DESC"><b>Normal Mode:</b> the parameter jumps directly and absolutely to the value determined by the current position of the knob.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_pm1.jpg" width="161" height="47" alt="PotMode 1"></td>
     <td><p class="DESC"><b>Snap Mode:</b> When you adjust a knob in Snap Mode, the original setting determines the value until the point where the movement of the knob passes beyond this position. In other words, the parameter does not jump to the value as in Normal Mode. However, keep in mind that your adjustments have no effect on the parameter until the knob "snaps" on at the position equivalent to the original parameter. In SNAP mode, an right arrow symbol appears instead of the parameter bar. It indicates in which direction the knob must be turned to exceed the current parameter value. Arrow Left implies the value is lower. The parameter bar appears when the value is "snapped".</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_pm2.jpg" width="161" height="47" alt="PotMode 2"></td>
     <td><p class="DESC"><b>Relative Mode:</b> When you adjust a knob in Relative Mode, the parameter is affected immediately but not absolutely. In other words, the parameter change from the original value to the new value now reflects precisely the amount you adjusted the given knob. ie if the knob value is +30, and when you switch over, the value is now +50, the knob continues on as if it were at the parameter-set +50 position, so when you turn the knob (even though the knob physically is at +30) the next parameter value will be +51 (even though the knob is at +31). Obvoiusly, the downside is that in an unfavorable configuration - the worst case scenario being a maximum parameter value and a knob position at the minimum value - you do not have the full control range of the knob at your disposal. To counteract this situation, you have to turn the knob in the opposite direction to adjust the physical knob position so that it is equivalent to the actual parameter value (ie. turn the knob up to maximum, which will sync it with the maximum parameter value).</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_pm3.jpg" width="161" height="47" alt="PotMode 3"></td>
     <td><p class="DESC"><b>Parallax Mode:</b> The name is cool, isn't it? ;-) A description regarding this mode can be found <a href="midibox/midibox_plus_parallax.gif">here</a></p></td>
  </tr>
  </table>
  </td>
</tr><tr>
</tr><tr>
  <td><p><img src="midibox_tutor/mb_m_merger.jpg" width="161" height="37" alt="Merger"></p><p class="INFO">MIDI Merger</p></td>
  <td>
    <p class="DESC">The MIDI merger allows you ie. to plug the MIDIbox and a keyboard to a computer w/o a second MIDI In interface. Just plug the MIDI Out of your keyboard to the MIDI In of MIDIbox and the MIDI Out of the MIDIbox to the MIDI In of your computer. But please note that for the Snapper and Relative Mode, you must connect the MIDI In of the MIDIbox with MIDI Out of your computer, otherwise this modes will not work correctly. Also, in this case, you should make sure that the MIDI merger is switched off to avoid feedback loops.</p>
    <table align="CENTER" cellspacing="2" cellpadding="3">
    <tr>   
      <td><img src="midibox_tutor/mb_merger.jpg" width="161" height="37" alt="Merger Display"></td>
      <td><p class="INFO">In this mode, you are also able to enable the MIDIbox-to-COM option with the Snapshot Button (4). Find more informations on the <a href="midibox_to_com.html">MIDIbox-to-COM Interface Page</a>!</p></td>
    </tr>
    </table>
  </td>
</tr>
</table>

## Controlling MIDI units with NRPN or SysEx controllers

Older versions of MIDIbox Plus offered the possibility to control AWE/SBLive, XG and GM synthesizer directly. The conversion of the poti values to NRPN and SysEx controllers was handled internaly. These routines allocated a lot of program memory and made it impossible to add new features (note that RAM-Extensions are not available for PICs... ;-)\
But with the MIDI Mapping function of <a href="https://www.midiox.com" target="_blank">MIDI-OX</a> everything changed. The MIDI Mapper allows to translate any controller values to any MIDI events. With the help of this powerfull tool, everyone is able to control synthesizers and soundcards which were not provided by me, and for me it opened the possibility to use the free memory for functions that are hard to find on commercial controllers. :)

## FAQ, Tips & Tricks

Please find the collected knowledge in the [MIDIbox Wiki](https://wiki.midibox.org) and at the [MIDIbox Forum (old copy from archive.org)](https://web.archive.org/web/20260206081045/http://forum.ucapps.de).

<!-- FOOTER -->
