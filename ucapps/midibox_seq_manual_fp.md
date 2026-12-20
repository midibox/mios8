<!-- HEADER 3 MIDIbox SEQ V4 User Manual --- Frontpanel -->

**[Back to main page...](midibox_seq_manual.html)**

# MIDIbox SEQ V4

# User Manual --- Frontpanel

<center><a href="midibox_seq/mbseq_panel_v3_with_v4_labels.gif"><img src="midibox_seq/mbseq_panel_v3_with_v4_labels_small.gif" width="575" height="160" align="center">MIDIbox SEQ V3/V4 panel</a></center>

## Buttons/LEDs of "Traditional" Frontpanel Layout

[mbseq_v3_with_v4_labels.fpd](midibox_seq/mbseq_v3_with_v4_labels.fpd) from <a href="http://www.schaeffer-apparatebau.de" target="_blank">Schaeffer Apparatebau</a>
<table class="BOX" width="575" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr>
    <td> <span class="BIG">GP #1-16</span></td>
    <td> <span class="NORM">The 16 "general purpose" buttons, LEDs and rotary encoders are assigned to various functions depending on the menu context.<br>
      <ul class="CL">
        <li><b>EDIT page:</b> the rotary encoders are used to change values of the parameter layers. By default, these layers control the note, velocity and gatelength.<br>
The GP buttons are used to active/deactivate steps in the trigger layers. The appr. LED will be lit when the function is activated. By default, the trigger layers are assigned to Gate, Accent and Roll.<br>
By pressing&amp;holding a GP button in this page, incoming MIDI events will be recorded into the step (as long as parameter layers are assigned to the appr. MIDI event type, and they are free).</li>
        <li><b>In all other menu pages:</b> the GP buttons and rotary encoders can be used to select and change the menu item which is displayed at the same location on the LCD (soft functions).<br>The usage is very intuitive and doesn't need further explanation - you will like it! :)</li>
    </ul></span></td>
  </tr>
  <tr>
    <td> <span class="BIG">(Track) 1-4</span></td>
    <td> <span class="NORM">Use these buttons to select the track(s) which should be edited.<br>The track buttons behave like "radio buttons" if only one is pressed so that you can quickly change between the tracks views. It's also possible to select multiple tracks by holding one, and pushing the additional track buttons - in this case every parameter change will be applied on all selected tracks.<br>
       Within the PATTERN and SONG page, these buttons are used to select the track group (1-4).</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">(Layer) A-C</span></td>
    <td> <span class="NORM">Use these buttons to select the layer which should be edited.<br>The layer buttons behave like "radio buttons", in distance to the track buttons multiple layers cannot be selected at once.<br>
       Since MIDIbox SEQ V4 supports up to 16 parameter layers, the "control logic" works the following way:
       <ul class="CL">
         <li>Layer A button always selects the first parameter layer
         </li><li>Layer B button always selects the second parameter layer
         </li><li>Layer C button toggles between third and fourth layer if the track has been partitioned for 4 layers<br>
             Layer C button displays the parameter layer selection page if the track has been partitioned for more than 4 layers (-> selection via GP buttons).<br>
             Pressing&amp;Holding Layer C button allows you to increment/decrement the Layer with A/B button.
       </li></ul>
       </span></td>
  </tr>
  <tr>
    <td> <span class="BIG">EDIT</span></td>
    <td> <span class="NORM">Changes to the EDIT page.<br>
This button has a second function - while it is pressed, various edit views and modes can be selected, and there are also shortcut buttons to the Record, Random and Euclid generator page.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">MUTE</span></td>
    <td> <span class="NORM">Changes to the MUTE page.<br>
This button has a second function - while it is pressed, individual parameter layers or drum instruments of the selected track can be muted/unmuted.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">PATTERN</span></td>
    <td> <span class="NORM">Changes to the PATTERN page.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">SONG</span></td>
    <td> <span class="NORM">Changes to the SONG page.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">SOLO</span></td>
    <td> <span class="NORM">If this function is active, only the selected tracks will be played. All other tracks will be muted.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">FAST</span></td>
    <td> <span class="NORM">Use this button to speed up the encoder and datawheel increments/decrements.<br>
         Note that on a parameter layer change, the FAST function will be activated or deactivated automatically depending on the value range which is edited by the rotary encoders.. This useful feature can be deactivated in the MBSEQ_HW.V4 file.<br>
         In MUTE page, the FAST button can be used to bypassed synchronized mutes &amp; unmutes.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">ALL</span></td>
    <td> <span class="NORM">If this function active, value changes will be made for all selected tracks, layers and steps. It allows you to change all selected notes, CC numbers, gatelengths, etc. at the same time.<br>
The GP LEDs will show the so called "selection pattern". This pattern can be changed with the GP buttons. Only selected steps will be modified by the ALL function.<br>
     Note that there are different use models:
     <ul class="CL">
     <li> press &amp; hold the ALL button and move the encoder of the already selected step
       (marked with &gt;...&lt;) to change all steps to the same value
     </li><li> if ALL button not pushed (but active), move the encoder of the already selected step
       (marked with &gt;...&lt;) to change all step values relatively to the original value.
     </li><li> NEW since v4.074: if the ALL button is active (regardless if pushed or not), and the encoder
       of an unselected step is moved, the editor will generate a ramp between the
       selected step and the moved encoder.<br>
       This feature has been borrowed from Sequentix Cirklon - thanks for the inspiration! :-)
     </li></ul>
     The "selected step" can either be changed with the datawheel, or it will be
     changed if the ALL function isn't active.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">F1-F4</span></td>
  <td> <span class="NORM">These are spare buttons, the function can be changed in the MBSEQ_HW.V4 file.<br>
    Following functions are assigned to the F buttons by default:<br>
    <b>F1:</b> shortcut to the UTILITY page<br>
    <b>F2:</b> selects the Step View<br>
    <b>F3:</b> selects the Trigger Layer<br>
    <b>F4:</b> selects the Track</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">MENU</span></td>
    <td> <span class="NORM">press this button together with a GP button in order to jump to a menu page directly. The page assignments are documented <a href="midibox_seq/mbseq_din_v4.pdf">here</a>.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">SELECT</span></td>
    <td> <span class="NORM">in most menu pages this button is used to select the parameter (cursor position) or special functions (e.g. in EDIT page it will toggle recording mode).<br>
                          Press MENU+SELECT to enter the BOOKMARKS page.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">EXIT</span></td>
    <td> <span class="NORM">use this button to exit the current menu page.
<br>
                          Press MENU+EXIT to enable/disable Follow mode.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">UP/DOWN or Datawheel</span></td>
    <td> <span class="NORM">used to increment/decrement the selected parameter.<br>
    In EDIT page the datawheel and these buttons can be used for different purposes: it can scroll the cursor, the step view, can change the value and it can be used to select the parameter/trigger layer.<br>
     The function can be selected by pressing EDIT + GP7/8.
</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">SCRUB</span></td>
    <td> <span class="NORM">if active, the sequencer position can be shifted with the datawheel (smoothly!). <i>Currently only the forward direction is supported!</i><br>
                          Press MENU+SCRUB to enable/disable Loop mode.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">METRONOME</span></td>
    <td> <span class="NORM">if active, a metronome click will be sent on every beat.<br>
                          Press MENU+METRONOME to send an "External Restart" request (MIDI start event) on the next measure to your MIDI devices.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">STOP</span></td>
    <td> <span class="NORM">stops the sequencer.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">PAUSE</span></td>
    <td> <span class="NORM">halts the sequencer until pause is pressed again.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">PLAY</span></td>
    <td> <span class="NORM">resets the pattern/song position and (re)starts the sequencer.<br>
         For Tap Tempo function: press&amp;hold MENU button, tap tempo with the PLAY button. If the sequencer is currently stopped, it will start automatically with the 5th tap.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">REW</span></td>
    <td> <span class="NORM">decrements the song position (in song mode only)<br>If not in song mode, this button can be used to decrement the step view</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">FWD</span></td>
    <td> <span class="NORM">increments the song position (in song mode only)<br>If not in song mode, this button can be used to increment the step view</span></td>
  </tr>
</table>

## Additional Buttons/LEDs of MIDIbox SEQ V4 Frontpanel Layout

<center><a href="midibox_seq/mbseq_panel_v4.gif"><img src="midibox_seq/mbseq_panel_v4_small.gif" width="575" height="178" align="center">Enhanced (optional) MIDIbox SEQ V4 panel</a></center>

If you are planning to create your own frontpanel, following additional buttons and LEDs are recommended, which are new for MIDIbox SEQ V4, and therefore haven't been considered in the MBSEQ V2 frontpanel layout. The buttons can be connected to any free DIN (button) and DOUT (LED) pin, and they have to be enabled in the MBSEQ_HW.V4 file.

The picture shows <a href="http://www.midibox.org/dokuwiki/doku.php?id=wilba_mb_seq" target="_blank">Wilba's Frontpanel layout</a>. A special PCB is available which replaces the DIN and DOUT modules. All buttons, encoders and LEDs are directly mounted on the PCB together with the DIN/DOUT shift registers.

The frontpanel PCB can be connected to the MBHP_CORE_STM32 resp. MBHP_CORE_LPC17 module with a simple 1:1 cable to J8/J9 of the core (see [this picture](midibox_seq/mbseq_v4_wilbas_pcb_connections.jpg)).
<table class="BOX" width="575" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr>
    <td> <span class="BIG">(Pattern) Group 1-4</span></td>
    <td> <span class="NORM">Four buttons which provide a direct access to the four track groups. In combination with the four track buttons, this allows you to change between the 16 tracks quickly.<br>
    Four LEDs which show the selected track group should be added as well.<br>
    With the MBSEQ V2/V3 frontpanel, the track group has to be selected with the F4 button.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">Trigger Layer A/B/C</span></td>
    <td> <span class="NORM">Three buttons which provide a direct access to the 3 trigger layers.<br>
    Three LEDs which show the selected trigger layer should be added as well.<br>
    With the MBSEQ V2/V3 frontpanel, the trigger layer has to be selected with the F3 button.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">Step View</span></td>
    <td> <span class="NORM">Changes the display view between step 1-16 and 17-32.<br>
    One or two LEDs show which show the selected step view can be added as well.<br>
    With the MBSEQ V2/V3 frontpanel, the step view has to be selected with the F2 button.
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG">Utility</span></td>
    <td> <span class="NORM">changes to the UTILITY page, e.g. to access the Copy/Paste/Clear function.<br>
    With the MBSEQ V2/V3 frontpanel, the UTILITY page has to be selected with the F1 button.
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG">Copy/Paste/Clear buttons</span></td>
    <td> <span class="NORM">direct access to the Copy/Paste/Clear function (no need to change to the UTILITY page).</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">COPY+PASTE</span></td>
    <td> <span class="NORM">Duplicates the steps of a track. E.g. a track of 16 steps will become a 32 steps track, the second half will be equal to the first half and can be varied after the paste operation.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">MENU+COPY</span></td>
    <td> <span class="NORM">Multi Copy function: exports all selected tracks into the /PRESETS folder on SD Card. The resulting files are named COPY[track].V4T (the [track] numbers are independent from the actual track position)</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">MENU+PASTE</span></td>
    <td> <span class="NORM">Multi Paste function: import "COPY[track].V4T" files from the /PRESETS folder into all selected tracks, starting from COPY1.V4T to (up to) COPY16.V4T<br>
Use these new functions to quickly copy&amp;paste tracks between patterns and sessions, to create temporary backups, to duplicate tracks, or whatever.<br>
Note that you can also import these COPY[track].V4T files from the MENU-&gt;Event-&gt;PRESETS menu, e.g. to exclude certain parts of the preset</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">SELECT+PASTE</span></td>
    <td> <span class="NORM">transfers the parameter layer, which was active during COPY, to the current parameter layer.<br>
     If a drum track is selected, it's doing this for the trigger layer (and not for the parameter layer).</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">SELECT+CLEAR</span></td>
    <td> <span class="NORM">clears only the current parameter layer.<br>
     If a drum track is selected, it's doing this for the trigger layer (and not for the parameter layer)</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">UP/DOWN buttons</span></td>
    <td> <span class="NORM">used to increment/decrement the selected parameter (same function as datawheel).</span></td>
  </tr>
</table>

## Even more optional Buttons/LED Functions

The [MBSEQ_HW.V4](https://github.com/midibox/mios32/blob/master/apps/sequencers/midibox_seq_v4/hwcfg/standard_v4/MBSEQ_HW.V4) file allows to assign even more Button/LED functions which have been requested by users for their own customisations:
<table class="BOX" width="575" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr>
    <td> <span class="BIG">Tap Tempo</span></td>
    <td> <span class="NORM">if you don't like the MENU+PLAY button combination (or if you want to use a foot switch)</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">Bookmarks</span></td>
    <td> <span class="NORM">if you don't like the MENU+SELECT button combination</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">Record</span></td>
    <td> <span class="NORM">to enter the live/step RECORDING page directly (alternatively press EDIT+GP11/GP12 or enter the UTILITY page and press GP button for "REC" button)</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">Loop</span></td>
    <td> <span class="NORM">to enable loop mode (alternatively can be enabled with MENU+SCRUB, or a GP button under Fx->Loop</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">Follow</span></td>
    <td> <span class="NORM">to enable follow mode (alternatively cam be enabled with MENU+EXIT<br>
  If activated, the step view in EDIT page will change automatically if the played step of the selected track is outside the page. Within the SONG page, the song pointer follows the current song position while a song is played.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">Ext.Restart</span></td>
    <td> <span class="NORM">if you don't like the MENU+METRONOME combination to send a MIDI Start event to all MIDI devices on the next measure.</span></td>
  </tr>
  <tr>
    <td> <span class="BIG">Tempo Preset</span></td>
    <td> <span class="NORM">to enter the TEMPO PRESET page (can be alternatively entered from the BPM menu)</span></td>
  </tr>
</table>

It cannot be excluded that newer button/LED functions are not documented here. The complete list is always part of the most recent [MBSEQ_HW.V4](https://github.com/midibox/mios32/blob/master/apps/sequencers/midibox_seq_v4/hwcfg/standard_v4/MBSEQ_HW.V4) file.

<!-- FOOTER -->
