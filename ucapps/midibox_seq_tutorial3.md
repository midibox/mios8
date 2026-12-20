<!-- HEADER 3 MIDIbox SEQ V2 Tutorial #3 -->

# MIDIbox SEQ V2

# Tutorial #3

*This Tutorial has been written for the old [MIDIbox SEQ V2](midibox_seq_v2.html) firmware. [MIDIbox SEQ V3](midibox_seq.html) provides the same features (and much more...), but the menu pages look different!*

In the third lesson you will learn how to use the drum mode, how to play triplet notes, and how to create a simple song sequence.

First some words to the drum mode: in this mode the three layers don't control Note/Velocity/Gatelength separately, but three independent lines with a fixed note and with a fixed gatelength. Only two velocity values are available (normal and accent). The MIDI event type and MIDI channel are taken for all three lines of the track. Also the settings like Direction/Length/Groove/etc. are taken for all three lines at once.

The 16 rotary encoders have a different purpose in drum mode:
- Encoder #9: changes the note (e.g. the drum instrument)
- Encoder #10: changes the gatelength. The setting of Layer A will also be taken for Layer B and C!
- Encoder #11: normal velocity value
- Encoder #12: accent velocity value
- Encoder #1-4: enables/disables the steps in a "strange manner" - Each encoder "unmutes" 4 steps (binary counted). This is not a bug, but a feature! The steps can also be enabled in a more comfortable way with the 16 GP buttons.
- Encoder #5-8: controls the accents (see above)

Steps can be enabled and accented with the 16 general purpose buttons. The accents are settable when the FAST button is activated.

Note: if the 16 step encoders are not stuffed, the parameters can be modified by pressing the appr. general purpose button two times. Thereafter the value can be changed with the datawheel (hint: this means that a nice MBSEQ based drum computer can be built without the 16 encoders)

Note also: at the first time the drum mode is activated, you will possibly be surprised by random mutes, accents, note/gatelength/velocity values. The reason is, that in drum mode the layer storage of a pattern is used for different informations, which don't match with the purpose of a normal setup. You can either adjust all settings by hand, or load the patterns/drums_init.syx pattern into the MIDIbox. This file is part of the MIDIbox SEQ package. Store this setup into the BankStick and use it as a template each time you want to have some drum fun.

Ok, lets start with the tutorial - MIDI Channel assignments (you propably have to change it for your equipment):
- **Channel #10:** GM Drums ("Analog Kit")

<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial3_1.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td><img src="midibox_seq/tutorial3/s1_1.gif" width="194" height="38" alt="" align="left">Change to the MODE menu and select "Drums"</td></tr>
        <tr><td><img src="midibox_seq/tutorial3/s1_2.gif" width="194" height="38" alt="" align="left">Change to the MIDI event menu and ensure that a "note" event is selected which will be sent over MIDI channel #10</td></tr>
        <tr><td>Now press the edit button, ensure that Layer A (the first drum line) is selected and enter following pattern:<br>
        </td></tr><tr><td><img src="midibox_seq/tutorial3/s1_3.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>You can adjust the note/gatelength/velocity values with encoder #9-#12</td></tr>
        <tr><td>Press the FAST button in order to set the accents:</td></tr>
        <tr><td><img src="midibox_seq/tutorial3/s1_4.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>Change to Layer B (the second drum line) and enter following pattern:</td></tr>
        <tr><td><img src="midibox_seq/tutorial3/s1_5.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>Press play (not on tape) to get an impression about the nice bass/snare drum rhythm that you just have created with a single track.</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial3_2.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>You are missing the HiHats? Here they are! Configure Track #2 for Drum Mode, MIDI Channel #10, and enter following patterns into Layer A and B:</td></tr>
        <tr><td><img src="midibox_seq/tutorial3/s2_1.gif" width="481" height="19" alt=""></td></tr>
        <tr><td><img src="midibox_seq/tutorial3/s2_2.gif" width="481" height="19" alt=""></td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial3_3.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>The third track is used for a shaker:</td></tr>
        <tr><td><img src="midibox_seq/tutorial3/s3_1.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>Note that some drum layers are not used in these examples - they are free for your own additions!</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial3_4.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td><img src="midibox_seq/tutorial3/s4_1.gif" width="194" height="38" alt="" align="left">The fourth track is used for a special HiHat effect - you will see this later - just configure this track like a common sequencer track (normal mode)</td></tr>
        <tr><td>Enter following pattern:</td></tr>
        <tr><td><img src="midibox_seq/tutorial3/s4_2.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>And press play (or download the MP3 example)</td></tr>
        <tr><td><img src="midibox_seq/tutorial3/s4_3.gif" width="194" height="38" alt="" align="left">This is our first drum pattern, it's time to store it in slot B1.</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial3_5.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>Change the pattern like shown below:</td></tr>
        <tr><td><img src="midibox_seq/tutorial3/s5_1.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>And change the gatelengths (Layer C) like shown below:</td></tr>
        <tr><td><img src="midibox_seq/tutorial3/s5_2.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>The number combinations (2x12 and 3x16) are displayed once the gatelength has exceeded the normal range (turn the encoder clockwise until the numbers are visible).</td></tr>
        <tr><td>The first number means, how often the event will be played (2, resp. 3 times), the second number specifies the number of clock ticks between the events (12, resp. 16).</td></tr>
        <tr><td><img src="midibox_seq/tutorial3/gatelength_2x12.gif" width="200" height="109" alt="" align="left">One step consists of 24 clock ticks. With the 2x12 setting the note will be played at the beginning and in the middle of the step. </td></tr>
        <tr><td><img src="midibox_seq/tutorial3/gatelength_3x16.gif" width="200" height="109" alt="" align="left">With 3x16, the note will be played three times with a distance of 16 clock steps - at 0, 16 and 32. A delay of 32 crosses the step range of 24, so that the last note slips into the range of the second step. Thats the reason for the "!!!!" marker after 3x16. It means: you have to activate (unmute) this step so that the last note will be played.</td></tr>
        <tr><td>So, enable the step which is marked with the "!!!!" - the marker will change to ">>>>", everything is ok now.</td></tr>
        <tr><td><img src="midibox_seq/tutorial3/s5_3.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>The number of combined notes is selectable from 2-4, and the delay is free adjustable from 1-31 (!) - very "asynchronous" sequences can be created with odd numbers, e.g. 2x25 or 4x29</td></tr>
        <tr><td>Sidenote: ">>>>" means also that you are able to change the Note/Velocity value of this step - keep this in mind when doing some more advanced experiments. This possibility is especially useful for expressive snare flams.</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial3_6.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td><img src="midibox_seq/tutorial3/s6_1.gif" width="194" height="38" alt="" align="left">Save the new pattern in slot B2.</td></tr>
        <tr><td>The MP3 example has some additional variations in the snare and HiHat line - you can do the same if you want.</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial3_7.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>Now we will create a small "song" in order to loop the B1 and B2 pattern.</td></tr>
        <tr><td><img src="midibox_seq/tutorial3/s7_1.gif" width="194" height="38" alt="" align="left">Press the SONG button, select song 1</td></tr>
        <tr><td><img src="midibox_seq/tutorial3/s7_2.gif" width="194" height="38" alt="" align="left">Position 1: select x1 (loop only once)</td></tr>
        <tr><td><img src="midibox_seq/tutorial3/s7_3.gif" width="194" height="38" alt="" align="left">Assign pattern B1 to this part of the song</td></tr>
        <tr><td><img src="midibox_seq/tutorial3/s7_4.gif" width="194" height="38" alt="" align="left">Position 2: select x1 (loop only once) and assign pattern B2 to this part of the song</td></tr>
        <tr><td><img src="midibox_seq/tutorial3/s7_5.gif" width="194" height="38" alt="" align="left">Position 3: select ->1 (go to song position 1)</td></tr>
      </table>
    </span></td>
  </tr>
</table>

Here you can download the MIDIbox SEQ patterns: [B1 Drumloop](midibox_seq/tutorial3/mbseq_tutorial3_B1.syx), [B2 Drumloop](midibox_seq/tutorial3/mbseq_tutorial3_B2.syx)

Note that the SEQ patches are loaded to A1 by default in order to prevent that you overwrite your own creations. Just copy the pattern to free BankStick location (e.g. B1 and B2) before using them. You can also change the pattern number directly by modifying the 8th byte in the SysEx file.

<!-- FOOTER -->
