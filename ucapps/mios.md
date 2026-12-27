<!-- HEADER 3 The MIDIbox Operating System -->

# The MIDIbox Operating System

<div><img class="full" src="mios/mios_intro.jpg" alt="" width="550" height="400"></div>

The **MI**DIbox **O**perating **S**ystem (**MIOS**) has been developed for the requirements of flexible MIDI applications like MIDI controllers, processors, synthesizers, sequencers. In difference to commercial ready made and closed source solutions, MIOS follows the concept of an open computing system as fundament for idea exchange and personal adaptations.

The [MIDIbox Gallery](midibox_gallery.html) already points out different opinions in terms of panel design, control elements and preferred workflow. Most of these MIDI controllers are based on [MIDIbox64](midibox64.html), [MIDIbox16E](midibox16e.html) or [MIDIO128](midio128.html) and therefore limited to the provided features of the firmware. With MIOS, such controllers can be enhanced to multipurpose devices with exchangeable program code, totally customized to the appr. host application, synthesizer or similar "MIDI devices". By releasing the application source codes, everybody will be free to use them as template for modifications and improvements. In this manner MIOS breaks down the skill barrier to getting started with microcontrollers and allows - even people new to electronics - to realize projects far away from the main stream.

Between 1999 and 2008, MIDIbox applications have been developed for [PIC microcontrollers](mbhp_core.html), since 2002 with MIOS8 as operating system. Most of them are implemented in assembly language to get the maximum out of the PIC, with the drawback that the code was difficult to understand and to enhance - not only for newbies. Later a [C interface](mios8_c.html) has been developed to allow the implementation of small gadgets on a more elegant way, but experienced programmers quickly reached the limitations of the PIC where only assembly optimized code or the usage of multiple PICs could help.

Between 2008/2010, MIOS32 has been developed for the [STM32](mbhp_core_stm32.html) microcontroller. No stone has been left unturned! As you can see in some [tutorial applications](mios32_c.html), execution performance doesn't need to be focused anymore, the usage of assembly language isn't required to realize even complex projects like an algorithmic MIDI sequencer or an audio synthesizer. Interfaces like USB (e.g. for native USB MIDI support) and Ethernet (e.g. for [native OSC support](midibox_osc.html)) speed up the communication with external devices dramatically, the usage of a [SD Card](mbhp_sdcard.html) instead of [BankStick](mbhp_bankstick.html) simplifies data exchange, premade [software modules (libraries)](https://github.com/midibox/mios32/tree/master/modules) reduce the time to develop new applications..

Since 2011, MIOS32 supports [LPC17xx](mbhp_core_lpc17.html) microcontrollers. Most applications which access peripheral functions via the [MIOS32 Hardware Abstraction Layer](mios32_c.html) are 100% compatible and only need to be recompiled for this microcontroller. Applications are typically running ca. 30..50% faster on a LPC1769, and thanks to the usage of the LPCXPRESSO evaluation board as basis it's also easier to adapt the "base board" for different usecases..

Since 2013, MIOS32 also supports [STM32F4](mbhp_core_stm32f4.html) microcontrollers. Again most applications which access peripheral functions via the [MIOS32 Hardware Abstraction Layer](mios32_c.html) are 100% compatible and only need to be recompiled for this microcontroller. Applications are typically running ca. 2..3 times faster compared to STM32F1, and ca. 50% faster compared to LPC1769..

## Specs

<table width="100%" border="0" cellspacing="5" cellpadding="0">
  <tr>
    <td class="TABCOLOR1" width="20%">&nbsp;</td>
    <td class="TABCOLOR1" width="20%"><span class="fs-small"><strong>MIOS8</strong></span></td>
    <td class="TABCOLOR1" width="20%"><span class="fs-small"><strong>MIOS32 STM32F1</strong></span></td>
    <td class="TABCOLOR1" width="20%"><span class="fs-small"><strong>MIOS32 STM32F4</strong></span></td>
    <td class="TABCOLOR1" width="20%"><span class="fs-small"><strong>MIOS32 LPC17</strong></span></td>
  </tr>
  <tr>
    <td colspan="5" class="TABCOLOR1"><span class="fs-medium"><strong>Hardware</strong></span></td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Core Module:</b></td>
    <td class="TABCOLOR2"><a href="mbhp_core.html">MBHP_CORE</a> module</td>
    <td class="TABCOLOR2"><a href="mbhp_core_stm32.html">MBHP_CORE_STM32</a> module</td>
    <td class="TABCOLOR2"><a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4</a> module</td>
    <td class="TABCOLOR2"><a href="mbhp_core_lpc17.html">MBHP_CORE_LPC17</a> module</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Microcontroller:</b></td>
    <td class="TABCOLOR2">PIC18F452<br>PIC18F4620<br>PIC18F4685</td>
    <td class="TABCOLOR2">STM32F103RE</td>
    <td class="TABCOLOR2">STM32F407VE</td>
    <td class="TABCOLOR2">LPC1769</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>CPU:</b></td>
    <td class="TABCOLOR2">PIC18 MCU (8-bit)</td>
    <td class="TABCOLOR2">ARM Cortex M3 (32-bit)</td>
    <td class="TABCOLOR2">ARM Cortex M4 (32-bit)</td>
    <td class="TABCOLOR2">ARM Cortex M3 (32-bit)</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Speed:</b></td>
    <td class="TABCOLOR2">10 MIPS @ 40 MHz</td>
    <td class="TABCOLOR2">90 DMIPS @ 72 MHz</td>
    <td class="TABCOLOR2">210 DMIPS @ 72 MHz</td>
    <td class="TABCOLOR2">typically 30..50% faster @120 MHz than STM32F1 @72 MHz, but slower than STM32F4</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Embedded memory:</b></td>
    <td class="TABCOLOR2">32k..96k Flash<br>1.5k..3.9k RAM</td>
    <td class="TABCOLOR2">512k Flash<br>64k RAM</td>
    <td class="TABCOLOR2">1024k Flash<br>196k RAM</td>
    <td class="TABCOLOR2">512k Flash<br>64k RAM</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>IO voltage:</b></td>
    <td class="TABCOLOR2">5V</td>
    <td class="TABCOLOR2">3.3V, but most input pins are 5V tolerant</td>
    <td class="TABCOLOR2">3.0V, but most input pins are 5V tolerant</td>
    <td class="TABCOLOR2">3.3V, but most input pins are 5V tolerant</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Price of uC only:</b></td>
    <td class="TABCOLOR2">ca. US $5..$10</td>
    <td class="TABCOLOR2">ca. US $10</td>
    <td class="TABCOLOR2">ca. US $12</td>
    <td class="TABCOLOR2">ca. US $12</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Core module kit with all parts:</b></td>
    <td class="TABCOLOR2">US $27 (Double Sided PCB, <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV</a>)<br>
                        EUR 23 (Single Sided PCB, <a href="https://www.mikes-elektronikseite.de">Mike</a>)</td>
    <td class="TABCOLOR2">US $57 (<a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV</a>)<br>STM32 chip already soldered on PCB</td>
    <td class="TABCOLOR2">ca. 20..30 EUR with all components (TODO: check once final PCB is available)</td>
    <td class="TABCOLOR2">ca. 50 EUR with all components, but low-cost solutions will be available as well (more DIY friendly)</td>
  </tr>
  <tr>
    <td colspan="5" class="TABCOLOR1"><span class="fs-medium"><strong>Software Architecture</strong></span></td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Kernel:</b></td>
    <td class="TABCOLOR2">Monolithic kernel programmed in assembly language. Two priorities (interrupt and main task), hooks to hard- and software events which optionally execute C routines.</td>
    <td class="TABCOLOR2" colspan="3">Modular kernel programmed in C language, combined with (but not strictly tied to) <a href="https://www.freertos.org" target="_blank">FreeRTOS</a> as realtime operating system.<br>While FreeRTOS provides preemptive multitasking, multiple tasks priorities and synchronisation mechanisms, MIOS32 acts as an abstraction layer between hardware and software components.</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Bootloader:</b></td>
    <td class="TABCOLOR2">yes, via MIDI (requires reliable MIDI interface)</td>
    <td class="TABCOLOR2" colspan="3">yes, via MIDI and USB MIDI (no additional MIDI interface required)</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Applications:</b></td>
    <td class="TABCOLOR2">PIC Assembly or C based.<br>Compiled as a separate binary.</td>
    <td class="TABCOLOR2" colspan="3">C (optionally C++) based.<br>Compiled together with FreeRTOS, MIOS32 and software modules to a single binary.</td>
  </tr><tr>
    <td class="TABCOLOR1" width="20%"><b>Toolchain:</b></td>
    <td class="TABCOLOR2">GPASM and SDCC based</td>
    <td class="TABCOLOR2" colspan="3">GCC based</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>GIT Repository:</b></td>
    <td class="TABCOLOR2"><a href="https://github.com/midibox/mios8" target="_blank">LINK</a></td>
    <td class="TABCOLOR2" colspan="3"><a href="https://github.com/midibox/mios32" target="_blank">LINK</a></td>
  </tr><tr>
    <td class="TABCOLOR1" width="20%"><b>Documentation:</b></td>
    <td class="TABCOLOR2"><a href="cmios8_fun.html">LINK</a> and <a href="http://www.ucapps.de/mios8_c.html">LINK</a></td>
    <td class="TABCOLOR2" colspan="3"><a href="https://www.midibox.org/mios32/manual">LINK</a> and <a href="http://www.ucapps.de/mios32_c.html">LINK</a></td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Download Area:</b></td>
    <td class="TABCOLOR2"><a href="mios_download.html">LINK</a></td>
    <td class="TABCOLOR2" colspan="3"><a href="mios32_download.html">LINK</a></td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Open Source:</b></td>
    <td class="TABCOLOR2">yes (completely)</td>
    <td class="TABCOLOR2" colspan="3">yes (completely)</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>License:</b></td>
    <td class="TABCOLOR2">Personal non-commercial use only</td>
    <td class="TABCOLOR2" colspan="3">Personal non-commercial use only</td>
  </tr>
  <tr>
    <td colspan="5" class="TABCOLOR1"><span class="fs-medium"><strong>Natively supported Peripherals</strong></span></td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>MIDI Interface:</b></td>
    <td class="TABCOLOR2">1 MIDI IN, 1 MIDI OUT</td>
    <td class="TABCOLOR2">2 MIDI IN, 2 MIDI OUT, optional third MIDI IO available at J5</td>
    <td class="TABCOLOR2">4 MIDI IN, 4 MIDI OUT available at J10E</td>
    <td class="TABCOLOR2">2 MIDI IN, 2 MIDI OUT, optional third MIDI IO available at J5, optional fourth MIDI IO at J4B</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>USB Device Interface:</b></td>
    <td class="TABCOLOR2">no</td>
    <td class="TABCOLOR2" colspan="3">yes</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>USB Host Interface:</b></td>
    <td class="TABCOLOR2" colspan="2">no</td>
    <td class="TABCOLOR2" colspan="1">yes</td>
    <td class="TABCOLOR2" colspan="1">no</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Ethernet Interface:</b></td>
    <td class="TABCOLOR2">no</td>
    <td class="TABCOLOR2">only via external HW</td>
    <td class="TABCOLOR2">only via external HW</td>
    <td class="TABCOLOR2">yes, integrated</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>CAN Interface:</b></td>
    <td class="TABCOLOR2">only PIC18F4685</td>
    <td class="TABCOLOR2">yes, but can't use USB in parallel!</td>
    <td class="TABCOLOR2">yes</td>
    <td class="TABCOLOR2">yes</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>JTAG Interface:</b></td>
    <td class="TABCOLOR2">no</td>
    <td class="TABCOLOR2" colspan="3">yes (for code debugging, e.g. to set set breakpoints, display runtime variables, etc.)</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>LCD Interface:</b></td>
    <td class="TABCOLOR2">yes (J15, multiple LCDs can be connected by sacrificing IO pins)</td>
    <td class="TABCOLOR2" colspan="3">yes (J15A/B to connect two LCDs, more LCDs can be connected by sacrificing IO pins)</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Direct digital IO:</b></td>
    <td class="TABCOLOR2">8 free programmable IO pins (Port J5)</td>
    <td class="TABCOLOR2">12 free programmable IO pins (Port J5A/B/C)</td>
    <td class="TABCOLOR2">24 free programmable IO pins (Port J5A/B and J10A/B)</td>
    <td class="TABCOLOR2">16 free programmable IO pins (Port J5A/B and J10)</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Serial digital IO:</b></td>
    <td colspan="2" class="TABCOLOR2">Up to 128 inputs via <a href="mbhp_din.html">DIN module</a>, up to 128 outputs via <a href="mbhp_dout.html">DOUT module</a>.<br>IO pins can be multiplexed to extend the number of controlable buttons/LEDs.</td>
    <td class="TABCOLOR2" colspan="3">Only limited by execution time and used HW buffers</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Direct analog IO:</b></td>
    <td class="TABCOLOR2">8 analog inputs (Port J5) at 10 bit resolution and 5V range</td>
    <td class="TABCOLOR2">16 analog inputs (Port J5A/B/C, J16) at 12 bit resolution and 3.3V range</td>
    <td class="TABCOLOR2">8 analog inputs (Port J5A/B) at 12 bit resolution and 3.0V range</td>
    <td class="TABCOLOR2">8 analog inputs (Port J5A/B) at 12 bit resolution and 3.3V range</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Multiplexed analog IO:</b></td>
    <td class="TABCOLOR2">up to 64 analog inputs, multiplexed via <a href="mbhp_ain.html">MBHP_AIN</a> module(s)</td>
    <td class="TABCOLOR2" colspan="3">via one or multiple <a href="mbhp_ainser64.html">MBHP_AIN64SER</a> module(s)</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Serial/Parallel Interface (SPI):</b></td>
    <td class="TABCOLOR2">Software emulated, e.g. to scan <a href="mbhp_din.html">DIN</a>/<a href="mbhp_dout.html">DOUT</a> modules.</td>
    <td class="TABCOLOR2">2 hardware based interfaces (J8/9 and J16), 1 software emulated (J19)</td>
    <td class="TABCOLOR2">3 hardware based interfaces (J8/9, J16 and J19)</td>
    <td class="TABCOLOR2">2 hardware based interfaces (J8/9 and J16), 1 software emulated (J19)</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>I2C Interface:</b></td>
    <td class="TABCOLOR2">1 SW based</td>
    <td class="TABCOLOR2">1 HW based, another alternative</td>
    <td class="TABCOLOR2">2 HW based</td>
    <td class="TABCOLOR2">3 HW based</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>I2S Interface:</b></td>
    <td class="TABCOLOR2">no</td>
    <td class="TABCOLOR2">yes (but shared with J8/9)</td>
    <td class="TABCOLOR2">On-Board Audio DAC</td>
    <td class="TABCOLOR2">yes, dedicated port!</td>
  </tr>
  <tr>
    <td colspan="5" class="TABCOLOR1"><span class="fs-medium"><strong>Software Layers</strong></span></td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>MIDI:</b></td>
    <td class="TABCOLOR2">yes (single port, stream oriented access)</td>
    <td class="TABCOLOR2" colspan="3">yes (multiple ports and interfaces, packet oriented access)</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>COM/RS232:</b></td>
    <td class="TABCOLOR2">no</td>
    <td class="TABCOLOR2" colspan="3">yes (multiple ports and interfaces)</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Ethernet:</b></td>
    <td class="TABCOLOR2">no</td>
    <td class="TABCOLOR2">yes (via <a href="mbhp_eth.html">ENC28J60</a>)</td>
    <td class="TABCOLOR2">yes (via <a href="mbhp_eth.html">ENC28J60</a>)</td>
    <td class="TABCOLOR2">yes (integrated)</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>OSC:</b></td>
    <td class="TABCOLOR2">no</td>
    <td class="TABCOLOR2" colspan="3">yes (<a href="midibox_osc.html">via Ethernet or alternative transport device</a>)</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>BOARD:</b></td>
    <td class="TABCOLOR2">as library component</td>
    <td class="TABCOLOR2" colspan="3">part of MIOS32</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>TIMER:</b></td>
    <td class="TABCOLOR2">1 at uS accuracy</td>
    <td class="TABCOLOR2" colspan="3">3 at uS accuracy, more at mS accuracy can be defined as FreeRTOS tasks.</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>Realtime Clock</b></td>
    <td class="TABCOLOR2">no</td>
    <td class="TABCOLOR2">yes, at mS resoltion</td>
    <td class="TABCOLOR2">yes, at mS resoltion</td>
    <td class="TABCOLOR2">yes, but only S resolution</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>SRIO:</b></td>
    <td class="TABCOLOR2">128 DIN, 128 DOUT pins (2 * 16 shift registers)</td>
    <td class="TABCOLOR2" colspan="3">128 DIN, 128 DOUT pins (2 * 16 shift registers)<br>Number of SRs extendible with hardware enhancements, e.g. usage of buffers for SCLK/RCLK line.</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>ENC (Encoders):</b></td>
    <td class="TABCOLOR2">up to 64 detented or non-detented rotary encoders</td>
    <td class="TABCOLOR2" colspan="3">like MIOS8, but number free definable</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>MF (Motorfaders):</b></td>
    <td class="TABCOLOR2">up to 8</td>
    <td class="TABCOLOR2" colspan="3">use the <a href="mbhp_mf_ng.html">MBHP_MF_NG module</a></td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>IIC:</b></td>
    <td class="TABCOLOR2">yes (single port)</td>
    <td class="TABCOLOR2">yes (two ports)</td>
    <td class="TABCOLOR2">yes (two ports)</td>
    <td class="TABCOLOR2">yes (three ports)</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>IIC_MIDI:</b></td>
    <td class="TABCOLOR2">as library component</td>
    <td class="TABCOLOR2" colspan="3">part of MIOS32 MIDI API</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>BANKSTICK:</b></td>
    <td class="TABCOLOR2" colspan="4">yes (up to 8 32k and 64k)</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>SD Card:</b></td>
    <td class="TABCOLOR2">as library component, but limited FAT support</td>
    <td class="TABCOLOR2" colspan="3">yes. FATFS module supports FAT12/FAT16/FAT32</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>(Internal) EEPROM:</b></td>
    <td class="TABCOLOR2">accessing 256..1024 byte depending on PIC</td>
    <td class="TABCOLOR2">accessing up to 2047 byte via EEPROM emulation</td>
    <td class="TABCOLOR2">accessing up to 2047 byte via EEPROM emulation</td>
    <td class="TABCOLOR2">onboard 1k IIC EEPROM</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>LCD:</b></td>
    <td class="TABCOLOR2" colspan="4">Various CLCDs and GLCDs as library component/software modules</td>
  </tr>
  <tr>
    <td class="TABCOLOR1" width="20%"><b>I2S Audio:</b></td>
    <td class="TABCOLOR2">no</td>
    <td class="TABCOLOR2" colspan="3">yes (16bit Stereo)</td>
  </tr>
</table>

## MIOS Applications

Now some words to the most interesting part: which applications can be realized with **MIOS8**. In respect to the limitations of the sweet little PIC it should be clear that it isn't possible to implement a workstation with a splendidly constructed graphical user interface, support for audio samples, video processing, voice recognition or similar memory eating programs. The strengths of a PIC microcontroller are microsecond accurate IO interactions and realtime processing. Here a few examples, some of them have already been implemented (see the [MIOS Download page](mios_download.html):
- generic MIDI control device with pots/faders/buttons/motorfaders/encoders/leds/led-rings
- MIDI IO processing device
- emulation of existing controllers (for instance Logic Control or Steinberg Houston)
- sequencers
- synthesizers
- ...add your wishes here...

Of course, MIOS allows also to manage other jobs outside the world of MIDI, here some inspirations:
- Robotics
- Light control
- HiFi equipment control
- Game computer
- Kid's computer
- Handheld
- ...add your wishes here...

Enhanced list for **MIOS32** based designs:
- as above, but easier implementation for resource hungry and complex applications
- MIDI IO processing device with generic support for USB (more than 100 times faster)
- access to Ethernet, usage of [OSC protocol](midibox_osc.html) for direct communication between devices (no PC based proxy required)
- I2S based audio synthesizer/sampler
- handling touch panels and graphical LCDs w/o memory limitations
- ...add your wishes here...

Some ready-to-use MIOS32 applications can be found at the [MIOS32 Download](mios32_download.html) page. Much more (applications, tutorials, examples and software modules) can be found in the [MIOS32 GitHub repository](https://github.com/midibox/mios32).

## MIOS32 and AI Assistants

Since 2026, more and more users without much programming knowledge started to enhance MIDIbox applications by themselves. AI coding assistants like [GitHub Copilot](https://github.com/features/copilot) or [Claude Code](https://www.anthropic.com/claude-code) gave them "super powers": a missing feature, a different behaviour of a button or support for another synth can now be implemented in a dialog with the assistant, w/o studying the sources for weeks before.

This is highly appreciated, and especially supported for MIOS32 applications! The [MIOS32 GitHub repository](https://github.com/midibox/mios32) contains skills and knowledge files for the assistants, which describe the workflow: how to prepare an application, how to build and test it, how to check the memory consumption, and how to upload the firmware to a MIDIbox. Both tools read the same files. An overview can be found in [README_AI.md](https://github.com/midibox/mios32/blob/master/README_AI.md).

These skills will be continuously enhanced with the knowledge of the authors, which is otherwise hidden in old forum threads, in the sources and in our heads. This way I want to keep the value of the MIDIbox projects, although the hardware is a bit outdated today.

Did you create something useful this way? Then please share it! I'm not always able to review and integrate all contributions into the official repository in a timely manner, therefore the page [Beyond the Repo](beyond_the_repo.html) collects them: open pull requests, forks with modified applications, and new applications which have been written from scratch for MIOS32. So other users can find your project, try it out and give you feedback. Note that the entries are not tested by me, each project is maintained by its author. The page also explains [how to get listed](beyond_the_repo.html#how-to-get-listed), and it contains an introduction for users who are [new to GitHub](beyond_the_repo.html#new-to-github); the AI assistants can help you with this part as well.

## Questions & Answers Addendum

This Addendum is now part of the <a href="https://www.midibox.org/dokuwiki/doku.php?id=mios_faq" target="_blank">MIDIbox Wiki</a>. Note that it has been written for MIOS8 based designs, it doesn't consider MIOS32.

## Wikipedia Entry

<a href="https://en.wikipedia.org/wiki/Midibox" target="_blank">MIDIbox</a>

<!-- FOOTER -->
