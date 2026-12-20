<!-- HEADER 3 MIDIbox SEQ V2 Tutorial #1 -->

# MIDIbox SEQ V2

# Tutorial #1

*This Tutorial has been written for the old [MIDIbox SEQ V2](midibox_seq_v2.html) firmware. [MIDIbox SEQ V3](midibox_seq.html) provides the same features (and much more...), but the menu pages look different!*

The aim of this tutorial is to give you some hints about the usage of [MIDIbox SEQ](midibox_seq.html) and especially a kick to make it better! ;-)

In the first lesson you will learn how to create an arpeggio, how to enrich it with a simple bass and drum line, and how to combine it to a pattern set. The 4 patterns can be downloaded below, but I highly suggest to edit them based on my instructions in order to become familiar with the various functions.

My channel assignments (you propably have to change it for your equipment):
- **Channel #1:** MIDIbox SID #1 (saw sound, poly mode! portamento!)
- **Channel #2:** MIDIbox SID #2 and #3 (PWM modulated pulse, poly mode! portamento! detuned!)
- **Channel #10:** GM Drums ("Analog Kit")
- **Channel #15:** GM Bass ("Flat Bass")
- **Channel #16:** GM Bass ("Distorted Bass")

<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial1_1.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td><img src="midibox_seq/tutorial1/s1_1.gif" width="194" height="38" alt="" align="left">We begin with a simple arpeggiator sequence. Change to the "Track Mode" menu and select Arpeggiator+Hold, so that you don't have to play the chords while editing the values.</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s1_2.gif" width="194" height="38" alt="" align="left">Change to the MIDI event menu and ensure that a "note" event is selected which will be sent over MIDI channel #1</td></tr>
        <tr><td>Now press the edit button and enter following arpeggiator pattern:<br>
        </td></tr><tr><td><img src="midibox_seq/tutorial1/s1_3.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>
          <ul class="CL">
            <li>Step #1: plays the second note of the chord, transposed by +1 octave</li>
            <li>Step #3: plays the first note of the chord, transposed by +1 octave</li>
            <li>Step #5: plays the second note of the chord, not transposed (+0)</li>
            <li>Step #7: plays the first note of the chord, not transposed (+0)</li>
            <li>Step #9, 11, 13 and 15: the same like #1, 3, 5 and 7</li>
          </ul>
        </td></tr>
        <tr><td>The velocity (Layer B) can be kept untouched, the gatelength (Layer C) should be changed until it sounds nice (press the ALL button to change the length of all notes at the same time):</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s1_4.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>Play some chords (only the first and second key are used by this arpeggio). The first note is the lowest key, the second note the next upper key. In the MP3 example you hear "A#2" and D#3"</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial1_2.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td><img src="midibox_seq/tutorial1/s2_1.gif" width="194" height="38" alt="" align="left">Change to the save menu to store the current sequence to a target pattern. Let's say: B1.<br>It's always a good idea not to overwrite the first patterns A1-A8, and to use them as templates for your new creations.</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s2_2.gif" width="194" height="38" alt="" align="left">Now a trick: we want to create some kind of MIDI echo. Just copy the first track to the second track...</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s2_3.gif" width="194" height="38" alt="" align="left">...and the first track again to the third track.</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s2_4.gif" width="194" height="38" alt="" align="left">Change to the "Shift" menu...</td></tr>
        <tr><td>...shift track2 by 3 steps to the right...</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s2_5.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>...and track3 by 6 steps to the right:</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s2_6.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>Play some chords again! Nice, hm? In the MP3 example you hear "A#2" and D#3"</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.c64.org/HVSC/MUSICIANS/G/Galway_Martin/Miami_Vice.sid">SID</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>For the case that you don't already know this tune, here a hint: it's the beginning of the "Miami Vice" ingame music, composed by Martin Galway - master of the SIDs! :-)<br>You can use <a href="https://sidplay2.sourceforge.net/" target="_blank">SIDPLAY2</a> to playback the .sid file.</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial1_3.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td><img src="midibox_seq/tutorial1/s3_1.gif" width="194" height="38" alt="" align="left">Ok, now lets begin with the bassline. Change to the Pattern menu, shift the B1 pattern to the second slot (P2) and select A1 for the first slot (P1) - <i>at the moment modifications can only be made for the first slot, this will be changed in the future</i>. The slot can be selected with the track 1/2/3/4 buttons.</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s3_2.gif" width="194" height="38" alt="" align="left">Change to the event menu and select the MIDI channel where a GM bass is located.</td></tr>
        <tr><td>Change to the edit page and enter following arpeggio:</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s3_3.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>Press PLAY, now you should hear the synth line as well as the new bass line. Try some different chords! Try also the SOLO button - if active, only the selected tracks of the modified pattern will be played.</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s3_4.gif" width="194" height="38" alt="" align="left">Finally save the pattern in C1.</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial1_4.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>Now we want to add a panning effect to give the bass more room. It's always a good idea to change CC parameters before the note will be played, therefore the CC change should be made on Track1, the note should be played on Track2.</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s4_1.gif" width="194" height="38" alt="" align="left">So, just copy the first track the second track in the save menu.</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s4_2.gif" width="194" height="38" alt="" align="left">Change to the event menu and select a CC event.</td></tr>
        <tr><td>Change to the edit page, select Layer A and select CC #10 for all steps (remember: the ALL button simplifies such changes):</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s4_3.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>Select Layer B and set some random numbers. Use the FAST button for tweaking the values faster. You can optimize the effect during the sequence is playing in background - just press the SOLO button and select Track1 and 2 at once.</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s4_4.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>The CC's shouldn't be gated, therefore set the gatelength to the maximum value for all tracks (remember the ALL button...).</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s4_5.gif" width="481" height="19" alt=""></td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial1_5.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>How about a nice distorted bassline in the background?</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s5_1.gif" width="194" height="38" alt="" align="left">Change to the save menu, copy Track1 to Track3 (the CCs)</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s5_2.gif" width="194" height="38" alt="" align="left">...and Track2 to Track4 (the notes).</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s5_3.gif" width="194" height="38" alt="" align="left">Change to the event menu and select channel for the CCs of Track3...</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s5_4.gif" width="194" height="38" alt="" align="left">...and the notes of Track4.</td></tr>
        <tr><td>Track3 should control the Cut-Off parameter of the distorted bass. Select CC#74 on LayerA...</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s5_5.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>...and change the CC values on LayerB until it sounds cool.</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s5_6.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>Track4: don't change the arpeggiator notes on LayerA...</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s5_7.gif" width="481" height="19" alt=""></td></tr>
        <tr><td>...but lower the velocity on LayerB for a better rhythmic feeling:</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s5_8.gif" width="481" height="19" alt=""></td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s5_9.gif" width="194" height="38" alt="" align="left">Don't forget to save your modifications!</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial1_6.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>Try some different chords before continuing with the drums.</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial1_7.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>The drums... ok, lets start with a bass drum.</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s7_1.gif" width="194" height="38" alt="" align="left">Change to the pattern menu and select A1 again (we are using A1 as template... later you could prepare a special pattern - lets say A2 - as a template for drums).</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s7_2.gif" width="194" height="38" alt="" align="left">Change to the MIDI event menu and select channel #10, which is normaly dedicated to drums when you are using a GM device.</td></tr>
        <tr><td>C-1 (note for the bass drum) should be played on every beat (every 4th step):</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s7_3.gif" width="481" height="19" alt=""></td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial1_8.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>A handshake should be played at the second and fourth beat:</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s8_1.gif" width="194" height="38" alt="" align="left">Change to the MIDI event menu and select channel #10 for Track2</td></tr>
        <tr><td>Do this also for Track3 and 4 - just select all 4 tracks and change the channel number, the change will take effect on all tracks at the same time!</td></tr>
        <tr><td>D#1 is the note for a handshake:</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s8_2.gif" width="481" height="19" alt=""></td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial1_9.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>The HiHats: it doesn't make sense to allocate two tracks for opened and closed HiHat (since a real drummer could never play them at the same time...), so just use a single track like shown below:</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s9_1.gif" width="481" height="19" alt=""></td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial1_10.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>In order to improve the groove, it makes sense to add some additional noise to the background (Track4):</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s10_1.gif" width="481" height="19" alt=""></td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s10_2.gif" width="194" height="38" alt="" align="left">Save the new pattern in D1 (or whereether)...</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s10_3.gif" width="194" height="38" alt="" align="left">and select the new pattern in the PATTERN menu.</td></tr>
        <tr><td>Feel free to play some chords! :-)</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial1_11.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>With the last pattern we want to realize a more fat synth sound!</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s11_1.gif" width="194" height="38" alt="" align="left">Copy B1 (the synth arpeggio) to B2</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s11_2.gif" width="194" height="38" alt="" align="left">Change the MIDI channel of <b>all 3 tracks</b> to #2</td></tr>
        <tr><td><img src="midibox_seq/tutorial1/s11_3.gif" width="194" height="38" alt="" align="left">And select the new pattern in the PATTERN menu</td></tr>
        <tr><td>Two PWM modulated SIDs are placed at channel #2. They are slightly detuned! Change the panorama position of SID#2 to the full left, the position of the other to the full right for a great stereo effect.</td></tr>
      </table>
    </span></td>
  </tr>
  <tr>
    <td> <span class="BIG"><a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_tutorial1_12.mp3">MP3</a></span></td>
    <td><span class="NORM">
      <table align="LEFT" cellspacing="2" cellpadding="3">
        <tr><td>The final MP3 demonstrates the potential of the arpeggiator! In this example various chords are played, and the results are very different from the initial idea, no? :-)</td></tr>
      </table>
    </span></td>
  </tr>
</table>

Here you can download the MIDIbox SEQ patterns: [Synth1](midibox_seq/tutorial1/mbseq_tutorial1_synth1.syx), [Synth2](midibox_seq/tutorial1/mbseq_tutorial1_synth2.syx), [Bass](midibox_seq/tutorial1/mbseq_tutorial1_bass.syx), [Drums](midibox_seq/tutorial1/mbseq_tutorial1_drums.syx)

Here you can download the MIDIbox SID patches: [Patch1](midibox_seq/tutorial1/mbsid_tutorial1_patch1.syx), [Patch2](midibox_seq/tutorial1/mbsid_tutorial1_patch2.syx), [Patch3](midibox_seq/tutorial1/mbsid_tutorial1_patch3.syx)

Note that the SEQ patches are loaded to A1, the SID patches to Patch #1 by default in order to prevent that you overwrite your own creations. Just copy the patches to free BankStick locations before using them. You can also change the pattern/patch number directly by modifying the 8th byte in the SysEx file.

<!-- FOOTER -->
