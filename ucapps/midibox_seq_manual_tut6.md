<!-- HEADER 3 MIDIbox SEQ V4 User Manual --- Tutorial #6: Arpeggiator Part 2 -->

**[\[ Main Page \]](midibox_seq_manual.html)
[\[ Tutorials \]](midibox_seq_manual_tut.html)
[\[ Previous Tutorial \]](midibox_seq_manual_tut5.html)
[\[ Next Tutorial \]](midibox_seq_manual_tut7.html)**

# MIDIbox SEQ V4

# User Manual --- Tutorial #6

### Arpeggiator Part 2

In this tutorial we will learn more about the so called "Multi-Arp events". In difference to common arpeggiator events (see the previous tutorial session), a Multi-Arp event plays the appr. step so many times as notes are held on the external keyboard. Each key will be transposed by the specified octave value (-3..+3). Once all keys have been played, the sequencer continues with the next step of the track.\
This might sound complicated, but in fact this is the way how common arpeggiators are working! Following examples demonstrate the possibilities.
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr><td colspan="2">
It's recommended to play the arpeggiator from an external keyboard. Please change to MENU-&gt;MIDI, and select the MIDI IN port to which your keyboard is connected. Please also ensure, that Mode is set to T&amp;A (and not to Live) - T&amp;A stands for Transposer and Arpeggiator:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut6_1a.gif" width="962" height="38" alt="Edit Screen"></center><br>
Select the Arpeggiator for track G1T1 in the MENU-&gt;Mode page, and enable the Hold and Sort function:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut6_1b.gif" width="962" height="38" alt="Edit Screen"></center><br>
In the MENU-&gt;Length page, select 2 steps (only):<br>
<center><img class="lcd" src="midibox_seq/cs4/tut6_1c.gif" width="962" height="38" alt="Edit Screen"></center><br>
Change to the EDIT page, and enter following values for the two steps:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut6_1d.gif" width="962" height="38" alt="Edit Screen"></center><br>
The "*" indicates a Multi-Arp event; turn the GP encoders counter-clockwise to get them (they are at the beginning of the value list).<br>
Press the PLAY button and play some chords on the keyboard - than more keys are held, than longer the sequence.<br>
Examples:
<ul class="CL">
  <li>if C-3 is pressed, the sequencer plays C-2 and C-3
  </li><li>if C-3 and D#3 are pressed, the sequencer plays C-2, D#2, C-3 and D#3
  </li><li>if C-3, D#3 and G-3 are pressed, the sequencer plays C-2, D#2, G-2, C-3, D#3 and G-3
</li></ul>
Audio Example:<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut6_1.mp3"#ffffff**<br><span class="NORM">
  </span></td></tr>                                                             
  <tr><td colspan="2">
Multi-Arp events get even more interesting when they are combined with common Arp events. Let's try this out!<br>
Change the track length to 4, and then enter following pattern:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut6_2a.gif" width="962" height="38" alt="Edit Screen"></center><br>
<ul class="CL">
<li>Step #1: plays a Multi-Arp event with all notes of the chord, transposed by -1 octave
</li><li>Step #2: plays the first note of the chord, not transposed (+0)
</li><li>Step #3: plays a Multi-Arp event with all notes of the chord, transposed by +1 octave
</li><li>Step #4: plays the second note of the chord, not transposed (+0)
</li></ul>
Audio Example (sounds a bit like music from Jean Michel Jarre...):<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut6_2.mp3"#ffffff**<br><span class="NORM">
  </span></td></tr>                                                             
  <tr><td colspan="2">
The next example demonstrates the high potential of the arpeggiator when multiple tracks are involved.<br>
Let G1T1 like it is, and change to G1T2. Enable the arpeggiator, set the length to 6, and in the MENU-&gt;Event page, select the same MIDI channel like for G1T1.<br>
Thereafter enter following pattern:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut6_3a.gif" width="962" height="38" alt="Edit Screen"></center><br>
Select a bellish sound on your synth with some delay and reverb. Play some chords:<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut6_3.mp3"#ffffff**<br><span class="NORM">
As you can hear in the audio example, the arpeggio is really "organic"! Depending on the number of notes which are played, and the order of changes, the resulting sequence is sometimes inpredictable, but still "rhythmic" and "melodic". Remind that 14 additional tracks are still unused here! ;-)
  </span></td></tr>                                                             
  <tr><td colspan="2">
Also trance arpeggios well known from the late 1990s can be created very easily.<br>
Change back to G1T1, and select a track length of 3 steps.<br>
Thereafter enter following pattern:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut6_4a.gif" width="962" height="38" alt="Edit Screen"></center><br>
Select an unisono saw sound with <b>much</b> chorus and <b>much</b> delay Fx on your synthesizer.<br>
A second track should play a simple bassline. Change to G1T2, select length 4, change the MIDI channel back to 2 in the MENU-&gt;Event page. Enter following pattern in the EDIT page:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut6_4b.gif" width="962" height="38" alt="Edit Screen"></center><br>
Finally start the sequencer, and play only single notes on your MIDI keyboard. The result:<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut6_4.mp3"#ffffff**<br><span class="NORM">
(drums are based on sample loops)<br>
Sidenote: in the second half of the MP3 you will hear the difference of a 100% gate length compared to ca. 50% gate length at the beginning.
  </span></td></tr>                                                             
  <tr><td colspan="2">
Finally a variation of the example above which combines common Arp events with Multi-Arp events.<br>
Change the track length of G1T1 to 4 steps, and then enter following pattern in the EDIT page:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut6_5a.gif" width="962" height="38" alt="Edit Screen"></center><br>
Play some chords and have fun! :-)<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut6_5.mp3"#ffffff**<br><span class="NORM">
  </span></td></tr>                                                             
</table>

**[\[ Main Page \]](midibox_seq_manual.html)
[\[ Tutorials \]](midibox_seq_manual_tut.html)
[\[ Previous Tutorial \]](midibox_seq_manual_tut5.html)
[\[ Next Tutorial \]](midibox_seq_manual_tut7.html)**

<!-- FOOTER -->
