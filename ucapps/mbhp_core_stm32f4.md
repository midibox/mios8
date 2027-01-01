<!-- HEADER 3 MBHP_CORE_STM32F4 Module -->

# MIDIbox Hardware Platform, CORE_STM32F4 Module

<div><img class="full" src="mbhp/mbhp_core_stm32f4.jpg" width="550" height="324"></div>

MBHP_CORE_STM32F4 is the successor of the [MBHP_CORE_STM32](mbhp_core_stm32.html) module, and an alternative solution to the [MBHP_CORE_LPC17](mbhp_core_lpc17.html) module.

Main features of the <a href="https://www.st.com/en/evaluation-tools/stm32f4discovery.html" target="_blank">STM32F407G-DISC1</a> based MBHP_CORE_STM32F4 module:
- 1MB Flash and 192k RAM (significantly more than previous core modules)
- The STM32F407G-DISC1 evaluation board is available at <a href="https://mouser.com/Search/Refine.aspx?Keyword=STM32F407G-DISC" target="_blank">Mouser</a>, <a href="https://www.reichelt.com/de/en/shop/product/discovery_kit_usb_windows_xp_7_8-219363" target="_blank">Reichelt</a> (Germany), <a href="https://uk.farnell.com/stmicroelectronics/stm32f407g-disc1/dev-brd-stm32f407vg-foundation/dp/2506840?ost=stm32f407g-disc&selectedCategoryId=&categoryName=All+Categories&categoryNameResp=All%2BCategories" target="_blank">Farnell</a> (GB) and <a href="https://www.amazon.de/s/ref=nb_sb_noss_1?__mk_de_DE=ÅMÅŽÕÑ&url=search-alias%3Daps&field-keywords=stm32f407g-disc1" target="_blank">Amazon</a>.\
  It will be attached on the MBHP_CORE_STM32F4 PCB, but can also be used standalone for mini applications which only require USB MIDI and a small number of IOs or the Audio DAC.
- Easily available for private persons in small quantities and no SMD soldering skills required
- ARM Cortex-M4 CPU is widely supported by the GNU toolchain, accordingly source code can be compiled under Windows/Linux/MacOS w/o spending money for an expensive ARM compiler
- increased performance compared to STM32F1xx and LPC17xx because of the higher frequency (168 MHz)
- the enhanced instruction set with DSP operations makes Cortex-M4 very interesting for audio applications (e.g. Synths and Fx)
- MIOS32 applications are typically running more than 2..3 times faster than on STM32F103RE @72 MHz, and ca. 50% faster than on a LPC1769 @120 MHz
- Very useful integrated peripherals for MIDI and Synthesizer applications, such as UART, SPI, I2C, USB, CAN, Timers, ADC, DAC
- The USB OTG (Micro-USB) socket supports MIDI Host, which means that it's possible to connect a USB MIDI Keyboard or Synth (see also <a href="https://forum.midibox.org/t/usb-host-support-for-mbhp-core-stm32f4/18441" target="_blank">this forum article</a>)
- The on-board Audio DAC predestinates this module for synthesizer projects - it could even be used standalone without the MBHP_CORE_STM32F4 breakout board for this purpose.
- in distance to STM32F103RE, CAN and USB can be used in parallel
- It's easy to interface external components like [SD Cards](mbhp_sdcard.html) and [MBHP_ETH](mbhp_eth.html)
- STM32F4xx is supplied at 3V, but 5V tolerant inputs allow to access all existing MBHP modules without additional hardware.
- Performance boost by using the DMA for background operations, such as scanning DIN/DOUT modules, analog inputs but also I2S transfers (Audio Output) w/o loading the CPU
- Supported by a free available Realtime Operating System: <a href="https://www.freertos.org" target="_blank">FreeRTOS</a>
- no external flash programmer required, ST-LINK/V2 is part of the STM32F407G-DISC1 board to program the MIOS32 bootloader into a "virgin" device
- Fast upload of application code via USB MIDI (ca. 50kb/s) - thanks to the [MIOS32 Bootloader](mios32_bootstrap_newbies.html)

Ok, enough praises for this nice toy. Here a list of issues/imperfections that I don't really like:
- ADCs cannot be supplied at 5V, 3.3V is the limit, and the STM32F407G-DISC1 board uses an even lower voltage (3V). This decreases the signal/noise ratio. The [MBHP_AINSER64](mbhp_ainser64.html) and [MBHP_AINSER8](mbhp_ainser8.html) module helps to overcome this by using an external 5V ADC.
- Pin mapping suboptimal in some cases. E.g., the outputs of the integrated DAC (not the on-board Audio-DAC) overlay SPI1 pins. However, one DAC channel has been freed up with the small drawback that SPI1 can't be used in slave mode.\
  The IO pins of the SDIO peripheral (high speed SD Card access) conflicts with the on-board Audio DAC, so that it can't be used.\
  Although the chip contains 6 UARTs, only 4 RX and TX pins could be found for MIDI IN/OUT. IN3/OUT3 even have to use two different UARTs.
- No on-board Ethernet PHY
- No PHY for the second USB peripheral - would be nice to have, e.g. to support USB MIDI device and host (e.g. for the connection of a USB MIDI Keyboard), USB Memory Sticks or even a USB harddisk in parallel.

However, although some of these limitations are really annoying, the STM32F4 based solution is currently the best choice for future MIDIbox projects. It beats the [LPC1769](mbhp_core_lpc17.html) performance, flash/RAM resources and feature-wise. :-) Only drawback is the missing ethernet interface, but as long as only [OSC](midibox_osc.html) messages should be sent and received, the external [MBHP_ETH](mbhp_eth.html) module might be sufficient.
<dl>
  <dt><h2>  Installing the MIOS32 Bootloader </h2></dt>
  <dd>
  <dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_core_stm32f4_prog.jpg" width="280" alt="The STM32F407G-DISC1 board is equipped with an on-board debugger (right side) which is called ST-LINK/V2."> | The STM32F407G-DISC1 board is equipped with an on-board debugger (right side) which is called ST-LINK/V2. It has to be connected via a Mini-USB cable to your PC, and allows to program the flash of the target device (the STM32F407VE chip).<br> We use ST-LINK to install the MIOS32 Bootloader, so that a MIOS32 application can be flashed via USB-MIDI later with the Micro-USB connector at the left side. This approach will allow you to update an application on-the-fly without the need for a second USB port on your MIDIbox, it's even faster than via ST-LINK, and it will work under MacOS and Linux as well by using <a href="mios_studio.html">MIOS Studio</a> instead of the Windows propritary ST-LINK utility.! :-)
<img src="mbhp/mbhp_core_stm32f4_prog_win.png" width="280" alt="STM provides a Windows tool for ST-LINK/V2 which can be downloaded from this webpage."> | STM provides a Windows tool for ST-LINK/V2 which can be downloaded from <a href="https://www.st.com/en/development-tools/stsw-link004.html" target="_blank">this webpage</a>. You should also download the Windows driver, and install it before starting the ST-Link utility.<br> Linux and Mac Users could run the ST-LINK utility on a virtual machine like <a href="https://www.virtualbox.org" target="_blank">VirtualBox</a> (this is what I did). Alternatively, they could try alternative debugging tools like <a href="https://openocd.sourceforge.net" target="_blank">OpenOCD</a> or <a href="https://code.google.com/p/qstlink2/" target="_blank">qstlink2</a>. However, using the "official" utility is the most simple solution, especially because it's ready-to-go (no compile orgies, no hunting for missing libraries, etc...).<br> You only need to install the MIOS32 bootloader once, thereafter you can continue with the platform independent <a href="mios_studio.html">MIOS Studio</a>!
<a href="mbhp/mbhp_core_stm32f4_prog_win1.png"><img src="mbhp/mbhp_core_stm32f4_prog_win1.png" width="280" alt="After the STM32F407G-DISC1 board has been connected to your PC, the driver has been installed, and the ST-LINK utility has..."></a> | After the STM32F407G-DISC1 board has been connected to your PC, the driver has been installed, and the ST-LINK utility has been opened, try to connect to the ST-LINK by pushing the appr. button.
<a href="mbhp/mbhp_core_stm32f4_prog_win2.png"><img src="mbhp/mbhp_core_stm32f4_prog_win2.png" width="280" alt="The target device should be displayed."></a> | The target device should be displayed.
<a href="mbhp/mbhp_core_stm32f4_prog_win3.png"><img src="mbhp/mbhp_core_stm32f4_prog_win3.png" width="280" alt="Click on the small &quot;Program and Verify&quot; icon."></a> | Click on the small "Program and Verify" icon. Click on the "Browse" button and search for the project.hex binary of the STM32F407G-DISC1 directory which comes with the <a href="mios32_download.html">MIOS32 Bootloader</a> application.
<a href="mbhp/mbhp_core_stm32f4_prog_win4.png"><img src="mbhp/mbhp_core_stm32f4_prog_win4.png" width="280" alt="The success message should show up after the programming procedure."></a> | The success message should show up after the programming procedure.
<a href="mbhp/mbhp_core_stm32f4_prog_led.jpg"><img src="mbhp/mbhp_core_stm32f4_prog_led.jpg" width="280" alt="Finally press the (black) Reset button on the STM32F407G-DISC1 board."></a> | Finally press the (black) Reset button on the STM32F407G-DISC1 board. The green status LED should flash two times (effect via PWM modulation) - the MIOS32 bootloader is up and running!
<a href="mbhp/mbhp_core_stm32f4_2usb.jpg"><img src="mbhp/mbhp_core_stm32f4_2usb.jpg" width="280" alt="The bootloader doesn't work through the USB port of ST-LINK."></a> | The bootloader doesn't work through the USB port of ST-LINK. Instead, a second USB cable has to be connected to the Micro-USB socket at the left side of the board!<br> After the cable has been plugged in, wait until your operating system has found the interface and installed the legacy USB MIDI driver (typically works immediately under MacOS and Linux, but could take several seconds under Windows).<br> <a href="mios32_bootstrap_newbies.html">More informations about the bootloader can be found here</a>.
<a href="mbhp/mbhp_core_stm32f4_prog_miosstudio.png"><img src="mbhp/mbhp_core_stm32f4_prog_miosstudio.png" width="280" alt="Now start MIOS Studio, select the correct MIDI IN and OUT ports (called &quot;MIOS32&quot; or &quot;MIOS32 Bootloader&quot;)."></a> | Now start <a href="mios_studio.html">MIOS Studio</a>, select the correct MIDI IN and OUT ports (called "MIOS32" or "MIOS32 Bootloader"). MIOS Studio should be able to query the device parameters as shown at the left picture.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Required Firmware Update for newer board version </h2></dt>
  <p class="INFO">Newer board versions marked with <b>MB997D</b> require a firmware update for STM Link, so that the microcontroller can boot with Micro USB power supply instead of the ST-Link connector. This update can be done with the ST Link Utility:</p>
<p></p><div><a href=""><img src="mbhp/st_link_firmware_update.png" width="347" height="112"></a></div>
</dl>

<dl>
  <dt><h2>  Using the STM32F407G-DISC1 Board standalone </h2></dt>
  <p class="INFO">You've probably already noticed, that the board is powered via the ST-LINK connector CN1, and not via the USB connector CN5 which is used for USB-MIDI. This can be changed by bridging the PA9 pin to the 5V input with a short cable:<br>
</p><p></p><div><img src="mbhp/mbhp_core_stm32f4_standalone.jpg" width="550" height="382"></div>
<p class="INFO">In addition, it makes sense to mount dual row pin headers at the bottom of the PCB for P1 and P2:<br>
</p><p></p><div><img src="mbhp/mbhp_core_stm32f4_headers.jpg" width="550" height="327"></div>
<p class="INFO">Two 2x25 SIL headers are required (e.g. Reichelt order number: <a href="https://www.reichelt.de/index.html?ACTION=3;ARTICLE=19494;SEARCH=SL%202X25G%202,54" target="_blank">SL 2X25G 2,54</a>). The usage of such headers has the advantage, that later you can plug the STM32F407G-DISC1 board on the MBHP_CORE_STM32F4 module into the corresponding female sockets - and that you can remove it, e.g. to plug it into another MBHP_CORE_STM32F4 module.
</p><p></p><div><img src="mbhp/mbhp_core_stm32f4_fheaders.jpg" width="550" height="338"></div>
</dl>

<dl>
   <dt><h2>  Download </h2></dt>
   <dd>
   <dd>
<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data | Quick-view
<i>MBHP_CORE_STM32F4_V1</i> | <a href="mbhp/mbhp_core_stm32f4.pdf">mbhp_core_stm32f4.pdf</a> | under construction | <a href="mbhp/mbhp_core_stm32f4_0.jpg">mbhp_core_stm32f4_0.jpg</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Additional informations
! File | Size | Description
<a href="#parts">Parts List</a> | - | What you have to buy for this module (see below)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the core module:
  <dd></dd></p>
<!-- TABLE pins -->
! Name | No. of pins | Description
J17 | 2 | This jumper enables power supply via USB (it connects PA9 with 5V, the same as recommended for the standalone version above). Before closing the jumper, ensure that any other supply sources (e.g. at J2) are removed to avoid shorts or backcurrents to your PC!
Micro-USB | 6 | Alternatively the core module can be supplied via USB (prefered solution).<br> Once multiple LEDs and/or backlit LCDs are connected to the core module, it's recommended to use a "selfpowered" USB Hub like <a href="https://www.reichelt.de/de/de/shop/produkt/digitus_usb_2_0_4-port_schwarz_alu_inkl_nt-118151" target="_blank">this one from Reichelt</a>. Advantage: it has a power-switch!<br> Using a hub has another advantage: it can be used to power multiple core modules even when no PC is available - this saves you from buying dedicated PSUs (therefore powering via J1 is obsolete).<br> The USB port provides the "MIDI USB" protocol by default, which works more than 50..100 times faster than a common MIDI IN/OUT connection. Also protocols like "Mass Storage Device" (MSD) to access a SD Card directly from a computer are provided by most MIOS32 based firmwares.<br> Applications can be updated quickly via USB port as <a href="mios32_bootstrap_newbies.html">explained here</a>.
J2 | 2 | <b>When used as +5V output:</b> to supply modules which are not connected to a Jxx port which already provides a 5V output. Note that the 7805 gets very hot when it delivers currents above 500 mA. Maximum current drain is 1A!<br> <b>When used as +5V input: </b> for supplying the core from an external stabilized Power Supply Unit (PSU).
J4A<br>J4B | 4 | Two IIC ports. Interface to <a href="mbhp_bankstick.html">BankSticks</a> or to MBHP_IIC_* modules like <a href="mbhp_iic_midi.html">MBHP_IIC_MIDI</a>.
J5a/b | 2*10 | Analog sources (like pots) can be connected to this port (8 pots maximum). If more analog pins should be scanned, please use the <a href="mbhp_ainser64.html">MBHP_AINSER64</a> module! There are also some application which use this pin as digital in- or output (mostly described in the README.md file of the application).<br> Alternatively J5 pins can also be used as digital input and/or output pins (MIOS32_BOARD_J5_*, see tutorial applications). And J5B.A6 (MIDI IN3) and J5B.A7 (MIDI OUT3) provide an alternative MIDI IO port as well if "#define MIOS32_UART_NUM 3" has been added to the mios32_config.h file (defines the number of UART ports).
J8/J9 | 10 | DMA driven SPI port which works at 5V level. J8 is the interface to the <a href="mbhp_dout.html">DOUT module</a> chain, whereas J9 is the interface to the <a href="mbhp_din.html">DIN module</a> chain.
J11E | 10 | This port provides four MIDI IOs at ca. 5V level (the pin is configured in open-drain mode, so that a resistor connected between the MOx pins and 5V can pull the output level to 3V or 5V. Normally this pull-up resistor is not required if an opto coupler is used at the receiver side)<br> Interface to the <a href="mbhp_midi_io.html">MBHP_MIDI_IO</a> breakout board.
J15a/b | 16 | Interface to one or two <a href="mbhp_lcd.html">LC display module(s)</a>.<br> Please note that the pinout is different compared to the <a href="mbhp_core.html">MBHP_CORE</a> module!<br> See also special section at the end of this page!
J15_S | 3 | Allows to select between 5V and 3.3V based LCDs.<br> For common LCDs (5V based) please stuff the jumper between the middle and 5V pin - the LCD won't be supplied (= won't work) without this jumper!
J16 | 10 | DMA driven SPI port at 3.3V level for <a href="mbhp_sdcard.html">SD Card</a> and <a href="mbhp_eth.html">MBHP_ETH</a>, and additional fast serial interfaces in future. Two chip select lines are available, additional chip selects could be provided by other free pins.<br> Note: the MBHP_CORE_STM32F4 module has an on-board SD Card Socket, which is directly connected to J16!
J18 | 2 | CAN interface at TTL level as used by <a href="midibox_network.html">MBNet</a>.
J19 | 8 | SPI interface to application specific module extensions at 5V level like the <a href="mbhp_ainser8.html">AINSER8</a>, <a href="mbhp_ainser64.html">AINSER64</a> and <a href="mbhp_aout.html">AOUT</a> module. Two chip select lines are available, additional select lines can be taken from free pins.
J10A<br>J10B | 10 | General purpose IO ports with 8 pins each, accessible via MIOS32_BOARD_J10* functions. J10A is mostly used for the "Standard Control Surface" (SCS, see the appr. tutorial application and <a href="mbhp/mbhp_scs_for_j10.pdf">this schematic</a>) to connect buttons and encoders without the need for a DIN Shift Register.
<!-- /TABLE -->
</dd>
</dl>

<dl>
   <dt><h2 id="parts">  Parts List </h2></dt>
   <dd>
<p class="DESC">Parts for one MBHP_CORE_STM32F4 module. The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. If a distributor sells a part in a different size, the number of pieces is noted in front of the link.</p>
  <dd>
<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
# Board
Module | 1 | STM32F407G-DISC1 evaluation board from STMicroelectronics | [STM32 F407GDISC1](https://www.reichelt.com/de/en/shop/product/discovery_kit_usb_windows_xp_7_8-219363) | [STM32F407G-DISC1](https://www.mouser.com/en/ProductDetail/STMicroelectronics/STM32F407G-DISC1?qs=mKNKSX85ZJejxc9JOGT45A%3D%3D)
IC1 | 1 | 74HCT541, DIP-20 package (e.g. Texas Instruments SN74HCT541N) | [74HCT 541](https://www.reichelt.com/de/en/shop/product/buffer_8-channel_ttl-compatible_dip-20-3420) | [SN74HCT541N](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HCT541N?qs=xJkDX%2FqrskMfAdKvqtBRuw%3D%3D)
for IC1 | 1 | IC socket, 20 pins (DIP-20) | [GS 20](https://www.reichelt.com/de/en/ic-socket-20-pin-double-spring-contact-gs-20-p8212.html) | [1-2199298-6](https://www.mouser.com/c/?q=1-2199298-6)
IC2 | 1 | 74HC595, DIP-16 package (e.g. Texas Instruments SN74HC595N) | [74HC 595](https://www.reichelt.com/de/en/shop/product/shift_register_3-state_output_2_6_v_dil-16-3269) | [SN74HC595N](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC595N?qs=IEl3ej0IqwBTHkYa8XPoMQ%3D%3D)
for IC2 | 1 | IC socket, 16 pins (DIP-16) | [GS 16](https://www.reichelt.com/de/en/shop/product/ic_socket_16-pin_double_spring_contact-8208) | [1-2199298-4](https://www.mouser.com/en/ProductDetail/TE-Connectivity/1-2199298-4?qs=fK8dlpkaUMvpL10rY9Abiw%3D%3D)
T1 | 1 | BC337 transistor, TO-92. Alternatively 2N3904, but note that the outer pins (E and C) are exchanged, so that it has to be mounted the other way round | [BC 337-16](https://www.reichelt.com/de/en/shop/product/bipolar_transistor_npn_45v_0_8a_0_625w_to-92-4985) | [BC33716TA](https://www.mouser.com/c/?q=BC33716TA)
D1 | 1 | 1N4148 diode, DO-35 | [1N 4148](https://www.reichelt.com/de/en/shop/product/switching_diode_100_v_150_ma_do-35-1730) | [1N4148](https://www.mouser.com/ProductDetail/onsemi/1N4148?qs=i4Fj9T%2FoRm8RMUhj5DeFQg%3D%3D)
C14, C15 | 2 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
R7a/b, R8a/b | 4 | Resistor 2.2k, 1/4W | [1/4W 2,2K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_2_2_kohm-1369) | [CFR-25JB-52-2K2](https://www.mouser.com/c/?q=CFR-25JB-52-2K2)
R11, R13 | 2 | Resistor 1k, 1/4W | [1/4W 1,0K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_1_0_kilo-ohms-1315) | [CFR-25JB-52-1K](https://www.mouser.com/c/?q=CFR-25JB-52-1K)
R12 | 1 | Resistor 10k, 1/4W | [1/4W 10K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4w_5_10_kilo-ohms-1338) | [CFR-25JB-52-10K](https://www.mouser.com/en/ProductDetail/YAGEO/CFR-25JB-52-10K?qs=oypCK0zG32646UD7yHncYg%3D%3D)
R33 | 1 | Resistor array 4 x 1k, SIL-5 (5 pins, pin 1 is the common pin) | [SIL 5-4 1,0K](https://www.reichelt.de/de/de/shop/produkt/widerstandsnetzwerk_1_0_kohm_sternschaltung_4wid_5pins-17670) | [4605X-101-102LF](https://www.mouser.com/c/?q=4605X-101-102LF)
P1, P2 | 2 | Trimpot 10k, 6 mm, horizontal (Piher PT6KV) | [PT 6-L 10K](https://www.reichelt.com/de/en/shop/product/setting_potentiometer_horizontal_6mm_10_k-ohm-14982) | [PT6KV-103A2020](https://www.mouser.com/c/?q=PT6KV-103A2020)
J4-J11, J16, J19 | 10 | Box header 2x5, straight, 2.54 mm pitch (German: "Wannenstecker") | [WSL 10G](https://www.reichelt.com/de/en/shop/product/box_connector_10-pin_straight-22816) | [61201021621](https://www.mouser.com/c/?q=61201021621)
J15A, J15B | 2 | Box header 2x8, straight, 2.54 mm pitch (German: "Wannenstecker") | [WSL 16G](https://www.reichelt.com/de/en/shop/product/box_connector_16-pin_straight-22822) | [61201621621](https://www.mouser.com/c/?q=61201621621)
J2, J15_S, J17, J18 | 1 | Pin header 1x36, straight, 2.54 mm pitch. Cut it into 3 pieces with 2 pins and 1 piece with 3 pins, the remaining pins are spares | [SL 1X36G 2,54](https://www.reichelt.com/de/en/shop/product/36-pin_header_straight_pitch_2_54-19504) | [68000-136HLF](https://www.mouser.com/c/?q=68000-136HLF)
for J15_S, J17 | 2 | Jumper, 2.54 mm pitch | [JUMPER 2,54GL RT](https://www.reichelt.com/de/en/shop/product/jumper_red_with_lug-9018) | [M7567-05](https://www.mouser.com/c/?q=M7567-05)
for the module | 2 | Female header 2x25, straight, 2.54 mm pitch. DigiKey has a cheaper alternative to the Mouser part: <a href="https://www.digikey.com/en/products/detail/sullins-connector-solutions/PPPC252LFBN-RC/810264" target="_blank">PPPC252LFBN-RC</a> | [BL 2X25G 2,54](https://www.reichelt.de/de/de/shop/produkt/2x25pol_buchsenleiste_gerade_rm_2_54-6080) | [SSW-125-01-G-D](https://www.mouser.com/c/?q=SSW-125-01-G-D)
SD Card | 1 | SD Card socket 3M SD-RSMT-2-MQ (or SD-RSMT-2-MQ-WF, same part in other packaging). <b>Discontinued by the manufacturer</b>, but distributors still have <a href="https://octopart.com/search?q=SD-RSMT-2-MQ" target="_blank">remaining stock</a>.<br> Possible replacement: TE Connectivity <a href="https://www.digikey.com/en/products/detail/te-connectivity-amp-connectors/2041021-4/2571152" target="_blank">2041021-4</a> (also discontinued, remaining stock at DigiKey). According to the datasheets the signal pins and locating pegs match, but this combination hasn't been tested yet. The card is pulled out by hand (no push-push mechanism), and the shield tabs don't reach the ground pads of the PCB: connect the shield to a ground pad with a short wire | - | [SD-RSMT-2-MQ](https://www.mouser.com/ProductDetail/3M-Electronic-Solutions-Division/SD-RSMT-2-MQ?qs=1Dv50y8t490imlwVQJuy5w%3D%3D)
# Cables
J* (2x5) | 10 | IDC socket 2x5, 2.54 mm pitch (German: "Pfostenbuchse"), the quantity depends on the modules you want to connect | [PFL 10](https://www.reichelt.com/de/en/shop/product/10-pin_idc_socket_with_strain_relief-14571) | [61201023021](https://www.mouser.com/c/?q=61201023021)
J15A, J15B | 2 | IDC socket 2x8, 2.54 mm pitch (German: "Pfostenbuchse") for LCDs | [PFL 16](https://www.reichelt.com/de/en/shop/product/16-pin_idc_socket_with_strain_relief-14573) | [61201623021](https://www.mouser.com/ProductDetail/Wurth-Elektronik/61201623021?qs=ZtY9WdtwX57DLOr1z4RBOw%3D%3D)
Ribbon cable | 1 | 16 wires, 1.27 mm pitch, 3 m (Mouser sells it per foot). Can be split for the 2x5 connectors | [AWG 28-16G 3M](https://www.reichelt.com/de/en/shop/product/flat_ribbon_cable_awg_28_16-pin_grey_3-m_ring-47640) | 10 x [3365/16FT](https://www.mouser.com/c/?q=517-3365%2F16FT)
USB cable | 1 | USB A to Micro-B, ca. 1.8 m, for the USB MIDI connection. In order to install the bootloader you need also a USB A to Mini-B cable once | [GOOBAY 93181](https://www.reichelt.com/de/en/usb-2-0-cable-a-connector-to-micro-b-connector-1-8-m-goobay-93181-p286819.html) | [MB-A-2M-BK](https://www.mouser.com/c/?q=MB-A-2M-BK)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide</h2></dt>
  <dd>
  <dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_core_stm32f4_1.jpg" width="280" height="208" alt="It's always a good idea to start with the smallest components to simplify mounting."> | It's always a good idea to start with the smallest components to simplify mounting.<br> So, start with the resistors and diodes: <ul class="CL"> <li>R7a, R7b, R8a, R8b: 2.2k </li><li>R11, R13: 1k </li><li>R12: 10k </li><li>R33: 4x1k resistor array (polarity!) </li><li>D1: 1N4148 (polarity!) <ul> </ul></li></ul>
<img src="mbhp/mbhp_core_stm32f4_2.jpg" width="280" height="207" alt="Continue with caps, transistor and trimpots: C14, C15 = 100 nF ceramic caps T1: BC337 transistor P1, P2: 10k trimpots"> | Continue with caps, transistor and trimpots: <ul class="CL"> <li>C14, C15 = 100 nF ceramic caps </li><li>T1: BC337 transistor </li><li>P1, P2: 10k trimpots </li></ul>
<img src="mbhp/mbhp_core_stm32f4_3.jpg" width="280" height="213" alt="Mount the IC sockets and DIL headers: IC1: 20 pin socket IC2: 16 pin socket 10 2x5 DIL headers 2 2x8 DIL headers"> | Mount the IC sockets and DIL headers: <ul class="CL"> <li>IC1: 20 pin socket </li><li>IC2: 16 pin socket </li><li>10 2x5 DIL headers </li><li>2 2x8 DIL headers </li></ul>
<img src="mbhp/mbhp_core_stm32f4_4.jpg" width="280" height="211" alt="And then the remaining headers: 2 2x25 female SIL headers for the STM32F407G-DISC1 module 3 1x2 male SIL header 1 1x3 male..."> | And then the remaining headers: <ul class="CL"> <li>2 2x25 female SIL headers for the STM32F407G-DISC1 module </li><li>3 1x2 male SIL header </li><li>1 1x3 male SIL header </li><li>2 jumpers stuffed on J17 (USB PWR) and J15_S to select the LCD voltage (5V or 3.3V) </li><li>SD Card socket </li></ul>
<img src="mbhp/mbhp_core_stm32f4_5.jpg" width="280" height="196" alt="And finally put the ICs, and then the STM32F407G-DISC1 module into the sockets: IC1: 74HCT541 IC2: 74HC595 STM32F407G-DISC1"> | And finally put the ICs, and then the STM32F407G-DISC1 module into the sockets: <ul class="CL"> <li>IC1: 74HCT541 </li><li>IC2: 74HC595 </li><li>STM32F407G-DISC1 </li></ul>
<img src="mbhp/mbhp_core_stm32f4_6.jpg" width="280" height="160" alt="The bootloader can be installed on the STM32F4 chip by connecting a Mini-USB cable at the right side of the module (see also..."> | The bootloader can be installed on the STM32F4 chip by connecting a Mini-USB cable at the right side of the module (see also description in the "Installing the MIOS32 Bootloader" section of this page) - this only has to be done once, thereafter updates are possible via MIOS Studio. This Mini-USB socket can't be used for USB MIDI based connections!
<img src="mbhp/mbhp_core_stm32f4_7.jpg" width="280" height="152" alt="Applications (and bootloader updates) can be installed via MIOS Studio by connecting a Micro-USB cable at the left side of..."> | Applications (and bootloader updates) can be installed via MIOS Studio by connecting a Micro-USB cable at the left side of the module. This USB port is also used for common USB MIDI connections.
<!-- /TABLE -->
</dd>
  </dd>
<p></p><div><img src="mbhp/mbhp_midi_io_chain.jpg" width="550" height="174"></div>
<p class="DESC">
In order to add up to 4 MIDI IN and OUT ports, you will need one or two MBHP_MIDI_IO modules. Please <a href="mbhp_midi_io.html">follow this page</a>.
</p>
</dl>

<dl>
  <dt><h2>  Special Guide: Connecting a 2x40 (or 2x20) LCD</h2></dt>
  <dd>
  <p class="INFO">The pinning of the 2x8 LCD connectors J15A and J15B is mirrored to simplify the cabling of common 2x20 and 2x40 displays (and partly due to historical reasons - it's originated from the so called "UltraPCB").<br>
J15 Pin 1 (labeled with Vs) goes to Pin 1 of the LCD (normaly named "Vss").<br>
Following picture illustrates the orientation of the IDC connectors:
</p><p></p><div><img src="mbhp/mbhp_core_stm32f4_lcd_connection.jpg" width="550" height="412"></div>
<p class="DESC">See also <a href="mbhp/mbhp_lcd_2x20_mios32.pdf">this schematic</a>.
</p><p class="DESC">You should be able to change the contrast of the LCD with the contrast pot. If the lumination pot changes the contrast instead, the orientation of the IDC connectors is not correct (rotated by 180 degrees).
  </p></dd>
</dl>

<dl>
  <dt><h2>  Credits </h2></dt>
  <dd><p class="DESC">Thanks to Tim aka. SmashTV for creating the PCB layout. PCBs are available at <a href="https://modularaddict.com/core-stm32f4-pcb-midibox" target="_blank">Modular Addict</a>.</p><p>
  </p></dd>
</dl>

<!-- FOOTER -->
