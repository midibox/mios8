# MIDIbox64 Change Log

## MIDIbox64 V2.4f

- corrected SNAPSHOT_AT_POWERON option takes optional DIN SR mapping
  into account

## MIDIbox64 V2.4e

- corrected SNAPSHOT_AT_POWERON option (current pot/button positions are
  sent as intended)

## MIDIbox64 V2.4d

- mk_syx now part of the release package
  (-> tools/mk_syx directory)

- added some meta handler examples
  (-> meta_examples directory)

## MIDIbox64 V2.4c

- Update for MIOS V1.9g
  No change in application itself.

## MIDIbox64 V2.4b

- Application can now be compiled for PIC18F4620 as well.
  No change in application itself.

## MIDIbox64 V2.4

- a patch mode has been implemented which can be selected as an
  alternative option to the common "bank" mode in main.asm

  In patch mode, each BankStick contains only one bank
  configuration (means: pot/button/label setup), but
  128 snapshots! This allows you to prepare one configuration
  for your MIDI gear, and to store/recall/morph up to 128 scenes.

- there are two new SysEx commands for storing/restoring patches

- patches and banks can be changed from external with a
  "Program Change" command. The channels are specified in
  main.asm. Default: Channel 16 - Banks; Channel 15: Patches

- some minor bugfixes and improvements

## MIDIbox64 V2.3

- three new SysEx commands have been implemented to simplify
  the configuration data up- and download. It's a block
  oriented format and therefore doesn't require delays between
  every byte anymore. This means, that data uploads can
  now also be realized without the use of MIDI-Ox so long the
  SysEx tool allows to insert delays between every block
  ("Delay after F7") - it should be 750 mS - thats the
  same requirement like for MIOS uploads.
  More infos can be found here:
  http://www.uCApps.de/howto_tools_mbsyx.html

- the mk_syx.pl script has been updated to support the
  new upload format. It can be downloaded from here:
  http://www.uCApps.de/midibox/mk_syx.zip

- the AMUX extension is now working, but not documented yet

## MIDIbox64 V2.2

- Bankswitching now significantly faster

- experimental support for 8 AOUTs (can be controlled via MIDI and
  from the pots, assigned to the first 8 pot positions)

- AMUX extension (64 analog outputs by using 8 sample & hold chips,
  each with 8 outputs) in preparation, but not implemented yet

- experimental support for drum triggers - driver needs some
  improvements!

- MTC code or alternatively the MIDIclock + BPM are now displayed
  in a new last display page

- support for a datawheel (rotary encoder) as replacement for
  the left/right button. To enable it, set DEFAULT_ENC_DATAWHEEL
  to 0 - connect the rotary encoder to pin 4 and 5 of the first
  DIN shift register, connect the exec button to pin 7 and
  the snapshot button to pin 6

- Matthias Schreiber has integrated a Page-Mode for MIDIBoxes
  with only 16 pots. Using the SF-Buttons you are able to switch
  between pots 1-16; 17-32; 33-48; 49-64 in the same bank. So 64
  pot-events could be used per bank instead of only 16.

  These SF-Buttons are added for the Page-Mode:
  FF 05 10 | Decrement BankStick Bank without overflow
  FF 05 11 | Decrement BankStick Bank with overflow
  FF 05 12 | Increment BankStick Bank without overflow
  FF 05 13 | Increment BankStick Bank with overflow

  Example panel layout:
  http://www.midibox.org/midibox_gallery/matthias1.jpg

- PayC has added some improvements especially for 4x16 displays

- separate layout files for 2x16, 2x20, 4x16 and 4x20 LCDs
  to simplify future improvements for various display sizes.
  The display size has to be selected in main.asm (DEFAULT_LCD_SIZE)

## MIDIbox64 V2.1

- Douglas Pederick has integrated a 4th display mode especially
  for 4x20 displays

- the LCD screen can now be centered for various displays, the
  cursor positions have to be configured in main.asm
  (search for DEFAULT_YOFFSET_LINE\*)

- MB64_POT_ScaleValue fixed (reverse direction didn't work)

- the DEFAULT_BANKSTICK_CS setting in main.asm allows you to
  select a dedicated EEPROM for your application or disable
  the BankStick support at all. This feature is especially
  usefull when different applications are used with the MIDIbox

- the predefined MIDI channels stored in the bank can now be
  overwritten by a global channel

## MIDIbox64 V2.0 - MIOS based version

- the complete MIDIbox64 firmware has been ported to [MIOS](http://www.ucapps.de/mios.html) and is
  now running on a PIC18F452. For new projects it's recommented
  to switch to the PIC18F452 because of the higher flexibility,
  but also the update of an existing MIDIbox to MIOS makes sense
  due to the new features - just only the processor and the
  crystal have to be changed.

- V2.0 is almost compatible to the PIC16F firmware, only the
  dynamic jitter filter is not available anymore (not required,
  MIOS works internally with 10bit resolution) and the 4-line LCD
  flag has been replaced by the possibility to freely customize
  the screen (see cs_m_display.inc), so that any kind of LCD which
  is supported by MIOS can be adapted to this firmware.

- Note that Serge's vmidibox64 editor (which has been developed
  for the PIC16F version) can also interact with the new
  implementation.
  The transfer rate has to be set to a value less than 150, otherwise
  the dump won't be received completely. This isn't a bug in MIOS, but
  a problem related to the PIC18F which can only save 64 bytes at once
  in the internal flash memory (the PIC16F saves 2 bytes (14 bit)
  at once).

- Beside of the MIDI Learn function, MIDI events can now also be
  edited directly

- Support for on-screen editing of pot lables and banknames

- up to 8 BankSticks can be handled by the firmware now (-> up to 128 banks)

- banks can be copied

- A morphing function has been added which allows to fade smoothly
  between two pot scenes: the current pot positions and the pot positions
  saved in a snapshot (bank)

- Pot events can now be triggered via Remote:
  F0 00 00 7E 43 [d]9 00 [pot] [value] F7
  ([d] = device number (0-7),
  [pot] = pot number (0-63),
  [value] = pot value (0-127)

- Button events (also menu buttons) can now be triggered via Remote:
  F0 00 00 7E 43 [d]9 01 [button] [value] F7
  ([d] = device number (0-7),
  [button] = button number (0-63),
  [value] = button value (0=pressed, 1=depressed)

- Special Functions can now be triggered via Remote:
  F0 00 00 7E 43 [d]9 02 [sfbn] [sfbp] [value] F7
  ([d] = device number (0-7),
  [sfbn] = special function number (0-127),
  [sfbp] = special function parameter (0-127),
  [value] = button value (0=pressed, 1=depressed)

- A software implemented MIDI Rx/Tx LED function has been integrated

- the [MIDIbox64 tutorial](http://www.ucapps.de/midibox64_tutorial.html) has been updated

## MIDIbox64 V1.00

- Sequencer part has been removed and is now available as dedicated and improved application (see [this article](http://forum.ucapps.de/cgi-bin/yabb/YaBB.cgi?board=news;action=display;num=1035749682))

- Also the motorfader part has been separated, see [MF module description](http://www.ucapps.de/mbhp_mf.html)

- MIDIbox64 now supports 64 pots, 64 buttons, 64 LEDs

- a device ID from 0-7 is now selectable in the SysEx menu; this allows you to address MIDIboxes in a long MIDI chain via SysEx (every box should become it's own ID)

- people who don't use a LCD can select the device ID and MIDIbox-to-COM option directly in the .hex file before burning the PIC. Patch instructions can be found in the README.txt of the firmware archive

- the new "disable navigation buttons" option can be activated if the 4 first buttons should be used as common MIDI triggers

- the navigation buttons are automatically disabled when no LCD is connected

- 5 new display modes are available now

- Banks can be named

- MIDI time code (MTC) will be displayed at Page #5

- several minor bugfixes and improvements

- New [mk_syx.zip](http://www.ucapps.de/midibox/mk_syx.zip) script and [MIDIbox64 Editor](http://serge.ucapps.de)

## MIDIbox64 V0.034

- Keyboard handler transpose function of the sequencer now works on the same way like known from monophonic synthesizers (or in other words: like the MIDIbox SID in mono mode ;-)

- New SysEx command "Switch Bank" allows to change a bank via MIDI (see also [midibox64_sysex_implementation.txt](http://www.ucapps.de/midibox/midibox64_sysex_implementation.txt)). It will be used by one of the next releases of [Serge's editor](http://serge.ucapps.de) to access all banks via remote. The feature could also be usefull in conjunction with sequencer software like Logic Audio to switch to a bank depending on the selected Song, Window, VST PlugIn (as far as the software supports such an automization).

- New SysEx command "Partial Write" allows to write quickly into particular memory locations (see also [midibox64_sysex_implementation.txt](http://www.ucapps.de/midibox/midibox64_sysex_implementation.txt)). It's a feature especially for the editor.

- Optimization for MIDI controllable LEDs to ensure that no MIDI data get lost when the MIDIbox receives a continuous MIDI stream. Restriction: only the MIDI event assignments which are embedded in the internal bank will be taken into account for the LEDs.

- Addresses of the special functions for increment/decrement bank have been changed to match with the MIDIbox16E format. Note: a complete setup file for Serge's Editor can now be found [here](http://www.ucapps.de/midibox/vmb64presets.ini).

- comes also with some minor optimizations and bugfixes which have been done in the last weeks...

## MIDIbox64 V0.033

- An additional firmware has been created for the MIDIbox Hardware Platform with a different pot addressing scheme which simplifies the wiring.

- Faster automatic button repeat mechanism for the menu buttons.

## MIDIbox64 V0.032

- Some Special Functions have been implemented which can be assigned to the buttons. These functions allow to customize the box for your very own requirements:
  - MIDI Event *or*
  - META Event *or*
  - Shortcut to a submenu *or*
  - Set/Increment/Decrement BankStick bank (optionally with automatic save/restore) *or*
  - Store/Restore current Bank *or*
  - Sequencer: Mute/Unmute pot column *or*
  - Sequencer: Mute/Unmute whole track *or*
  - Sequencer: Set/Increment/Decrement Loop Length

  Find a complete list and some instructions for the customization here: [midibox64_sfb_table.txt](http://www.ucapps.de/midibox/midibox64_sfb_table.txt)\
  The [mk_syx](http://www.ucapps.de/midibox/mk_syx.zip) script comes with some special examples for SFB (midibox64_sfb.ini) and the Sequencer (midibox64_seq\*.ini).\
  More Special Functions will be available in future.

- Display Mode #4 (Sequencer Status) now shows additional informations: current bank, loop position, loop length, muted tracks, muted columns. With a 4-line display, you will also see all informations from Display Mode #3 (a barline and the currently modified controller/note)

- Button Debouncing now independent from number of pots - you will notice a faster response.

- A bug has been fixed in the SysEx receiving routine which prevented fast&secure download from [Serge's Editor and Download Manager](http://serge.uCApps.de). Now the possible download rates are: 150 bytes/s (internal bank), 200 bytes/s (BankStick)

- Several other minor bugfixes & enhancements

## MIDIbox64 V0.031

*Note: most of the new functions require an update of the [mk_syx](http://www.ucapps.de/midibox/mk_syx.zip) script*

- The behaviour of the MIDIbox in Snap Mode has been changed. Before the change, it was necessary to move the pot to exactly the right position before MIDI events were sent. Now values are sent immediately when the pot passes the position.

- new switch: AUTO_SNAPSHOT. If enabled, and a bank is changed via Program Change or within the Bank Submenu, MIDIbox will automatically restore and send the last-saved settings of the new bank.

- new switch for the motor extension: MF_TOUCH_DETECTION. if enabled, the motor driver and MIDI event OUT handler will notice when a fader is moved manually and react accordingly: If the MIDIbox receives a new value for a fader, manual fader moves will not be sent out for about 1s. If if the touch sensor input is 0V, or a motorfader is moved manually, all incoming values for the currently moved fader will be ignored for about 1s.\
  NOTE: you need to connect at least a pull-up at Pin RD4 (#27) of the PIC otherwise the firmware will react randomly. More informations can be found here: [midibox64_mf_touchsensor.pdf](http://www.ucapps.de/midibox/midibox64_mf_touchsensor.pdf)

- 6 different sequencer modes are available now: Independent (thats the old mode), Combined, Transpose, Transpose+Hold, Arpeggiator, Arpeggiator+Hold. Further details can be found in the [MIDIbox64 Tutorial](http://www.ucapps.de/midibox64_tutorial.html), Demo Songs [here](http://www.ucapps.de/midibox64.html)

## MIDIbox64 V0.030

- two new settings for the motordriver have been implemented: Motorfader Speed (0-127) and Mode (Precise or Quick). See the appr. entries in the [midibox64.ini](http://www.ucapps.de/midibox/mk_syx.zip) file for further details. With these settings you are able to optimize the driver behaviour for the motorfaders you are using.

- a new motorfader submenu has been added which allows you to play with different speed/mode settings "online".

- the CONNECTED_POTS setting in the midibox64.ini file allows you to speed up the box if less than 64 pots are connected. Especially users of motorfaders will like this option, because the box will react faster on position changes. Other users will not notify a big change because of the dynamic priorities feature, which also ensures low latencies.

- SNAPSHOT_AT_POWERON: if enabled, the MIDIbox64 will send the current pot settings when it is switched on.

- now you have to press the snapshot button in the BankStick submenu longer than 3 seconds in order to avoid unwanted BankStick formats.

## MIDIbox64 V0.029

- Users who own a BankStick are able to name the events for every pot in every bank - in this way the display gets more ergonomic. Hexadecimal as well as decimal values can be displayed in addition. Also +/- value ranges are supported. The strings have to be defined within the midibox64.ini file. See the [MIDIbox64 Tutorial](http://www.ucapps.de/midibox64_tutorial.html) for some examples.

- new switch: SEND_PC_ON_BANKCHANGE. If enabled, the MIDIbox sends a Program Change Event on every bank change. Very usefull if you would like to alternate the settings in your MIDI application automatically with the bank change (supported by Logic, Cubase, MIDI-OX Mapper)

- new switch: RECEIVE_PC_FOR_BANKCHANGE. If enabled, the MIDIbox switches the bank when a Program Change on MIDI Channel F (CF &lt;bank&gt;) has been received

- new switch: MIDI_THROUGH_FILTER. should be enabled to avoid MIDI feedback loops. All MIDI events, which are assigned to the pots and buttons will not be forwarded by the MIDI merger.

## MIDIbox64 V0.028

*By now a 1k PullUp resistor is required at Pin RA4 of the PIC. Currently this resistor connection is not provided by the PCB, you have to mount it with two wires! Refer to the [MIDIbox64 Core Schematic](http://www.ucapps.de/midibox/midibox64_core.pdf)*

- with this release the MIDIbox64 is the worldwide first MIDI controller with a exchangable, hot plug&playable bank storage device: the **BankStick**. If you find commercial controllers with the same feature in some years, you know from where the idea comes from. ;-)\
  Every BankStick can save up to 16 different setups. Since a standard 32k IIC EEPROM is used, these sweet little things are really cheap (about 5 EUR). So just take one stick for Reaktor, one for Logic (or Cubase/Cakewalk/Sonar/Ableton of course), some for your Synthesizers, etc... :). More infos regarding the BankStick can be found in the [MIDIbox64 Tutorial](http://www.ucapps.de/midibox64_tutorial.html).

- the SysEx dump structure has been changed again. All settings are configurable now, find the new mk_syx script [here](http://www.ucapps.de/midibox/mk_syx.zip).

- the MIDIbox-to-COM mode can be configured from the MIDI Merger menu. No special firmware is required for this option anymore. Find more infos [here](http://www.ucapps.de/midibox_to_com.html).

- last but not least: the motordriver has been improved; faders are moved much more smoother now.

## MIDIbox64 V0.027

- a "MIDI Through Filter" has been implemented for the Motor Extension. This filter has to be enabled within the midibox64.ini file when using motorfaders with Emagic Logic Audio in order to avoid feedback loops. Possibly this filter is also usefull for other MIDI applications.

- a "Dyanmic Jitter Filter" can be enabled within the midibox64.ini file. It eliminates unstable pot values: slow pot changes will only be processed when they are stable for at least 20 ms (without the filter: ca. 500 us), fast pot changes will be processed immediately (500 us) if the CC value difference is >= 2.\
  Normally this filter is not necessary, but if you notice jitter on the analog inputs and don't find a way to fix the hardware, just try out the software solution.

- support for +16 additional LEDs (see [midibox64_sr.pdf](http://www.ucapps.de/midibox/midibox64_sr.pdf)).

## MIDIbox64 V0.026

- support for optional motor extension (see [midibox64_mf.pdf](http://www.ucapps.de/midibox/midibox64_mf.pdf)). More informations regarding this extension which enables you to drive up to 64 Motorfader/Motorpots are available [here](http://www.ucapps.de/midibox64_mf.html).\
  Up to 64 motordevices can be connected, the number has to be set in the .ini file (see [mk_syx.zip](http://www.ucapps.de/midibox/mk_syx.zip)).

- the LED driver has been improved: every LED can be switched on/off via MIDI with the same event which is triggered by the appropriate button.

## MIDIbox64 V0.025

- support for optional +16 Button Extension (see [midibox64_sr.pdf](http://www.ucapps.de/midibox/midibox64_sr.pdf)). The are full configurable via MIDI Learn or the (new) [mk_syx.zip](http://www.ucapps.de/midibox/mk_syx.zip) script.

- support for 4\*16 LC Displays. With such a LCD all 64 pot bars are displayed at once (Display Mode 1), the last two sent MIDI events are displayed together with the appropriate pot row (Display Mode 3), the sequencer status is displayed together with the last moved pot and the appropriate row (Display Mode 5). All other display modes are only usefull for 2\*16 LCDs.

## MIDIbox64 V0.024

- The analog input conversion routine has been revised in order to eliminate potential jitter problems. Up to now the MIDIbox works internally with 8 bit values.

## MIDIbox64 V0.023

- The pot handler have been enhanced in order to achieve a higher flexibility: min and max values are definable for every pot. The CC values are automatically scaled over the whole pot moving range dependent on your settings. That means, if you define a range from $30 to $4F, the value $30 will be sent when the pot is on the left side and the CC value slowly increases up to $4F until the pot reaches the end of the right side.

- The SysEx Dump structure have been enhanced by min/max entries. See the new mk_syx.pl script at [mk_syx.zip](http://www.ucapps.de/midibox/mk_syx.zip).

- A hyteresis behaviour have been implemented for the Snap mode. With a hysteresis value of 0 the box behaves like before: the pot "snaps" until it exactly reaches the received CC position. With a higher hysteresis the pot snaps in between the hysteresis loop which depends on the pot position and the moving direction.

## MIDIbox64 V0.022

*Some small but usefull enhancements*

- Meta Events allow you to send full customizable (programmable) MIDI data on pot or button movements. With this new feature you are able to send out SysEx strings - or - more than one Note Event with a button - or - mathematical functions over pot values - or -- well -- what you want.\
  **Disadvantage:** Meta Events are not definable via MIDI Learn, they have to be embedded directly into the firmware. All what you need is the source code of the firmware (available by mail request) and the free MPLAB environment by Microchip. The Meta Event function is isolated from the main code modules and reusable on further releases. Some examples demonstrate the most common cases.\
  **Advantage:** MIDIbox64 is the only free available MIDI controller which is *really* free programmable without any restrictions ;-)

- The LED controller number (formerly Bn 77 vv) can be defined via SysEx Dump

- Alternatively to the MIDI Learn function the MIDIbox can be configured via MIDI Dump. The new mk_syx.pl script converts a textbased .ini file to a .syx MIDI Dump file. It can be found under [http://www.uCApps.de/midibox/mk_syx.zip](http://www.uCApps.de/midibox/mk_syx.zip).

## MIDIbox64 V0.021

- Merger will not be automatically switched off in Snap Mode anymore. It has to be done manually to avoid feedback loops if your software echos every incoming MIDI event. On the other hand an enabled MIDI merger allows you to cascade MIDIboxes in Snap Mode

- MIDI Learn for the formerly unused four "general purpose" control buttons. They are nice to control a sequencer like Cubase (MIDI remote)

- the 16 LEDs can be controlled directly via MIDI. To switch off a LED send Bn 77 00 (n is the channel/number of LED, 77 hex = 119 decimal). To switch on a LED send Bn 77 7F.

## MIDIbox64 V0.020

*All Features of MIDIbox Plus (and more) are available now*

- Snap/Relative/"Parallax" pot behaviour have been adapted

- MIDI Learn has been enhanced: every type of MIDI Event (Note On/Off, Controller, Aftertouch, PitchBend, Program Change, ...) can be assigned to the pots and buttons.

- A different behaviour can be assigned to each button: On/Off Value, On Value, Toggle Value.

- Two additional display modes have been implemented: "Show last sent MIDI Event and current Pot Row" and "Sequencer Display"

- Change in the behaviour of the MIDI Event Display: if a pot event is already displayed, it doesn't change the position on the display when another pot will be moved

- The simple snapshot button has been enhanced to a Save/Recall button. Press the button for one second to save the pot settings, tap it shortly to recall the settings.

- Special save/recall functionality for Snap/Relative/Parallax Mode.

- SysEx Dump of the whole bank setup can be requested and transfered to the MIDIbox64. Note that SysEx transfers **to** the MIDIbox must have a delay of 10 ms for each byte.

- In sequencer mode, the buttons are used as "Mute Buttons". This allows you to mute and unmute a whole pot column very quickly (nice for live playing)

## MIDIbox64 V0.011

*The '874 version is frozen and will not be enhanced in the future.*

- Bugfix for "Dynamic Pot Priority" feature.

## MIDIbox64 V0.010

First official Beta Release for PIC16F874 and PIC16F877.\
Following Features have been implemented:

- Control over 64 Pots and 24 Buttons

- MIDI Learn Mode for every Pot/Button

- Different Displays for Pots and Buttons

- Menu with 2 cursor and 1 exec button

- LCD Backlight Control

- Snapshot Key

- MIDI Learn for Single Pot/Button, automatic Row Channel, automatic Row Add

- Note/Controller Sequencer

- Send MIDI Sync (MIDI Clock Master)

- Receive MIDI Sync (MIDI Clock Slave)

- Set BPM

- Set Note Length

- Buttons trigger Notes or Controller

- Pots control Notes (Velocity) or Controller (Value)

- control over the LEDs

- Different sequencer modes

- concat pot rows, different loop lengths (2-64 pots)

- Dynamic priorities for the pots. The result is a latency time of less than 1 ms :-)
