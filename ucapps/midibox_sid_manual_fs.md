<!-- HEADER 3 MIDIbox SID V2 User Manual --- First Steps -->

**[Back to main page...](midibox_sid_manual.html)**

# MIDIbox SID V2

# User Manual --- First Steps

The aim of this chapter is to give you a rough oversight about the user interface handling, and the possibilities for sound modifications. The menu pages which are introduced here are described in detail within the Lead/Multi/Ensemble chapters of this manual.

<!-- TOC -->

## BankStick Formatting

Whenever you connect a new [BankStick](mbhp_bankstick.html) to the MIDIbox SID, it will be formatted automatically with 63 (24LC256) or 127 (24LC512) initial patches. The first patch is always the one which is stored in internal EEPROM. This procedure takes some seconds and will be notified on the LCD. In addition, the SID will play beeping sounds so long formatting is ongoing to notify that MBSID is not able to do anything else this time.
<div><img src="midibox_sid/cs2/fs_format_p.gif" width="242" height="38" alt="Formatting Patch"></div>

The BankStick at CS#7 (E0/E1/E2 pin of BankStick connected to Vd (5V)) will be used to store ensembles. It doesn't matter of you are using a 24LC256 or 24LC512 here, in both cases 128 ensembles will be stored in the lower 32k range.
<div><img src="midibox_sid/cs2/fs_format_e.gif" width="242" height="38" alt="Formatting Ensemble"></div>

Note that your MIDIbox SID will also work without BankSticks, but in this case only a single patch and a single ensemble can be stored within the internal EEPROM, which isn't a really useful setup and therefore not recommended.

## Main screen and root menus

This is the main screen which is visible after power-on:
<div><img src="midibox_sid/cs2/fs_main1.gif" width="242" height="38" alt="Formatting Patch"></div>

It displays:
- the selected ensemble (here: E002)
- the selected and available SIDs (here: 1-\*\* means: SID1 selected, SID2 (first slave) not selected, SID3 and SID4 (second and third slave): no [MBNet connection](midibox_network.html) (this is at least the case if your MIDIbox SID is only stuffed with a single slave).
- the selected patch of SID1 (here: A001 - the internal patch)
- the engine of the selected patch (here: Ld = Lead Engine)
- the assigned MIDI Channel of the selected SID, first instrument (here: Chn. 1)
- the patch name (here: Lead Patch)

Within the main screen, press the **LEFTMOST SELECT BUTTON** to enter the ensemble root menu.
<div><img src="midibox_sid/cs2/root_ens1.gif" width="290" height="38" alt="Ens Root"></div>

Here you can change some global parameters, like patch/bank assignments, MIDI channels, etc...

Go back to the main page by pressing the MENU button.

Now, within the main screen, press one of the **RIGHT SELECT BUTTONS** (#2, #3, #4 or #5) to enter the root menu of the synth engine.
<div><img class="lcd" src="midibox_sid/cs2/root1.gif" width="674" height="38" alt="Root"></div>

From this menu page, you get access to submenus which contain all available sound parameters.

## Menu navigation

The menu navigation is inspired from the VST control feature of Logic Control and the menu handling of my HP48 calculator ;-)
<table cellspacing="20" cellpadding="0">
  <tr>
    <td><img src="midibox_sid_cs/nav1.gif" width="242" height="38" alt="A (slow) blinking cursor notifies the selected menu item."></td>
    <td class="gap"></td>
    <td><span class="NORM"> A (slow) blinking cursor notifies the selected menu item. Here: OSC</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/nav2.gif" width="242" height="38" alt="If the item, which should be modified, is not visible on screen, you can scroll through the parameter list with the rotary..."></td>
    <td class="gap"></td>
    <td><span class="NORM">If the item, which should be modified, is not visible on screen, you can scroll through the parameter list with the rotary encoder <i>(or Inc/Dec buttons - in the following it will not be mentioned anymore that the encoder can be replaced by two buttons)</i></span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/nav3.gif" width="242" height="38" alt="the parameters are shifted to the left step by step by the encoder..."></td>
    <td class="gap"></td>
    <td><span class="NORM">the parameters are shifted to the left step by step by the encoder...</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/nav4.gif" width="242" height="38" alt="...until the end of item list has been reached"></td>
    <td class="gap"></td>
    <td><span class="NORM">...until the end of item list has been reached</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/nav5.gif" width="242" height="38" alt="Once you've found the parameter, just press the appropriate selection button to enter the edit mode."></td>
    <td class="gap"></td>
    <td><span class="NORM">Once you've found the parameter, just press the appropriate selection button to enter the edit mode.</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/nav6.gif" width="242" height="38" alt="Tweak the encoder to change the value."></td>
    <td class="gap"></td>
    <td><span class="NORM">Tweak the encoder to change the value.</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/nav7.gif" width="242" height="38" alt="You can press another selection button anytime to edit another value."></td>
    <td class="gap"></td>
    <td><span class="NORM">You can press another selection button anytime to edit another value.</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/nav8.gif" width="242" height="38" alt="And you've to press the menu button to leave the edit mode."></td>
    <td class="gap"></td>
    <td><span class="NORM">And you've to press the menu button to leave the edit mode.</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/main1.gif" width="242" height="38" alt="Press the menu button again to change to the next upper menu."></td>
    <td class="gap"></td>
    <td><span class="NORM">Press the menu button again to change to the next upper menu.</span></td>
  </tr>
</table>

## Stereo Mode and MIDI Channel

The firmware is not able to determine, if one or two [MBHP_SID](mbhp_sid.html) modules are connected to the core. If only a single SID is connected, it is recommended to select Mono mode within the ensemble - this is especially required if you are using preset patches which where made for the stereo option.

So, from the main page, press the leftmost select button to enter the ensemble menu. Select SID to enter the SID menu, and select the Mon flag:
<div><img src="midibox_sid/cs2/fs_sid_mon.gif" width="242" height="38" alt="Mono flag"></div>

Users of the stereo SID option should not select this flag of course for a fat stereo sound! :-)

Now go back to the ensemble menu (MENU button), and enter the INS page to select the MIDI channel. In my own setup, SID1 is played over MIDI channel 9:
<div><img src="midibox_sid/cs2/fs_ins_chn.gif" width="290" height="38" alt="MIDI channel"></div>

For lead sounds, only the MIDI channel of the first instrument is relevant. For multi sounds the channels of all 6 instruments have to be adapted (we will try this later)

You can do the same for the remaining SIDs (if slaves are connected). Assign different channels for independent sounds, or the same channel for layered sounds.

In order to ensure, that this setup is available again after power-on, the ensemble should be stored into the internal EEPROM (E001) or into BankStick (E002-E128):
<div><img src="midibox_sid/cs2/fs_ens_sav.gif" width="242" height="38" alt="Ens Save"></div>

Using the BankStick is the most preferred way, as the internal EEPROM will be overwritten on each firmware update. In other words: E001 is only intended as fallback solution for people who don't have a special BankStick ready for ensembles.

## The fun begins...

Let's play some notes on a keyboard (or from an external sequencer) for a first sound check:\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_osc1.mp3"#ffffff**

The intial lead patch sounds poor and lifeless, mainly because it plays only on a single oscillator. Let's make it more fat by using three oscillators! From the main page, press one of the rightmost select buttons to enter the patch root menu. From there, go into the OSC menu and select all three oscillators:
<div><img src="midibox_sid/cs2/fs_osc_sel.gif" width="242" height="38" alt="Osc selection"></div>

Now parameter changes will be applied on all three oscillators. Change the waveform to Pulse (can also be done with the dedicated Wave button of the Control Surface!):
<div><img src="midibox_sid/cs2/fs_osc_wav.gif" width="242" height="38" alt="Osc selection"></div>

Play some notes - it still doesn't sound fat. In distance - it sounds a little bit strange, because all oscillators are in sync:\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_osc2.mp3"#ffffff**

Let's get use of a "secret weapon": the detune parameter! :)
<div><img src="midibox_sid/cs2/fs_osc_det.gif" width="242" height="38" alt="Osc selection"></div>

Play some notes:\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_osc3.mp3"#ffffff**

Especially for this tune it makes sense to play two oscillators with a lower octave for more bass. So, change the transpose value to -12 within the OSC menu. Do this for OSC2 and OSC3 separately (note: you can quickly switch between the oscillators with the Page Up/Down button):
<div><img src="midibox_sid/cs2/fs_osc_trn.gif" width="242" height="38" alt="Osc selection"></div>

Play some notes - still boring, hm?\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_osc4.mp3"#ffffff**

But there are additional measures for ultimative fatness: the usage of detuned LFOs to modulate the pulsewidth. So - change into the LFO menu and enter different Depth/Rate values for LFO1, 2 and 3:
<div><img src="midibox_sid/cs2/fs_lfo_1.gif" width="434" height="38" alt="LFO1"></div>

<div><img src="midibox_sid/cs2/fs_lfo_2.gif" width="434" height="38" alt="LFO2"></div>

<div><img src="midibox_sid/cs2/fs_lfo_3.gif" width="434" height="38" alt="LFO3"></div>

Now change to the MOD menu to configure the source/target assignments:
<div><img class="lcd" src="midibox_sid/cs2/fs_mod_lfo1.gif" width="818" height="38" alt="LFO Mod"></div>

<div><img class="lcd" src="midibox_sid/cs2/fs_mod_lfo2.gif" width="818" height="38" alt="LFO Mod"></div>

<div><img class="lcd" src="midibox_sid/cs2/fs_mod_lfo3.gif" width="818" height="38" alt="LFO Mod"></div>

Note that:
- we are using MOD path 3, 4 and 5, since they are already prepared for LFO1, LFO2 and LFO3 (default Src1 assignments)
- we set the Inversion flag In2 for these MODs, so that the right audio channel will be modulated inverse to the left channel - this guarantees an even more fat sound! :-)
- we use the direct modulation connections for PW1 (Pulsewidth of OSC1), PW2 and PW3, assigned to left/right channel. Each oscillator gets its own LFO
- these modulation path connections can also be controlled from the modulation matrix of the control surface. For example, press the button of the fourth row and the button of the third column the same time in order to enable/disable the MOD3->PW1 connection.

The resulting sound:\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_osc5.mp3"#ffffff**

And here the final mix, where I added a stereo delay to the SID track + some drums:\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_osc5_fx.mp3"#ffffff**

Ok, let's store this new patch before it gets lost. Change to the SAV page and select a free patch slot, e.g. A002:
<div><img src="midibox_sid/cs2/fs_sav1.gif" width="242" height="38" alt="Save"></div>

Press the third selection button (below "do!") and give the patch a more or less meaningful name:
<div><img src="midibox_sid/cs2/fs_sav2.gif" width="242" height="38" alt="Save Name"></div>

Finally press SAVE to store the patch.

Now you could also select the same new patch for the other SID cores. Go back to the main page, select SID2, change patch with the main encoder, select SID3, change patch with the main encoder, select SID4, change patch with the main encoder. Ensure that all SIDs are assigned to the same MIDI channel. Lower the volume of your amp! Play a single note. Wow! Take a deep breath and play another note, this time maybe a little bit longer. Enjoy! (sorry, no sample available, as the sound of 24 SID oscillators is to massive for the MP3 format ;-)

## Filter experiments

Each SID provides an analog 12db multistate filter, which we want to investigate now. Change to the filter menu and activate the filter for all three oscillators:
<div><img src="midibox_sid/cs2/fs_fil_chn.gif" width="242" height="38" alt="Filter Channel"></div>

Switch the filter type to L (Lowpass), and change resonance and CutOff (from this menu, or with the dedicated rotary encoders/buttons of the control surface):
<div><img src="midibox_sid/cs2/fs_fil_cut.gif" width="242" height="38" alt="Filter CutOff"></div>

With the previously created PW modulated patch it should sound like this:\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_fil1.mp3"#ffffff**

Very static, no? So, let's modulate the filter cutoff frequency with an envelope. Change to the MOD menu and configure the MOD1 path like shown below:
<div><img class="lcd" src="midibox_sid/cs2/fs_mod_env1.gif" width="818" height="38" alt="ENV1 Mod"></div>

- ENV1 is used two times as modulation source - operator is 1+2, which means: the ENV modulation will be doubled
- depth is set to 128 for maximum modulation
- no inversion
- Fil target is assigned for Left/Right channel

Change to the ENV menu and change the parameters while playing some notes:
<div><img class="lcd" src="midibox_sid/cs2/fs_env1.gif" width="914" height="38" alt="ENV1"></div>

The cutoff frequency should be set to minimum (0), so that the envelope can control the whole 12bit range! Sound example for different filter types (Lowpass, Bandpass, Low/Bandpass, Highpass:\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_fil2.mp3"#ffffff**

The distortion of the filter which happens when all three oscillators are playing is one of the major features of the SID chip which makes it so unique. No emulation can ever reproduce this original sound!

## Arpeggiator

The lead engine provides 6 independent arpeggiators, but for the first experiments I recomment to use them with identical settings to avoid chaotic effects. So, change to the arp menu and select all oscillators:
<div><img src="midibox_sid/cs2/fs_arp1.gif" width="242" height="38" alt="Arp OSCs"></div>

Now turn on the arp (click on the button below "On"), and try out all parameters. Here an example setup:
<div><img src="midibox_sid/cs2/fs_arp2.gif" width="578" height="38" alt="Arp parameters"></div>

## Modulation

Now some words about one of the major features of MIDIbox SID V2: the operator based modulation matrix. We already made some experiments with modulation using LFOs and Envelopes, but this is just classic stuff which is available in most synths. The modulation concept of MBSID V2 allows to apply an operation on two modulation sources before the resulting waveform is forwarded to the modulation targets. This powerful approach is basically inspired from Waldorf synthesizers (Modifier concept).

We will try this out on a single oscillator. First the patch should be initialized to get a defined start. Press&Hold the SHIFT (formerly LINK) button and press the select button below "Ini" to get the default patch:
<div><img src="midibox_sid/cs2/fs_initpatch.gif" width="242" height="38" alt="Shift"></div>

Now activate the filter for all oscillators, set cutoff to 400 and resonance to 15:
<div><img src="midibox_sid/cs2/fs_mod1_cut.gif" width="242" height="38" alt="Filter"></div>

LFO1 should be set to following values (ensure that the Sync flag is set, so that the LFO restarts on a new note):
<div><img src="midibox_sid/cs2/fs_mod1_lfo1.gif" width="434" height="38" alt="LFO1"></div>

Configure ENV1 like shown below:
<div><img class="lcd" src="midibox_sid/cs2/fs_mod1_env1.gif" width="914" height="38" alt="ENV1"></div>

And finally the MOD matrix setup - set the values step by step in order to hear the changes:
<div><img class="lcd" src="midibox_sid/cs2/fs_mod1_mod3.gif" width="818" height="38" alt="ENV1"></div>

This is the result when LFO1 is played alone (Op=Sr1):\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_mod1_1.mp3"#ffffff**

Here ENV1 is played alone (Op=Sr2):\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_mod1_2.mp3"#ffffff**

And here LFO1 is multiplied by ENV1 (Op=1\*2), or in other words: the envelope controls the depth of LFO1:\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_mod1_3.mp3"#ffffff**

Finally the inversion flag for the right audio channel is set - it was never so easy to create nice stereo effects :-)\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_mod1_4.mp3"#ffffff**

Now let's try an unusual experiment: let's modulate the pitch of the oscillator with LFO2:
<div><img src="midibox_sid/cs2/fs_mod1_lfo2.gif" width="434" height="38" alt="LFO1"></div>

<div><img class="lcd" src="midibox_sid/cs2/fs_mod1_mod4.gif" width="818" height="38" alt="ENV1"></div>

And the LFO2 rate with the same waveform, which already controls the filter (MP3=output of modulation path 3), combined via XOR with the constant value 90:
<div><img class="lcd" src="midibox_sid/cs2/fs_mod1_mod5.gif" width="818" height="38" alt="ENV1"></div>

Resulting sound:\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_mod1_5.mp3"#ffffff**

*Warning: try different constant values - you will notice dramatic changes! Such binary combinations can keep you busy for hours! :-)*

There are hundreds of other possibilities for using the modulation matrix, especially with the binary operators. But illustrating them is very time consuming, therefore I will propably provide a bunch of examples in a special preset bank.

## Wavetable Sequencer

The Wavetable sequencer allows you to step through a list of values in order to control sound parameters. It's an alternative modulation method which can be used to generate customized waveforms, but also to play notes (enhanced arpeggiator). 4 (Lead) or 6 (Multi) sequencer tracks are available, which can be clocked independent from each other!

More details about the WT sequencer can be found in the [Lead Engine](midibox_sid_manual_l.html) chapter. Here we only want to get some practice, so let's start without the theoretical background knowledge.

Initialized the patch to get a defined start. Press&Hold the SHIFT (formerly LINK) button and press the select button below "Ini" to get the default patch:
<div><img src="midibox_sid/cs2/fs_initpatch.gif" width="242" height="38" alt="Shift"></div>

Select all oscillators, enter pulse waveform and change the detune parameter:
<div><img src="midibox_sid/cs2/fs_osc_det.gif" width="242" height="38" alt="Osc selection"></div>

Switch the filter type to L (Lowpass), and change resonance and CutOff (from this menu, or with the dedicated rotary encoders/buttons of the control surface):
<div><img src="midibox_sid/cs2/fs_fil_cut.gif" width="242" height="38" alt="Filter CutOff"></div>

Change to the WTC page and enter following configuration:
<div><img src="midibox_sid/cs2/fs_wt1.gif" width="482" height="38" alt="WTC"></div>

This will play the first track from $00 to $05 at speed 30. It will be looped (endless) restarting at $00. Parameter Assignment #4 stands for CutOff frequency. The parameter name will be displayed on screen while you are changing it. Feel free to try different parameters later.

Now change to the WTE page and edit the sequence for Track 1, which starts at $00:
<div><img src="midibox_sid/cs2/fs_wt2.gif" width="338" height="38" alt="WTC"></div>

Enter following sequence at the first track column, starting at position 0 (use the Page Up/Down button to change the position):

```
$00 = 18
$01 = 60
$02 = 30
$03 = 60
$04 = 40
$05 = 30
```

Resulting sequence:\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_wt1.mp3"#ffffff**

Now let's create a nice stereo effect: change WT1, so that it only controls the left audio channel:
<div><img src="midibox_sid/cs2/fs_wt3.gif" width="482" height="38" alt="WTC"></div>

And enter following values into the WT2 configuration, so that it controls the right audio channel and plays the same wavetable with an offset:
<div><img src="midibox_sid/cs2/fs_wt4.gif" width="482" height="38" alt="WTC"></div>

Resulting sequence:\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_wt2.mp3"#ffffff**

Now we add a WT track which plays notes:
<div><img src="midibox_sid/cs2/fs_wt5.gif" width="482" height="38" alt="WTC"></div>

Within the Wavetable Editor (WTE), enter following sequence at the third column:
<div><img src="midibox_sid/cs2/fs_wt6.gif" width="338" height="38" alt="WTC"></div>

<div><code><pre>
$40 = F-0
$41 = +++
$42 = F-1
$43 = +++
</pre></code></div>

*(Sidenote: you could also enter Ky0/Ky1 instead of F-0/F-1, so that the two notes are changing with the played chord)*

Resulting sequence:\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_wt3.mp3"#ffffff**

## Triggering

The Trigger Matrix allows to react on events, like Note On/Off, LFO overruns, ENV phases or the global clock. For a short introduction it should be sufficient to enhance the previously created patch by a trigger connection between LFO1 period (L1P) and WT step (W1S..W4S):
<div><img class="lcd" src="midibox_sid/cs2/fs_trg1.gif" width="1202" height="38" alt="TRG1"></div>

As the WT is normaly triggered by the global clock generator, this connection should be disabled:
<div><img class="lcd" src="midibox_sid/cs2/fs_trg2.gif" width="1202" height="38" alt="TRG2"></div>

Finally the WT speed of **all three used tracks WT1..WT3** should be set to 1, so that the L1P event steps the wavetable without predivider:
<div><img src="midibox_sid/cs2/fs_trg3.gif" width="482" height="38" alt="WTC"></div>

When LFO1 controls the pulsewidth of all three oscillators in addition, it results into following sound:\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_wt4.mp3"#ffffff**

Note that now the WT speed is directly controlled by LFO1. This means, that the modulation caused by this LFO is always in sync with the WT modulation. We can prove this by modulating the LFO1 rate and the pitch of all oscillators with ENV1 - enjoy the result! :-)\
**MP3**"http://www.ucapps.de/mp3/midibox_sid/mbsidv2_fs_wt5.mp3"#ffffff**

*to be continued...*

<!-- FOOTER -->
