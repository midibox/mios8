<!-- HEADER 3 MIDIbox .syx configuration (PIC16F) -->

*This page has been written for the old PIC16F877/PIC16F874 firmwares. For newer MIOS based PIC18F projects see [this page](howto_tools_mbsyx.html)*

# MIDIbox .syx configuration

Some MIDIbox applications like [MIDIbox Plus](midibox_plus.html), [MIDIbox64](midibox64.html), [MIDIbox64E](midibox64e_changelog.html), [MIDIbox MF](midibox_mf_changelog.html) and [MIDIO128](midio128_v2.html) are providing additional configuration possibilities which are part of a "Bank". In difference to the program code, such memory dumps can be uploaded on-the-fly during runtime, and some of the applications also allow to store the dumps in a [BankStick](mbhp_bankstick.html), so that you are able to switch between different setups very quickly.

There are two ways to edit the bank content. You can either use the [mk_syx](midibox/mk_syx.zip) or mk_midio128_syx script for a text based configuration (the fastest way to customize a large number of settings), or you can use Serge's vmidibox editors which are described [here](howto_tools_syxedit.html) (GUI based configuration).
<table align="CENTER" cellspacing="20" cellpadding="0">
  <tr>
    <td><a href="https://www.midiox.com" target="_blank"><img src="images/moxtitle.gif" width="160" alt="Link to the MIDI-OX site"></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Download MIDI-OX from <a href="https://www.midiox.com" target="_blank">this site</a>.</span></td>
  </tr>
  <tr>
    <td><a href="https://www.perl.com" target="_blank"><img src="images/lcamel.gif" width="72" height="81" alt="Link to the perl.com"></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Download perl if it isn't installed on your computer.<br>Unix users: it comes mostly with your distribution.<br>Windows users: take <a href="https://www.activestate.com/products/perl/" target="_blank">Active Perl</a>.<br>Mac users: take <a href="http://www.macperl.com/" target="_blank">MacPerl</a></span></td>
  </tr>
  <tr>
    <td><a href="howto_tools/mbsyx1.gif"><img src="howto_tools/mbsyx1.gif" width="160" alt="Open a .ini file with your favourite text editor and change the settings for your needs."></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Open a .ini file with your favourite text editor and change the settings for your needs.</span></td>
  </tr>
  <tr>
    <td><a href="howto_tools/mbsyx2.gif"><img src="howto_tools/mbsyx2.gif" width="160" alt="Open a shell and change to the directory which contains the .ini file."></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Open a shell and change to the directory which contains the .ini file. Start the mk_syx.pl script with <i>perl mk_syx.pl [ini-file]</i>.<br>Example: <i>perl mk_syx.pl midibox64.ini</i></span></td>
  </tr>
  <tr>
    <td><a href="howtosysex/snap1.gif"><img src="howtosysex/snap1.gif" width="160" alt="Now Start MIDI-OX and configure the MIDI In/Out Ports."></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Now Start MIDI-OX and configure the MIDI In/Out Ports.</span></td>
  </tr>
  <tr>
    <td><a href="mios/bootstrap_sysex0.gif"><img src="mios/bootstrap_sysex0.gif" width="160" alt="Ensure that the datastream from the MIDI In port is not forwarded to the MIDI Out port in order to avoid a feedback loop!"></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Ensure that the datastream from the MIDI In port is not forwarded to the MIDI Out port in order to avoid a feedback loop! Deselect the Auto-switch in the lower left corner before selecting a MIDI In/Out port so that this connection will not be done automatically. Check the port mapping at the right side: the MIDI In port should not appear in the list!</span></td>
  </tr>
  <tr>
    <td><a href="howtosysex/snap2.gif"><img src="howtosysex/snap2.gif" width="160" alt="Ensure that SysEx is enabled."></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Ensure that SysEx is enabled.</span></td>
  </tr>
  <tr>
    <td><a href="howtosysex/snap3.gif"><img src="howtosysex/snap3.gif" width="160" alt="Start the SysEx tool."></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Start the SysEx tool.</span></td>
  </tr>
  <tr>
    <td><a href="howtosysex/snap4.gif"><img src="howtosysex/snap4.gif" width="160" alt="Go into the configure menu."></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Go into the configure menu.</span></td>
  </tr>
  <tr>
    <td><a href="howto_tools/midiox_mbsyx_setup.gif"><img src="howto_tools/midiox_mbsyx_setup.gif" width="160" alt="IMPORTANT: the SysEx tool configuration is different to the configuration required for the Bootstrap Loader!"></a></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>IMPORTANT:</b> the SysEx tool configuration is <b>different</b> to the configuration required for the <a href="mios_bootstrap.html">Bootstrap Loader</a>! For a bank upload, the Low Level Output Buffer has to be configured to : Size = 1 Byte, Delay = 20 ms!</span></td>
  </tr>
  <tr>
    <td><a href="howto_tools/mbsyx3.gif"><img src="howto_tools/mbsyx3.gif" width="160" alt="Load the .syx file"></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Load the .syx file</span></td>
  </tr>
  <tr>
    <td><a href="howtosysex/snap7.gif"><img src="howtosysex/snap7.gif" width="160" alt="Send it to the MIDIbox/MIDIO."></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Send it to the MIDIbox/MIDIO.</span></td>
  </tr>
</table>

<!-- FOOTER -->
