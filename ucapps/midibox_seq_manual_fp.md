<!-- HEADER 3 MIDIbox SEQ V4 User Manual --- Frontpanel -->

**[Back to main page...](midibox_seq_manual.html)**

# MIDIbox SEQ V4

# User Manual --- Frontpanel

<div><a href="midibox_seq/mbseq_panel_v3_with_v4_labels.gif"><img class="full" src="midibox_seq/mbseq_panel_v3_with_v4_labels.gif" width="1912" height="531" alt="MIDIbox SEQ V3/V4 panel">MIDIbox SEQ V3/V4 panel</a></div>

## Buttons/LEDs of "Traditional" Frontpanel Layout

[mbseq_v3_with_v4_labels.fpd](midibox_seq/mbseq_v3_with_v4_labels.fpd) from <a href="http://www.schaeffer-apparatebau.de" target="_blank">Schaeffer Apparatebau</a>

<!-- TABLE buttons -->
! Button | Function
GP #1-16 | The 16 "general purpose" buttons, LEDs and rotary encoders are assigned to various functions depending on the menu context.
  > <ul class="CL">
  > <li><b>EDIT page:</b> the rotary encoders are used to change values of the parameter layers. By default, these layers control the note, velocity and gatelength.<br>The GP buttons are used to active/deactivate steps in the trigger layers. The appr. LED will be lit when the function is activated. By default, the trigger layers are assigned to Gate, Accent and Roll.<br>By pressing&amp;holding a GP button in this page, incoming MIDI events will be recorded into the step (as long as parameter layers are assigned to the appr. MIDI event type, and they are free).</li>
  > <li><b>In all other menu pages:</b> the GP buttons and rotary encoders can be used to select and change the menu item which is displayed at the same location on the LCD (soft functions).<br>The usage is very intuitive and doesn't need further explanation - you will like it! :)</li>
  > </ul>
(Track) 1-4 | Use these buttons to select the track(s) which should be edited.<br>The track buttons behave like "radio buttons" if only one is pressed so that you can quickly change between the tracks views. It's also possible to select multiple tracks by holding one, and pushing the additional track buttons - in this case every parameter change will be applied on all selected tracks.<br>Within the PATTERN and SONG page, these buttons are used to select the track group (1-4).
(Layer) A-C | Use these buttons to select the layer which should be edited.<br>The layer buttons behave like "radio buttons", in distance to the track buttons multiple layers cannot be selected at once.<br>Since MIDIbox SEQ V4 supports up to 16 parameter layers, the "control logic" works the following way:
  > <ul class="CL">
  > <li>Layer A button always selects the first parameter layer</li>
  > <li>Layer B button always selects the second parameter layer</li>
  > <li>Layer C button toggles between third and fourth layer if the track has been partitioned for 4 layers<br>Layer C button displays the parameter layer selection page if the track has been partitioned for more than 4 layers (-> selection via GP buttons).<br>Pressing&amp;Holding Layer C button allows you to increment/decrement the Layer with A/B button.</li>
  > </ul>
EDIT | Changes to the EDIT page.<br>This button has a second function - while it is pressed, various edit views and modes can be selected, and there are also shortcut buttons to the Record, Random and Euclid generator page.
MUTE | Changes to the MUTE page.<br>This button has a second function - while it is pressed, individual parameter layers or drum instruments of the selected track can be muted/unmuted.
PATTERN | Changes to the PATTERN page.
SONG | Changes to the SONG page.<br>This button has a second function - while it is pressed, the song utility page is displayed.
SOLO | If this function is active, only the selected tracks will be played. All other tracks will be muted.
FAST | Use this button to speed up the encoder and datawheel increments/decrements.<br>Note that on a parameter layer change, the FAST function will be activated or deactivated automatically depending on the value range which is edited by the rotary encoders.. This useful feature can be deactivated in the MBSEQ_HW.V4 file.<br>In MUTE page, the FAST button can be used to bypassed synchronized mutes &amp; unmutes.
ALL | If this function active, value changes will be made for all selected tracks, layers and steps. It allows you to change all selected notes, CC numbers, gatelengths, etc. at the same time.<br>The GP LEDs will show the so called "selection pattern". This pattern can be changed with the GP buttons. Only selected steps will be modified by the ALL function.<br>Note that there are different use models:
  > <ul class="CL">
  > <li>press &amp; hold the ALL button and move the encoder of the already selected step (marked with &gt;...&lt;) to change all steps to the same value</li>
  > <li>if ALL button not pushed (but active), move the encoder of the already selected step (marked with &gt;...&lt;) to change all step values relatively to the original value. Relative changes and ramps can be disabled in the Options page.</li>
  > <li>NEW since v4.074: if the ALL button is active (regardless if pushed or not), and the encoder of an unselected step is moved, the editor will generate a ramp between the selected step and the moved encoder.<br>This feature has been borrowed from Sequentix Cirklon - thanks for the inspiration! :-)</li>
  > </ul>
  > The "selected step" can either be changed with the datawheel, or it will be changed if the ALL function isn't active.
F1-F4 | These are spare buttons, the function can be changed in the MBSEQ_HW.V4 file.<br>Following functions are assigned to the F buttons by default:
  F1: shortcut to the UTILITY page
  F2: selects the Step View
  F3: selects the Trigger Layer
  F4: selects the Track
MENU | press this button together with a GP button in order to jump to a menu page directly. The page assignments are documented [here](midibox_seq/mbseq_v4_din.pdf).
SELECT | in most menu pages this button is used to select the parameter (cursor position) or special functions (e.g. in EDIT page it will toggle recording mode).<br>Press MENU+SELECT to enter the BOOKMARKS page.
EXIT | use this button to exit the current menu page.<br>Press MENU+EXIT to enable/disable Follow mode.
UP/DOWN or Datawheel | used to increment/decrement the selected parameter.<br>In EDIT page the datawheel and these buttons can be used for different purposes: it can scroll the cursor, the step view, can change the value and it can be used to select the parameter/trigger layer.<br>The function can be selected by pressing EDIT + GP9/10.
SCRUB | if active, the sequencer position can be shifted with the datawheel (smoothly!). <i>Currently only the forward direction is supported!</i><br>Press MENU+SCRUB to enable/disable Loop mode.
METRONOME | if active, a metronome click will be sent on every beat.<br>Press MENU+METRONOME to send an "External Restart" request (MIDI start event) on the next measure to your MIDI devices.
STOP | stops the sequencer.<br>Press the button again to reset the pattern/song position.
PAUSE | halts the sequencer until pause is pressed again.
PLAY | resets the pattern/song position and (re)starts the sequencer.<br>For Tap Tempo function: press&amp;hold MENU button, tap tempo with the PLAY button. If the sequencer is currently stopped, it will start automatically with the 5th tap.
REW | decrements the song position (in song mode only)<br>If not in song mode, this button can be used to decrement the step view
FWD | increments the song position (in song mode only)<br>If not in song mode, this button can be used to increment the step view
<!-- /TABLE -->

## Additional Buttons/LEDs of MIDIbox SEQ V4 Frontpanel Layout

<div><a href="midibox_seq/mbseq_panel_v4.gif"><img class="full" src="midibox_seq/mbseq_panel_v4.gif" width="1905" height="590" alt="Enhanced (optional) MIDIbox SEQ V4 panel">Enhanced (optional) MIDIbox SEQ V4 panel</a></div>

If you are planning to create your own frontpanel, following additional buttons and LEDs are recommended, which are new for MIDIbox SEQ V4, and therefore haven't been considered in the MBSEQ V2 frontpanel layout. The buttons can be connected to any free DIN (button) and DOUT (LED) pin, and they have to be enabled in the MBSEQ_HW.V4 file.

The picture shows <a href="https://www.midibox.org/dokuwiki/doku.php?id=wilba_mb_seq" target="_blank">Wilba's Frontpanel layout</a>. A special PCB is available which replaces the DIN and DOUT modules. All buttons, encoders and LEDs are directly mounted on the PCB together with the DIN/DOUT shift registers.

The frontpanel PCB can be connected to the MBHP_CORE_STM32 resp. MBHP_CORE_LPC17 module with a simple 1:1 cable to J8/J9 of the core (see [this picture](midibox_seq/mbseq_v4_wilbas_pcb_connections.jpg)).

<!-- TABLE buttons -->
! Button | Function
(Pattern) Group 1-4 | Four buttons which provide a direct access to the four track groups. In combination with the four track buttons, this allows you to change between the 16 tracks quickly.<br>Four LEDs which show the selected track group should be added as well.<br>With the MBSEQ V2/V3 frontpanel, the track group has to be selected with the F4 button.
Trigger Layer A/B/C | Three buttons which provide a direct access to the 3 trigger layers.<br>Three LEDs which show the selected trigger layer should be added as well.<br>With the MBSEQ V2/V3 frontpanel, the trigger layer has to be selected with the F3 button.
Step View | Changes the displayed step view (16 steps per view, up to 256 steps).<br>LEDs which show the selected step view can be added as well.<br>With the MBSEQ V2/V3 frontpanel, the step view has to be selected with the F2 button.
Utility | changes to the UTILITY page, e.g. to access the Copy/Paste/Clear function.<br>With the MBSEQ V2/V3 frontpanel, the UTILITY page has to be selected with the F1 button.
Copy/Paste/Clear buttons | direct access to the Copy/Paste/Clear function (no need to change to the UTILITY page).
COPY+PASTE | Duplicates the steps of a track. E.g. a track of 16 steps will become a 32 steps track, the second half will be equal to the first half and can be varied after the paste operation.
MENU+COPY | Multi Copy function: exports all selected tracks into the /PRESETS folder on SD Card. The resulting files are named COPY[track].V4T (the [track] numbers are independent from the actual track position)
MENU+PASTE | Multi Paste function: import "COPY[track].V4T" files from the /PRESETS folder into all selected tracks, starting from COPY1.V4T to (up to) COPY16.V4T<br>Use these new functions to quickly copy&amp;paste tracks between patterns and sessions, to create temporary backups, to duplicate tracks, or whatever.<br>Note that you can also import these COPY[track].V4T files from the MENU-&gt;Event-&gt;PRESETS menu, e.g. to exclude certain parts of the preset
SELECT+PASTE | transfers the parameter layer, which was active during COPY, to the current parameter layer.<br>If a drum track is selected, it's doing this for the trigger layer (and not for the parameter layer).
SELECT+CLEAR | clears only the current parameter layer.<br>If a drum track is selected, it's doing this for the trigger layer (and not for the parameter layer)
UP/DOWN buttons | used to increment/decrement the selected parameter (same function as datawheel).
<!-- /TABLE -->

## MIDIbox SEQ V4+ Frontpanel Layout by midiphy

<div><a href="https://www.midiphy.com/en/mbseq-v4-/" target="_blank"><img class="full" src="midibox_seq/mbseq_v4plus_midiphy.jpg" width="1600" height="1066" alt="MIDIbox SEQ V4+ by midiphy">MIDIbox SEQ V4+ (picture: midiphy)</a></div>

The <a href="https://www.midiphy.com/en/mbseq-v4-/" target="_blank">MIDIbox SEQ V4+</a> frontpanel designed by antilog devices and available from midiphy extends the traditional layout by an additional row of Select Mode keys and dedicated keys for the most important functions. Hardware details and where to get the kits can be found in the [Hardware Options](midibox_seq_manual_hw.html#midibox-seq-v4-by-midiphy) chapter. The frontpanel is available in a left-hand and right-hand version, the appr. MBSEQ_HW.V4 files can be found in the <a href="https://github.com/midibox/mios32/tree/master/apps/sequencers/midibox_seq_v4/hwcfg" target="_blank">hwcfg directory</a> (midiphy_lh and midiphy_rh).

The frontpanel elements:
- **Displays:** two OLED displays, each one shows 8 steps of the 16 step view (up to 256 steps). In menu pages they show the functions of the GP keys and knobs below.
- **Activity Matrix Display:** shows the session name after loading, and while playing either a MIDI velocity meter for each track, the track positions or the current BPM (selected in UTILITY->Options #27).
- **Parameter Adjustment Knobs:** 16 rotary encoders, the GP encoders of the traditional layout.
- **Steps/General Purpose (GP) Keys:** 16 keys, like the GP buttons of the traditional layout.
- **Select Mode Keys:** an additional row of 16 keys. Their function is selected with the Select Mode keys around the datawheel, e.g. direct track, parameter layer, trigger layer, drum instrument, mute or phrase selection.
- **Data Wheel:** increments/decrements values; in EDIT page it scrolls the cursor, changes the step view or the value; in menu pages it scrolls through all menu options; with SCRUB it shifts the step or note position.
- **Function Keys** below the GP keys, and the transport keys.
- **Beat LED:** flashes green on the first beat of a measure, and red on every other beat.

Following key descriptions are taken from the cheat sheets by clddstllr: <a href="https://www.midiphy.com/files/b12/SEQV4+%20Cheat%20Sheet%201.pdf" target="_blank">Overview</a> (incl. rear panel connectors) and <a href="https://www.midiphy.com/files/fea/SEQV4+%20Cheat%20Sheet%202.pdf" target="_blank">Function Keys</a>:

<!-- TABLE buttons -->
! Key | Function
# Function Keys
COPY | Copy the active Track into the buffer, optionally limited to a range defined by the Parameter knobs
PASTE | Paste the buffer into the active Track, optionally at the position defined by the Parameter knobs
CLEAR | Clear the Steps or the whole Track (configure with UTILITY->Option #11)
MOVE | Hold and reposition Steps within a Track using knob movements
SCROLL | Hold and scroll through Step Views using knob movements
FAST | Toggle knob behavior between fine and fast adjustments
ALL | Hold to make absolute changes or release to make relative changes. Adjust the parameter knob at the cursor position to affect all Steps or choose another position to interpolate the values between the chosen Step and the cursor.
SHIFT | This is a context dependent modifier key, please refer to the manual for usage. SHIFT was previously known as SELECT key.
&lt; | Decrement the cursor position or current value (see also Data Wheel)
&gt; | Increment the cursor position or current value (see also Data Wheel)
EXIT | Toggle between the "Main" menu (EXIT LED illuminated) and the last viewed page
MENU | Press and hold to jump between "Menu" pages with the General Purpose (GP) keys or Parameter knobs. Display page names on each press.
EDIT | Enter "Edit" mode and input triggers with GP keys. Also hold and press certain GP keys to choose different Views, change the "All" range, Data Wheel function, or navigate to the Recording Configuration or Generators.
PATTERN | Select one of 64 Patterns for each of the four Track Groups
SONG | Enter Song Mode. Hold and press certain GP keys to toggle between <i>Phrase</i> (blinking LED) and <i>Song</i> (solid LED) Modes, choose a Guide Track, (Save and) Take Over Patterns or use Utility Functions.
UTILITY | Enter "Utility" page and press a GP key to action an item
# Transport and Mode Keys
REW (◀◀) | Jump to the previous Step view
FWD (▶▶) | Jump to the next Step view
STOP (■) | Stop the sequencer clock
PLAY (▶) | Start the sequencer clock
PAUSE (II) | Pause or resume at the current position
SOLO | Solo the current Track and mute the others
METR. | Metronome on/off key. Configure via UTILITY->Options.
LOOP | Toggle "Loop" mode on/off (define loops in "Song" mode)
REC. | Arm the current Track for recording
LIVE | Route incoming MIDI events to the output port of the current Track
# Select Mode Keys (select the function of the Select Mode key row)
BOOKM. | Recall a "Bookmark" or store into a slot by holding down the Selection key
STEP | Select a "Step" view
TRACK | Select a Track or multiple Tracks. Track groups are indicated by four illuminated keys.
PARAM | Select the active "Parameter" layer as defined from the "Event" page
TRIGGER | Select the active "Trigger" layer as defined from the "Trigger" page
INSTR. | Select the active Instrument of a "Drum Track"
MUTE | Mute Tracks via the GP keys
PHRASE | Select and configure "Phrases"
<!-- /TABLE -->

## Even more optional Buttons/LED Functions

The [MBSEQ_HW.V4](https://github.com/midibox/mios32/blob/master/apps/sequencers/midibox_seq_v4/hwcfg/standard_v4/MBSEQ_HW.V4) file allows to assign even more Button/LED functions which have been requested by users for their own customisations:

<!-- TABLE buttons -->
! Button | Function
Tap Tempo | if you don't like the MENU+PLAY button combination (or if you want to use a foot switch)
Bookmarks | if you don't like the MENU+SELECT button combination
Record | to enable/disable the record mode
Jam Live/Jam Step | to enter the JAM page in live or step recording mode (alternatively press EDIT+GP11/GP12 or enter the UTILITY page and press the GP button for "Jam")
Live | to enable/disable the forwarding of incoming MIDI events to the port and channel of the selected track
Loop | to enable loop mode (alternatively can be enabled with MENU+SCRUB, or a GP button under Fx->Loop
Follow | to enable follow mode (alternatively cam be enabled with MENU+EXIT<br>If activated, the step view in EDIT page will change automatically if the played step of the selected track is outside the page. Within the SONG page, the song pointer follows the current song position while a song is played.
Ext.Restart | if you don't like the MENU+METRONOME combination to send a MIDI Start event to all MIDI devices on the next measure.
Tempo Preset | to enter the TEMPO PRESET page (can be alternatively entered from the BPM menu)
Foot Switch | punch in/out: recording is enabled as long as the switch is pressed. A short tap (&lt; 0.5 seconds) clears the track, together with SELECT only the layer.
Save | stores the pattern of the selected group
Save All | stores the complete session
Undo/Move/Scroll | same functions as in the UTILITY page
Page Shortcuts | to enter the Mixer, Track Mode, Groove, Length, Direction, Morph, Transpose or Fx page directly
Phrase | to enter the phrase selection
Pattern Remix | to enter the [Pattern Remix page](midibox_seq_manual_m.html#pattern-remix-page)
Layer/Instr. Select | to enter the parameter layer or drum instrument selection page
Direct Track 1-16 | 16 buttons which directly select a track
Direct Bookmark 1-16 | 16 buttons which directly recall a bookmark
Mute/Unmute | mutes or unmutes all tracks, all layers of the selected track, or all tracks and layers with a single button
Fast2 | a second FAST button with separate behaviour (by default only active as long as it is pressed)
Encoder Buttons | the push buttons of the rotary encoders can be connected as well
<!-- /TABLE -->

It cannot be excluded that newer button/LED functions are not documented here. The complete list is always part of the most recent [MBSEQ_HW.V4](https://github.com/midibox/mios32/blob/master/apps/sequencers/midibox_seq_v4/hwcfg/standard_v4/MBSEQ_HW.V4) file.

<!-- FOOTER -->
