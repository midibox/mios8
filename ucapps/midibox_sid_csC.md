<!-- HEADER 3 MIDIbox SID -->

# MIDIbox SID Control Surface Step C

<center><img src="midibox_sid/midibox_sid_cs1.jpg" width="575" height="283"></center>

**WARNING:** This tutorial describes features of MIDIbox SID V1 - they are partly handled on a different way in MIDIbox SID V2. More details can be found in the [MBSID V2 User Manual](midibox_sid_manual.html).

## Resources

- **Firmware**: see the [MIOS download](mios_download.html) page.
- **Connection diagram for buttons & encoders**: [mbsid_din_default.pdf](midibox_sid_cs/mbsid_din_default.pdf)
- **Connection diagram for LEDs**: [mbsid_dout_default.pdf](midibox_sid_cs/mbsid_dout_default.pdf)
- **Connection diagram for the power wiring**: [mbhp_4xsid_c64_psu_optimized.pdf](mbhp/mbhp_4xsid_c64_psu_optimized.pdf)
- **More Photos**: <a href="http://www.midibox.org/midibox_sid_photos/" target="_blank">midibox_sid_photos/</a>
- **Panel template**: [mbsid_panel.fpd](midibox_sid_cs/mbsid_panel.fpd) - can be edited with Frontpanel Designer, available at <a href="http://www.schaeffer-apparatebau.de" target="_blank">Schaeffer Apparatebau</a> (\*)
- **Panel template**: [mbsid_panel2fix.dwg](midibox_sid_cs/mbsid_panel2fix.dwg) - the same in Autocad 2000 format (thanks to Klingen and Thomas)

<center><img src="midibox_sid_cs/sid_csC_panel.gif" width="574" height="186"></center>

<center><img src="midibox_sid/midibox_sid_cs_inside.jpg" width="575" height="520"></center>

(\*) **Please note:** in [MIDIbox SID V2](midibox_sid_v2_wishlist.html), the LINK/CC/EDIT buttons got a new/modified function! The LINK button has the purpose of a SHIFT button (the MIDI link is obsolete, since MIDIbox Link has been replaced by [MBNet](midibox_network.html)). In addition, it displays a special configuration page, which for example allows you to switch between left and right SID channel. The CC button is used for "Page Up" (increments OSC/LFO/ENV/MOD/TRG/KNB), and the Edit button is used for "Page Down" (decrements OSC/LFO/ENV/MOD/TRG/KNB). SHIFT+CC and SHIFT+EDIT still switch the CC/Edit function like before (means: the two LED labels are still valid).\
This changed behaviour should be considered when labling a new front panel

*Frequently asked question: are LEDrings required for the endless rotary encoders or not?*\
**Answer:** no, LEDrings are not supported and not required for the MIDIbox SID application. When you turn an encoder, or press a button, the LCD will automatically jump to the menu entry which belongs to the parameter you are tweaking. LEDrings wouldn't give you more information - even worse - they would be too confusing, since the purpose of an encoder can change depending on the functional bank which is selected (e.g. in the oscillator section). Last but not least building the hardware would be more difficult (think about all the cables...)

Here a YouTube video which demonstrates the usage:
<div><object width="425" height="350"><param name="movie" value="http://www.youtube.com/v/lnTh4e0b-ic"><embed src="http://www.youtube.com/v/lnTh4e0b-ic" type="application/x-shockwave-flash" width="600" height="350"></embed></object></div>

<!-- FOOTER -->
