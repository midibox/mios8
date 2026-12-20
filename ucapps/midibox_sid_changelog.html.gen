HEADER 3 ChangeLog of MIDIbox SID V2

<CENTER><H1>MIDIbox SID V2 Change Log</H1></CENTER>
<CENTER><H3>Last Release: 2023-11-04</H3></CENTER>

<IMG SRC="images/1x1dot.gif" height=5 ALT=""><BR>

<P CLASS=DESC>Current firmware, schematics, additional infos are located at <A HREF="midibox_sid.html">http://www.uCApps.de/midibox_sid.html</A>.</P>

<IMG SRC="images/1x1dot.gif" height=10 ALT=""><BR>

<UL CLASS=CL>

<IMG SRC="images/1x1dot.gif" height=20 ALT=""><BR>
<LI><I>V2.046</I>
  <UL CLASS=CL>
    <LI> adapted MIDI synchronisation handling to newer LogicX versions:
      <UL CLASS=CL>
        <LI> SPP not considered anymore
        <LI> fast back-to-back Stop->Continue won't sporadically stop the sequencer anymore
      </UL>

   <LI> UI change: if already selected bassline or drum sequence is selected again with the
     matrix buttons, it will be disabled

   <LI> MB6582 frontpanel: swapped left/right button so that it matches
     with frontpanel labels
  </UL>
</LI>

<IMG SRC="images/1x1dot.gif" height=20 ALT=""><BR>
<LI><I>V2.045</I>
  <UL CLASS=CL>
   <LI> current instrument can now be selected via SysEx (see doc/mbsidv2_sysex_implementation.txt)

   <LI> support for FPGASID (has to be enabled with DEFAULT_ENABLE_FPGASID switch in setup_*.asm)
  </UL>
</LI>

<IMG SRC="images/1x1dot.gif" height=20 ALT=""><BR>
<LI><I>V2.044</I>
  <UL CLASS=CL>
   <LI> This version got an improved rotary encoder handling.<BR>
     Please update to MIOS V1.9h before uploading the application, otherwise the improvements
     won't be effective.

   <LI> swapped behaviour of ENC speed control again, so that encoders are at fast speed
     by default, and slow if SHIFT button pressed.<BR>
     This behaviour can now be alternated in your setup_*.asm file by changing
     the DEFAULT_SHIFT_SPEED_CONTROL_MODE option

   <LI> implemented special encoder testmode which can be enabled with
     DEFAULT_TESTMODE_ENC_SPEED in the setup_*.asm file

   <LI> envelopes are now released properly when a note is played via the SysEx editor
     (or with the PLAY button)

   <LI> added new "SuperSaw" detune mode which has been created by Lis0r.<BR>
     In distance to the normal (legacy) mode, results are much better especially on
     higher detune values!<BR>
     The detune mode (DtM) can be selected in the OSC page for lead engine patches, and
     in the O23 page for bassline patches.
  </UL>
</LI>

<IMG SRC="images/1x1dot.gif" height=20 ALT=""><BR>
<LI><I>V2.043</I>
  <UL CLASS=CL>
   <LI> fixed NRPN handling for Multi patches

   <LI> implemented CCs for Bassline/Drum/Multi Engine<BR>
     See doc/mbsidv2_cc_chart.txt for available CCs

   <LI> display updated when the patch name has been changed from external
  </UL>
</LI>

<IMG SRC="images/1x1dot.gif" height=20 ALT=""><BR>
<LI><I>V2.042</I>
  <UL CLASS=CL>
  <LI> new SysEx commands to support the Lemur Editor

  <LI> MIDI Clock is now optionally sent with the "Out" option of the Ensemble Clk page.

  <LI> default encoder mode is "DETENTED3" now, since it works better for most encoders
    available on the market

  <LI> swapped behaviour of ENC speed control: encoder now at fast speed if SHIFT button is pressed
  </UL>
</LI>

<IMG SRC="images/1x1dot.gif" height=20 ALT=""><BR>
<LI><I>V2.041</I>
  <UL CLASS=CL>
    <LI>corrected sysex handling for MIOS Studio SysEx Librarian
  </UL>
</LI>

<IMG SRC="images/1x1dot.gif" height=20 ALT=""><BR>
<LI><I>V2.040</I>
  <UL CLASS=CL>
    <LI>fixed SysEx patch write issue which happened when patches were received
    with the common format (e.g. preset patches)
  </UL>
</LI>

<IMG SRC="images/1x1dot.gif" height=20 ALT=""><BR>
<LI><I>V2.039</I>
  <UL CLASS=CL>
  <LI> LFO MIDI Clock Sync has been overworked, it now supports 32 different
    rates from 16 bars to 1/32 notes including triple and dotted delays!<BR>

    If the CSn flag enabled the available rates are:<BR>
    0=LFO disabled, 8=16 bars, 16=14 bars, 24=12 bars, 32=10 bars,
    40=9 bars, 48=8 bars, 56=7 bars, 64=6 bars, 72=5 bars, 80=4 bars,
    88=3.5 bars, 96=3 bars, 104=2.5 bars, 112=2 bars, 120=1.5 bars,
    128=1 bar, 136=1/2., 144=1/1T, 152=1/2, 160=1/4., 168=1/2T,
    176=1/4, 184=1/8., 192=1/4T, 200=1/8, 208=1/16., 216=1/8T,
    224=1/16, 232=1/32., 240=1/16T, 248=1/32<BR>

   Note that in MIDI Sync mode, the LFO Delay won't work because
    the appr. resource is used as MIDI clock counter.

  <LI> current bank and patch number won't be changed anymore on direct RAM
    access via SysEx
  </UL>
</LI>

<IMG SRC="images/1x1dot.gif" height=20 ALT=""><BR>
<LI><I>V2.0RC1 .. RC38</I>
  <UL>
    <LI>Please read the README.txt and CHANGELOG.txt file of the package!</LI>
  </UL>
</LI>

</UL>

FOOTER
