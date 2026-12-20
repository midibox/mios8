<!-- HEADER 3 MIDIbox SEQ V3 -->

# MIDIbox SEQ V3

# 16 Track Live Step and Morph Sequencer + advanced Arpeggiator

### Created 2003-2007

<p><img src="midibox_seq/mbseq_v3_final.jpg" width="575" height="270" style="display:block;width:100%;height:auto"></p>

**NOTE:** This design is expired! In 2009 MIDIbox SEQ V4 has been developed which replaced the old version. See [this page](midibox_seq.html) for more details.

<a name="features"></a>
<dl>
  <dt><h2>  Feature list of MIDIbox SEQ V3:</h2></dt>
  <ul class="CL" type="DISC">
    <li> optimized for live playing and editing</li>
    <li> intuitive user interface with flat menu hierarchy, wide screen display (2 * 2x40 = 160 characters) and 16+1 rotary encoders with menu page dependent "soft function".</li>
    <li> up to 5 MIDI Out ports for reduced MIDI latency</li>
    <li> up to 2 MIDI In ports (e.g. for separated MIDI clock and MIDI keyboard input)</li>
    <li> every parameter can be modified in realtime w/o affecting the sequencer timings</li>
    <li> one sequencer pattern consists of 4 independent tracks</li>
    <li> four patterns can be played at the same time -> makes 16 tracks</li>
    <li> each track consists of 3 layers which can be assigned to various parameters (e.g. Note/Velcity/Gatelength, Chord/Velocity/Gatelength, 3 Notes, 1 Note + 2 CCs, 3 CCs, ...)</li>
    <li> Transpose and Arpeggiator function</li>
    <li> Force-to-Scale function with 128 predefined scales</li>
    <li> Chord Memory function</li>
    <li> Track directions: Forward/Backward/PingPong/Pendulum/Random Dir/Random Step</li>
    <li> Track direction progressive parameters (Step Forward, Jump Back, Repeat)</li>
    <li> free adjustable clock divider for each track. Supported timebases 1..64, normal and tripled</li>
    <li> available length for every track: 1-32 steps</li>
    <li> up to 4 tracks can be chained to extend the number of steps</li>
    <li> with 96ppqn resolution, 64th notes can be played</li>
    <li> loop point within track</li>
    <li> step events can be triggered multiple times (up to 4 times per step) with a delay value of 1-31 to realize drumrolls, ratterbeats, flams...</li>
    <li> 3 trigger layers for Gate/Skip/Accent/Glide/Roll/Random Gate/Random Value</li>
    <li> various Groove styles (shuffle/inverted shuffle/...), prepared for 16 styles</li>
    <li> Humanizer function (random modification of note/velocity/gatelength)</li>
    <li> Pattern Morphing, controllable in 128 steps with a Modulation Wheel</li>
    <li> Manual step triggering</li>
    <li> Step and Realtime Record function</li>
    <li> Copy/Paste/Clear function</li>
    <li> Scroll and Step Move function</li>
    <li> Random pattern generator</li>
    <li> Undo function</li>
    <li> parameters of multiple steps can be changed relatively and absolutely with a single rotary encoder</li>
    <li> parameters of multiple tracks can be changed the same time with a single rotary encoder</li>
    <li> Tracks can be muted</li>
    <li> Accent/Slide/CC sequences</li>
    <li> inbuilt MIDI mixer/controller with 128 free definable mixer maps</li>
    <li> inbuilt MIDI router</li>
    <li> virtual "Loopback port" for Master/Slave tracks</li>
    <li> split function for Transposer/Arpeggiator</li>
    <li> 8 optional CV outputs and gates for analog gear</li>
    <li> CV outputs can also be accessed from MIDI In (-> replaces a CV interface)</li>
    <li> 48 optional 1 mS drum trigger outputs</li>
    <li> 128 patterns can be saved in every 64k BankStick</li>
    <li> additional BankStick for up to 16 songs with 16 parts, each consists of 8 pattern sets</li>
    <li> additional BankStick for up to 128 mixer maps</li>
    <li> pattern sets can be looped and chained in song mode</li>
    <li> phrase mode which allows to switch between the 16 predefined pattern sets (for fills/breaks/chorus, etc...)</li>
    <li> pattern switching can be synchronized to the measure</li>
    <li> <a href="midibox_seq/mbseq_remote_functions.pdf">MIDI Remote</a> functions</li>
    <li> 48-255 BPM (MIDI clock master)</li>
    <li> external sync (MIDI clock slave)</li>
    <li> DIN sync output for controlling vintage sequencers</li>
    <li> works with quadrubled MIDI clock resolution (96 ppqn)</li>
    <li> several <a href="midibox_seq_v3_options.html">hardware options</a> (e.g. a 64 Button/Duo-LED matrix)</li>
    <li> details and demo samples in the <a href="midibox_seq_v3_manual.html">User Manual</a></li>
    <li> <i>DIY ONLY!!!</i> (commercial release neither planned, nor allowed!)</li>
  </ul>
</dl>

<a name="history"></a>
<dl>
  <dt><h2>  History</h2></dt>
  <dl>
    <p class="INFO">MBSEQ V3 is the third generation of the MIDIbox sequencer project.</p>
    <p class="DESC">It started as a primitive extension of <a href="midibox64.html">MIDIbox 64</a>, which allowed to play four tracks controlled from 64 analog pots. Highlight was the arpeggiator mode with an uncommon definition of an "Arp Event", which is still one of the main features of MIDIbox SEQ today.</p>
    <p class="DESC">With <a href="midibox_seq_v2.html">MIDIbox SEQ V2</a> the project advanced as a separate application, based on <a href="mios.html">MIOS</a> and the PIC18F452 microcontroller, enhanced by a new user interface with two 2x40 LCDs and rotary encoders instead of pots. During the development I had to fight against a lot of limitations of the PIC18F452, accordingly the feature set was limited, incomplete, not always fully functional.</p>
    <p class="DESC">MIDIbox SEQ V3 is the reincarnation of the project, based on the bigger PIC18F4620 microcontroller which is hardware compatible to the PIC18F452. This chip contains more code memory (64k instead of 32k) and more RAM (3986 instead of 1536 bytes). Accordingly it allowed me to implement the MIDIbox SEQ application almost free from hardware restrictions, and to enhance it by features I was not able to realize in previous versions.</p>
    <p class="DESC">During the last years I got a lot of inspirations and feature requests from MIDIbox users, which went into the firmware. Although I wasn't able to realize all recommendations, e.g. due to the resulting implementation effort (I'm a sparetime programmer!) or conceptional mismatches (it's really difficult to fully understand and combine everbody's wishes), I want to explicitly mention, that MIDIbox SEQ V3 wouldn't be where it is today without your input! Thank you! :-)</p>
  </dl>
</dl>

<a name="concept"></a>
<dl>
  <dt><h2>  Basic Usage Concept </h2></dt>
  <dl>
    <p class="DESC">Each track consists of 3 parameter layers. In the simple case, a layer controls Note, Velocity and Gatelength. But there are also other combinations selectable like:
    </p><ul class="CL">
      <li>Chord (up to 4 notes), Velocity, Gatelength</li>
      <li>3 Notes (Velocity and Gatelength fixed)</li>
      <li>3 Velocities (Notelength and Gatelength fixed - for Drums)</li>
      <li>Note, Gatelength and additional CC (to control an additional sound parameter)</li>
      <li>Note and two CCs (to control two additional sound parameters)</li>
      <li>2 CCs und Gatelength (e.g. for Trancegate effect)</li>
      <li>3 CCs (e.g. for envelope modulation)</li>
      <li>etc. (all modes are described in the <a href="midibox_seq_v3_manual.html">User Manual</a>)</li>
    </ul>
    <p class="DESC">The layer which is displayed on the LCDs, and which can be modified with the rotary encoders, can be selected with the layer buttons</p>
    <p class="DESC">Trigger functions like Gate/Skip/Accent/Glide/Roll/Random are also accessible in 3 "trigger layers"</p>
    <p class="DESC">Notes can be played as "Arpeggio". "Arp Events" are realized in a special way which might sound unusual, but which is very powerful: up to 4 notes can be played on a keyboard. Each step can pick up one of this played note, and transpose it.</p>
    <p class="DESC">There are functions available to randomize the played notes/CCs</p>
    <p class="DESC">A track consists of 32 steps with a resolution of 64th note to 1 quarter note, triggerable with a resolution rate of 96 ppqn. Steps can be looped, and the progression can be controlled with an algorithm which consists of a "Step Forward", "Jump Back" and "Repeat" parameter.</p>
    <p class="DESC">A pattern consists of 4 tracks, the tracks can be optionally chained to enhance the track length to 128 steps. This makes especially sense for 32th and 64th notes, but also for melody lines.</p>
    <p class="DESC">Next to this pattern, you can create a second one which contains a variation. With the modulation Wheel it is possible to morph between these two patterns with a resolution of 128 steps</p>
    <p class="DESC">4 patterns can be played concurrently (small side calculation: since each track can play up to 4 events, and a pattern consists of 4 tracks, up to 64 MIDI events can be played in parallel!)</p>
    <p class="DESC">The 4 patterns can be combined to pattern sets, which can be triggered with a single button to build up a song parts interactively ("Phrase Mode").</p>
    <p class="DESC">Additionally, pattern sets can be chained and looped in Song mode.<br>
      Example:<br>
    </p><ul class="CL">
      <li>Patternset 1 plays "A1 C1 E1 G1" permanently</li>
      <li>Patternset 2 plays (3 * A2 C1 E1 G2) and (1 * A3 C1 E1 G3)</li>
      <li>Patternset 3 loops between (A4 C4 E4 G4) und (A5 C5 E5 G5)</li>
    </ul>
    <p class="DESC">Switching between the pattern sets works immediately, or synchronized to the measure</p>
    <p class="DESC">With the mixer maps it's possible to prepare sound setups for your synths (independent on the MIDI port to which they are connected), and to control sound parameters while patterns are playing.</p>
    <p class="DESC">The MIDI router allows to forward MIDI events from the MIDI In port to the MIDI Out port of your synths, so that you don't need to re-connect the MIDI cables if the synths should be played from another source (e.g. from another MIDI sequencer or from a MIDI keyboard).</p>
    <p class="DESC">Tracks can be muted and solo'ed to build up a phrase. But the most important: everything is editable in realtime, the sequencer will response immediately and it is possible to optimize sequences w/o jostling the computer mouse over the table - this is the big difference compared to Mac/PC based sequencers!</p>
  </dl>
</dl>

<dl><dt><h2>  Sneak Previews </h2></dt>
   <dl>
<p class="DESC">During the development phase of MIDIbox SEQ V3 I created some videos to demonstrate the new possibilities to the community. I think that they give a nice impression about what you can expect from the project, but please note: my musical skills are limited! I'm more a slave of my algorithms than an artist! ;-)</p>
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr>
    <td><a href="https://www.youtube.com/watch?v=bgjET6dNA14" target="_blank">YouTube</a> </td>
    <td> <span class="NORM">Live session with MIDIbox SEQ V3 (the stereo MP3 version is <a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_v3_demo3.mp3">here</a>):<br>
<iframe width="420" height="315" src="https://www.youtube.com/embed/bgjET6dNA14" frameborder="0" allowfullscreen></iframe></span></td>
  </tr>                                                             
  <tr>
    <td><a href="https://www.youtube.com/watch?v=gyffClGnFN4" target="_blank">YouTube</a> </td>
    <td> <span class="NORM">And another session with MIDIbox SEQ V3 (the stereo MP3 version is <a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_v3_demo1.mp3">here</a>):<br>
<iframe width="420" height="315" src="https://www.youtube.com/embed/gyffClGnFN4" frameborder="0" allowfullscreen></iframe></span></td>
  </tr>                                                             
  <tr>
    <td><a href="https://www.youtube.com/watch?v=UtnUMpykQLc" target="_blank">YouTube</a> </td>
    <td> <span class="NORM">Demo of the new Button/Duo-LED switch matrix, supported by MIDIbox SEQ V3 (the stereo MP3 version is <a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_v3_demo4.mp3">here</a>):<br>
<iframe width="420" height="315" src="https://www.youtube.com/embed/UtnUMpykQLc" frameborder="0" allowfullscreen></iframe></span></td>
  </tr>                                                             
  </table></dl>
  <p class="DESC">More demo samples are available in the <a href="midibox_seq_v3_manual.html">User Manual</a>.</p>
</dl>

<a name="todo"></a>
<dl>
  <dt><h2>  Wishlist for future releases </h2></dt>
  <dl>
    <ul class="CL">
      <li>currently no item - old TODO list has been completely implemented in release V3.2! :-)</li>
    </ul>
  </dl>
</dl>

<dl>
  <dt><h2>  Download </h2></dt>
  <dd><table width="550" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Schematics &amp; PCBs</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>File</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Size</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp.html">MBHP</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">see MIDIbox Hardware Platform</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_v3_interconnections.pdf">mbseq_v3_interconnections.pdf</a></td>
      <td class="TABCOLOR2">14k</td>
      <td class="TABCOLOR2">Module Interconnections</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_v3_din.pdf">mbseq_v3_din.pdf</a></td>
      <td class="TABCOLOR2">26k</td>
      <td class="TABCOLOR2">default DIN pin assignments for the setup_mbseq_v3 option</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_v3_dout.pdf">mbseq_v3_dout.pdf</a></td>
      <td class="TABCOLOR2">11k</td>
      <td class="TABCOLOR2">default DOUT pin assignments for the setup_mbseq_v3 option</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/midibox_seq_photos/">Pictures</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Some pictures of the inner life of MIDIbox SEQ</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/midibox_seq_blm_ext/">Pictures</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Some pictures of the optional 64 Button/Duo-LED extension</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_v3.fpd">mbseq_v3.fpd</a></td>
      <td class="TABCOLOR2">3k</td>
      <td class="TABCOLOR2">Panel which can be edited with the Frontpanel Designer of <a href="http://www.schaeffer-apparatebau.de" target="_blank">Schaeffer Apparatebau</a></td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Firmware</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mios_download.html">MIOS Download</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">The PIC18F4620 firmware</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Documentation</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq_v3_options.html">Options</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Description about various hardware options</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq_v3_manual.html">Manual</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">User Manual</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseqv3_remote_functions.txt">mbseqv3_remote_functions.txt</a></td>
      <td class="TABCOLOR2">2k</td>
      <td class="TABCOLOR2">MIDI Remote functions of MIDIbox SEQ V3</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseqv3_remote_functions.pdf">mbseqv3_remote_functions.pdf</a></td>
      <td class="TABCOLOR2">2k</td>
      <td class="TABCOLOR2">Graphical overview about the MIDI Remote functions of MIDIbox SEQ V3</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseqv3_cc_implementation.txt">mbseqv3_cc_implementation.txt</a></td>
      <td class="TABCOLOR2">12k</td>
      <td class="TABCOLOR2">CC Implementation of MIDIbox SEQ V3</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseqv3_sysex_implementation.txt">mbseqv3_sysex_implementation.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2">SysEx Implementation of MIDIbox SEQ V3</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_preset_list.pdf">mbseq_preset_list.pdf</a></td>
      <td class="TABCOLOR2">22k</td>
      <td class="TABCOLOR2">Matteo Bosi has created a useful sheet template where you can write down some notes about the saved tracks - it improves the overview a lot!</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Misc.</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://forum.midibox.org" target="_blank">MIDIbox Forum</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Support at the MIDIbox Forum</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://wiki.midibox.org" target="_blank">MIDIbox Wiki</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">A lot of additional informations on MIDIbox and MIOS</td>
    </tr>
  </table></dd>
</dl>

**NOTE:** This design is expired! In 2009 MIDIbox SEQ V4 has been developed which replaced the old version. See [this page](midibox_seq.html) for more details.

<!-- FOOTER -->
