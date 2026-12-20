<!-- HEADER 3 MIDIbox SEQ V4 User Manual --- Tutorial #4: Berlin School -->

**[\[ Main Page \]](midibox_seq_manual.html)
[\[ Tutorials \]](midibox_seq_manual_tut.html)
[\[ Previous Tutorial \]](midibox_seq_manual_tut3.html)
[\[ Next Tutorial \]](midibox_seq_manual_tut5.html)**

# MIDIbox SEQ V4

# User Manual --- Tutorial #4

### Berlin School

In following tutorial we will create some typical <a href="http://en.wikipedia.org/wiki/Berlin_School_of_electronic_music" target="_blank">Berlin School</a>-like sequences with techniques, which came up in the 1970s by using multiple analog sequencers. Today we only need a single sequencer to generate such tunes: MIDIbox SEQ! :-)
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr><td colspan="2">Let's start with the transpose track in G4T4 (of course, you could also control the transposer from an external keyboard, but we want to keep the sequence fully automated): enter 8 times D-3, G-3, F-3 and D-3:
<center><img class="lcd" src="midibox_seq/cs4/tut4_1a.gif" width="962" height="38" alt="Edit Screen"></center><br>
<center><img class="lcd" src="midibox_seq/cs4/tut4_1b.gif" width="962" height="38" alt="Edit Screen"></center><br>
Additional configurations:
<ul class="CL">
  <li><b>Event:</b> Note track, send to the Bus1 port (loopback)
  </li><li><b>Divider:</b> set to 256 (whole notes). You could also push GP9 for the quick selection of this divider value.
  </li><li><b>Length:</b> 32 steps (available as quick selection at the right side as well)
</li></ul>
Thereafter go to the Fx-&gt;Scale menu, select the Harmonic Minor scale, and select Keyb(oard) as root note, which means that this note will be set to the same one which is played into the transposer:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut4_1c.gif" width="962" height="38" alt="Edit Screen"></center><br>
This means in other words: in conjunction with the transposer track G4T4, we will play D Minor for 8 measures, thereafter G Minor, F Minor and finally D Minor again.
  </td></tr>                                                             
  <tr><td colspan="2">
Change to G1T1, and enter following notes:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut4_2.gif" width="962" height="38" alt="Edit Screen"></center><br>
Additional configurations:
<ul class="CL">
  <li><b>Mode:</b> select Transpose and enable Force-to-Scale
  </li><li><b>Fx-&gt;Echo</b> 7 Repeats, 8d Delay
</li></ul>
You could play a plucked synth with this track. The synth should vary the cut-off frequency with the velocity value. Add a lot of reverb, and maybe also an additional audio delay.<br>
Example:<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut4_1.mp3"#ffffff**<br><span class="NORM">
So: with only two notes, and the MIDI delay we create a sequence which plays 16 notes over 4 bars. If you like to experiment a bit more with this configuration, enter additional notes at various positions.
  </span></td></tr>
  <tr><td colspan="2">
Change to G1T2, and enter following notes:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut4_3a.gif" width="962" height="38" alt="Edit Screen"></center><br>
Additional configurations:
<ul class="CL">
  <li><b>Mode:</b> select Transpose and enable Force-to-Scale
  </li><li><b>Divider:</b> 32 (8th nodes)
  </li><li><b>Length:</b> 4 steps (only)
</li></ul>
And now you will learn a new trick to "stretch" such a sequence: change to the Direction page, and set the "Repeat" value to 1, and the Interval (Itv.) to 7:
<center><img class="lcd" src="midibox_seq/cs4/tut4_3b.gif" width="962" height="38" alt="Edit Screen"></center><br>
With this configuration, after 7 steps the last step will be repeated. Accordingly we add a note each 2 iterations of this 4-step sequence: each measure will start with a different note!<br>
Before we listen to the audio example, I will tell you another trick to make this sequence even more interesting:<br>
Enter the Groove page, select a Custom groove, and set it to 6 steps:
<center><img class="lcd" src="midibox_seq/cs4/tut4_3c.gif" width="962" height="38" alt="Edit Screen"></center><br>
Enter following velocity values for this 6 steps:
<ul class="CL">
  <li><b>Step 1:</b> Vel 0
  </li><li><b>Step 2:</b> Vel -32
  </li><li><b>Step 3:</b> Vel -50
  </li><li><b>Step 4:</b> Vel -32
  </li><li><b>Step 5:</b> Vel 0
  </li><li><b>Step 6:</b> Vel -32
</li></ul>
So: now we have a sequence which changes it's starting note with each measure, and concurrently apply a velocity scheme which repeats each 6 steps. This is the result:<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut4_2.mp3"#ffffff**<br><span class="NORM">
Hard to imagine, that we actually only entered 4 notes, no? :-)<br>
The step repeat function in conjunction with a groove pattern is a great field for experiments. E.g. if you try different notes, but also track lengths, you will get very different variants on each change.
  </span></td></tr>                                                             
  <tr><td colspan="2">
In G1T3 we create a sequence, where another typical "vintage technique" is used: skipped steps.<br>
Enter following note values:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut4_4a.gif" width="962" height="38" alt="Edit Screen"></center><br>
Additional configurations:
<ul class="CL">
  <li><b>Mode:</b> select Transpose and enable Force-to-Scale
</li></ul>
Change back to the EDIT page, and press the Trigger Layer C button. It will display a menu page for all 8 trigger layers. Select Trigger Layer E (Skip).<br>
With the GP buttons, enable the skip function for step 4, 6, 8, 12 and 14 (note: an uneven number of disabled steps).<br>
So, we reduced the sequence to 11 steps - and this is the result:<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut4_3.mp3"#ffffff**<br><span class="NORM">
While the sequence is playing, you could enable/disable Skip also for some other steps to vary it even more.
  </span></td></tr>                                                             
  <tr><td colspan="2">
With G1T4 we want to play a bass sound with a lot of reverb and maybe also a phaser (as usual for ambient...). Enter following note values:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut4_5a.gif" width="962" height="38" alt="Edit Screen"></center><br>
Additional configurations:
<ul class="CL">
  <li><b>Mode:</b> select Transpose and enable Force-to-Scale
  </li><li><b>Divider:</b> set to 32 (8th notes). You could also push GP12 for the quick selection of this divider value.
</li></ul>
The result:<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut4_4.mp3"#ffffff**<br><span class="NORM">
  </span></td></tr>                                                             
  <tr><td colspan="2">
Let's play a pad chord with G2T1:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut4_6a.gif" width="962" height="38" alt="Edit Screen"></center><br>
<ul class="CL">
  <li><b>Mode:</b> select Transpose and enable Force-to-Scale and Sustain (!)
  </li><li><b>Divider:</b> set to 64 (4th notes). You could also push GP11 for the quick selection of this divider value.
</li></ul>
Since the track length is still 16, the reduced resolution means that the chord will be played over 4 measures:<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut4_5.mp3"#ffffff**<br><span class="NORM">
  </span></td></tr>                                                             
  <tr><td colspan="2">
Ok, and last but not least some drums.<br>
I'm too lazy to describe you all the details how I created this pattern, therefore just upload this <a href="midibox_seq/TUTOR4_D.zip" target="_blank">TUTOR4_D.V4T</a> file into the PRESETS folder of the SD Card (you could use the <a href="mios_studio.html">MIOS Studio based filebrowser</a> for this purpose).<br>
Thereafter import the preset into G2T3 with the MENU-&gt;EVENT-&gt;PRESETS function.<br>
An audio sample of the drum track:<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut4_6.mp3"#ffffff**<br><span class="NORM">
  </span></td></tr>
  <tr><td colspan="2">
Finally the complete sequence where all tracks are played together with some (sample loop based) drums:<br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut4.mp3"#ffffff**<br><span class="NORM">
I recommend you to change some track notes and configurations while the sequence is playing, mute tracks, add more tracks - a typical Berlin School song must take at least 20 minutes! ;-)
  </span></td></tr>                                                             
  <tr><td colspan="2">
Addendum: you could also play another synth line live, but unfortunately I can only give you a poor example for this, because I'm a lousy keyboard player (that's the reason why I created MIDIbox SEQ! ;-).<br>
In order to ensure, that I don't play wrong notes which are out of scale during this recording, I played the synth via the Live function with Force-to-Scale enabled. This function can be activated with UTILITY-&gt;LIVE. Activate Force-to-Scale with the FTS option, select Bus2 (and not Bus1, because it's used by the transposer), adjust the MIDI IN port, and set the Bus mode to "Play" instead of T&amp;A:<br>
<center><img class="lcd" src="midibox_seq/cs4/tut4_8a.gif" width="962" height="38" alt="Edit Screen"></center><br>
**MP3**"http://www.ucapps.de/mp3/midibox_seq/mbseqv4_tut4_with_keys.mp3"#ffffff**<br><span class="NORM">
Sorry again for the bad performance!<br>
And yes, I'm a big fan of <a href="http://www.klaus-schulze.com" target="_blank">Klaus Schulze</a>! :-)
  </span></td></tr>                                                             
</table>

**[\[ Main Page \]](midibox_seq_manual.html)
[\[ Tutorials \]](midibox_seq_manual_tut.html)
[\[ Previous Tutorial \]](midibox_seq_manual_tut3.html)
[\[ Next Tutorial \]](midibox_seq_manual_tut5.html)**

<!-- FOOTER -->
