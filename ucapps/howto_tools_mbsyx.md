<!-- HEADER 3 MIDIbox .syx configuration -->

*This page has been written for PIC18F452 firmwares based on [MIOS](mios.html). For old PIC16F projects see [this page](howto_tools_mbsyx_pic16f.html)*

# MIDIbox .syx configuration

Some MIOS applications like [MIDIbox64](midibox64.html), [MIDIbox64E](midibox64e_changelog.html), [MIDIbox MF](midibox_mf_changelog.html) and [MIDIO128](midio128_v2.html) are providing additional configuration possibilities which are part of a "Bank". In difference to the program code, such memory dumps can be uploaded on-the-fly during runtime, and some of the applications also allow to store the dumps in a [BankStick](mbhp_bankstick.html), so that you are able to switch between different setups very quickly.

There are two ways to edit the bank content. You can either use the mk_syx.pl or mk_midio128_syx script (part of the MIDIbox64/64E/MIDIO128 release package) for a text based configuration (the fastest way to customize a large number of settings), or you can use Serge's vmidibox editors which are described [here](howto_tools_syxedit.html) (GUI based configuration).

**Serge's editor doesn't support the new features of the PIC18F firmwares yet, therefore the method descriped here is the only way to get access over all possibilities!**
<table align="CENTER" cellspacing="20" cellpadding="0">
  <tr>
    <td><a href="mios_download.html" target="_blank"><img src="mios_studio/mios_studio_icon.png" width="128" height="128" alt="Link to MIOS Studio"></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> <a href="mios_studio.html" target="_blank">Download MIOS Studio</a> - this is a Juce based environment with MIOS specific tools which runs on PCs and Macs.</span></td>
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
</table>

Now start the SysEx tool of MIOS Studio 2, ensure that the delay between SysEx blocks is set to >= 750 mS, load the .syx file and press the SEND button:
<div><img src="mios_studio/mios_studio_sysex.png" width="863" height="529" alt="Now start the SysEx tool of MIOS Studio 2, ensure that the delay between SysEx blocks is set to >= 750 mS, load the .syx..."></div>

<!-- FOOTER -->
