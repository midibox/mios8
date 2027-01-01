<!-- HEADER 3 MBHP USB GM5 Module -->

# MIDIbox Hardware Platform, USB GM5 Module

<div><img class="full" src="mbhp/mbhp_usb_gm5_v1_1.jpg" width="500" height="380"></div>

<dl>
   <dt><h2>  Background Infos </h2></dt>
   <dd>
<ul class="CL">
  <li><a href="https://www.midibox.org/forum/index.php/topic,11387.msg90225.html#msg90225" target="_blank">Forum Article</a></li>
  <li><a href="https://www.midibox.org/dokuwiki/tk_gm5_bulkorder" target="_blank">Wiki Page for GM5 and "Small PCB" order</a></li>
  <li><a href="https://www.midibox.org/dokuwiki/gm5x5x5" target="_blank">Wiki Page for order of fully featured GM5 Expansion Board</a></li>
</ul>
  </dd>
</dl>

<dl>
   <dt><h2>  Download </h2></dt>
   <dd>
   <dd><p class="DESC">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</p>

<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data | Quick-view
<i>MBHP_USB_GM5_V1_1</i> | <a href="mbhp/mbhp_usb_gm5.pdf">mbhp_usb_gm5.pdf</a> | <a href="mbhp/mbhp_usb_gm5_v1_2.brd">mbhp_usb_gm5_v1_2.brd</a> | <a href="mbhp/mbhp_usb_gm5_v1_2.gif">mbhp_usb_gm5_v1_2.gif</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Additional informations
! File | Size | Description
<a href="#parts">Parts List</a> | - | What you have to buy for this module (see below)
<a href="mbhp/mbhp_usb_gm5_4io_board.pdf">mbhp_usb_gm5_4io_board.pdf</a> | 13k | Breakout board for 4 additional MIDI INs and 4 additional MIDI OUTs
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the USB GM5 module:</p>
  <dd>
<!-- TABLE pins -->
! Name | No. of pins | Description
J1, J2, J3 | 2 | Configuration jumpers. See table in schematic
J4 | 3 | MIDI In1 Jack (opto isolated)
J5 | 3 | MIDI Out1 Jack
J6 | 10 | Digital MIDI IO pins. Can be used for direct digital connections to J11 (MIDI Link port) of the <a href="mbhp_core.html">MBHP_CORE</a> module. Connect a J6:Ox pin to J11:MI, and J6.Ix to J11:MO. Up to 5 cores can be bidirectionally linked this way. Ground (J11:Vs, don't forget it!) is available at J7.<br> For audio applications like MIDIbox SID, MIDIbox FM or MIDIbox CV it is recommended to use an optocoupler at MIDI In to avoid a ground loop between USB and audio (-> 50 Hz hum!)<br> For a full featured 2x5 MIDI Interface, line I2-I5 and O2-O5 can be connected to a breakout board with 4 additional opto isolated MIDI INs and 4 additional MIDI Out Jacks.
J7 | 2 | External power supply port. The "Vs" (GND) pin provides the ground for digital MIDI IO connections to J11 (MIDI Link port) of the <a href="mbhp_core.html">MBHP_CORE</a> module. Cores could be USB powered via J7, but this isn't recommended for audio applications like MIDIbox SID, MIDIbox FM or MIDIbox CV since this will lead to a ground loop between USB and audio (-> 50 Hz hum!). Note also, that a USB host limits the max. current drain to 500 mA.<br> This port can also be used to power a breakout board for 4 additional MIDI IOs + optocoupler.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2 id="parts">  Parts List </h2></dt>
   <dd>
<p class="DESC">Parts for one MBHP_USB_GM5 module. The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. If a distributor sells a part in a different size, the number of pieces is noted in front of the link.</p>
  <dd>
<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
# Components
IC2 | 1 | GM5 chip from Ploytec (SMD). Sold by <a href="https://www.usb-audio.com/gm5/" target="_blank">Ploytec</a>, minimum quantity is 5 chips | - | -
IC1 | 1 | 6N138 optocoupler, DIP-8 package | [6N 138](https://www.reichelt.com/de/en/optocoupler-6n-138-p2859.html) | [6N138](https://www.mouser.com/ProductDetail/Lite-On/6N138?qs=PByDJ0nQNwrHY388gp7wNw%3D%3D)
IC3 | 1 | 24C04 EEPROM, DIP-8 package (e.g. Microchip 24LC04B-I/P). Optional | [24LC04B-I/P](https://www.reichelt.com/de/en/eeprom-4-kb-2x-256-x-8-i2c-400-khz-2-5--5-5-v-dip-8-24lc04b-i-p-p40073.html) | [24LC04B-I/P](https://www.mouser.com/c/?q=24LC04B-I%2FP)
for IC1, IC3 | 2 | IC socket, 8 pins (DIP-8) | [GS 8](https://www.reichelt.com/de/en/ic-socket-8-pin-double-spring-contact-gs-8-p8230.html) | [1-2199298-2](https://www.mouser.com/c/?q=1-2199298-2)
Q1 | 1 | 16 MHz crystal, HC49 package | [16,0000-HC49U-S](https://www.reichelt.com/standaardquartz-basistoon-16-000000-mhz-16-0000-hc49u-s-p32852.html) | [ABL-16.000MHZ-B2](https://www.mouser.com/ProductDetail/ABRACON/ABL-16.000MHZ-B2?qs=A7YjigRBFZlH19Ss3q%2BAbA%3D%3D)
D1 | 1 | 1N4148 diode | [1N 4148](https://www.reichelt.com/de/en/shop/product/switching_diode_100_v_150_ma_do-35-1730) | [1N4148](https://www.mouser.com/ProductDetail/onsemi/1N4148?qs=i4Fj9T%2FoRm8RMUhj5DeFQg%3D%3D)
Rx/Tx | 1 | LED 3 mm, green | [LED 3MM GN](https://www.reichelt.com/de/en/shop/product/led_3_mm_wired_green_74_mcd_38_-10227) | [WP710A10LGD](https://www.mouser.com/c/?q=WP710A10LGD)
C1, C2 | 2 | Ceramic capacitor 22 pF, 2.5 mm pitch | [KERKO 22P](https://www.reichelt.com/de/en/ceramic-capacitor-22-p-kerko-22p-p9281.html) | [K220J15C0GF5TL2](https://www.mouser.com/c/?q=K220J15C0GF5TL2)
C3 | 1 | Ceramic capacitor 1 uF, 5 mm pitch | [Z5U-5 1,0&micro;](https://www.reichelt.com/de/en/multi-layer-ceramic-capacitor-1-0-20--z5u-5-1-0--p22985.html) | [C322C105K5R5TA](https://www.mouser.com/ProductDetail/KEMET/C322C105K5R5TA?qs=AbvNRnczFITGWoFhoGOLBw%3D%3D)
C4, C5 | 2 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
C6 | 1 | Electrolytic capacitor 10 uF, 35V or more, radial, 2 or 2.5 mm pitch, 5 mm diameter | [RAD 10/35](https://www.reichelt.com/de/en/shop/product/electrolytic_capacitor_5_x_11_mm_spacing_2_0_mm-23716) | [ECA-1HM100](https://www.mouser.com/c/?q=ECA-1HM100)
R11, R12 | 2 | Resistor 27 Ohm, 1/4W | [1/4W 27](https://www.reichelt.com/fr/fr/r-sistance-couche-de-carbone-1-4w-5-27-ohms-1-4w-27-p1389.html) | [CFR-25JB-52-27R](https://www.mouser.com/c/?q=CFR-25JB-52-27R)
R6, R29, R38, R55 | 4 | Resistor 220 Ohm, 1/4W | [1/4W 220](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_220_ohm-1382) | [CFR-25JB-52-220R](https://www.mouser.com/c/?q=CFR-25JB-52-220R)
R14, R15, R56 | 3 | Resistor 1k, 1/4W | [1/4W 1,0K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_1_0_kilo-ohms-1315) | [CFR-25JB-52-1K](https://www.mouser.com/c/?q=CFR-25JB-52-1K)
R28 | 1 | Resistor 4.7k, 1/4W | [1/4W 4,7K](https://www.reichelt.com/de/en/carbon-film-resistor-1-4-w-5-4-7-kohm-1-4w-4-7k-p1425.html) | [CFR-25JB-52-4K7](https://www.mouser.com/ProductDetail/Yageo/CFR-25JB-52-4K7?qs=oypCK0zG3252T%2FvSUvCH9g%3D%3D)
# Connectors and cables
USB | 1 | USB socket, type B, right angle, PCB mounting | [USB BW](https://www.reichelt.com/de/en/usb-panel-socket-series-b-angled-pcb-assembly-usb-bw-p22186.html) | [61400416121](https://www.mouser.com/c/?q=61400416121)
J4, J5 | 2 | MIDI socket: DIN socket, 5 pins (180 degrees), right angle, PCB mounting | [MABP 5S](https://www.reichelt.com/de/en/din-socket-5-pin-semi-circular-printed-version-mabp-5s-p11178.html) | [KCDX-5S-N](https://www.mouser.com/ProductDetail/Kycon/KCDX-5S-N/?qs=uMQTibCNu0QKDGeRAj6hLg%3D%3D)
J6, J7 | 1 | Pin header 2x40, straight, 2.54 mm pitch. Cut it into 1 piece with 2x5 pins (J6) and 1 piece with 2 pins (J7), the remaining pins are spares. Alternatively separate pin headers | [SL 2X40G 2,54](https://www.reichelt.de/2x40pol-stiftleiste-gerade-rm-2-54-sl-2x40g-2-54-p19498.html) | [61301021121](https://www.mouser.com/c/?q=61301021121),<br>[61300211121](https://www.mouser.com/c/?q=61300211121)
USB cable | 1 | USB 2.0 cable, A plug to B plug, 1.8 m | [AK 672/HS-2,0](https://www.reichelt.com/de/en/shop/product/usb_2_0_cable_hi-speed_tm_a_connector_to_b_connector_1_8_m-63612) | -
# Optional breakout board for 4 additional MIDI INs and OUTs
Board | 1 | Prototype board, 200 x 100 mm, 2.54 mm pitch | [H25PR200](https://www.reichelt.com/de/en/breadboard-laminated-paper-200x100-mm-h25pr200-p8273.html) | -
Optocouplers | 4 | 6N138 optocoupler, DIP-8 package | [6N 138](https://www.reichelt.com/de/en/optocoupler-6n-138-p2859.html) | [6N138](https://www.mouser.com/ProductDetail/Lite-On/6N138?qs=PByDJ0nQNwrHY388gp7wNw%3D%3D)
for the optocouplers | 4 | IC socket, 8 pins (DIP-8) | [GS 8](https://www.reichelt.com/de/en/ic-socket-8-pin-double-spring-contact-gs-8-p8230.html) | [1-2199298-2](https://www.mouser.com/c/?q=1-2199298-2)
Diodes | 4 | 1N4148 diode | [1N 4148](https://www.reichelt.com/de/en/shop/product/switching_diode_100_v_150_ma_do-35-1730) | [1N4148](https://www.mouser.com/ProductDetail/onsemi/1N4148?qs=i4Fj9T%2FoRm8RMUhj5DeFQg%3D%3D)
Resistors | 12 | Resistor 220 Ohm, 1/4W | [1/4W 220](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_220_ohm-1382) | [CFR-25JB-52-220R](https://www.mouser.com/c/?q=CFR-25JB-52-220R)
Resistors | 4 | Resistor 1k, 1/4W | [1/4W 1,0K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_1_0_kilo-ohms-1315) | [CFR-25JB-52-1K](https://www.mouser.com/c/?q=CFR-25JB-52-1K)
Resistors | 4 | Resistor 4.7k, 1/4W | [1/4W 4,7K](https://www.reichelt.com/de/en/carbon-film-resistor-1-4-w-5-4-7-kohm-1-4w-4-7k-p1425.html) | [CFR-25JB-52-4K7](https://www.mouser.com/ProductDetail/Yageo/CFR-25JB-52-4K7?qs=oypCK0zG3252T%2FvSUvCH9g%3D%3D)
Capacitor | 1 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
Capacitor | 1 | Electrolytic capacitor 10 uF, 35V or more, radial, 2 or 2.5 mm pitch, 5 mm diameter | [RAD 10/35](https://www.reichelt.com/de/en/shop/product/electrolytic_capacitor_5_x_11_mm_spacing_2_0_mm-23716) | [ECA-1HM100](https://www.mouser.com/c/?q=ECA-1HM100)
MIDI sockets | 8 | MIDI socket: DIN socket, 5 pins (180 degrees), right angle, PCB mounting | [MABP 5S](https://www.reichelt.com/de/en/din-socket-5-pin-semi-circular-printed-version-mabp-5s-p11178.html) | [KCDX-5S-N](https://www.mouser.com/ProductDetail/Kycon/KCDX-5S-N/?qs=uMQTibCNu0QKDGeRAj6hLg%3D%3D)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Windows Driver </h2></dt>
  <dd>
<p class="DESC">All major platforms (Windows/Linux/MacOS) natively support the USB MIDI protocol, so that the 5 MIDI IO ports of GM5 will be available without additional driver installation. However, the Microsoft driver has some flaws (e.g. no multi client capability, corrupted SysEx transfers when large blocks are transfered, 1 mS latency between each event when they are sent over multiple ports) which can only be solved with a dedicated driver.</p>
<p class="DESC"><a href="https://www.ploytec.de" target="_blank">Ploytec</a> (the makers of the GM5 chip) provide a Windows driver, which overcomes all these limitations. The performance is great, and the best: for GM5 buyers it's free!<br>
<b>Download:</b>
  </p><ul class="CL">
    <li><a href="gm5/midibox.org_gm5_WIN32_1.0.10.zip">midibox.org_gm5_WIN32_1.0.10.zip from 2009-11-27</a> (32bit version)
    </li><li><a href="gm5/midibox.org_gm5_X64_1.0.10.zip">midibox.org_gm5_X64_1.0.10.zip from 2009-11-27</a> (64bit version)
  </li></ul>
<p class="DESC"><b>Hint:</b> it's possible to give each MIDI port it's own name by editing the [Strings] section in the midibox.org_gm5.inf file.<br>
Example:
<tt></tt></p><pre>
WDM.MIDI_1.szPname="MIDIbox SID (1)"
WDM.MIDI_2.szPname="MIDIbox FM (2)"
WDM.MIDI_3.szPname="MIDIbox SEQ (3)"
WDM.MIDI_4.szPname="MIDIbox Stribe (4)"
WDM.MIDI_5.szPname="Keyboard (5)"
</pre>
<p class="INFO">This helps you to organize your MIDI ports, so that they are easier to find:
</p><div><img src="gm5/gm5_multi_port.gif" width="658" height="168"></div>
  </dd>
</dl>

<dl>
  <dt><h2>  FAQ </h2></dt>
  <dd>
    <ul class="CL">
       <li><b>Q:</b> the EEPROM is marked as optional in the schematic, what does this mean?<br>
           <b>A:</b> it means, that you don't need to mount an EEPROM to get the module working. It's only a minor feature which helps to separate the modules in the device list if more than 2 devices are connected to a PC, so that they don't appear under the same name. Instead of midibox.org or ploytec.com you could give it the name of your wife/girlfriend or whoever.<br>
              The EEPROM can only be programmed with a special <a href="https://github.com/midibox/mios8/tree/master/mbhp/mbhp_usb_gm5_eeprom">application</a> running on a <a href="mbhp_core.html">MBHP_CORE</a> module.<br>
              My proposal if you are unsure about this option: don't buy an EEPROM, you don't really need it, even when multiple GM5 modules are connected to your PC!</li>
       <li><b>Q:</b> I want to use two GM5 modules for getting 10 MIDI IO ports, how can I give them individual names?<br>
           <b>A:</b> Break the bridge at J8 of the PCB with a small screwdriver, so that IC2:IO4 is not connected to ground anymore. This selects the ploytec.com VID, so that your operating system can differ between two devices (midibox.org and ploytec.com) and installs an individual .inf file.<br>
           If more ports with individual names are required, you could use different IO number configurations (J1..J3), since this results into different PIDs. Alternativeley you can use an EEPROM to define your own IO port configuration and PID - so long VID is assigned to Ploytec range, the Windows driver will find it.<br>
           Note that without individual names, your OS will numerate the ports so that you are still able to differ between them.</li>
       <li><b>Q:</b> Is a dedicated driver planned for MacOS or Linux?<br>
           <b>A:</b> This isn't required, as the legacy drivers are already working great!</li>
    </ul>
  </dd>
</dl>

<!-- FOOTER -->
