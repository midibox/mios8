<!-- HEADER 3 MIDIbox SEQ V2 Tutorial #4 -->

# MIDIbox SEQ V2

# Tutorial #4

*This Tutorial has been written for the old [MIDIbox SEQ V2](midibox_seq_v2.html) firmware. [MIDIbox SEQ V3](midibox_seq.html) provides the same features (and much more...), but the menu pages look different!*

The fourth part of the tutorial describes the use of "Multi-Arp events", a feature which has been introduced with MBSEQ V1.4

In difference to normal arpeggiator events (see [the first tutorial session](midibox_seq_tutorial1.html)), a Multi-Arp event plays the appr. step so many times as notes are held on the external keyboard. Each key will be transposed by the specified octave value (-3..+3). Once all keys have been played, the sequencer continues with the next step of the track.

This might sound complicated, but in fact this is the way how common arpeggiators are working! Following examples demonstrate the new possibilities.
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial4_1.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td><img src="midibox_seq/tutorial4/s1_1.gif" width="194" height="38" alt="" align="left">Change to the MODE menu and select "Arpeggiator"</td></tr>
        <tr><td><img src="midibox_seq/tutorial4/s1_2.gif" width="194" height="38" alt="" align="left">Change to the MIDI event menu and ensure that a "note" event is selected which will be sent over MIDI channel #1</td></tr>
        <tr><td><img src="midibox_seq/tutorial4/s1_3.gif" width="194" height="38" alt="" align="left">Change to the LENGTH menu and set the track length to 2</td></tr>
        <tr><td>Now press the edit button, ensure that Layer A is selected, and enter following pattern - the "*" indicates a Multi-Arp event, which will be reached when the encoder is turned anti-clockwise:</td></tr>
        <tr><td><img src="midibox_seq/tutorial4/s1_4.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>Press the PLAY button and play some chords on the keyboard - than more keys are held, than longer the sequence.<br>
                Examples: if C-3 is pressed, the sequencer plays C-2 and C-3.<br>
                If C-3 and D#3 is pressed, the sequencer plays C-2, D#2, C-3 and D#3<br>
                If C-3, D#3 and G-3 is pressed, the sequencer plays C-2, D#2, G-2, C-3, D#3 and G-3</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial4_2.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td><img src="midibox_seq/tutorial4/s2_1.gif" width="194" height="38" alt="" align="left">Now change the track length to 4</td></tr>
        <tr><td>...and enter following pattern:</td></tr>
        <tr><td><img src="midibox_seq/tutorial4/s2_2.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>Step #1: plays a Multi-Arp event with all notes of the chord, transposed by -1 octave<br>
                Step #2: plays the first note of the chord, not transposed (+0)<br>
                Step #3: plays a Multi-Arp event with all notes of the chord, transposed by +1 octave<br>
                Step #4: plays the second note of the chord, not transposed (+0)<br></td></tr>
        <tr><td>the result sounds "jarrish".</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial4_3.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>The next example demonstrates the high potential of the MIDIbox SEQ arpeggiator by using multiple tracks:</td></tr>
        <tr><td><img src="midibox_seq/tutorial4/s3_1.gif" width="194" height="38" alt="" align="left">Change to the MODE menu, select the second track and choose "Arpeggiator" mode</td></tr>
        <tr><td><img src="midibox_seq/tutorial4/s3_2.gif" width="194" height="38" alt="" align="left">Change to the MIDI event menu and ensure that a "note" event is selected which will be sent over MIDI channel #1</td></tr>
        <tr><td><img src="midibox_seq/tutorial4/s3_3.gif" width="194" height="38" alt="" align="left">Set the track length to 6</td></tr>
        <tr><td>...and enter following pattern:</td></tr>
        <tr><td><img src="midibox_seq/tutorial4/s3_4.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>Select an organ sound with delay Fx on your synthesizer, and play some chords. As you can hear in the MP3, the arpeggio is really "organic"! Depending on the number of notes which are played, and the order of changes, the resulting sequence is sometimes inpredictable, but still "rhythmic" and "melodic". Remind that 14 additional tracks are still unusued here! :-)</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial4_4.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>Also the techno/trance arpeggios well known from the late 90s can be realized very easily.</td></tr>
        <tr><td><img src="midibox_seq/tutorial4/s4_1.gif" width="194" height="38" alt="" align="left">Mute (or disable) the second track, change back to the first track and set the track length to 3</td></tr>
        <tr><td>Enter following pattern:</td></tr>
        <tr><td><img src="midibox_seq/tutorial4/s4_2.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>Select an unisono saw sound with <b>much</b> chorus and <b>much</b> delay Fx on your synthesizer, add also some drums and play only one note each time. In the second half of the MP3 you will hear the difference of a 100% gate length compared to ca. 50% gate length at the beginning.<br>
                (Sidenote: the simple bass line is played by a second MBSEQ track in transpose mode, drums are played by a groovebox)</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial4_5.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>At the end a variation of the example above which combines the classical MIDIDbox SEQ arpeggiator events with the new Multi-Arp events.</td></tr>
        <tr><td><img src="midibox_seq/tutorial4/s5_1.gif" width="194" height="38" alt="" align="left">Change the track length to 4</td></tr>
        <tr><td>and enter following pattern:</td></tr>
        <tr><td><img src="midibox_seq/tutorial4/s5_2.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>Play some chords and have fun! :-)</td></tr>
      </table>
    </span></td>
  </tr>
</table>

<!-- FOOTER -->
