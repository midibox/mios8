<!-- HEADER 3 MBHP IIC MIDI Module -->

# MIDIbox Hardware Platform, IIC MIDI Module

<div><img class="full" src="mbhp/mbhp_iic_midi_sideview.jpg" width="550" height="464"></div>

The IIC MIDI module provides a bridge between IIC and MIDI, and mainly consists of a PIC16F88 microcontroller from <a href="https://www.microchip.com" target="_blank">Microchip</a>, which runs with a special firmware (not MIOS!).

IIC and MIDI are both serial interfaces:
- IIC (Inter-IC, the abbreviation "I2C" is oftenly used as well) is qualified for fast data exchange between multiple devices via a single clock and data line
- MIDI (Musical Instrument Digital Interface) is the asynchrous interface you propably know very well (otherwise you wouldn't be interested in this site ;-)

Combining these two interfaces opens the possibility to access multiple MIDI In and Out ports from a single [microcontroller](mbhp_core.html). In addition, the IIC MIDI "slaves" are doing some high level MIDI protocol handling in order to relieve the "master" core from time and memory intensive tasks. This improves the overall performance.

The firmware has been prepared for up to 4 IIC MIDI slaves connected via the IIC bus to a single master:
<div><img src="mbhp/mbhp_iic_midi_bus.gif" width="550" height="250" alt="The firmware has been prepared for up to 4 IIC MIDI slaves connected via the IIC bus to a single master"></div>

Each slave needs an unique address, which has to be be selected with two jumpers (binary coded). In theory up to 127 slaves could be attached to the bus by altering the base address within the firmware, but in practice the bus load could increase to a level, where buffers overflow and data get lost. Performance considerations are a complex topic, and I don't know if I will ever find the time to explain all the aspects in detail here, but I can say, that there shouldn't be performance issues with up to 4 IIC_MIDI slaves - this is the configuration I'm using for my own [MIDI Router](midi_router.html), which will be heavily tested under reallife conditions in the next years :)

As a sidenote it should be mentioned, that not only MBHP_IIC_MIDI modules can be attached to the IIC bus, but also [BankSticks](mbhp_bankstick.html) (IIC EEPROMs), IIC LCDs or even other microcontrollers with IIC slave interface - the MBHP_IIC_MIDI firmware can be used as template for such "gadgets", like special sensors, analog/digital IO extensions, bridges to RS232, PS2 ports or... how about ethernet, a wireless link or a modem? ;-)

<!-- TOC -->

<dl>
  <dt><h2>  Use Cases </h2></dt>
  <dd>
  <p class="DESC">The module has been developed with following use cases in mind:
  </p><ul class="CL">
    <li>as "workaround" for the annoying <a href="https://www.midibox.org/dokuwiki/eusart_bug">EUSART bug</a>, which exists in PIC18F4620 A3 and A4 (64k flash device) and PIC18F4550 A3 (USB device), and which affects the reliability of the MIDI Out port.<br>
    Note that this silicon bug doesn't exist in newer chip revisions anymore</li>
    <li>as basis for a flexible <a href="midi_router.html">MIDI Router</a></li>
    <li>as simple possibility to get additional, independent MIDI In and Out ports for projects like <a href="midibox_seq.html">MIDIbox SEQ</a> and <a href="midibox_sid.html">MIDIbox SID</a></li>
    <li>as template for even more powerful gadgets, developed by members of the MIDIbox community! :-)</li>
  </ul>
  </dd>
</dl>

<dl>
  <dt><h2>  Configuration and Interconnections </h2></dt>
  <dd>
    <p class="DESC">The <a href="mbhp/mbhp_iic_midi.pdf">MBHP_IIC_MIDI</a> schematic contains a superset of all components which are supported by the firmware.</p>
    <p class="DESC">There is also a reduced <a href="mbhp/mbhp_iic_midi_out_only.pdf">"OUT only"</a> version available, which only contains the parts that are required for a single MIDI Out port - this version is especially interesting for people, who want to use the module as workaround for the EUSART bug. Note that this circuit could be downstripped even more by removing the Power and Tx LED, but in this case debugging could get difficult. If this minimal circuit is built on a vector- or stripeboard, only the PIC16F88, a 20 MHz crystal, 4 caps, 4 resistors and 2 LEDs are required.</p>
<p class="DESC">Back to the complete version: the MBHP_IIC_MIDI address needs to be selected with jumpers at the J3 port. By default, both jumpers should be stuffed in order to select address 0x10. By removing jumpers, address 0x12, 0x14 or 0x16 can be selected. <b>Each slave module needs an unique address at the IIC bus, therefore never use the same configuration for more than one module!</b><br>
</p><div><img src="mbhp/mbhp_iic_midi_jumpers.gif" width="551" height="204"></div>
<p class="DESC">Port J4 is a "MIDIbox Link" port, which provides MIDI IN/OUT at TTL level. It can be connected to a <a href="mbhp_ltc.html">MBHP_LTC</a> module in order to duplicate the MIDI OUT, and to get a MIDI THRU. J4 can also be used for a direct connection to another core module without using optocouplers.</p>
<p class="DESC">Port J1 is currently not used, it's free for customizations in the firmware.</p>
<p class="DESC">Last not least J2: this is the IIC port which is realized as a DIL header in order to simplify the 1:1 bus wiring between slaves and master. 4 of these pins (Vs/Vd for power, SC/SD for IIC) have to be connected to the <b>pins with the same name</b> at CORE::J4 and to IIC_MIDI::J2 of the other slaves. The RI# output is a special signal which identicates, that the receive buffer has been filled. It will only be used by a small number of applications and need to be connected to the core module, further details can be found at the appr. project pages. If no special hint is given, let this pin open. Never connect the RI# lines of the slaves together, because this will cause a short circuit!</p>
<p class="DESC">A simplified interconnection diagram:<br>
</p><div><img src="mbhp/mbhp_iic_midi_interconnections.gif" width="550" height="429"></div>
<p class="DESC"><b>Imortant note for MBHP_CORE_V2 users:</b> an additional 1k pull-up resistor is required between the Vd and SC line, it has to be directly soldered at CORE::J4 in order to allow "clock stretching". Thats a method to delay serial transfers when a slave cannot response immediately on a master request. The pull-up resistor for the SD line is already available at the core module (CORE::R2).<br>
MBHP_CORE_V3 users will notice, that both pull-up resistors are already available - no additional resistor needs to be added!</p>
  </dd>
</dl>

<dl>
  <dt><h2>  PIC16F88 programming adapter</h2></dt>
  <dd>
<p class="DESC">Propably SmashTV and Mike will provide pre-programmed PIC16F88 in future, but so long this service is not available, you need to "burn" the firmware into the PIC16F88 by yourself (alternatively you could ask somebody in the forum) by using a PIC programmer like <a href="mbhp_burner.html">MBHP_BURNER</a>.</p>
<p class="DESC">For 40 pin programmers an adapter to 18 pin is required, the schematic is located <a href="mbhp/mbhp_burner_16f88_adapter.pdf">here</a>.
</p><p class="DESC">Pictures of the programming adapter:<br>
</p><div><img src="mbhp/mbhp_burner_16f88_adapter.jpg" width="345" height="200"></div>
<p class="DESC">The programming voltage is 13.1V (PIC16F device!), the programming software <a href="https://web.archive.org/web/20181217004940/https://www.sprut.de/electronic/soft/pbrenner.htm" target="_blank">PBrenner (old copy from archive.org)</a> has to be used.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  MBHP_IIC_MIDI transfer protocol </h2></dt>
  <dd>
    <p class="DESC">Details about the I2C protocol are described in the <a href="https://www.nxp.com/docs/en/user-guide/UM10204.pdf">I2C bus specification</a> of <a href="https://www.nxp.com" target="_blank">Philips</a>. So long you are using <a href="cmios_fun.html#MIOS_IIC_AckSend">MIOS functions</a> to access the module, you don't need to take care about these bitstreams - just continue at the next chapter which describes the access algorithms.</p>
    <p class="DESC"><b>Slave address:</b> the address could be confusing, therefore it will be mentioned first, that the MBHP_IIC_MIDI address is the IIC slave address leftshifted one (multiplied by two). Example: IIC address 0x08 is MBHP_IIC_MIDI address 0x10. This is to simplify the programming when appending the R/W# bit to the address. Thats also the reason, why MBHP_IIC_MIDI addresses are always even numbers.</p>
    <p class="DESC">If 0x10 is sent after a Start condition, we are starting a write operation on the first MBHP_IIC_MIDI module, when 0x11 is sent, we are starting a read operation.</p>
    <p class="DESC"><b>Transfers to MIDI OUT:</b> Transfers to the OUT port are "Master Write" operations. After the master has sent the Start condition and the address, it continues with the data bytes, which are directly forwarded to the MIDI Tx buffer of the MBHP_IIC_MIDI module. After the last byte a Stop condition has to be sent in order to release the bus:<br>
</p><div><img src="mbhp/mbhp_iic_midi_tx.gif" width="548" height="57"></div>
    <p class="DESC">The Tx buffer has a size of 96 bytes. Once the buffer is full, the slave will respond with a NAK (not acknoweledge, A bit=1). In this case, the master needs to send a Stop condition, thereafter it can retry.<br>
A Restart condition (start without Stop condition) is not allowed due to a silicon bug in the SSP module of most PIC16F derivatives.</p>
    <p class="DESC">The data value "0xff" (255 decimal) has a special purpose, because it is used as command mode token. The command mode has been prepared for future expansions of the firmware. Following sequences are currently supported:<br>
</p><ul class="CL">
  <li><b>FF 00:</b> enters and exits command mode, no further action.</li>
  <li><b>FF FF:</b> enters command mode, sends 0xff over MIDI OUT, exits command mode.</li>
  <li><b>FF &lt;cmd&gt; &lt;data1&gt; ... &lt;data_n&gt;:</b> enters command mode, branches to IIC_CMD_Handler in iic_cmd.asm on each byte being received. The maximum number of data bytes has to be determined within the handler, currently the handler just exits command mode after the first data byte.</li>
</ul>
<p class="DESC">The command mode leads to following requirement: if 0xff ("MIDI Reset") should be forwarded to the MIDI OUT port, the master has to sent it twice via IIC.</p>
    <p class="DESC"><b>Transfers from MIDI IN:</b> the master can either poll the receive state via IIC, or it can check the low-active RI# output of the MBHP_IIC_MIDI module (fastest solution, but requires an additional signal connection to the master). In case of polling via IIC, a Start condition and the address has to be sent. The R/W# flag must be 1 (Master Read operation). Thereafter the master can read the first byte which contains the "package type". If it is 0, the master can abort the transaction by sending NAK and a Stop condition:<br>
</p><div><img src="mbhp/mbhp_iic_midi_rx_type0.gif" width="554" height="53"></div>
    <p class="DESC">If the package type is not zero, the master has to read up to three additional bytes:<br>
</p><div><img src="mbhp/mbhp_iic_midi_rx_type_ne_0.gif" width="550" height="101"></div>
    <p class="DESC">The coding of a "package" is inspired from the <a href="https://www.usb.org/documents" target="_blank">USB MIDI</a> specification. Using this format has the advantage, that a MIDI-&gt;IIC-&gt;USB router just only needs to forward the package to the IN pipe of the USB host (the package type is the CIN, and the cable number can be ORed to the high-nibble). It also simplifies the implementation of a MIDI merger, because for all packages beside of SysEx, the forwarding streams don't need to be locked - MBHP_IIC_MIDI transmits the complete MIDI event:<br>
</p>
<!-- TABLE files bold=0 -->
! Type | Size | Description
0x00 | 3 | No package - all bytes are zero
0x01 | 3 | reserved
0x02 | 2 | two-byte system common messages like MTC, Song Select, etc.
0x03 | 3 | three-byte system common messages like SPP, etc.
0x04 | 3 | SysEx starts or continues
0x05 | 1 | Single-byte system common message or sysex sends with following single byte
0x06 | 2 | SysEx sends with following two bytes
0x07 | 3 | SysEx sends with following three bytes
0x08 | 3 | Note Off
0x09 | 3 | Note On
0x0a | 3 | Poly-Key Press
0x0b | 3 | Control Change
0x0c | 2 | Program Change
0x0d | 2 | Channel Preassure
0x0e | 3 | PitchBend Change
0x0f | 1 | Single Byte
<!-- /TABLE -->
  </dd>
</dl>

<dl>
  <dt><h2>  MBHP_IIC_MIDI access algorithms </h2></dt>
  <dd>
    <p class="DESC">With MIOS V1.9 and higher, the MBHP_IIC_MIDI device can be accessed in the following ways:</p>
    <p class="DESC"><b>MIOS Tx Buffer Redirection:</b> <a href="cmios_fun.html#MIOS_MIDI_TxBufferPut">MIOS_MIDI_TxBufferPut</a> operations can be redirected to a slave by selecting the address with <a href="cmios_fun.html#MIOS_MIDI_InterfaceSet">MIOS_MIDI_InterfaceSet</a> function:<br>
<tt></tt></p><pre>
  // send MIDI clock over internal MIDI Out with normal baudrate
  MIOS_MIDI_InterfaceSet(MIOS_MIDI_INTERFACE_COMMON);
  MIOS_MIDI_TxBufferPut(0xf8);
<!---->
  // send MIDI clock over MBHP_IIC_MIDI with address 0x10
  MIOS_MIDI_InterfaceSet(0x10);
  MIOS_MIDI_TxBufferPut(0xf8);
<!---->
  // switch back to default interface
  MIOS_MIDI_InterfaceAutoSet();
</pre>
    <p class="DESC"><b>Default Tx Redirection:</b> with MIOS Bootloader V1.2 and higher, Tx buffer operations will be automatically redirected to a MBHP_IIC_MIDI module by setting the address in byte 5 if the ID header. ID Example: 0000000000100000: sends outgoing MIDI data to MBHP_IIC_MODULE with address 0x10. The address can still be changed with the <a href="cmios_fun.html#MIOS_MIDI_InterfaceSet">MIOS_MIDI_InterfaceSet</a> during runtime, and it can be set back to the default value with <a href="cmios_fun.html#MIOS_MIDI_InterfaceAutoSet">MIOS_MIDI_InterfaceAutoSet</a></p>
    <p class="DESC"><b>Receive function:</b> following function can be used to receive a MIDI package:<br>
<tt></tt></p><pre>
<!---->
// global array which stores the package
unsigned char iic_midi_package[4];
<!---->
/////////////////////////////////////////////////////////////////////////////
// This function polls the given MBHP_IIC_MIDI module for a new package
// it returns != 0 on a new package, the data will be copied into the
// global array "iic_midi_package[4]" (this is to speed up parameter passing)
/////////////////////////////////////////////////////////////////////////////
unsigned char IIC_MIDI_Receive(unsigned char addr) __wparam
{
  // start IIC access
  MIOS_IIC_Start();
<!---->
  // send address, abort if NAK received
  if( !MIOS_IIC_ByteSend(addr | 1) ) {
    MIOS_IIC_Stop();
    return 0;
  }
<!---->
  // receive package type, abort if type is 0x00
  if( (iic_midi_package[0] = MIOS_IIC_ByteReceive()) == 0x00 ) {
    MIOS_IIC_NakSend();  // abort transfer
    MIOS_IIC_Stop();     // stop IIC
    return 0;
  }
  MIOS_IIC_AckSend();
<!---->
  // receive three bytes
  iic_midi_package[1] = MIOS_IIC_ByteReceive();
  MIOS_IIC_AckSend();
  iic_midi_package[2] = MIOS_IIC_ByteReceive();
  MIOS_IIC_AckSend();
  iic_midi_package[3] = MIOS_IIC_ByteReceive();
  MIOS_IIC_NakSend();
<!---->
  // stop IIC access
  MIOS_IIC_Stop();
<!---->
  return 1;
}
</pre>
    <p class="DESC"><b>Transmit function:</b> following function can be used to send a MIDI package:<br>
<tt></tt></p><pre>
// this table contains the number of bytes depending on the package type
const unsigned char iic_midi_type_bytes[16] = { 0,0,2,3,3,1,2,3,3,3,3,3,2,2,3,1 };
<!---->
/////////////////////////////////////////////////////////////////////////////
// This function sends a package to the given MBHP_IIC_MIDI module
// the package content is expected in the global array iic_midi_package[4]
// 0 is returned if the module is not available
/////////////////////////////////////////////////////////////////////////////
unsigned char IIC_MIDI_Send(unsigned char addr) __wparam
{
  unsigned char retry_ctr;
  unsigned char i;
  unsigned char num_bytes;
<!---->
  // start IIC access
  MIOS_IIC_Start();
<!---->
  // send address
  retry_ctr = 0;
  while( !MIOS_IIC_ByteSend(addr) ) {
    // slave has sent a NAK - retry 255 times
    MIOS_IIC_Stop();
    if( ++retry_ctr == 255 )
      return 0;
    MIOS_IIC_Start();
  }
<!---->
  // send package
  num_bytes = iic_midi_type_bytes[iic_midi_package[0] &amp; 0x0f];
  for(i=0; i&lt;num_bytes; ++i) {
    retry_ctr = 0;
    while( !MIOS_IIC_ByteSend(iic_midi_package[i+1]) ) {
      // slave has sent a NAK - retry
      // the address needs to be sent again!
      MIOS_IIC_Stop();
      MIOS_IIC_Start();
      while( !MIOS_IIC_ByteSend(addr) ) {
	MIOS_IIC_Stop();
	if( ++retry_ctr == 255 )
	  return 0;
	MIOS_IIC_Start();
      }
    }
  }
<!---->
  // stop IIC access
  MIOS_IIC_Stop();
<!---->
  // the complete package has been transmitted
  return 1;
}
</pre>
  <p class="DESC">Note that the IIC_MIDI_Send() function can be "beautified" by using a separate function for sending the address - I've choosen the long version to simplify the reading. An assembly optimized version can be found in the <a href="midi_router.html">MIDI Router</a> project.</p>
  <p class="DESC">Please note also, that this version doesn't take care about the special condition for sending a "0xff" byte over MIDI - the assembly optimized version will just be called recursively. This method would really "explode" the above example.</p>
    <p class="DESC"><b>MIDI Routing:</b> the above examples might look complex, but they simplify MIDI routing a lot - here a simple snippet, which forwards incoming packages from the first MBHP_IIC_MIDI module to the second:<br>
<tt></tt></p><pre>
/////////////////////////////////////////////////////////////////////////////
// This function is called by MIOS after startup to initialize the 
// application
/////////////////////////////////////////////////////////////////////////////
void Init(void) __wparam
{
  // enable clock stretching
  MIOS_IIC_CtrlSet(0x01);
}
<!---->
/////////////////////////////////////////////////////////////////////////////
// This function is called by MIOS in the mainloop when nothing else is to do
/////////////////////////////////////////////////////////////////////////////
void Tick(void) __wparam
{
  if( IIC_MIDI_Receive(0x10) ) {
    if( !IIC_MIDI_Send(0x12) ) {
      MIOS_LCD_Clear();
      MIOS_LCD_PrintCString("Slave 0x12 not connected");
      MIOS_LCD_MessageStart(255);
    }
  }
}
</pre>
   <p class="DESC">Here a variant, which only forwards Control Change (CC) packages:<br>
<tt></tt></p><pre>
/////////////////////////////////////////////////////////////////////////////
// This function is called by MIOS in the mainloop when nothing else is to do
/////////////////////////////////////////////////////////////////////////////
void Tick(void) __wparam
{
  if( IIC_MIDI_Receive(0x10) &amp;&amp; iic_midi_package[0] == 0x0b ) {
    if( !IIC_MIDI_Send(0x12) ) {
      MIOS_LCD_Clear();
      MIOS_LCD_PrintCString("Slave 0x12 not connected");
      MIOS_LCD_MessageStart(255);
    }
  }
}
</pre>
  </dd>
</dl>

<dl>
   <dt><h2>  Download </h2></dt>
   <dd>
   <dd><p class="DESC">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</p>

<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data | Quick-view
<i>MBHP_IIC_MIDI</i> | <a href="mbhp/mbhp_iic_midi.pdf">mbhp_iic_midi.pdf</a> | <a href="mbhp/mbhp_iic_midi_v3.brd">mbhp_iic_midi_v3.brd</a> | <a href="mbhp/mbhp_iic_midi_v3.gif">mbhp_iic_midi_v3.gif</a>
<i>MBHP_IIC_MIDI</i> | <a href="mbhp/mbhp_iic_midi_out_only.pdf">mbhp_iic_midi_out_only.pdf</a> | not planned | -
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Firmware
! File | Size | Description
<a href="mbhp/mbhp_iic_midi_v1_0c.zip">mbhp_iic_midi_v1_0c.zip</a> | 23k | This package contains the precompiled firmware and the source code for PIC16F88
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
   <dt><h2 id="parts">  Parts List </h2></dt>
   <dd>
<p class="DESC">Parts for one complete MBHP_IIC_MIDI module (MIDI IN and OUT). The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. If a distributor sells a part in a different size, the number of pieces is noted in front of the link.</p>
<p class="DESC">Users of the old MBHP_CORE_V2 module need an additional 1k resistor, see <a href="#configuration-and-interconnections">Configuration and Interconnections</a>.</p>
  <dd>
<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
IC1 | 1 | PIC16F88-I/P, DIP-18 package. Has to be programmed with the MBHP_IIC_MIDI firmware, see above | [PIC 16F88-I/P](https://www.reichelt.com/de/en/shop/product/mcu_picmicro_7_kb_20_mhz_dil-18-58512) | [PIC16F88-I/P](https://www.mouser.com/en/ProductDetail/Microchip-Technology/PIC16F88-I-P/?qs=3huTxzs8ogrcnY75RptLuQ%3D%3D)
for IC1 | 1 | IC socket, 18 pins (DIP-18). Strongly recommended, because the PIC has to be removed for firmware updates | [GS 18](https://www.reichelt.com/de/en/shop/product/ic_socket_18-pin_double_spring_contact-8210) | [4818-3000-CP](https://www.mouser.com/c/?q=4818-3000-CP)
IC2 | 1 | 6N138 optocoupler, DIP-8 package | [6N 138](https://www.reichelt.com/de/en/optocoupler-6n-138-p2859.html) | [6N138](https://www.mouser.com/ProductDetail/Lite-On/6N138?qs=PByDJ0nQNwrHY388gp7wNw%3D%3D)
for IC2 | 1 | IC socket, 8 pins (DIP-8) | [GS 8](https://www.reichelt.com/de/en/ic-socket-8-pin-double-spring-contact-gs-8-p8230.html) | [1-2199298-2](https://www.mouser.com/c/?q=1-2199298-2)
Q1 | 1 | 20 MHz crystal, parallel resonant (parallel cut), HC49 package | [20,0000-HC49U-S](https://www.reichelt.com/de/en/shop/product/standard_quartz_fundamental_20_0_mhz-32853) | [ABL-20.000MHZ-B2](https://www.mouser.com/en/ProductDetail/ABRACON/ABL-20000MHZ-B2/?qs=zLkLEWnxMJwfJ1OKBMthLQ%3D%3D)
C1, C2 | 2 | Ceramic capacitor 15 pF, 2.5 mm pitch (the Reichelt part has 5 mm pitch, bend the wires) | [KERKO-500 15P](https://www.reichelt.com/de/en/ceramic-capacitor-500-v-15-p-kerko-500-15p-p9322.html) | [K150J15C0GF5TL2](https://www.mouser.com/c/?q=K150J15C0GF5TL2)
C3 | 1 | Electrolytic capacitor 10 uF, 35V or more, radial, 2 or 2.5 mm pitch, 5 mm diameter | [RAD 10/35](https://www.reichelt.com/de/en/shop/product/electrolytic_capacitor_5_x_11_mm_spacing_2_0_mm-23716) | [ECA-1HM100](https://www.mouser.com/c/?q=ECA-1HM100)
C4 | 1 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
D1 | 1 | 1N4148 diode | [1N 4148](https://www.reichelt.com/de/en/shop/product/switching_diode_100_v_150_ma_do-35-1730) | [1N4148](https://www.mouser.com/ProductDetail/onsemi/1N4148?qs=i4Fj9T%2FoRm8RMUhj5DeFQg%3D%3D)
R1, R2, R3, R8, R9, R10 | 6 | Resistor 220 Ohm, 1/4W | [1/4W 220](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_220_ohm-1382) | [CFR-25JB-52-220R](https://www.mouser.com/c/?q=CFR-25JB-52-220R)
R6 | 1 | Resistor 1.2k, 1/4W | [1/4W 1,2K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_1_2_kilo-ohms-1321) | [CFR-25JB-52-1K2](https://www.mouser.com/c/?q=CFR-25JB-52-1K2)
R7 | 1 | Resistor 5.6k, 1/4W | [1/4W 5,6K](https://www.reichelt.com/de/en/carbon-film-resistor-1-4-w-5-5-6-kohm-1-4w-5-6k-p1439.html) | [CFR-25JB-52-5K6](https://www.mouser.com/c/?q=CFR-25JB-52-5K6)
R4, R5 | 2 | Resistor 10k, 1/4W | [1/4W 10K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4w_5_10_kilo-ohms-1338) | [CFR-25JB-52-10K](https://www.mouser.com/en/ProductDetail/YAGEO/CFR-25JB-52-10K?qs=oypCK0zG32646UD7yHncYg%3D%3D)
Pwr | 1 | LED 3 mm, green | [LED 3MM GN](https://www.reichelt.com/de/en/shop/product/led_3_mm_wired_green_74_mcd_38_-10227) | [WP710A10LGD](https://www.mouser.com/c/?q=WP710A10LGD)
Rx | 1 | LED 3 mm, yellow | [LED 3MM ST GE](https://www.reichelt.com/de/en/led-3-mm-standard-yellow-led-3mm-st-ge-p6830.html) | [WP710A10LYD](https://www.mouser.com/c/?q=WP710A10LYD)
Tx | 1 | LED 3 mm, red | [LED 3MM ST RT](https://www.reichelt.com/de/en/led-3-mm-standard-red-led-3mm-st-rt-p6828.html) | [WP710A10LID](https://www.mouser.com/c/?q=WP710A10LID)
J5, J6 | 2 | MIDI socket: DIN socket, 5 pins (180 degrees), right angle, PCB mounting | [MABP 5S](https://www.reichelt.com/de/en/din-socket-5-pin-semi-circular-printed-version-mabp-5s-p11178.html) | [KCDX-5S-N](https://www.mouser.com/ProductDetail/Kycon/KCDX-5S-N/?qs=uMQTibCNu0QKDGeRAj6hLg%3D%3D)
J1-J3 | 1 | Pin header 2x40, straight, 2.54 mm pitch. Cut it into 2 pieces with 2x5 pins (J1, J2) and 1 piece with 2x2 pins (J3), the remaining pins are spares. Alternatively separate pin headers | [SL 2X40G 2,54](https://www.reichelt.de/2x40pol-stiftleiste-gerade-rm-2-54-sl-2x40g-2-54-p19498.html) | 2 x [61301021121](https://www.mouser.com/c/?q=61301021121),<br>[61300421121](https://www.mouser.com/c/?q=61300421121)
J4 | 1 | Pin header 1x36, straight, 2.54 mm pitch. Cut off 1 piece with 4 pins, the remaining pins are spares | [SL 1X36G 2,54](https://www.reichelt.com/de/en/shop/product/36-pin_header_straight_pitch_2_54-19504) | [68000-136HLF](https://www.mouser.com/c/?q=68000-136HLF)
for J3 | 2 | Jumper, 2.54 mm pitch | [JUMPER 2,54GL RT](https://www.reichelt.com/de/en/shop/product/jumper_red_with_lug-9018) | [M7567-05](https://www.mouser.com/c/?q=M7567-05)
Cables | 1 | Ribbon cable, 16 wires, 1.27 mm pitch, 3 m (Mouser sells it per foot). Can be split for smaller connectors | [AWG 28-16G 3M](https://www.reichelt.com/de/en/shop/product/flat_ribbon_cable_awg_28_16-pin_grey_3-m_ring-47640) | 10 x [3365/16FT](https://www.mouser.com/c/?q=517-3365%2F16FT)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Testing </h2></dt>
  <dd><p class="DESC">A software loopback application (iic_midi_sw_loopback) can be found in the <a href="mios_download.html">MIOS Download</a> section, which scans for available slaves, and directly forwards incoming MIDI data to the output ports of the same MBHP_IIC_MIDI slaves. This is a perfect application to test the module(s), and the included iic_midi.asm/iic_midi.h files can be used as module driver for selfwritten applications as well.</p><p>
  </p></dd>
</dl>

<dl>
  <dt><h2>  More PICs </h2></dt>
  <dd><p class="DESC"><img src="mbhp/mbhp_iic_midi_connected_to_core.jpg" width="500" height="320"><br>A single full stuffed MBHP_IIC_MIDI module connected to a MBHP_CORE (SmashTV's PCB version)</p></dd>
  <dd><p class="DESC"><img src="mbhp/mbhp_iic_midi_two_out_only.jpg" width="500" height="487"><br>Two MIDI-Out only modules (SmashTV's PCB version)</p></dd>
</dl>

<dl>
  <dt><h2>  Credits </h2></dt>
  <dd><p class="DESC">Thank-you goes to SmashTV who created the PCB layout, and to Michael Klein who supplied me with several free prototype boards (great service!)</p><p>
  </p></dd>
</dl>

<!-- FOOTER -->
