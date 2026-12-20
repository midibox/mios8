<!-- HEADER 3 MIDIbox SEQ V4 User Manual --- Tutorial #3: Transpose, Force-to-Scale and Loopback -->

**[\[ Main Page \]](midibox_seq_manual.html)
[\[ Tutorials \]](midibox_seq_manual_tut.html)
[\[ Previous Tutorial \]](midibox_seq_manual_tut2.html)
[\[ Next Tutorial \]](midibox_seq_manual_tut4.html)**

# MIDIbox SEQ V4

# User Manual --- Tutorial #3

### Transpose, Force-to-Scale and Loopback

In this tutorial we discuss the simple, but very valid <a href="http://midibox.org/forums/topic/17937-how-2-play-chords/" target="_blank">question from Elektruck in the MIDIbox forum</a>: how to play chord progressions, e.g. Em-Am-C-Em. There are various ways to do this, below I describe the typical (recommended) approach.
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr><td colspan="2">
Enter some chords in 32-step track (you should already know how to configure this from the previous tutorials):<br>
<center><img class="lcd" src="midibox_seq/cs4/tut3_1a.gif" width="962" height="38" alt="Edit Screen"></center><br>
<center><img class="lcd" src="midibox_seq/cs4/tut3_1b.gif" width="962" height="38" alt="Edit Screen"></center><br>
The resulting tune, played with a Piano:<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut3_1.mp3"#ffffff**<br><span class="NORM">
  </span></td></tr>                                                             
  <tr><td colspan="2">
Enable the transpose function for this track in the MENU-&gt;MODE page:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut3_2a.gif" width="962" height="38" alt="Edit Screen"></center><br>
You would now be able to transpose the chords with an external keyboard... but in this example, we want to control this from another track, the so called "loopback track"!.<br>
I'm normaly using the last track (G4T4) for this purpose, but you are free to use any other free track if you want. In order to send notes to the transposer, one of the Bus ports has to be selected, such as Bus1. Please select this port in the MENU-&gt;EVENT page for G4T4:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut3_2b.gif" width="962" height="38" alt="Edit Screen"></center><br>
In our example, different base notes should be sent to the transposer each 8 bars. In order to keep the oversight, it makes sense to reduce the step resolution to whole notes (=4 bars, =1 measure). This can be done from the MENU-&gt;DIVIDER page: either push the GP9 button (below the "1") to select the whole note resolution, or set the clock divider to 256 with the GP2 encoder (both adjustments will lead to the same change):<br>
<center><img class="lcd" src="midibox_seq/cs4/tut3_2c.gif" width="962" height="38" alt="Edit Screen"></center><br>
The track should cycle over 8 measures, therefore we have to change the track length to 8 (8 whole notes should be played):<br>
<center><img class="lcd" src="midibox_seq/cs4/tut3_2d.gif" width="962" height="38" alt="Edit Screen"></center><br>
Finally enter the base notes:
<center><img class="lcd" src="midibox_seq/cs4/tut3_2e.gif" width="962" height="38" alt="Edit Screen"></center><br>
and listen to the result:<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut3_2.mp3"#ffffff**<br><span class="NORM">
  </span></td></tr>                                                             
  <tr><td colspan="2">
Did you notice, that the transposed chords don't match with our plan to play Em-Am-C-Em? Instead of minor chords, E and A major chords are played - these are the chords which have been specified G1T1. How to solve this? In this particular case, the best way is the usage of the Force-To-Scale function.<br>
Please enter this page with MENU-&gt;FX-&gt;Scale, and select following configuration:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut3_3a.gif" width="962" height="38" alt="Edit Screen"></center><br>
With the C Major scale only the notes C, D, E, F, G, A, and H will be played, but no other semitones (see also <a href="http://en.wikipedia.org/wiki/Major_scale" target="_blank">this Wikipedia article</a> for details). In other words: only the white keys (in the C scale) will be played. All notes of the intended chord sequence Em-Am-C-Em are in this scale, and therefore this is a perfect match.<br>
Once the Force-to-Scale function has been configured, it also has to be enabled for the track. Please do this in the MENU-&gt;MODE page:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut3_3b.gif" width="962" height="38" alt="Edit Screen"></center><br>
and then listen to the result:<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut3_3.mp3"#ffffff**<br><span class="NORM">
  </span></td></tr>                                                             
  <tr><td colspan="2">
Let's add a bass in G1T2. Please enter following notes:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut3_4a.gif" width="962" height="38" alt="Edit Screen"></center><br>
and enable Transpose + Force-to-Scale in the MENU-&gt;Mode page:
<center><img class="lcd" src="midibox_seq/cs4/tut3_4b.gif" width="962" height="38" alt="Edit Screen"></center><br>
The result:<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut3_4.mp3"#ffffff**<br><span class="NORM">
  </span></td></tr>                                                             
  <tr><td colspan="2">
Finally let's also add some drums with a typical rock pattern. The track should neither be transposed, nor forced to scale (of course...):<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut3_5.mp3"#ffffff**<br><span class="NORM">
  </span></td></tr>                                                             
  <tr><td colspan="2">
This pattern works well with Guitar instead of Piano samples:<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut3_6.mp3"#ffffff**<br><span class="NORM">
After the 8th measure the Guitar starts to play a nice glissando! This has been achieved by using the (beloved) echo function with 3 repeats and 8d delays. In addition I'm interactively changing the note increase value from +1..+12 notes. The Force-to-Scale function ensures, that the echos are still "valid" notes in the C scale! :-)
  </span></td></tr>                                                             
</table>

**[\[ Main Page \]](midibox_seq_manual.html)
[\[ Tutorials \]](midibox_seq_manual_tut.html)
[\[ Previous Tutorial \]](midibox_seq_manual_tut2.html)
[\[ Next Tutorial \]](midibox_seq_manual_tut4.html)**

<!-- FOOTER -->
