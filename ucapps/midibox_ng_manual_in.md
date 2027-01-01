<!-- HEADER 3 MIDIbox NG User Manual --- Installation -->

**[Back to main page...](midibox_ng_manual.html)**

# MIDIbox NG

# User Manual --- Installation

The MIDIbox NG firmware is released as a precompiled binary, which can be easily updated via USB MIDI by using MIOS Studio. Details about the bootloader are explained [here](mios32_bootstrap_newbies.html).

## Step by Step

- it's assumed that you already tested the USB MIDI communication by pressing the Query button in [MIOS Studio](mios_studio.html) as explained in the [Bootloader page](mios32_bootstrap_newbies.html) - you should get some informations about the chip and the running application.\
  If this procedure sounds unfamiliar to you, please follow the hardware test procedure first as explained in the [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) resp. [MBHP_CORE_LPC17](mbhp_core_lpc17.html) page.
- download the latest midibox_ng_v1\_\* release package from the [MIOS32 Download Page](mios32_download.html).
- unzip the .zip archive.
- load the project.hex file of your core module (located in the MBHP_CORE_STM32F4, MBHP_CORE_LPC17 or MBHP_CORE_STM32 directory) with the "Hex Upload" window of MIOS Studio and press the Start button.
- the new firmware will be transfered to your MIDIbox.
- once the "Upload completed" message is displayed by MIOS Studio (after ca. 20..30 seconds), your MIDIbox will reboot, and the new firmware will be started.

Now you could start to explore the capabilities of MIDIbox NG by going through the [First Steps](midibox_ng_manual_fs.html) chapter, and/or you could try out some premade configurations which are part of the release package, and located in the cfg directory.

## Working under Windows?

MIDIbox NG enables 4 USB MIDI ports. Unfortunately some windows versions can't handle this correctly: MIDI is stucking sometimes, Filebrowser operations are failing, etc.

In order to overcome this issue, sometimes it helps to install the GM5 USB MIDI driver, which can be downloaded from the [MIOS32 Download page](mios32_download.html).

Unfortunately the GM5 driver can cause new issues if multiple cores are connected. And users reported that it doesn't work stable under Windows XP. In such cases it's recommended to force the usage of a single USB port which solves the MIDI transfer issues with the drawback of the reduced functionality.

So: if you notice MIDI transfer issues, please enable the single_usb option with the [MIOS32 Bootloader](mios32_bootstrap_newbies.html) update application.

## Working under MacOS?

The USB MIDI implementation of MacOS is perfectly working, regardless of the number of USB MIDI ports!

So far we only noticed a minor issue when an app changes the number of USB MIDI ports or the device name. Such changes won't be taken over automatically, instead you've to delete the old interface description in the Audio-MIDI-Setup:
- start the Audio-MIDI-Setup of MacOS (e.g. search for "audio-midi" with Spotlight)
- disconnect the core module from USB
- delete the interface in the Audio-MIDI-Setup
- connect the core module to USB again

Thereafter you should see an interface with the new names and the right number of USB MIDI Ports:
<a href="mios32/macos_midi_setup.png"><img class="full" src="mios32/macos_midi_setup.png" width="1528" height="452" alt="Thereafter you should see an interface with the new names and the right number of USB MIDI Ports"></a>

<!-- FOOTER -->
