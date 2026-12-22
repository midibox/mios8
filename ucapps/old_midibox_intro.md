<!-- HEADER 3 MIDIbox Tutorial (expired) -->

---

[--> Enough from the old stuff, go back to the MIDIbox page](midibox.html)

<img src="images/d.gif" width="50">Deutsche Version [hier](old_midibox_intro_de.html)

---

# MIDIbox Tutorial

MIDIbox is built, the power supply is switched on, the MIDI cable is connected - and now? This lesson shows you, how to operate with the Box.

For a first test you should get a MIDI monitor with MIDI Thru function for the PC to look for the incoming MIDI signals. Most MIDI monitors provide the possibility to forward MIDI data to another MIDI device like your soundcard or software synthesizer. I recommend the <a href="http://www.midiox.com" target="_blank">MIDI-OX</a> tool from Jamie O'Connell and Jerry Jorgenrud which is really great!

Lets go, take a look to the sketch:
<div><img src="midibox/intro_pic.gif"></div>

<table align="CENTER" border cellspacing="2" cellpadding="3">
<tr>
<td> <p class="INFO">(1)</p> </td>
<td>
<p class="DESC"><b>MIDI Message Indicator:</b>
flashes when MIDI messages are sent through the MIDI out port.</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(2)</p> </td>
<td>
<p class="DESC"><b>Init Value Indicator:</b>
flashes when the actual value of the current knob is the initial value (Volume: $7f, Panorama: $40, Modulation: $00)</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(3)</p> </td>
<td>
<p class="DESC"><b>MIDI-Channel:</b>
four switches to select the MIDI channel (binary coding).
On MIDIBox Plus to select the superlayer.</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(4)</p> </td>
<td>
<p class="DESC"><b>Knobs/Fader:</b>
Knobs, Faders, Pots... take your favourite name for these things. ;-)</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(5)</p> </td>
<td>
<p class="DESC"><b>Layer-Keys:</b>
selection of Layer 1-6 (ref. to tables below).</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(6)</p> </td>
<td>
<p class="DESC"><b>Memo-Key:</b>
save current values of the knobs.</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(7)</p> </td>
<td>
<p class="DESC"><b>Reset-Key:</b>
reset current values of the knobs.</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(8)</p> </td>
<td>
<p class="DESC"><b>LC-Display:</b>
(nur MIDIbox Plus) Anzeige der Layer und der aktuellen Poti-Werte.</p>
</td>
</tr>                                                             
</table>

After switching on the box the MIDI monitor should show the controller messages like this: *bC 1P XX* (C=channel, P=pot 0-7, XX=value). The green LED should flush. If not: check the circuit, the cable, your Wintendo installation. If this doesnt help, curse Wintendo and your soundcard!

## The Layer concept

Sixteen Knobs are available, but this is not enough for modifing complex sounds. For instance the AWE soundcard provides over 32 soundparameters. Normaly you dont need to change it at the same time. So I distribute it on some layers. You can switch the parameters by changing the layer. MIDIbox provides six layers, two for software synthesizers, four for the AWE/SBLive. With MIDIbox plus there are also sixteen Superlayers available, which can be selected on-the-fly. On this way, there are 96 Layers or 786 parameters available. Hey, and if your assembler skills are high enough, you can also extend the layers for your needs! :)

## MIDIbox as a mixer

With superlayer 13-16 the MIDIbox can operate as mixer. Each pot has an own
midi channel. The controllers for volume, panning, modulation, reverb, chorus and variation
can be selected with the layer buttons.

## Direct Mode and MIDI Learn

The Direct Mode opens the possibility to customize the pots and buttons. The configuration takes place with a MIDI learn function. Depending of the version you build (8 or 16 pots), the configuration can be done with:
<div>
   <table align="CENTER" border cellspacing="2" cellpadding="3">
   <tr>
   <th> <p class="INFO">Enter Mode</p> </th>
   <th> <p class="INFO">8 Pot Version, during startup</p> </th>
   <th> <p class="INFO">16 Pot Version</p> </th>
   </tr>
   <tr>
   <td> <p class="INFO"><b>Direct</b></p> </td>
   <td> <p class="INFO">...press the reset button</p> </td>
   <td> <p class="INFO">change to Super Layer 9</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>Learn</b></p> </td>
   <td> <p class="INFO">...press the memo button</p> </td>
   <td> <p class="INFO">change to Super Layer 10</p> </td>
   </tr>
   </table>
</div>

How does MIDI Learn work: plug a MIDI cable from the MIDI IN port of the MIDIbox to the MIDI OUT port of a keyboard or PC and send a note or controller event. MIDIbox will regognize the event and display it. If you want to set the controller to a pot, just turn it to "total right" and to "total left". If a button should learn the event, just press the button. After the configuration, enter the direct mode and try it out.

## Snapper and Relative Mode

(Ideas to this modes were originated by [Frank](mailto:frankgl@cyberway.com.sg) and [Kieran](mailto:klive@smug.adelaide.edu.au). The Descriptions are partly quoted from the Access Virus Synthesizer Manual. Copyright 2001 by <a href="http://www.access-music.de" target="_blank">Access Music GmbH</a>. See the [MIDIbox Forum (old copy from archive.org)](https://web.archive.org/web/20260206081045/http://forum.ucapps.de) for further details)

Snapper Mode: When you adjust a knob in Snapper Mode, the original setting determines the value until the point where the movement of the knob passes beyond this position. In other words, the parameter does not jump to the value as in Normal Mode. However, keep in mind that your adjustments have no effect on the parameter until the knob "snaps" on at the position equivalent to the original parameter. In SNAPPER mode, an > symbol appears instead of the parameter bar. It indicates in which direction the knob must be turned to exceed the current parameter value. &lt; implies the value is lower. The parameter bar appears when the value is "snapped".

Relative Mode: When you adjust a knob in Relative Mode, the parameter is affected immediately but not absolutely. In other words, the parameter change from the original value to the new value now reflects precisely the amount you adjusted the given knob. ie if the knob value is +30, and when you switch over, the value is now +50, the knob continues on as if it were at the parameter-set +50 position, so when you turn the knob (even though the knob physically is at +30) the next parameter value will be +51 (even though the knob is at +31). Obvoiusly, the downside is that in an unfavorable configuration - the worst case scenario being a maximum parameter value and a knob position at the minimum value - you do not have the full control range of the knob at your disposal. To counteract this situation, you have to turn the knob in the opposite direction to adjust the physical knob position so that it is equivalent to the actual parameter value (ie. turn the knob up to maximum, which will sync it with the maximum parameter value).

## Operating with the MIDIbox

Here are some tips'n'tricks for operating with the Box:
<dl>
   <dt> <p class="INFO"><img src="images/bullet.gif"> <b>Layer Change</b></p></dt>
   <dd>
<p class="DESC">During Layer change the last saved parameters of the layers are sent to the MIDI interface. The great advantage of this method is that this provide a "undo" function. Dont forget to push the memo button before layer change if you want to save the actual settings.</p>
   </dd>
   <dt> <p class="INFO"><img src="images/bullet.gif"> <b>Superlayer Change (only MIDIbox Plus)
   <dd>
</dd></b></p><p class="DESC">After selecting the superlayer just press a layer button to accept your choice. If you have a LCD, the layer numbers will flash during selection</p>
   <dt> <p class="INFO"><img src="images/bullet.gif"> <b>Select MIDI channel</b></p></dt>
   <dd>
<p class="DESC">With the four switches (3) you can select the MIDI channel: binary coding.
   </p></dd>
   <dt> <p class="INFO"><img src="images/bullet.gif"> <b>Save the knob settings with a MIDI sequencer</b></p></dt>
   <dd>
<p class="DESC">...its very easy: start the record function of your sequencer and push the layer buttons one to another. The sequencer receives all the controller messages and so you saved your settings.</p>
   </dd>
   <dt> <p class="INFO"><img src="images/bullet.gif"> <b>Control Cubase VST faders with the MIDIbox Plus</b></p></dt>
   <dd>
<p class="DESC">This tip comes from <a href="mailto:dave@lizardpoint.demon.co.uk">Dave Wraight</a>: to control the Cubase VST faders with MIDIbox Plus you have to switch on the VST Remote mode and to select the Roland external controller. Also you have to select MIDI Channel 16 on the Box. Now you can move the faders with controller $40-$47 and $30-$37 (Superlayer 4-1 and 5-1).
</p><p class="DESC">An anonymous poster mailed me some more informations about how to control Cubase VST:</p>
<hr>
<p class="INFO">Select Roland option in VST remote.  Set midibox plus to channel 16.</p>
<div>
   <table align="CENTER" border cellspacing="2" cellpadding="3">
   <tr>
   <th> <p class="INFO">Superlayer/Layer</p> </th>
   <th> <p class="INFO">Cubase Mixer Parameter</p> </th>
   </tr>
   <tr>
   <td> <p class="INFO"><b>01-1</b></p> </td>
   <td> <p class="INFO">Solo (channels 1 - 8)</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>02-3</b></p> </td>
   <td> <p class="INFO">Transport Controls ($13-rewind; $14-forward; $15-stop; $16-play; $17-record)</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>03-1</b></p> </td>
   <td> <p class="INFO">Solo (channels 9 - 16)</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>03-2</b></p> </td>
   <td> <p class="INFO">Mute (channels 1 - 8)</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>04-1</b></p> </td>
   <td> <p class="INFO">Volume (channels 9 - 16)</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>04-2</b></p> </td>
   <td> <p class="INFO">Pan (channels 9 - 16)</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>05-1</b></p> </td>
   <td> <p class="INFO">Volume (channels 1 - 8)</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>05-2</b></p> </td>
   <td> <p class="INFO">Pan (channels 1 - 8)</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>06-2</b></p> </td>
   <td> <p class="INFO">Mute (channels 9 - 16)</p> </td>
   </tr>
   </table>
</div>
<p class="INFO">When altering the solo or mute or transport controls, turning the knob on the
Midibox plus switches these on - off - on - off as you turn the knob in a circle.</p>
<p class="INFO">There is a problem using VST remote if you only have one midi input on your
computer and, z.b., you are merging your keyboard with your midibox plus.
The problem is that VST remote takes up a whole midi in port.  When VST
remote is switched on, the note on/note off information from your keyboard
does not function in Cubase.  Your keyboard must be plugged into another
midi in port.</p>
<p class="INFO">I only have one midi in port, but I managed to solve this problem by using
Hubi's loopback software with multiple instances of Hubi's midi cable, to
create a new virtual midi in port.  Then I used the midi filter facility in
the Hubi software to send the VST remote information to one midi in port and
the other information (note on/off etc.) to the other.  Finally I created a
batch file to start Cubase and the Hubi cables with the saved filter
information with one mouse click.  So it can be done!</p>
<hr>
   </dd>
   <dt> <p class="INFO"><img src="images/bullet.gif"> <b>"Keyboards" Soundforum Synthesizer mit der MIDIbox/Plus/16Pot ansteuern</b></p></dt>
   <dd>
<p class="DESC">The german music magazine <a href="http://www.keyboards.de" target="_blank">Keyboards</a> introduced a free <a href="https://web.archive.org/web/20130729023438/http://www.keyboards.de/soundforum.htm" target="_blank">virtual synthesizer (old copy from archive.org)</a> in their 12-2000 release, which is very nice for building sounds, at least because of the integrated oscilloscope. The sound can be controlled via MIDI, the adaption to MIDIbox is very simple because of a MIDI learn function: select a "General Purpose Layer" on MIDIbox (1, Plus, 16Pot). On the virtual synthesizer, right-click the desired knob and choose "MIDI-Learn". Now turn one of the 8 (or 16) Pots of your MIDIbox and viola - the synth has learned a new assignment :-)</p>
   </dd>
</dt></dl>

---

<address>
<p class="AUTOR" align="right">
Last update: 2000-12-12
</p>
</address>

Copyright © 1998-2001, Thorsten Klose. All rights reserved.

<!-- FOOTER -->
