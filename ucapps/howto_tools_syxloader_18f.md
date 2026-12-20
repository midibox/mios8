<!-- HEADER 3 Serge's SysEx Loader (PIC18F) -->

# Serge's SysEx Loader, PIC18F Version

Serge's comfortable SysEx Loader simplifies the up- and download of MIOS code and configuration data. In difference to MIDI-Ox, you don't have to take care for timings, but only need to load the .syx file and push the button.\
:-)
<div><img src="howto_tools/sysexbox_18f.gif" alt="Serge's SysEx Loader" width="576" height="451"></div>

## Download

<a href="https://miostools.midibox.org" target="_blank">The program can be downloaded from miostools.midibox.org</a>.

## Uploading a SysEx file

Just click the "Open SysEx file" button and select the .syx file you want to upload to the core. The SysEx format will be detected automatically and displayed at the right side. Click the "Send SysEx" button to send the file. The receive status will be displayed in the message box at the bottom.

## Downloading a SysEx file

Select the format type you want to request from your MIDIbox. E.g., if you want to get a MIDIbox SID patch, then select "MIDIbox SID Patch", the SID device ID (normaly 0) and the patch number. Click the "Request SysEx Dump" button and wait until the patch has been received. Thereafter click "Store SysEx File" to store the patch. Now you can load the new .syx file again and send it back to your box if you want.

Another example: if you want to make a backup of your BankStick, then select "MIOS 32k BankStick" (or 64k if you are using a bigger one), select the MIOS device ID of your core (normaly 0) and select the BankStick number (1). Click the "Request SysEx Dump" button and wait until all 32 blocks have been received. Thereafter store the .syx file.

## Device ID and Patch/Bank/Pattern number

Depending on the file format, you have additional options:
<table class="BOX" width="100%" align="CENTER" border width="500" cellspacing="2" cellpadding="3">
  <tr>
    <th> <span class="BIG">File content</span></th>
    <th> <span class="BIG">Options/Notes</span></th>
  </tr>
  <tr>
    <td> <span class="NORM">MIOS program memory</span></td>
    <td> <span class="NORM">MIOS Device ID from 0 to 127</span><br>
         <span class="CYAN">Core will be rebooted after up/download!</span></td>
  </tr>
  <tr>
    <td> <span class="NORM">MIOS EEPROM memory</span></td>
    <td> <span class="NORM">MIOS Device ID from 0 to 127</span><br>
         <span class="CYAN">Core will be rebooted after up/download!</span></td>
  </tr>
  <tr>
    <td> <span class="NORM">MIOS 32k BankStick</span></td>
    <td> <span class="NORM">MIOS Device ID from 0 to 127</span><br>
         <span class="NORM">BankStick Number from 1 to 8</span><br>
         <span class="CYAN">Core will be rebooted after up/download!</span></td>
  </tr>
  <tr>
    <td> <span class="NORM">MIOS 64k BankStick</span></td>
    <td> <span class="NORM">MIOS Device ID from 0 to 127</span><br>
         <span class="NORM">BankStick Number from 1 to 8</span><br>
         <span class="CYAN">Core will be rebooted after up/download!</span></td>
  </tr>
  <tr>
    <td> <span class="NORM">MIDIbox64 Bank</span></td>
    <td> <span class="NORM">MB64 ID from 0 to 7</span><br>
         <span class="NORM">Bank Number from 1 to 128</span></td>
  </tr>
  <tr>
    <td> <span class="NORM">MIDIbox64 Patch</span></td>
    <td> <span class="NORM">MB64 Device ID from 0 to 7</span><br>
         <span class="NORM">Patch Number from 1 to 128</span><br>
         <span class="NORM"><b>Note:</b> not supported by firmware yet!</span></td>
  </tr>
  <tr>
    <td> <span class="NORM">MIDIO128 Bank</span></td>
    <td> <span class="NORM">MIDIO128 Device ID from 0 to 7</span></td>
  </tr>
  <tr>
    <td> <span class="NORM">MIDIbox64E Bank</span></td>
    <td> <span class="NORM">MB64E Device ID from 0 to 7</span><br>
         <span class="NORM">Bank Number from 1 to 128</span></td>
  </tr>
  <tr>
    <td> <span class="NORM">MIDIbox64E Patch</span></td>
    <td> <span class="NORM">MB64E Device ID from 0 to 7</span><br>
         <span class="NORM">Patch Number from 1 to 128</span><br>
         <span class="NORM"><b>Note:</b> not supported by firmware yet!</span></td>
  </tr>
  <tr>
    <td> <span class="NORM">MIDIbox SID Patch</span></td>
    <td> <span class="NORM">SID Device ID from 0 to 127</span><br>
         <span class="NORM">Patch Number from 1 to 128</span></td>
  </tr>
  <tr>
    <td> <span class="NORM">MIDIbox SEQ Pattern</span></td>
    <td> <span class="NORM">MBSEQ Device ID from 0 to 127</span><br>
         <span class="NORM">Patch Number from 1 to 128</span></td>
  </tr>
  <tr>
    <td> <span class="NORM">MIDIbox CV Patch</span></td>
    <td> <span class="NORM">MBCV Device ID from 0 to 127</span><br>
         <span class="NORM">Patch Number from 1 to 128</span></td>
  </tr>
  <tr>
    <td> <span class="NORM">MIDIbox FM Patch</span></td>
    <td> <span class="NORM">MBFM Device ID from 0 to 127</span><br>
         <span class="NORM">Patch Number from 1 to 128</span><br>
         <span class="NORM"><b>Note:</b> future project, not available yet!</span></td>
  </tr>
</table>

These options always overwrite the values of the SysEx dump - means: if the loaded file contains device ID 0, you can select device ID 1, 2, 3, ... in order to send the dump to a core with another ID. The same does apply to the Patch/Pattern/Bank number (depending on the format). In this way you are able to copy contents between multiple cores or BankSticks without editing (or regenerating) the .syx file.

## Please Note:

This loader works only with MIOS based projects. For the discontinued PIC16F projects please use the [old version of the SysEx Loader](howto_tools_syxloader.html)

<!-- FOOTER -->
