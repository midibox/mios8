<!-- HEADER 3 MIDIbox SEQ V4 -->

# MIDIbox SEQ V4

# 16 Track Live Step and Morph Sequencer + advanced Arpeggiator

### Created 2008-2010, enriched with new features in the following years, and still in active development today!

<p><img src="midibox_seq/mbseq_case30.jpg" width="575" height="255" style="display:block;width:100%;height:auto"></p>

<p><img src="midibox_seq/mbseq_case32.jpg" width="575" height="154" style="display:block;width:100%;height:auto"></p>

## Features

- optimized for live playing and editing
- intuitive user interface with flat menu hierarchy, wide screen display (2 \* 2x40 = 160 characters) and 16+1 rotary encoders with menu page dependent "soft function".
- multiple MIDI Out ports (up to 12) for reduced MIDI latency
- up to 4 MIDI In ports (e.g. for separated MIDI clock and MIDI keyboard inputs)
- USB interface which supports USB MIDI protocol to send events more than 100 times faster
- optional Ethernet interface for sending/receiving OSC packets (or MIDI events embedded into OSC packets)
- every parameter can be modified in realtime w/o affecting the sequencer timings
- one sequencer pattern consists of 4 independent tracks
- four patterns can be played at the same time -> makes 16 tracks
- each track consists of up to 16 layers which can be assigned to various parameters (e.g. Note/Velcity/Gatelength/Chords/CC/PitchBender/Delay/Probability/Roll)
- Transpose and Arpeggiator function
- Force-to-Scale function with 166 predefined scales
- Track directions: Forward/Backward/PingPong/Pendulum/Random Dir/Random Step
- Track direction progressive parameters (Step Forward, Jump Back, Repeat, Interval, Skip, Repeat)
- free adjustable clock divider for each track. Supported timebases 1..256, normal and tripled
- available length for every track: 1-256 steps
- with 384ppqn resolution, 256th notes can be played
- loop point within track
- step events can be triggered multiple times (up to 4 times per step) with a delay value of 1-31 to realize drumrolls, ratterbeats, flams...
- 8 trigger layers for Gate/Skip/Accent/Glide/Roll/Random Gate/Random Value/No Fx
- various Groove styles (shuffle/inverted shuffle/...) + customizable Groove Templates (Delay/Length/Velocity)
- Humanizer function (random modification of note/velocity/gatelength)
- Pattern Morphing, controllable in 128 steps with a Modulation Wheel
- Echo Fx with Repeat/Delay/Feedback/Note increment/Gatelength/Delay parameters
- LFO Fx with different waveforms, synchronized period length, adjustable reset point, phase, OneShot mode. Assignable to Note/Velocity/Length/CC
- Note Limiter Fx
- Manual step triggering
- Step and Realtime Record function
- Copy/Paste/Clear function
- Scroll and Step Move function
- Random and Euclidean pattern generator
- Undo function
- parameters of multiple steps can be changed relatively and absolutely with a single rotary encoder
- parameters of multiple tracks can be changed the same time with a single rotary encoder
- Tracks and parameter layers can be muted
- Accent/Slide/CC sequences
- inbuilt MIDI mixer/controller with 128 free definable mixer maps
- inbuilt MIDI router
- virtual "Loopback port" for Master/Slave tracks
- split function for Transposer/Arpeggiator
- up to 32 optional CV outputs and gates for analog gear
- CV outputs can also be accessed from MIDI In (-> replaces a CV interface)
- 64 optional 1 mS drum trigger outputs
- 8\*128 patterns are stored on SD Card
- 128 mixer maps are stored on SD Card
- pattern sets can be looped and chained in song mode
- phrase mode which allows to switch between the 16 predefined pattern sets (for fills/breaks/chorus, etc...)
- pattern switching can be synchronized to the measure
- [MIDI Remote](midibox_seq/mbseq_remote_functions.pdf) functions
- 2.5-300 BPM (MIDI clock master)
- external sync (MIDI clock slave)
- DIN sync output for controlling vintage sequencers
- works with 16x MIDI clock resolution (384 ppqn)
- several [hardware options](midibox_seq_manual_hw.html) (e.g. a 64 Button/Duo-LED matrix)
- details and demo samples in the [User Manual](midibox_seq_manual.html)
- *DIY ONLY!!!* (commercial release neither planned, nor allowed!)

## History

MBSEQ V4 is the fourth generation of the MIDIbox sequencer project.

It started as a primitive extension of [MIDIbox 64](midibox64seq.html), which allowed to play four tracks controlled from 64 analog pots. Highlight was the arpeggiator mode with an uncommon definition of an "Arp Event", which is still one of the main features of MIDIbox SEQ today.

With [MIDIbox SEQ V2](midibox_seq_v2.html) the project advanced as a separate application, based on [MIOS](mios.html) and the PIC18F452 microcontroller, enhanced by a new user interface with two 2x40 LCDs and rotary encoders instead of pots. During the development I had to fight against a lot of limitations of the PIC18F452, accordingly the feature set was limited, incomplete, not always fully functional.

[MIDIbox SEQ V3](midibox_seq_v3.html) was the reincarnation of the project, based on the bigger PIC18F4620 microcontroller which is hardware compatible to the PIC18F452. This chip contains more code memory (64k instead of 32k) and more RAM (3986 instead of 1536 bytes). Accordingly it allowed me to implement the MIDIbox SEQ application almost free from hardware restrictions, and to enhance it by features I was not able to realize in previous versions.

With MIDIbox SEQ V4 I switched to a 32bit processor with 512k embedded flash and 64k embedded SRAM. The firmware has been completely re-written in C, which finally allowed be to implement more complex algorithms, like a MIDI event scheduler and effects like Echo and LFO. The STM32 core provides an integrated USB interface which sends events more than 100 times faster than a usual MIDI port. Patterns/Songs/Groove Templates/Hardware configuration/etc. are now stored on SD Card. Now it's even possible to emulate the sequencer on a computer (currently only MacOS) for demonstration, but also development purposes.

During the last years I got a lot of inspirations and feature requests from MIDIbox users, which went into the firmware. Although I wasn't able to realize all recommendations, e.g. due to the resulting implementation effort (I'm a sparetime programmer!) or conceptional mismatches (it's really difficult to fully understand and combine everbody's wishes), I want to explicitly mention, that MIDIbox SEQ V4 wouldn't be where it is today without your input! Thank you! :-)

## Application Overview

The overview shows how MIDIbox SEQ V4 fits into your setup: on the left what you control it with, in the middle how the sequencer organizes the music, and on the right what it plays. Each step passes through the effects of its track on its way out, and everything can be changed in realtime while the sequencer is running.

<div class="arch">
<svg viewBox="0 0 960 774" width="960" height="774" role="img" aria-labelledby="seq-title seq-desc" xmlns="http://www.w3.org/2000/svg">
<title id="seq-title">MIDIbox SEQ V4 from the user point of view</title>
<desc id="seq-desc">Left: what you control the sequencer with (control surface, MIDI keyboard, clock, remote control). Middle: the sequencer with song and phrases, 4 patterns of 4 tracks playing at the same time, the parameter and trigger layers of each track and the effects chain. Right: what it plays (synths via MIDI, analog gear via CV and gates, computer, other sequencers). Bottom: sessions on SD card and the supported MIOS32 core modules.</desc>
<rect x="0" y="0" width="222" height="586" rx="8" class="band"/>
<rect x="0" y="0" width="6" height="586" rx="3" fill="#1d6f9a"/>
<text x="20" y="26" class="t">You and your gear</text>
<rect x="14" y="44" width="194" height="150" rx="6" class="sub"/>
<rect x="14" y="44" width="4" height="150" rx="2" fill="#1d6f9a"/>
<text x="28" y="65" class="b">Control surface</text>
<text x="28" y="84" class="d">2 LCDs with 2x40 characters</text>
<text x="28" y="101" class="d">16+1 rotary encoders,</text>
<text x="28" y="118" class="d">buttons and LEDs, optional</text>
<text x="28" y="135" class="d">button/LED matrix (BLM)</text>
<text x="28" y="152" class="d">→ edit everything while</text>
<text x="28" y="169" class="d">    the sequencer is playing</text>
<rect x="14" y="204" width="194" height="116" rx="6" class="sub"/>
<rect x="14" y="204" width="4" height="116" rx="2" fill="#1d6f9a"/>
<text x="28" y="225" class="b">MIDI keyboard</text>
<text x="28" y="244" class="d">MIDI IN 1..4 or USB</text>
<text x="28" y="261" class="d">→ transposer, arpeggiator</text>
<text x="28" y="278" class="d">→ step and live recording</text>
<text x="28" y="295" class="d">→ keyboard split</text>
<rect x="14" y="330" width="194" height="98" rx="6" class="sub"/>
<rect x="14" y="330" width="4" height="98" rx="2" fill="#1d6f9a"/>
<text x="28" y="351" class="b">Clock</text>
<text x="28" y="370" class="d">master: 2.5..300 BPM</text>
<text x="28" y="387" class="d">or slave of an external</text>
<text x="28" y="404" class="d">MIDI clock</text>
<rect x="14" y="438" width="194" height="116" rx="6" class="sub"/>
<rect x="14" y="438" width="4" height="116" rx="2" fill="#1d6f9a"/>
<text x="28" y="459" class="b">Remote control</text>
<text x="28" y="478" class="d">MIDI remote functions,</text>
<text x="28" y="495" class="d">OSC over Ethernet, terminal</text>
<text x="28" y="512" class="d">of MIOS Studio (scripts,</text>
<text x="28" y="529" class="d">AI assistants)</text>
<rect x="252" y="0" width="456" height="586" rx="8" class="band"/>
<rect x="252" y="0" width="6" height="586" rx="3" fill="#9bb21e"/>
<text x="272" y="26" class="t">MIDIbox SEQ V4</text>
<text x="418" y="26" class="d">16 tracks, 384 ppqn</text>
<rect x="266" y="44" width="428" height="70" rx="6" class="sub"/>
<rect x="266" y="44" width="4" height="70" rx="2" fill="#9bb21e"/>
<text x="280" y="65" class="b">Song and phrases</text>
<text x="280" y="84" class="d">Phrase mode: 16 pattern sets, switched with one button</text>
<text x="280" y="101" class="d">Song mode: 64 songs which chain and loop the pattern sets</text>
<rect x="266" y="124" width="428" height="96" rx="6" class="sub"/>
<rect x="266" y="124" width="4" height="96" rx="2" fill="#9bb21e"/>
<text x="280" y="145" class="b">4 patterns play at the same time</text>
<text x="280" y="162" class="d">switched immediately or synchronized to the measure</text>
<rect x="280" y="174" width="94" height="34" rx="4" class="chip" stroke="#9bb21e"/>
<text x="327" y="188" class="c" text-anchor="middle">G1</text>
<text x="327" y="203" class="d" text-anchor="middle">4 tracks</text>
<rect x="382" y="174" width="94" height="34" rx="4" class="chip" stroke="#9bb21e"/>
<text x="429" y="188" class="c" text-anchor="middle">G2</text>
<text x="429" y="203" class="d" text-anchor="middle">4 tracks</text>
<rect x="484" y="174" width="94" height="34" rx="4" class="chip" stroke="#9bb21e"/>
<text x="531" y="188" class="c" text-anchor="middle">G3</text>
<text x="531" y="203" class="d" text-anchor="middle">4 tracks</text>
<rect x="586" y="174" width="94" height="34" rx="4" class="chip" stroke="#9bb21e"/>
<text x="633" y="188" class="c" text-anchor="middle">G4</text>
<text x="633" y="203" class="d" text-anchor="middle">4 tracks</text>
<rect x="266" y="230" width="428" height="236" rx="6" class="sub"/>
<rect x="266" y="230" width="4" height="236" rx="2" fill="#9bb21e"/>
<text x="280" y="251" class="b">Each track</text>
<text x="280" y="270" class="d">up to 256 steps, own length, loop, direction and clock divider</text>
<text x="280" y="288" class="d">mode: Note, Chord, CC or Drum (up to 16 instruments)</text>
<text x="280" y="310" class="d">up to 16 parameter layers:</text>
<rect x="280" y="318" width="43" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="302" y="334" class="c" text-anchor="middle">Note</text>
<rect x="329" y="318" width="72" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="365" y="334" class="c" text-anchor="middle">Velocity</text>
<rect x="407" y="318" width="58" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="436" y="334" class="c" text-anchor="middle">Length</text>
<rect x="471" y="318" width="50" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="496" y="334" class="c" text-anchor="middle">Chord</text>
<rect x="527" y="318" width="28" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="541" y="334" class="c" text-anchor="middle">CC</text>
<rect x="561" y="318" width="101" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="612" y="334" class="c" text-anchor="middle">Pitch Bender</text>
<rect x="280" y="348" width="94" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="327" y="364" class="c" text-anchor="middle">Probability</text>
<rect x="380" y="348" width="50" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="405" y="364" class="c" text-anchor="middle">Delay</text>
<rect x="436" y="348" width="43" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="458" y="364" class="c" text-anchor="middle">Roll</text>
<text x="280" y="392" class="d">8 trigger layers:</text>
<rect x="280" y="400" width="43" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="302" y="416" class="c" text-anchor="middle">Gate</text>
<rect x="329" y="400" width="43" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="350" y="416" class="c" text-anchor="middle">Skip</text>
<rect x="378" y="400" width="58" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="407" y="416" class="c" text-anchor="middle">Accent</text>
<rect x="442" y="400" width="50" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="467" y="416" class="c" text-anchor="middle">Glide</text>
<rect x="498" y="400" width="43" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="520" y="416" class="c" text-anchor="middle">Roll</text>
<rect x="547" y="400" width="94" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="594" y="416" class="c" text-anchor="middle">Random Gate</text>
<rect x="280" y="430" width="101" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="330" y="446" class="c" text-anchor="middle">Random Value</text>
<rect x="387" y="430" width="50" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="412" y="446" class="c" text-anchor="middle">No Fx</text>
<rect x="266" y="476" width="428" height="96" rx="6" class="sub"/>
<rect x="266" y="476" width="4" height="96" rx="2" fill="#8a5cb8"/>
<text x="280" y="497" class="b">Effects per track</text>
<text x="406" y="497" class="d">in this order, every step on its way out</text>
<rect x="280" y="508" width="72" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="316" y="524" class="c" text-anchor="middle">Robotize</text>
<text x="361" y="524" class="a" text-anchor="middle">→</text>
<rect x="370" y="508" width="108" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="424" y="524" class="c" text-anchor="middle">Transpose/Arp</text>
<text x="487" y="524" class="a" text-anchor="middle">→</text>
<rect x="496" y="508" width="72" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="532" y="524" class="c" text-anchor="middle">Humanize</text>
<text x="577" y="524" class="a" text-anchor="middle">→</text>
<rect x="586" y="508" width="36" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="604" y="524" class="c" text-anchor="middle">LFO</text>
<text x="631" y="524" class="a" text-anchor="middle">→</text>
<rect x="280" y="538" width="58" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="309" y="554" class="c" text-anchor="middle">Groove</text>
<text x="347" y="554" class="a" text-anchor="middle">→</text>
<rect x="356" y="538" width="116" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="414" y="554" class="c" text-anchor="middle">Force-to-Scale</text>
<text x="481" y="554" class="a" text-anchor="middle">→</text>
<rect x="490" y="538" width="50" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="515" y="554" class="c" text-anchor="middle">Limit</text>
<text x="549" y="554" class="a" text-anchor="middle">→</text>
<rect x="558" y="538" width="43" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="580" y="554" class="c" text-anchor="middle">Echo</text>
<rect x="738" y="0" width="222" height="586" rx="8" class="band"/>
<rect x="738" y="0" width="6" height="586" rx="3" fill="#a5793a"/>
<text x="758" y="26" class="t">Your setup</text>
<rect x="752" y="44" width="194" height="132" rx="6" class="sub"/>
<rect x="752" y="44" width="4" height="132" rx="2" fill="#a5793a"/>
<text x="766" y="65" class="b">Synths via MIDI</text>
<text x="766" y="84" class="d">up to 12 MIDI OUT ports:</text>
<text x="766" y="101" class="d">MIDI OUT 1..4, USB,</text>
<text x="766" y="118" class="d">IIC MIDI modules, OSC</text>
<text x="766" y="135" class="d">128 mixer maps for the</text>
<text x="766" y="152" class="d">sound setups, MIDI router</text>
<rect x="752" y="186" width="194" height="116" rx="6" class="sub"/>
<rect x="752" y="186" width="4" height="116" rx="2" fill="#a5793a"/>
<text x="766" y="207" class="b">Analog gear</text>
<text x="766" y="226" class="d">up to 32 CV outputs and</text>
<text x="766" y="243" class="d">gates (AOUT modules),</text>
<text x="766" y="260" class="d">64 drum triggers,</text>
<text x="766" y="277" class="d">clock and DIN sync outputs</text>
<rect x="752" y="312" width="194" height="116" rx="6" class="sub"/>
<rect x="752" y="312" width="4" height="116" rx="2" fill="#a5793a"/>
<text x="766" y="333" class="b">Computer / DAW</text>
<text x="766" y="352" class="d">USB MIDI: notes, clock,</text>
<text x="766" y="369" class="d">and the MIDI router</text>
<text x="766" y="386" class="d">connects it with</text>
<text x="766" y="403" class="d">your other gear</text>
<rect x="752" y="438" width="194" height="98" rx="6" class="sub"/>
<rect x="752" y="438" width="4" height="98" rx="2" fill="#a5793a"/>
<text x="766" y="459" class="b">Other sequencers</text>
<text x="766" y="478" class="d">MIDI clock master for</text>
<text x="766" y="495" class="d">drum machines and</text>
<text x="766" y="512" class="d">vintage gear</text>
<line x1="224" y1="293" x2="242" y2="293" stroke="#1d6f9a" stroke-width="3"/>
<path d="M240,286 L250,293 L240,300 Z" fill="#1d6f9a"/>
<line x1="710" y1="293" x2="728" y2="293" stroke="#a5793a" stroke-width="3"/>
<path d="M726,286 L736,293 L726,300 Z" fill="#a5793a"/>
<rect x="0" y="600" width="960" height="96" rx="8" class="band"/>
<rect x="0" y="600" width="6" height="96" rx="3" fill="#13958f"/>
<text x="20" y="626" class="t">SD card</text>
<text x="20" y="650" class="d">Sessions with 8 × 128 patterns, 64 songs, 128 mixer maps, grooves and the setup. Switch between sessions,</text>
<text x="20" y="668" class="d">exchange them with a computer, import and export MIDI files.</text>
<rect x="0" y="710" width="960" height="64" rx="8" fill="#5d6b78"/>
<text x="20" y="736" class="t w">Hardware</text>
<text x="20" y="757" class="d w">MIOS32 core modules</text>
<text x="230" y="738" class="c w b">V4+: MBHP_CORE_STM32F4</text>
<text x="230" y="756" class="c w">STM32F407, more memory</text>
<text x="475" y="738" class="c w b">V4: MBHP_CORE_LPC17</text>
<text x="475" y="756" class="c w">LPC1769</text>
<text x="720" y="738" class="c w b">V4: MBHP_CORE_STM32</text>
<text x="720" y="756" class="c w">STM32F103</text>
</svg>
</div>

## Basic Usage Concept

Each track consists of up to 16 parameter layers. In the simple case, a layer controls Note, Velocity and Gatelength. But they can also control:
- Chords (up to 4 notes)
- Pitch Bender
- CCs
- Probability
- Delay
- Roll
- etc. (all modes are described in the [User Manual](midibox_seq_manual.html))

Alternatively a track can be configured as drum track which allows a [MIDIbox 808](midibox_808.html)-like handling for up to 16 drum instruments per track.

The layer which is displayed on the LCDs, and which can be modified with the rotary encoders, can be selected with the layer buttons

Trigger functions like Gate/Skip/Accent/Glide/Roll/Random are also accessible in 8 "trigger layers"

Notes can be played as "Arpeggio". "Arp Events" are realized in a special way which might sound unusual, but which is very powerful: up to 4 notes can be played on a keyboard. Each step can pick up one of this played note, and transpose it.

There are functions available to randomize the played notes/CCs

A track consists of up to 256 steps with a resolution of 256th note to 1 quarter note, triggerable with a resolution rate of 384 ppqn. Steps can be looped, and the progression can be controlled with an algorithm which consists of a "Step Forward", "Jump Back" and "Repeat" parameter.

A morph function is available for each track which allows to morph between two parts of the track with a resolution of 128 steps.

A pattern consists of 4 tracks.

4 patterns can be played concurrently (small side calculation: since each track can play up to 16 events, and a pattern consists of 4 tracks, up to 256 MIDI events can be played in parallel!)

The 4 patterns can be combined to pattern sets, which can be triggered with a single button to build up a song parts interactively ("Phrase Mode").

Additionally, pattern sets can be chained and looped in Song mode.\
Example:
- Patternset 1 plays "A1 C1 E1 G1" permanently
- Patternset 2 plays (3 \* A2 C1 E1 G2) and (1 \* A3 C1 E1 G3)
- Patternset 3 loops between (A4 C4 E4 G4) und (A5 C5 E5 G5)

Switching between the pattern sets works immediately, or synchronized to the measure

With the mixer maps it's possible to prepare sound setups for your synths (independent on the MIDI port to which they are connected), and to control sound parameters while patterns are playing.

The MIDI router allows to forward MIDI events from the MIDI In port to the MIDI Out port of your synths, so that you don't need to re-connect the MIDI cables if the synths should be played from another source (e.g. from another MIDI sequencer or from a MIDI keyboard).

Tracks can be muted and solo'ed to build up a phrase. But the most important: everything is editable in realtime, the sequencer will response immediately and it is possible to optimize sequences w/o jostling the computer mouse over the table - this is the big difference compared to Mac/PC based sequencers!

## Demos

During the development phase of MIDIbox SEQ V4 I created some videos to demonstrate the new possibilities to the community. I think that they give a nice impression about what you can expect from the project, but please note: my musical skills are limited! I'm more a slave of my algorithms than an artist! ;-)
<div>
<iframe src="https://player.vimeo.com/video/5250512" width="640" height="480" frameborder="0" webkitallowfullscreen mozallowfullscreen allowfullscreen></iframe>
<p><a href="https://vimeo.com/5250512">MIDIbox SEQ V4 Teaser #2</a></p>
</div>

<div>
<iframe src="https://player.vimeo.com/video/3046696" width="640" height="483" frameborder="0" webkitallowfullscreen mozallowfullscreen allowfullscreen></iframe>
<p><a href="https://vimeo.com/3046696">MIDIbox SEQ V4 Teaser</a></p>
</div>

<div>
<iframe width="640" height="360" src="https://www.youtube.com/embed/CrlMPq6zybY" frameborder="0" allow="autoplay; encrypted-media" allowfullscreen></iframe>
<p><a href="https://www.youtube.com/watch?v=CrlMPq6zybY">TK and Hawkeye - Air Time</a></p>
</div>

<div>
<iframe width="640" height="360" src="https://www.youtube.com/embed/i-ClNqM_2eE" frameborder="0" allow="autoplay; encrypted-media" allowfullscreen></iframe>
<p><a href="https://www.youtube.com/watch?v=i-ClNqM_2eE">MIDIbox SEQ V4 and BLM16x16+X New Case Demo</a></p>
</div>

<div>
<iframe width="640" height="360" src="https://www.youtube.com/embed/MkFrYHgEjag" frameborder="0" allow="autoplay; encrypted-media" allowfullscreen></iframe>
<p><a href="https://www.youtube.com/watch?v=MkFrYHgEjag">MIDIbox SEQ V4 Antilog Frontpanel Prototype Demo</a></p>
</div>

<div>
<iframe width="640" height="360" src="https://www.youtube.com/embed/UJ3Wof8eCqc" frameborder="0" allow="accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
<p><a href="https://www.youtube.com/watch?v=UJ3Wof8eCqc">Ande here from the productive version: MIDIbox SEQ V4+ midiphy Frontpanel Demo</a></p>
</div>

## License

This project is a DIY project licensed under <a href="http://www.ucapps.de/TAPR_Noncommercial_Hardware_License_v1.0.pdf" target="_blank">TAPR NCL</a>. A commercial release is neither planned, nor allowed! But the license allows you to build and sell up to 10 units per year (e.g. to friends) as long as the given constraints of the license are not violated.

## Project Documentation

Details about the MIDIbox SEQ V4 project are documented in the [User Manual](midibox_seq_manual.html)!

<!-- FOOTER -->
