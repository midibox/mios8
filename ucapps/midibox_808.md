<!-- HEADER 3 MIDIbox 808 -->

<table width="100%" border="0" cellpadding="0" cellspacing="0">
<tr><td width="600">
<h1>MIDIbox 808</h1>
<h1>Specification</h1>
</td><td></td></tr>
<tr><td width="600">
<a href="http://www.synthfrog.com" target="_blank"><img src="midibox_808/mb808_1.jpg" width="550"></a>
</td><td></td></tr>
<tr><td width="600">
<img src="images/1x1dot.gif" height="20" alt=""><br>
</td></tr><tr><td width="600">
<img src="images/1x1dot.gif" height="20" alt=""><br>
<h2>  Introduction </h2>
<p class="DESC">MIDIbox 808 is a variant of <a href="midibox_seq.html">MIDIbox SEQ V3</a> and is mainly intended as drum sequencer for Jeff Farr's <a href="http://www.eight-oh-eight.org" target="_blank">MB808</a> project. But it is possible to use the firmware for other "analog drums" projects as well, or as MIDI drum sequencer.</p>
<iframe width="600" height="450" src="https://www.youtube.com/embed/Z3d6U9ahh_E" frameborder="0" allowfullscreen></iframe>
<br><span class="INFO">MIDIbox 808 Introduction Video (<a href="http://www.youtube.com/watch?v=Z3d6U9ahh_E" target="_blank">YouTube</a>)</span>
<img src="images/1x1dot.gif" height="20" alt=""><br>
<p class="DESC">Differences in comparison to <a href="midibox_seq.html">MIDIbox SEQ V3</a>:
</p><ul class="CL">
  <li>Minimal (=inexpensive) control surface with 33 buttons, 35 LEDs and 1 rotary encoder. Additional control elements (e.g. 4x16 Button/Duo-LED matrix, Instrument selection encoder, BPM LED digit display, 2x16 LCD or two 2x40 LCD, etc...) are supported as well, but they are not required to experience the full potential of the firmware!</li>
  <li>Patterns are stored in a new (incompatible!) data structure, optimized for 16 drum tracks with up to 64 steps and 2 layers (gate/auxiliary)</li>
  <li>A pattern is divided into 4 sections (A/B/C/D), which can be used for variations.</li>
  <li>The auxiliary layer can be used to trigger one of following functions: skip step, Flam, random gate, random flam, Accent (for external instruments), Step Microdelay (to add manual shuffling) + placeholders for future extensions</li>
  <li>One track can be optionally used as global accent (requirement for MB808 drums). Note that this accent layer has it's own time base and step progression!!!  </li>
  <li>Simple to use chain pattern function (alternative to song mode)</li>
  <li>Live recording function allows to record all 16 instruments in one run, controlled from the GP buttons, or from an external MIDI device (drum pads or MIDI keyboard). The MIDI solution has the advantage, that the auxiliary trigger layer (e.g. accent or flam) can be controlled with the velocity of MIDI Note events.</li>
  <li>Sequencer can be perfectly synched to <a href="midibox_seq.html">MIDIbox SEQ V3</a> or similar sequencer/groove boxes/recording software, either as MIDI clock master or slave. A DIN synch output for clocking vintage gear (e.g. original TR-808, TR-909, TB-303, etc...) is provided as well. A DIN synch input is not provided!</li>
</ul>
<p class="DESC">It is possible to run the firmware on the original <a href="midibox_seq.html">MIDIbox SEQ V3</a> hardware, but not all control elements will be used. The 16 GP rotary encoders are used to select the instrument (they don't change values), the two 2x40 LCD will be enabled to show the correlating button functions, but the messages won't be so selfexplaining like known from MBSEQ (many abbreviations...) to allow easy re-use between 2x40 and 2x80 output functions.</p>
<p class="DESC">In other words: the option to install MIDIbox 808 firmware on MIDIbox SEQ V3 is provided for people who want to evaluate this alternative solution, or just want to spend some nice hours with a dedicated drum sequencer. BankSticks won't be re-formatted while switching the firmware - but because of the changed data structure, patterns will output "random data" when played with a different firmware!</p>
</td><td></td></tr>
<tr><td width="600">
<img src="images/1x1dot.gif" height="20" alt=""><br>
<h2>  Hardware Requirements </h2>
<p class="DESC">Either the <a href="http://www.eight-oh-eight.org" target="_blank">MB808 PCB</a>, or following modules:</p>
<ul class="CL">
  <li>1 x <a href="mbhp_core.html">MBHP_CORE</a>, stuffed with PIC18F4620</li>
  <li>2 x <a href="mbhp_din.html">MBHP_DINX4</a> (only 6 74HC165 shift registers used)</li>
  <li>2 x <a href="mbhp_dout.html">MBHP_DOUTX4</a> (7 74HC595 shift registers used)</li>
  <li>1 rotary encoder (for tempo, could also be used for additonal purposes in future)</li>
  <li>33 buttons</li>
  <li>35 LEDs (33 could be integrated into buttons, 2 additional LEDs to display selected layer and record mode)</li>
</ul>
</td><td></td></tr>
<tr><td width="600">
<img src="images/1x1dot.gif" height="20" alt=""><br>
<h2>  Optional Hardware </h2>
<ul class="CL">
  <li>An "Instrument selection" encoder as alternative possibility to select a single track, or all tracks together.</li>
  <li>A "swing" pot, which controls the "groove intensity" with a higher resolution (in groove layer, only 3bit = 8 values selectable). This pot is already part of MB808 PCB.</li>
  <li>Button/LED functions, that are located in the SHIFT or ALT layer, can be assigned to dedicated buttons/LEDs (e.g. Record, Pause, ALL, Solo, etc...)</li>
  <li>2x16 LCD for better overview over selected mode, edited steps, pattern, song position, etc... Some nice animations (e.g. in mute page: meters which visualize the track activity) are provided as well :)</li>
  <li>or two 2x40 LCDs to show the correlated GP button functions depending on the selected page.</li>
  <li>3 LED digits for BPM display (requires two additional 74HC595 shift registers)</li>
  <li>4x16 Button/Duo-LED matrix (<a href="mbhp/button_duoled_matrix.pdf">Pinning of Button/Duo-LED matrix</a> <i>(Note: circuit needs to be improved for high-current LEDs!)</i>)<br>
      It will be possible to edit 4 tracks at once, or a single track in 64 step view!<br>
      Matrix can either be used in addition to the 16 GP buttons/LEDs, or the upper row of the matrix replaces the GP functions.</li>
  <li>4 "group select" buttons + LEDs (only required if 4x16 Button/Duo-LED matrix used)</li>
  <li>MBHP_AOUT, MBHP_AOUT_LC or MBHP_AOUT_NG to output velocity. Please note, that each track has only two velocity values defined (accented and not accented). It isn't possible to set individual velocities for each step.</li>
</ul>
</td><td></td></tr>
<tr><td width="600">
  <img src="midibox_808/808_front_v1_0.png" width="575">
</td><td></td></tr>
<tr><td width="600">
<img src="images/1x1dot.gif" height="20" alt=""><br>
<h2>  Button Functions </h2>
<p class="DESC">When you look on the <a href="midibox_808/808_front_v0_9.gif">Frontpanel</a> again, you will notice a SHIFT and ALT button. They are used to select different button layers, labeled with red and green font. It would be possible to combine SHIFT+ALT to a new layer in future.</p>
<p class="DESC">Please note, that the frontpanel labeling is not intended "for production", but only to visualize the layers. The final frontpanel has to be discussed in the <a href="http://www.eight-oh-eight.org/phpbb2/index.php" target="_blank">MB808 forum</a>.</p>
<p class="DESC"><i><b>Menu Page Selection</b></i><br>
</p><p class="DESC">By pressing the ALT button, the GP LEDs will display the currently selected menu page. The page can be changed by pressing the appr. GP button above the green labels.</p>
</td><td></td></tr>
<tr><td colspan="2">
<img src="midibox_808/808_menu.png" width="760" height="94">
<table width="100%" border="0" cellspacing="1" cellpadding="1">
  <tr>
    <td class="TABCOLOR1"><font size="2"><strong>Page</strong></font></td>
    <td class="TABCOLOR1" colspan="16"><font size="2"><strong>Functions</strong></font></td>
  </tr>
  <tr>
    <td class="TABCOLOR2">Edit</td>
    <td class="TABCOLOR2" colspan="16">Same as EDIT button - only available as additional way to select the edit page.</td>
  </tr>
  <tr>
    <td class="TABCOLOR2">Util(ity)</td>
    <td class="TABCOLOR2">Copy Track</td>
    <td class="TABCOLOR2">Paste Track</td>
    <td class="TABCOLOR2">Clear Track</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">Copy Steps</td>
    <td class="TABCOLOR2">Paste Steps</td>
    <td class="TABCOLOR2">Clear Steps</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">Undo</td>
    <td class="TABCOLOR2">Clear Pattern</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">MuteAll</td>
    <td class="TABCOLOR2">UnMute All</td>
  </tr>
  <tr>
    <td class="TABCOLOR2">Opt(ions)</td>
    <td class="TABCOLOR2">Oneshot Pattern Chains</td>
    <td class="TABCOLOR2"><b>Follow Pattern/Song (default)</b></td>
    <td class="TABCOLOR2">Synch Section Changes to Measure</td>
    <td class="TABCOLOR2">Synch Pattern Changes to Measure</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">Send Pattern changes via MIDI CC</td>
    <td class="TABCOLOR2">Send Song changes via MIDI CC</td>
    <td class="TABCOLOR2">Send Mute changes via MIDI CC</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
  </tr>
  <tr>
    <td class="TABCOLOR2">Dir(ection)</td>
    <td class="TABCOLOR2"><b>Forward (default)</b></td>
    <td class="TABCOLOR2">Backward</td>
    <td class="TABCOLOR2">PingPong</td>
    <td class="TABCOLOR2">Pendulum</td>
    <td class="TABCOLOR2">Rand.Dir</td>
    <td class="TABCOLOR2">Rand.Step</td>
    <td class="TABCOLOR2">Rand.D+S</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
  </tr>
  <tr>
    <td class="TABCOLOR2">Timeb(ase)</td>
    <td class="TABCOLOR2">1</td>
    <td class="TABCOLOR2">1T</td>
    <td class="TABCOLOR2">2</td>
    <td class="TABCOLOR2">2T</td>
    <td class="TABCOLOR2">4</td>
    <td class="TABCOLOR2">4T</td>
    <td class="TABCOLOR2">8</td>
    <td class="TABCOLOR2">8T</td>
    <td class="TABCOLOR2"><b>16 (default)</b></td>
    <td class="TABCOLOR2">16T</td>
    <td class="TABCOLOR2">32</td>
    <td class="TABCOLOR2">32T</td>
    <td class="TABCOLOR2">64</td>
    <td class="TABCOLOR2">Odd</td>
    <td class="TABCOLOR2">Extreme Odd</td>
    <td class="TABCOLOR2">Restart Track on each Bar (Measure)</td>
  </tr>
  <tr>
    <td class="TABCOLOR2">Prog(ression)</td>
    <td class="TABCOLOR2"><b>Fwd 1 (default)</b></td>
    <td class="TABCOLOR2">Fwd 2</td>
    <td class="TABCOLOR2">Fwd 3</td>
    <td class="TABCOLOR2">Fwd 4</td>
    <td class="TABCOLOR2">Fwd 5</td>
    <td class="TABCOLOR2">Fwd 6</td>
    <td class="TABCOLOR2">Fwd 7</td>
    <td class="TABCOLOR2">Fwd 8</td>
    <td class="TABCOLOR2"><b>Back 0 (default)</b></td>
    <td class="TABCOLOR2">Back 1</td>
    <td class="TABCOLOR2">Back 2</td>
    <td class="TABCOLOR2">Back 3</td>
    <td class="TABCOLOR2">Back 4</td>
    <td class="TABCOLOR2">Back 5</td>
    <td class="TABCOLOR2">Back 6</td>
    <td class="TABCOLOR2">Back 7</td>
  </tr>
  <tr>
    <td class="TABCOLOR2">Loop</td>
    <td class="TABCOLOR2" colspan="16">Allows to set the loop points of a step.<br>
    There is a loop and end point. The loop point defines where the pattern should continue after the end point has been played (in other words: the end point defines the track length)<br>
    The GP LEDs show the steps between these points.<br>
    If you select a GP button right of the loop point, the end point will be changed.<br>
    If you select a GP button left of the loop point, or if you press the SHIFT button, the loop point will be changed.<br>
    Note that the track length can be set between 17 and 32 steps by setting the end point in section B. By doing so, section AB and CD will be combined to single section.<br>
    A track length of more than 32 steps requires an end point at section C or E. By doing so, ABCD will be combined, and there are no separately selectable sections anymore.<br>
    <b>Hint:</b> activate the "All function" (SHIFT+Edit button) to change the lengh of all tracks at once!</td>
  </tr>
  <tr>
    <td class="TABCOLOR2">Groove</td>
    <td class="TABCOLOR2">Off</td>
    <td class="TABCOLOR2"><b>Shuffle (default)</b></td>
    <td class="TABCOLOR2">Inv. Shuffle</td>
    <td class="TABCOLOR2">Shuffle 2</td>
    <td class="TABCOLOR2">Inv. Shuffle 2</td>
    <td class="TABCOLOR2">Shuffle 3</td>
    <td class="TABCOLOR2">Shuffle 4</td>
    <td class="TABCOLOR2">Shuffle 5</td>
    <td class="TABCOLOR2"><b>Intensity 0 (default)</b></td>
    <td class="TABCOLOR2">Intensity 1</td>
    <td class="TABCOLOR2">Intensity 2</td>
    <td class="TABCOLOR2">Intensity 3</td>
    <td class="TABCOLOR2">Intensity 4</td>
    <td class="TABCOLOR2">Intensity 5</td>
    <td class="TABCOLOR2">Intensity 6</td>
    <td class="TABCOLOR2">Intensity 7</td>
  </tr>
  <tr>
    <td class="TABCOLOR2">Assign</td>
    <td class="TABCOLOR2">Accent</td>
    <td class="TABCOLOR2">Skip Step</td>
    <td class="TABCOLOR2"><b>Flam 1 (default)</b></td>
    <td class="TABCOLOR2">Flam 2</td>
    <td class="TABCOLOR2">Flam 3</td>
    <td class="TABCOLOR2">Flam 4</td>
    <td class="TABCOLOR2">Random Gate</td>
    <td class="TABCOLOR2">Random Flam</td>
    <td class="TABCOLOR2">MicroDelay 1</td>
    <td class="TABCOLOR2">MicroDelay 2</td>
    <td class="TABCOLOR2">MicroDelay 3</td>
    <td class="TABCOLOR2">MicroDelay 4</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
  </tr>
  <tr>
    <td class="TABCOLOR2">SPM</td>
    <td class="TABCOLOR2">2</td>
    <td class="TABCOLOR2">4</td>
    <td class="TABCOLOR2">6</td>
    <td class="TABCOLOR2">8</td>
    <td class="TABCOLOR2">10</td>
    <td class="TABCOLOR2">12</td>
    <td class="TABCOLOR2">14</td>
    <td class="TABCOLOR2"><b>16</b></td>
    <td class="TABCOLOR2">18</td>
    <td class="TABCOLOR2">20</td>
    <td class="TABCOLOR2">22</td>
    <td class="TABCOLOR2">24</td>
    <td class="TABCOLOR2">26</td>
    <td class="TABCOLOR2">28</td>
    <td class="TABCOLOR2">30</td>
    <td class="TABCOLOR2">32</td>
  </tr>
  <tr>
    <td class="TABCOLOR2"></td>
    <td class="TABCOLOR2" colspan="16">In song/chain mode, the SPM (Steps per Measure) value defines, after how many steps the next pattern is selected.<br></td>
  </tr>
  <tr>
    <td class="TABCOLOR2">Manual</td>
    <td class="TABCOLOR2" colspan="16">If sequencer playing: position of all tracks will be set to the selected step.<br>
      Sequencer not playing: triggers the step of the selected instrument</td>
  </tr>
  <tr>
    <td class="TABCOLOR2">Rand(om)</td>
    <td class="TABCOLOR2" colspan="16">16 GP buttons used for obscure random options.<br>
    Note that it also works with multiple selected tracks.<br>
    E.g., select LT/MT/HT tracks, and randomize them - it rocks! :-)</td>
  </tr>
  <tr>
    <td class="TABCOLOR2">BPM</td>
    <td class="TABCOLOR2">Master</td>
    <td class="TABCOLOR2">Slave</td>
    <td class="TABCOLOR2"><b>Auto (default)</b></td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2"><b>Int 1:1 (default)</b></td>
    <td class="TABCOLOR2">Int 1:2</td>
    <td class="TABCOLOR2">Int 1:4</td>
    <td class="TABCOLOR2">Int 1:8</td>
    <td class="TABCOLOR2">Ext 1:1</td>
    <td class="TABCOLOR2">Ext 1:2</td>
    <td class="TABCOLOR2"><b>Ext 1:4 (default)</b></td>
    <td class="TABCOLOR2">Ext 1:8</td>
  </tr>
  <tr>
    <td class="TABCOLOR2">Vel</td>
    <td class="TABCOLOR2" colspan="16">SHIFT button not pressed: velocity unaccented steps<br>
      SHIFT button pressed: velocity of accented steps.</td>
  </tr>
  <tr>
    <td class="TABCOLOR2">MIDI</td>
    <td class="TABCOLOR2" colspan="16">SHIFT button not pressed: select a MIDI note with the 12 leftmost buttons, and the octave (1/2/3/4) with the 4 rightmost buttons.<br>
    SHIFT button pressed: assign MIDI channel</td>
  </tr>
  <tr>
    <td class="TABCOLOR2">SysEx</td>
    <td class="TABCOLOR2" colspan="16">Allows to send a SysEx dump of current pattern or whole Bank for embedding into a DAW based project. The button number correlates to the device ID of the dump.</td>
  </tr>
</table>
</td></tr>
<img src="images/1x1dot.gif" height="10" alt=""><br>
<tr><td width="600">
<p class="DESC"><i><b>Mode Selection</b></i><br>
<img src="midibox_808/808_modesel.gif" width="388" height="207">
</p><ul class="CL">
  <li><b>Mute:</b> mute/unmute tracks</li>
  <li><b>SHIFT+Mute:</b> solo (only) the selected track(s)</li>
  <li><b>Pattern:</b> enters pattern selection page: GP buttons select one of 64 patterns within the current bank<br>
   The left side of the GP buttons select the pattern section: A/B/C/D/E/F/G/H<br>
   The right side selects the actual pattern within the section, e.g. A1, A2, A3, ... A8.<br>
   The sequencer will only change to a new pattern if you press one of the right side GP buttons (so that you can change to a new section or bank without disturbing the currently played sequence).<br>
   Pressing multiple buttons allow non-destructive changes (e.g. press 1: A1 will be played. Press 2 in addition: A2 will be played. Release 2: A1 will be played again. Release 1: A1 still be played)</li>
  <li><b>SHIFT+Pattern:</b> enters bank selection page: the GP buttons select one of 16 banks. A 64k BankStick can store 2 Banks (-> 128 patterns), which are called "Upper" and "Lower" bank, and print on the display with capital or lower case letter (A1: pattern in upper bank, a1: pattern in lower bank).<br>
   A 32k BankStick can only store a single Bank (-> 64 patterns)<br>
   A Bank change won't take place immediately - you have to enter a new pattern number in the PATTERN page so the bank will be changed.</li>
  <li><b>ALT+Pattern:</b> store pattern page: The target location has to be entered the same way as descriped above: select the section (A/B/C/D/E/F/G/H) with the left GP buttons, and the target location (1/2/3/4/5/6/7/8) with the right GP buttons. The bank can be pre-selected with "SHIFT+Pattern" if desired, otherwise the current bank will be used.<br>
  After the store operation, the sequencer will switch back to the pattern selection page to ensure, that you don't accidently overwrite multiple patterns.</li>
  <li><b>Song:</b> restore pattern chain A1..H8. Up to 64 chains can be stored in a separate "Song" BankStick), same selection method as in pattern page. If no "Song" BankStick is connected, all LEDs will flash to inform you about this state (no Chain store/restore possible).<br>
  The CS configuration of this BankStick can be changed in the setup_*.asm file. By default it's CS=3</li>
  <li><b>SHIFT+Song:</b> store current pattern chain in slot A1..H8</li>
  <li><b>Edit:</b> track editing mode</li>
  <li><b>HOLD Edit:</b> direct selection of track(s) - see next chapter</li>
  <li><b>SHIFT+Edit:</b> activates/deactivates "change all" function - changes will take place on all 16 tracks when activated</li>
  <li><b>Gate:</b> selects gate layer for editing</li>
  <li><b>Aux:</b> selects auxiliary layer for editing</li>
  <li><b>Gate+Aux:</b> selects both layers for editing (button will cycle between Gate On, Gate+Aux On, Gate+Aux Off)</li>
  <li><b>SHIFT+Gate:</b> temporary forces accent on all selected tracks (+the global accent trigger)</li>
  <li><b>SHIFT+Aux:</b> temporary forces the aux trigger on all selected tracks</li>
</ul>
</td><td></td></tr>
<img src="images/1x1dot.gif" height="10" alt=""><br>
<tr><td width="600">
<p class="DESC"><i><b>Entering a pattern chain</b></i><br>
</p><p class="DESC">The pattern selection page provides a chain function, which allows you to enter a chain of pattern changes. The chain will be automatically looped until a single pattern is entered without pressing the SHIFT button, or it will be processed only once (and not loop) if the "oneshot" option is enabled in ALT-Options menu.<br>
Usage example:<br>
</p><ul class="CL">
  <li>press PATTERN button</li>
  <li>press&amp;hold SHIFT button</li>
  <li>press GP button #9, B1 will be added to the chain</li>
  <li>press GP button #9 again, a second B1 will be added to the chain</li>
  <li>press GP button #10, B2 will be added to the chain</li>
  <li>press GP button #11, B3 will be added to the chain</li>
  <li>the sequencer has already started to process the chain. It switches to the next pattern after each 16 steps (one bar)</li>
  <li>release SHIFT button</li>
  <li>note that you can always add patterns to the chain by pressing&amp;holding SHIFT again. A chain consist of up to 128 pattern changes.</li>
  <li>exit chain mode by selecting a pattern w/o pressing SHIFT button.<br>
      The chain will be automatically cleared in oneshot mode, after the last pattern has been selected.</li>
</ul>
<p class="DESC"><b>Note:</b> Up to 64 pattern chains can be stored in the "Save Song" page (SHIFT+Song), and restored in the Song page (Song button). This function requires an additional BankStick</p>
</td><td></td></tr>
<img src="images/1x1dot.gif" height="10" alt=""><br>
<tr><td width="600">
<p class="DESC"><i><b>Track selection</b></i><br>
</p><p class="DESC">Tracks can be selected the following ways:</p>
<ul class="CL">
  <li><b>Inst Encoder:</b> allows you to select a single track quickly. The track will be displayed by the GP LEDs for a short moment.<br>
  The last position of the encoder activates all tracks together. This is especially useful, when global changes should be made (e.g. selecting groove mode)</li>
  <li><b>Press&amp;Hold Edit button:</b> alternatively, one or more tracks can be selected with the GP buttons so long the edit button is pressed.<br>
     Especially the multi selection is very useful, because they allow changes on the OH/CH or LT/MT/HT track parameters at the same time (especially important when timebase or progression is modified while sequencer is running)</li>
  <li><b>Live play mode:</b> if live play mode is activated, the last "tapped" track will be automatically selected. This allows you to quickly search for the track of a certain instrument (you will hear it while tapping the GP button...)</li>
</ul>
</td><td></td></tr>
<tr><td width="600">
<p class="DESC"><i><b>A/B/C/D buttons and LEDs</b></i><br>
<img src="midibox_808/808_stepsel.gif" width="411" height="156">
</p><ul class="CL">
  <li><b>A:</b> play and edit step 1-16</li>
  <li><b>B:</b> play and edit step 17-32</li>
  <li><b>C:</b> play and edit step 33-48</li>
  <li><b>D:</b> play and edit step 49-64</li>
  <li><b>Multiselection:</b> press more than one button to combine sections to a chain. E.g., if A+C+D are pressed, the pattern will be looped between A, C and D section, until you press a single button again.</li>
</ul>
<p class="DESC">The LEDs of the step selection buttons have two functions:<br>
</p><ul class="CL">
  <li>lit solid to notify the section(s) which is/are played</li>
  <li>the LED of the currently played section flashes synchronously to the beat</li>
</ul>
<p class="DESC">By pressing SHIFT+Section button, it is possible to edit a section, while the sequencer plays another one (e.g. edit B, while section A is played).</p>
<p class="DESC">Please note: if the track length is &gt;16 steps, AB and CD section will be automatically combined. If track length is &gt;32 steps, ABCD will be combined.</p>
</td><td></td></tr>
<tr><td width="600">
<img src="images/1x1dot.gif" height="10" alt=""><br>
<p class="DESC"><i><b>Transport</b></i><br>
<img src="midibox_808/808_transport.gif" width="524" height="184">
</p><ul class="CL">
  <li><b>Live:</b> enables/disables live play mode, which allows you to trigger the drums manually with the GP buttons.</li>
  <li><b>Record (SHIFT+Live):</b>  activates live recording function. Tracks can either be recorded by tapping the GP buttons (live play mode has to be enabled in addition), or from an external MIDI device (keyboard, drum pads, ...)</li>
  <li><b>Rew:</b> Pattern mode: switch back 4 steps synchronously (nudge).<br>
         Chain mode: switch to previous pattern</li>
  <li><b>Fwd:</b> Pattern mode: switch forward 4 steps synchronously (nudge).<br>
         Chain mode: switch to next pattern</li>
  <li><b>Rotate &lt;&gt;: (SHIFT+Rew/Fwd)</b> rotates (scrolls) the selected track(s) to left/right direction between the given loop points (!) and within the selected step view (if step 1-16 or 17-32 selected: rotate between A loop points, if step 33-48 or 49-64 selected: rotate between B loop points). This function is especially useful after a random pattern has been generated.</li>
  <li><b>Stop:</b> stop sequencer</li>
  <li><b>Pause (SHIFT+Stop):</b> pauses sequencer</li>
  <li><b>Play:</b> start sequencer. Pattern/Song will be restarted if button is pressed while sequencer already playing (same behaviour as known from Logic Audio)</li>
  <li><b>Tap (SHIFT+Play):</b> "tap tempo" function: tap it at least four times to define the BPM tempo<br>
  If the sequencer is currently stopped, it will start automatically with the 5th tap</li>
</ul>
</td><td></td></tr>
<tr><td width="600">
<img src="images/1x1dot.gif" height="20" alt=""><br>
<h2>  Encoder/Pot Functions </h2>
<p class="DESC"></p><ul class="CL">
<li><b>Inst(rument) Encoder:</b> allows to select the track that should be edited. While this encoder is moved, one of 16 GP LEDs will flash for a short time to notify the selected track. The last position of the encoder activates all tracks together. This is especially useful, when global changes should be made (e.g. selecting groove mode)<br>
Note that alternatively one or more tracks can be selected with the GP buttons while EDIT button is pressed&amp;held - accordingly, this encoder is only an optional feature (I must admit, that I only find it useful to select all tracks with a single turn).</li>
<li><b>Swing Pot:</b> this pot (= absolute values) allows to change the "swing intensity" if one of the groove functions is activated.</li>
<li><b>Tempo:</b> allows to change the BPM</li>
</ul></td><td></td></tr>
<tr><td width="600">
<img src="images/1x1dot.gif" height="20" alt=""><br>
<h2>  Mapped button functions of MIDIbox SEQ V3 hardware </h2>
<ul class="CL">
  <li>Track 1/2/3/4 are mapped to the A/B/C/D buttons</li>
  <li>Layer A/B are mapped to Gate/Aux layer selection buttons</li>
  <li>Layer C is assigned to Live button</li>
  <li>F1..F4 have no function yet (could be used for copy/paste/... later)</li>
  <li>Exit and Menu button are mapped to ALT function.</li>
  <li>Select button is mapped to SHIFT function.</li>
  <li>Datawheel is mapped to tempo encoder</li>
  <li>GP encoders are used to select a track</li>
</ul>
</td><td></td></tr>
<tr><td width="600">
<img src="images/1x1dot.gif" height="20" alt=""><br>
<h2>  Current State </h2>
<p class="DESC">The firmware has reached the release candidate state. All documented functions are implemented.</p>
<p class="DESC">Planned features for future releases:</p>
<ul class="CL">
  <li> find a button combination to activate "loop mode" when a chain is playing: holds current pattern so long function activated. Especially useful if a pattern should be edited while chain is playing (the sequencer won't switch to the next pattern so long loop function is activated)</li>
  <li> more random generator options</li>
  <li> alternative view on the 4x16 LED matrix to display all 64 steps of a track</li>
</ul>
</td><td></td></tr>
<tr><td width="600">
<img src="images/1x1dot.gif" height="20" alt=""><br>
<h2>  Firmware Download </h2>
<p class="DESC">The firmware (midibox_808) is available in the <a href="mios_download.html">MIOS Download section</a>.</p>
<p class="DESC">Before uploading the new firmware, please update to <a href="mios_download.html">MIOS V1.9g</a> first if this hasn't been done yet, otherwise the Tap Tempo function and the encoders won't work.</p>
<p class="DESC">The release package contains a prepared .hex file for MIDIbox SEQ V3 hardware (-> setup_808_mbseqv3_hardware.hex) and for the MB808 hardware (-> setup_808_default.hex or setup_808_with_swingpot.hex)</p>
<p class="DESC">MB808 users: please note, that the data structure is not compatible to Moogah's MBSEQ V2 based version! The BankStick will be reformatted after the new firmware has been uploaded!! So, please remove the BankStick (or create a <a href="mios/mios_backup.txt">backup</a>. If somebody is interested, I could write a pattern converter for the new format.</p>
</td></tr>
<tr><td width="600">
<a href="http://www.synthfrog.com" target="_blank"><img src="midibox_808/mb808_2.jpg" width="550"></a>
</td><td></td></tr>
</table>

<!-- FOOTER -->
