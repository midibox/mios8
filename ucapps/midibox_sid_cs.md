<!-- HEADER 3 MIDIbox SID Control Surface -->

# MIDIbox SID Control Surface

### Created 2003

<div><img src="midibox_sid_cs/mini_unit.jpg" width="550" height="233"></div>

**WARNING:** This tutorial describes features of MIDIbox SID V1 - they are partly handled on a different way in MIDIbox SID V2. More details can be found in the [MBSID V2 User Manual](midibox_sid_manual.html).

The intention behind the minimal MIDIbox SID Control surface was to provide a flexible menu navigation for a fast access to all parameters. It doesn't allocate too much memory so that enough program space is still free for even more sound features, and it supports various hardware options, so that users can decide how much money (and panel area) they want to spent for their SID synthesizer.

If you haven't read the [introduction of MIOS](mios.html) yet, you should do it now, because the control unit is only supported by the PIC18F version of MIDIbox SID. There is no way to integrate something similar into the PIC16F version due to the limitations of this product family. Therefore the PIC16F based cores can only be used as pure sound devices whose parameters are soley controllable via MIDI. However, a later version of the control surface will provide a [link](midibox_link.html) to PIC16F (and PIC18F) cores so that several MIDIbox SIDs running with the older chip can be accessed from the PIC18F control unit.

<!-- TOC -->

## Plans

Current implementation status:
- [**Step A:**](midibox_sid_cs.html) *done* - a minimal control unit w/ some navigations buttons and an optional rotary encoder for data entry
- [**Step B:**](midibox_sid_csB.html) *done* - the possibility to control up to 4 SIDs from the control surface
- [**Step C:**](midibox_sid_csC.html) *done* - the [complete control surface](midibox_sid/mbsid_surface4.gif)

## Hardware options

Currently following options are provided. They have to be configured in the **main.asm** file of the [application source code](mios_download.html):
- **2x40 LCD** <img src="midibox_sid_cs/2x40.gif" alt="2x40 option" width="482" height="38">\
  **SCHEMATIC:** With rotary encoder ([2x40_enc.pdf](midibox_sid_cs/2x40_enc.pdf)) or Inc/Dec buttons ([2x40_b.pdf](midibox_sid_cs/2x40_b.pdf)), one menu and 10 selection buttons.
- **2x20 LCD** <img src="midibox_sid_cs/2x20.gif" alt="2x20 option" width="242" height="38">\
  **SCHEMATIC:** With rotary encoder ([2x20_enc.pdf](midibox_sid_cs/2x20_enc.pdf)) or Inc/Dec buttons ([2x20_b.pdf](midibox_sid_cs/2x20_b.pdf)), one menu and 5 selection buttons.
- **2x16 LCD** <img src="midibox_sid_cs/2x16.gif" alt="2x16 option" width="194" height="38">\
  **SCHEMATIC:** With rotary encoder ([2x16_enc.pdf](midibox_sid_cs/2x16_enc.pdf)) or Inc/Dec buttons ([2x16_b.pdf](midibox_sid_cs/2x16_b.pdf)), one menu and 4 selection buttons.

I will use a 2x20 LCD for my own control surface, since a 2x40 is too big for the panel, and not necessary anyhow due to the additional encoders. With the complete setup the data entry unit is still usefull for editing wavetables and for further configurations (MIDI channel, patch number, patch name, etc...)

## Menu navigation

The menu navigation is based on inspirations from the VST control feature of Logic Control and the menu handling of my HP48 calculator ;-)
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

## Meaning of the parameters

Here a short introduction of the available parameters. Note that upcoming versions of MIDIbox SID could provide even more which are not listed here!
<table cellspacing="20" cellpadding="0">
  <tr>
    <td><img src="midibox_sid_cs/main1.gif" width="242" height="38" alt="In the main section you can select between several submenus: OSC (oscillators), FIL (filters), LFO (low frequency..."></td>
    <td class="gap"></td>
    <td><span class="NORM">In the main section you can select between several submenus: <b>OSC</b> (oscillators), <b>FIL</b> (filters), <b>LFO</b> (low frequency oscillators), <b>ENV</b> (envelopes), <b>MOD</b> (modulation matrix), ...</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/main2.gif" width="242" height="38" alt="WT (wavetables), CFG (configuration), SAV (save patch)"></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>WT</b> (wavetables), <b>CFG</b> (configuration), <b>SAV</b> (save patch)</span></td>
  </tr>
</table>

## OSC submenu

<table cellspacing="20" cellpadding="0">
  <tr>
    <td><img src="midibox_sid_cs/osc1.gif" width="242" height="38" alt="OSC selects the oscillator(s)."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>OSC</b> selects the oscillator(s). The parameters right to this item are displayed accordingly. If more than one oscillator is selected, only the values of the first will be displayed, but the values of all selected will be changed.<br><b>WAV</b> stands for waveform, <b>S/R</b> for Sync/Ringmodulation, <b>Del</b> for Delay, <b>Atk</b> for Attack.</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/osc2.gif" width="242" height="38" alt="Dec Decay, Sus Sustain, Rel Release, PRnl Pitch Range, Trn Transpose"></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Dec</b> Decay, <b>Sus</b> Sustain, <b>Rel</b> Release, <b>PRnl</b> Pitch Range, <b>Trn</b> Transpose</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/osc3.gif" width="242" height="38" alt="Trn Transpose, Fin Finetune, Por Portamento Rate, Arp Arpeggiator Rate, PW Pulsewidth"></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Trn</b> Transpose, <b>Fin</b> Finetune, <b>Por</b> Portamento Rate, <b>Arp</b> Arpeggiator Rate, <b>PW</b> Pulsewidth</span></td>
  </tr>
</table>

## FIL submenu

<table cellspacing="20" cellpadding="0">
  <tr>
    <td><img src="midibox_sid_cs/fil1.gif" width="242" height="38" alt="Chn Channels which are assigned to the filter, Cut Cutoff Frequency, Res Resonance, Mod Mode (L: Lowpass, B: Bandpass, H..."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Chn</b> Channels which are assigned to the filter, <b>Cut</b> Cutoff Frequency, <b>Res</b> Resonance, <b>Mod</b> Mode (<b>L</b>: Lowpass, <b>B</b>: Bandpass, <b>H</b> Highpass)</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/fil2.gif" width="242" height="38" alt="Ext activates filter also for the audio input, 3Of disables the 3rd oscillator."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Ext</b> activates filter also for the audio input, <b>3Of</b> disables the 3rd oscillator.</span></td>
  </tr>
</table>

## LFO submenu

<table cellspacing="20" cellpadding="0">
  <tr>
    <td><img src="midibox_sid_cs/lfo1.gif" width="242" height="38" alt="LFO selects 1 of 6 LFOs, Wav selects the waveform (Sin since, Tri Triangle, Saw Saw, Pul Pulse), Rte LFO rate, Dep LFO..."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>LFO</b> selects 1 of 6 LFOs, <b>Wav</b> selects the waveform (<b>Sin</b> since, <b>Tri</b> Triangle, <b>Saw</b> Saw, <b>Pul</b> Pulse), <b>Rte</b> LFO rate, <b>Dep</b> LFO depth, <b>Syn</b> synchronization to note events (<b>no</b> unsynced, <b>All</b> to all notes, <b>Asn</b> to assigned notes of the same channel)</span></td>
  </tr>
</table>

## ENV submenu

<table cellspacing="20" cellpadding="0">
  <tr>
    <td><img src="midibox_sid_cs/env1.gif" width="242" height="38" alt="ENV selects 1 of 2 envelopes"></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>ENV</b> selects 1 of 2 envelopes</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/env2.gif" width="242" height="38" alt="Dep envelope depth, Atk Attack, Dec Decay, Sus Sustain, Rel Release"></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Dep</b> envelope depth, <b>Atk</b> Attack, <b>Dec</b> Decay, <b>Sus</b> Sustain, <b>Rel</b> Release</span></td>
  </tr>
</table>

## MOD submenu

<table cellspacing="20" cellpadding="0">
  <tr>
    <td><img src="midibox_sid_cs/mod1.gif" width="242" height="38" alt="Mod selects the modulation target: O[123]P OSC1/2/3 pitch, O[123]W OSC1/2/3 pulsewidth, Fil filter"></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Mod</b> selects the modulation target: <b>O[123]P</b> OSC1/2/3 pitch, <b>O[123]W</b> OSC1/2/3 pulsewidth, <b>Fil</b> filter</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/mod2.gif" width="242" height="38" alt="With E1, E2, L1, L2, L3, L4, L5, L6 the modulation sources (envelopes and LFOs) can be assigned to the selected targets."></td>
    <td class="gap"></td>
    <td><span class="NORM">With <b>E1</b>, <b>E2</b>, <b>L1</b>, <b>L2</b>, <b>L3</b>, <b>L4</b>, <b>L5</b>, <b>L6</b> the modulation sources (envelopes and LFOs) can be assigned to the selected targets.</span></td>
  </tr>
</table>

## WT submenu

<table cellspacing="20" cellpadding="0">
  <tr>
    <td><img src="midibox_sid_cs/wt2.gif" width="242" height="38" alt="Pos selects wavetable entry, Mod the mode (Ply: Play, Jmp: Jump, End end). #1, #2 and #3 are the parameters which are..."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Pos</b> selects wavetable entry, <b>Mod</b> the mode (<b>Ply</b>: Play, <b>Jmp</b>: Jump, <b>End</b> end). <b>#1</b>, <b>#2</b> and <b>#3</b> are the parameters which are modified with every step.</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/wt3.gif" width="242" height="38" alt="Rte the play rate (speed) of the wavetable, CC1-3 the CC values which are modified by the wavetable sequencer"></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Rte</b> the play rate (speed) of the wavetable, <b>CC1-3</b> the CC values which are modified by the wavetable sequencer</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/wt4.gif" width="242" height="38" alt="Btw.: since it's difficult to remember all available CC numbers, the CC parameter string will be displayed when you modify..."></td>
    <td class="gap"></td>
    <td><span class="NORM">Btw.: since it's difficult to remember all available CC numbers, the CC parameter string will be displayed when you modify the number</span></td>
  </tr>
</table>

## CFG submenu

<table cellspacing="20" cellpadding="0">
  <tr>
    <td><img src="midibox_sid_cs/cfg1.gif" width="242" height="38" alt="Chn MIDI channel, Dev Device ID (only the ID of the control surface can be changed here!), Nam Patch Name, Vol volume, Ply..."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Chn</b> MIDI channel, <b>Dev</b> Device ID (only the ID of the control surface can be changed here!), <b>Nam</b> Patch Name, <b>Vol</b> volume, <b>Ply</b> Play mode (<b>Mon</b> mono, <b>Leg</b> legato, <b>WTS</b> Notes only controlled by Wavetable sequencer, <b>Pol</b> Poly)</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/cfg2.gif" width="242" height="38" alt="SuK SusKey on/off, Clk Clock sources (Int all targets clocked from internal, else combinations of: W: Wavetable, L: LFOs, E..."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>SuK</b> SusKey on/off, <b>Clk</b> Clock sources (<b>Int</b> all targets clocked from internal, else combinations of: <b>W:</b> Wavetable, <b>L:</b> LFOs, <b>E:</b> Envelopes are clocked from external), <b>VCC</b> CC number assigned to velocity, <b>VIn</b> Init value, <b>VDp</b> Depth</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/cfg3.gif" width="242" height="38" alt="MCC CC number assigned to the modulation wheel, MIn Init value, MDp Depth, ACC CC number assigned to the aftertouch, MIn..."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>MCC</b> CC number assigned to the modulation wheel, <b>MIn</b> Init value, <b>MDp</b> Depth, <b>ACC</b> CC number assigned to the aftertouch, <b>MIn</b> Init value</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/cfg4.gif" width="242" height="38" alt="ADp Aftertouch depth"></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>ADp</b> Aftertouch depth</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/cfg5.gif" width="242" height="38" alt="When you select the Nam item, an edit screen will appear which allows you to change the patch name"></td>
    <td class="gap"></td>
    <td><span class="NORM">When you select the <b>Nam</b> item, an edit screen will appear which allows you to change the patch name</span></td>
  </tr>
</table>

## Top Screen

<table cellspacing="20" cellpadding="0">
  <tr>
    <td><img src="midibox_sid_cs/top1.gif" width="242" height="38" alt="Press the enter button twice to reach the top screen."></td>
    <td class="gap"></td>
    <td><span class="NORM">Press the enter button twice to reach the top screen. Here you can select the patch with the rotary encoder. Additional informations: <b>P</b> Patch number, <b>C</b> MIDI Channel, <b>1234</b> selected SIDs</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/top2.gif" width="242" height="38" alt="Note: patch number as well as parameter changes will be forwarded to all selected SIDs"></td>
    <td class="gap"></td>
    <td><span class="NORM">Note: patch number as well as parameter changes will be forwarded to all selected SIDs</span></td>
  </tr>
</table>

(\*) **Please note:** in [MIDIbox SID V2](midibox_sid_v2_wishlist.html), the LINK/CC/EDIT buttons got a new/modified function! The LINK button has the purpose of a SHIFT button (the MIDI link is obsolete, since MIDIbox Link has been replaced by [MBNet](midibox_network.html)). In addition, it displays a special configuration page, which for example allows you to switch between left and right SID channel. The CC button is used for "Page Up" (increments OSC/LFO/ENV/MOD/TRG/KNB), and the Edit button is used for "Page Down" (decrements OSC/LFO/ENV/MOD/TRG/KNB). SHIFT+CC and SHIFT+EDIT still switch the CC/Edit function like before (means: the two LED labels are still valid).\
This changed behaviour should be considered when labling a new front panel

## Wanna tweak more?

[...then continue here...](midibox_sid_csB.html)

<!-- FOOTER -->
