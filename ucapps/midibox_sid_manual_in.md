<!-- HEADER 3 MIDIbox SID V2 User Manual --- Installation -->

**[Back to main page...](midibox_sid_manual.html)**

# MIDIbox SID V2

# User Manual --- Installation

## Initial Installation of the Master Core

- **1)** Burn the [MIOS Bootloader](mios_bootstrap.html) into the microcontroller with a PIC burner like [MBHP_BURNER](mbhp_burner.html). The .hex file can be found in the pic18f4685/burner directory of the [MIOS update package](mios_download.html).\
  If you purchased the PIC from <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV</a> or <a href="https://forum.midibox.org" target="_blank">Doc</a>, the PIC is already "pre-burned", so that the remaining code can be uploaded via MIDI (no PIC burner required)
- **2)** Install the latest [MIOS](mios.html) version with [MIOS Studio](mios_studio.html). The .hex file can be found in the [MIOS update package](mios_download.html) as well (pic18f4685/midi directory)
- **3)** Install the latest [midibox_sid_v2](mios_download.html) version with [MIOS Studio](mios_studio.html).
- **4)** Assumed that "blank" [BankSticks](mbhp_bankstick.html) are connected to the master core, the firmware will automatically start to format them. This will take some seconds. After formatting, you can upload the preset bank with your favourite SysEx tool (e.g. MIDI-Ox), which is located in the presets/ directory of the midibox_sid_v2 package.

## Initial Installation of Slave Cores

- **1)** Burn the [MIOS Bootloader](mios_bootstrap.html) into the microcontroller if this hasn't been done yet. If your burning software allows to change the PIC ID header, use:
  - *0000000000000001* for the first slave
  - *0000000000000002* for the second slave
  - *0000000000000003* for the third slave

  <span class="LI">Don't worry if you don't find an appr. entry field - you can change the ID later once MIOS has been installed.</span>
- **2)** Install the latest [MIOS](mios.html) version with [MIOS Studio](mios_studio.html)
- **3)** if the MIOS device ID hasn't been adapted during bootloader installation, you have to do this now. Download the "change_id" application at the [MIOS Download](mios_download.html) section, and upload following .hex files with [MIOS Studio](mios_studio.html):
  - *device_id_01.hex* for the first slave
  - *device_id_02.hex* for the second slave
  - *device_id_03.hex* for the third slave
- **4)** Install the latest [midibox_sid_v2](mios_download.html) version with [MIOS Studio](mios_studio.html).

**IMPORTANT:** a bidirectional MIDI connection is required to upload code to a slave. Normaly the MIDI Out port of your MIDIbox SID V2 is only connected to the master core. There are two possibilities to connect this to your MIDI interface:
- **a)** temporary plug the slave PIC into the socket of the master core. Thats the most simple solution, especially because you are using a "known-working infrastructure" if you already uploaded code to the master PIC successfully
- **b)** change the MIDI wiring within your MIDIbox. It heavily depends on how your hardware looks like. E.g., on the <a href="https://www.midibox.org/dokuwiki/wilba_mb_6582" target="_blank">MB-6582 board</a> you will find some jumpers which allow you to change the MIDI Out port routing.

## Updating Firmware to a new Version

Thats easy: just upload the new [midibox_sid_v2](mios_download.html) release to the master core with [MIOS Studio](mios_studio.html).

Once this firmware is booting, and the version number is displayed, press&hold the MENU button of your [Control Surface](midibox_sid_manual_hw.html) to "clone" the new firmware to the slaves via CAN interface.

<!-- FOOTER -->
