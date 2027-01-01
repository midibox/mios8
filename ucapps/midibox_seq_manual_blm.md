<!-- HEADER 3 MIDIbox SEQ V4 User Manual --- 16x16+X Button/LED Matrix -->

**[Back to main page...](midibox_seq_manual.html)**

# MIDIbox SEQ V4

# User Manual --- 16x16+X Button/LED Matrix

<div><iframe width="560" height="315" src="https://www.youtube.com/embed/tSkaGWImzII" frameborder="0" allowfullscreen></iframe></div>

<div><iframe width="560" height="315" src="https://www.youtube.com/embed/i-ClNqM_2eE" frameborder="0" allowfullscreen></iframe></div>

## General informations and discussions about this project

<a href="https://forum.midibox.org/c/midibox-blm/42" target="_blank">Link to special "MIDIbox BLM" forum section</a>

<a href="https://wiki.midibox.org/doku.php?id=mididocs:seq:blm16x16_x" target="_blank">Link to special Wiki Page, maintained by the user community</a>

## Supported features by MIDIbox SEQ V4

MIDIbox BLM doesn't provide any intelligence to play sequences by itself, instead it only acts as a control surface enhancement for the host application such as [MIDIbox SEQ V4](midibox_seq.html). This means in other words, that all features are implemented at the host side.

Following BLM modes are supported by MBSEQ. You can switch between the modes by holding the SHIFT button while pressing an "extra column" button.
<!-- -->

The ALT+Extra Column functions listed below are only available on BLMs with a separate shift column, such as the virtual BLM: hold ALT in the shift column, and press a button of the extra column.
- **Grid mode:** displays a 16 step view of the selected track. The usage depends on the parameter layer assignment:
  - **Note Layer:** each 16x16 row will play a different note. The 16 notes per column are pre-selected based on the current scale (MENU+FX-&gt;Scale) to increase the octave range, and to simplify the entry of harmonic notes.\
    **Important:** one note per step can be selected if the track only contains a single note layer (default). By adding more note layers in the MENU+Event page it's possible to select multiple notes per step for polyphonic sequences.
  - **Any other parameter layer** such as velocity/length/CC/PitchBender/Roll/Probability/etc.: each 16x16 column works like a VU meter.
  - **Drum Tracks:** each 16x16 row is assigned to a different note (drum instrument) as configured in the MENU+Event page.\
    **Hint:** instead of drums you could also play a synth. Since each note can be predefined, you are able to create your own "scale" this way.
  - **Extra Column:** selects the track that should be edited (green LED: selected track, red LED: muted track).
  - **Extra Row:** selects the step view. Increase the track length to play more step views. Use loop mode or the section function to play only a single step view.
  - **ALT+Extra Column:** selects the octave (drum tracks on a BLM with 8 rows: instrument 1-8 or 9-16)
  - **Planned future enhancements:** pressing SHIFT+16x16 button should set accent, pressing SHIFT+extra row button should select the section that should be played
- **Track mode:** displays a 16 step view of all tracks.
  - **16x16 buttons:** set/clear a trigger.
  - **Extra Column:** selects a track.
  - **Extra Row:** selects the step view. Increase the track length to play more step views. Use loop mode or the section function to play only a single step view.
  - **ALT+Extra Column:** selects the trigger layer
  - **Planned future enhancements:** pressing SHIFT+16x16 button should set accent, pressing SHIFT+extra row button should select the section that should be played
- **Pattern mode:** displays the patterns of all 4 groups.
  - **16x16 buttons:** each quarter directly selects the pattern of a group (up to 64 patterns per group)
  - **ALT+16x16 buttons:** each quarter stores the pattern into the selected slot
  - **16x16 LEDs:** green: pattern is selected for next measure, red: pattern is played, yellow: pattern is selected and played
  - **Extra Column:** selects a track.
  - **Extra Row:** no function yet.
  - **Planned future enhancements:** pressing SHIFT+16x16 button should select the pattern synchronized to measure independent from the global "synch-to-measure" function.\
    The extra row could select a song phrase (so that all 4 groups change to predefined patterns)
- **Keyboard mode:** allows to play notes of the selected track "live".
  - **16x16 buttons:** each 16x16 column will play a different note. Than lower the row, than higher the velocity of the played note (inverted, piano like). The 16 notes per column are pre-selected based on the current scale (MENU+FX-&gt;Scale) to increase the octave range, and to simplify the entry of harmonic notes.\
    If the selected track is a drum track, each column plays a drum instrument.\
    Played notes will be recorded if the record mode is enabled.
  - **Extra Column:** selects a track.
  - **Extra Row:** sends a note to the transposer of Bus1 (starting from C-3, unscaled)
  - **ALT+Extra Column:** selects the octave
  - **Planned future enhancements:** pressing SHIFT+16x16 button should play&hold a note until the same column is selected again.
- **303 mode:**
  - first row selects accent
  - second row selects glide
  - third and fourth row select octave (4 different selections)
  - remaining rows select key of octave and set/clear gate
- **Mute:** the extra column mutes/unmutes the tracks. Select the function again to leave this mode. Press ALT+Mute to clear all mutes.
- **Solo:** the extra column enables/disables solo for the tracks. Select the function again to leave this mode. Press ALT+Solo to clear all solos.\
  LEDs of the extra column while the mute or solo mode is selected: green: track is muted, yellow: track is soloed, red: track is muted and soloed
- **Stop:** stops the sequencer. Select the function again to reset the position.
- **Start:** starts/restarts the sequencer

Following extensions are planned for future releases:
- **Transposer mode:** direct access to all 4 Transposer/Arpeggiator busses
- **Keyboard Split mode:** play two instruments with upper/lower half of 16x16 matrix (with reduced velocity resolution)
- **Keyboard Track mode:** all 16 tracks can be played "live" with only a single velocity value. Will be nice for quick soundchecks.
- **Loop mode:** all 16 tracks are displayed like in "Track" mode. By pressing one button the last step can be defined (restart at first step once this step has been reached). By pressing two buttons the sequencer will loop between the steps.
- **Mixer mode:** direct control of CCs and program changes like in the MENU+Mixer page

## Hardware and Connection to MIDIbox SEQ

The MIDIbox BLM firmware is running on a [MBHP_CORE](mbhp_core.html) module, and communicates with MIDIbox SEQ via MIDI. It's possible to add a third MIDI IN/OUT pair to the MBHP_CORE_STM32 resp. MBHP_CORE_LPC17 module so that the original two IO ports can still be used for other connections.

Here a <a href="mbhp/mbhp_core_stm32_midi3_extension.pdf" target="_blank">schematic for MIDI IN3/MIDI OUT3 extension for STM32</a>, here a <a href="mbhp/mbhp_core_lpc17_midi3_midi4_extension.pdf" target="_blank">schematic for MIDI IN3/MIDI OUT3 extension for LPC17</a> here an alternative <a href="midibox_blm/blm_connector_mbseq.pdf" target="_blank">schematic for a special BLM connector</a> which allows to power the BLM via a (strong) USB hub, or from the MBSEQ PSU (+5V/Ground connected to MBHP_CORE::J2, MIDI OUT3 connected to MIDI IN of MBHP_CORE module, MIDI IN3 to MIDI OUT of the MBHP_CORE module - take care for the polarities!)
- <a href="midibox_blm/blm_connector_mbseq.pdf" target="_blank">schematic for BLM connector (MBSEQ Side)</a>
- <a href="midibox_blm/blm_connector_core.pdf" target="_blank">schematic for BLM connector (MBHP_CORE Side)</a>
- <a href="midibox_blm/blm_connector_minicore.pdf" target="_blank">schematic for BLM connector (Latigid On's MINICORE Side)</a>
- <a href="https://forum.midibox.org/t/video-midibox-seq-v4-and-blm16x16-x-prototype/14197" target="_blank">Pictures of the prototype</a>

No special configuration has to be done in the MBSEQ_HW.V4 file. Please don't be confused about BLM\_\* and BLM8x8\_\* parameters. BLM\_\* parameters configure the (expired) 4x16 BLM which was provided by MBSEQ V3 but isn't so powerful as BLM16x16+X. BLM8x8\_\* parameters configure a special matrix for Wilba's Frontpanel to save some shift registers.

The only configuration which is required has to be done in the MIDI-&gt;Misc menu as shown in this picture:
<div><img class="lcd" src="midibox_seq/cs4/midi4.gif" width="962" height="38" alt="MIDI Cfg"></div>

Once selected, MIDIbox SEQ V4 will start an auto-detection at this MIDI port and configure the BLM16x16+X firmware remotely.

**Sidenote:** the term "BLM_SCALAR" is sometimes used instead of BLM16x16+X to highlight the scalability of the hardware concept - in future different BLM dimensions could be provided, MBSEQ V4 is prepared for detecting the size w/o the need for additional configurations.

## MatriX by midiphy

<div><a href="https://www.midiphy.com/en/matrix/" target="_blank"><img class="full" src="midibox_blm/midiphy_matrix.jpg" width="1600" height="1067" alt="midiphy MatriX">midiphy MatriX (picture: midiphy)</a></div>

The <a href="https://www.midiphy.com/en/matrix/" target="_blank">MatriX</a> from midiphy is a mechanical grid controller with a 17x17 button/LED matrix for graphical sequencing. It's fully compatible with the BLM16x16+X protocol, and therefore supports the midiphy SEQ V4+ and MIDIbox SEQ V4. It can also be used with midiphy's LoopA.

Features:
- 289 (17x17) RGB-backlit mechanical keys with custom keycaps for optimal light dispersion
- full-color 128x128 OLED display (60 Hz) for info and graphical sequence/clip previewing
- six analog sliders, extra buttons and a navigation joystick
- two bidirectional BLM ports (BLM1 and BLM2) to connect two sequencers, e.g. a SEQ V4+ and a LoopA. A dedicated button switches between them at any time
- STM32F4 microcontroller; the firmware can be updated via USB with MIOS Studio
- powered by a 12V/5A power supply (5.5/2.5mm barrel connector, positive center)

**Connection to the SEQ V4+:** connect a DIN cable between a MatriX BLM port and the O4/BLM port of the SEQ V4+ (a slimline 5-pin DIN cable works, as long as all pins are wired through), and select IN4 as BLM port in the MIDI->Misc menu like described above. A "found" message indicates a successful connection. It might be necessary to save the session to store the configuration.

Notes entered or changed on the MatriX appear on the SEQ track and vice versa. While the sequencer is running, a cursor steps across the 16x16 key area. The extra row shows the active step view and allows to jump to other regions of the track (the number of views depends on the track length, e.g. 16 views for a 256-step track). The extra column selects the track. With SHIFT held, the extra column provides additional functions and modes:

<!-- TABLE buttons -->
! Key | Function (with SHIFT held)
1 | Start sequencer
2 | Stop sequencer
3 | Toggle mutes: the extra column mutes/unmutes tracks
4 | Toggle solos: the extra column solos tracks
11 | 303 mode (for monophonic note tracks): the lower twelve rows are mapped to notes, the upper four rows control accent, glide and transpose (+2 and +1 octave)
12 | Keyboard mode: columns play notes of the current scale, velocity is mapped to the y-axis
13 | Patterns mode: four blocks of 4x16 keys select one of 64 patterns for each pattern group
14 | 16-Tracks mode: all 16 tracks are displayed at once, one track per row
15 | Single-track mode: all note triggers of a track are displayed, incl. chords; note pitch increases vertically
16 | Alt key (e.g. to store the pattern info in Patterns mode)
<!-- /TABLE -->

Details can be found in the <a href="https://www.midiphy.com/files/6f5/midiphy%20MatriX%20User%20Manual%20v101.pdf" target="_blank">MatriX User Manual</a>, the build documentation is available at the <a href="https://www.midiphy.com/en/building-matrix/" target="_blank">Building MatriX</a> page. Kits, PCBs, parts and cases are available in the <a href="https://www.midiphy.com/en/shop/192/midiphy-MatriX" target="_blank">midiphy shop</a>, support in the <a href="https://forum.midiphy.com" target="_blank">midiphy forum</a>.

## Virtual BLM16x16+X

The virtual MIDIbox BLM16x16+X runs on a Windows PC or Mac and allows you to evaluate the new possibilities before building the hardware:
<div><img src="midibox_blm/midibox_blm16x16_virtual.png" width="853" height="830" alt="The virtual MIDIbox BLM16x16+X runs on a Windows PC or Mac and allows you to evaluate the new possibilities before building..."></div>

To establish the communication between MIDIbox SEQ and the BLM emulation, select an unused USB MIDI port (e.g. USB4) in the BLM application and in the MENU+MIDI menu of your MIDIbox SEQ V4:
<div><img class="lcd" src="midibox_seq/cs4/midi4_usb4.gif" width="962" height="38" alt="MIDI Cfg"></div>

**Important:** the BLM modes are normaly selected with the SHIFT button. Since it isn't possible to select two button functions with a mouse (if you don't own a touchscreen...), the SHIFT function can alternatively be activated with the space key of your computer keyboard.\
**/Update:** since v1.1 the shift button functions are selectable (and displayed) with a second extra column at the left side of the BLM.
- [MIDIbox_BLM_1_4 for WinXP/Vista/Win7/Win8](midibox_blm/MIDIbox_BLM_1_4.zip)
- [MIDIbox_BLM_1_4.app for MacOS 10.5/10.6/10.7/10.8/10.9](midibox_blm/MIDIbox_BLM_1_4.app.zip)
- [MIDIbox_BLM_1_4 for Linux at 32bit](midibox_blm/MIDIbox_BLM_1_4.tar.gz)\
  If you are running Linux in 64bit mode, you may have to install i386 libraries with:\
  *apt-get install libfreetype6-dev:i386 libasound2-dev:i386 libasound2-plugins:i386 libgl1-mesa-glx:i386 libgl1-mesa-dev:i386*

Note: meanwhile the code base has been updated to 64bit systems --- if you notice problems with these older release, please let me know and I will make the binaries available

## Lemur based BLM16x16+X for iPad

After I got my first experiences with <a href="https://apps.apple.com/de/app/lemur/id6739544164" target="_blank">Lemur for iPad</a> I must say that this software is really a master piece!

In distance to <a href="https://itunes.apple.com/de/app/touchosc/id288120394?mt=8" target="_blank">TouchOSC</a> the controllers are fully programmable with an easy to learn script language.

And in distance to OSC it's also possible to work with MIDI at low-level -&gt; means: at bit basis (e.g. a MBSID Editor is feasible)!

Within a couple of hours I was able to implement a complete BLM16x16+X emulation:
<div><img src="midibox_blm/blm16x16+x_lemur3.png" width="800" alt="Lemur"></div>

The user interface feels much better than the Juce implementation, and due to the easy to use Lemur Editor it's possible for everybody to customize the user interface!

So, if you own an iPad, and already bought Lemur, just install this template:
- [MIDIbox_BLM16x16+X_v1_004.zip for Lemur](midibox_blm/MIDIbox_BLM16x16+X_v1_004.zip)

Thereafter start the Lemur Daemon for a MIDI;lt&-;gt&OSC connection, and on MBSEQV4 configure the BLM port (MIDI-;gt&Misc page)\
E.g. to USB3 like I did...

This MIDI port can be select in Lemur as well:
<div><img src="midibox_blm/blm16x16+x_lemur2.jpg" width="800" alt="Lemur"></div>

Now you are ready for having some Multitouch BLM fun!
<div><img src="midibox_blm/blm16x16+x_lemur1.jpg" width="800" alt="Lemur"></div>

**Update:** with MBSEQV4L V4.055 the BLM is also supported by [MIDIbox SEQ Lite](midibox_seq_lite.html)!

Sequences can be directly entered in Grid or 303 mode.\
Patterns can be selected in a grid as well (like known from Ableton Live).\
The keyboard mode allows to play a synth directly, but can also be used for recording!

Setup procedure (commands can be entered in MIOS Terminal):\
(assumed that iPad IP address is 192.168.1.110):
- set osc_remote 3 192.168.1.110
- set osc_local_port 3 8000
- set osc_remote_port 3 8000
- set osc_mode 3 1
- set blm_port OSC3
- store

In Lemur, set the IP address of your MIDIbox with port 8000
<div><img src="midibox_blm/blm16x16+x_lemur4.jpg" width="800" alt="Lemur"></div>

<!-- FOOTER -->
