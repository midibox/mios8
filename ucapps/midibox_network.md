<!-- HEADER 3 MIDIbox Network -->

# MIDIbox Network (MBNet)

### Defined in January 2007

The MIDIbox Network concept is the basis for linking multiple [Core Modules](mbhp_core.html) in the upcoming [MIDIbox SID V2](midibox_sid_v2_wishlist.html) project, and it will replace the [MIDIbox Link](midibox_link.html) which was used in the previous version.

The High Level Protocol (HLP) has been prepared for communication with other MIDIbox applications over the same network. It is multimaster capable. Up to 128 network nodes are supported. 8 nodes can act as a master, and all nodes can operate as slaves.

Note that it isn't the intention to define an universal protocol for multiple purposes. The scope is on exchanging control informations and RAM buffer contents, similar to [MIDI](https://www.midibox.org/dokuwiki/doku.php?id=midi_specification), but much faster and especially bidirectional without the need for point-to-point connections (MIDI Out->MIDI In).
<dl>
  <dt><h2>  Physical/Transfer Layer </h2></dt>
  <dd><p class="DESC">For the physical/transfer layer the <a href="https://en.wikipedia.org/wiki/Controller_Area_Network" target="_blank">CAN (Controller Area Network)</a> standard has been selected, since many inexpensive microcontrollers are available in the meantime, which include an integrated CAN controller. The PIC18F4685 is predestinated for <a href="mios.html">MIOS</a>, as it not only contains an ECAN peripheral, but also enough RAM (no compatibility issues) and more than enough flash memory (96k) for upcoming MIDIbox applications.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  High Level Protocol </h2></dt>
  <dd><p class="DESC">The HLP uses a simple request-acknowledge scheme. A master sends a message to the slave and waits for a response, before the next message is sent. There is no stack-based implementation allowed like known from TCP. The software based flow control throttles the bandwidth, but also reduces the memory and data managing requirements for the slaves. The CPU load is low compared to other bidirectional interfaces like IIC or SPI, the bitrate is higher (1 MBit/s), accordingly CAN is a good selection for performance critical applications.</p>
<p class="DESC">The ECAN peripheral is configured in Mode 1 (Enhanced Legacy Mode) with 1 transmit buffer for sending commands, 7 receive buffers for receiving commands from different masters, and a dedicated transmit and receive buffer for handling the acknowledge messages.</p>
<p class="DESC">CAN frames are sent in extended format with 29 bit identifier. Parts of the identifier contain control or address informations. The acceptance mask only filters the bitfield 10:3 (8 bits). 7 bits for addressing the node, and another for seperating acknowledge messages:</p>
<p></p><div><img src="mbnet/mbnet_id.gif" width="500" height="74"></div>
<p class="DESC">The 2-bit wide TOS (Type-Of-Service) field qualifies the CAN message for different purposes. Together with the A (acknowledge) flag, 8 different types are available:</p><p>
</p><p></p><table width="100%" border="0" cellspacing="1" cellpadding="1">
  <tr>
    <td class="TABCOLOR1" width="20"><span class="fs-small"><strong>A</strong></span></td>
    <td class="TABCOLOR1" width="20"><span class="fs-small"><strong>TOS</strong></span></td>
    <td class="TABCOLOR1"><span class="fs-small"><strong>Purpose</strong></span></td>
    <td class="TABCOLOR1"><span class="fs-small"><strong>Control Field</strong></span></td>
    <td class="TABCOLOR1"><span class="fs-small"><strong>Payload</strong></span></td>
  </tr>
  <tr>
    <td class="TABCOLOR2">0</td>
    <td class="TABCOLOR2">0</td>
    <td class="TABCOLOR2">Special Service</td>
    <td class="TABCOLOR2">Bitfield 18:11 contains the service ID, Bitfield 26:19 is unused</td>
    <td class="TABCOLOR2">depends on service, see below</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">0</td>
    <td class="TABCOLOR2">1</td>
    <td class="TABCOLOR2">Read RAM</td>
    <td class="TABCOLOR2">Bitfield 26:11 contains the address (16-bit, 64k address space), the acknowledge response with TOS=1 will always contain 8 bytes, starting from the given address.<br>Depending on the application, the RAM could be segmented into different partitions for different purposes (e.g. Patch, Ensemble, Drumkit)</td>
    <td class="TABCOLOR2">unused</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">0</td>
    <td class="TABCOLOR2">2</td>
    <td class="TABCOLOR2">Write RAM</td>
    <td class="TABCOLOR2">Bitfield 26:11 contains the address (16-bit, 64k address space).</td>
    <td class="TABCOLOR2">1-8 bytes which will be written into RAM</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">0</td>
    <td class="TABCOLOR2">3</td>
    <td class="TABCOLOR2">Ping</td>
    <td class="TABCOLOR2">unused, the acknowledge response with TOS=0 will contain 8 bytes with the Pong Response (see below)</td>
    <td class="TABCOLOR2">unused</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR1" width="20"><span class="fs-small"><strong>A</strong></span></td>
    <td class="TABCOLOR1" width="20"><span class="fs-small"><strong>TOS</strong></span></td>
    <td class="TABCOLOR1"><span class="fs-small"><strong>Purpose</strong></span></td>
    <td class="TABCOLOR1"><span class="fs-small"><strong>Control Field</strong></span></td>
    <td class="TABCOLOR1"><span class="fs-small"><strong>Payload</strong></span></td>
  </tr>
  <tr>
    <td class="TABCOLOR2">1</td>
    <td class="TABCOLOR2">0</td>
    <td class="TABCOLOR2">Acknowledge Response with status "Ok"</td>
    <td class="TABCOLOR2">Bitfield 18:11 contains the node ID of the sender for doublechecking the flow.</td>
    <td class="TABCOLOR2">no payload on normal replies.<br>8 bytes on a ping response ("Pong"). Structure see below.</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">1</td>
    <td class="TABCOLOR2">1</td>
    <td class="TABCOLOR2">Acknowledge Response on Read</td>
    <td class="TABCOLOR2">Bitfield 18:11 contains the node ID of the sender for doublechecking the flow.</td>
    <td class="TABCOLOR2">8 bytes, starting from the requested address (A=0, TOS=1)</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">1</td>
    <td class="TABCOLOR2">2</td>
    <td class="TABCOLOR2">Acknowledge Response with status "Retry"</td>
    <td class="TABCOLOR2">Bitfield 18:11 contains the node ID of the sender.</td>
    <td class="TABCOLOR2">Sent when a slave was not ready for handling the requested TOS, e.g. if it has been temporary locked by another master.</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">1</td>
    <td class="TABCOLOR2">3</td>
    <td class="TABCOLOR2">Acknowledge Response with status "Error"</td>
    <td class="TABCOLOR2">Bitfield 18:11 contains the node ID of the sender.</td>
    <td class="TABCOLOR2">Sent on an unknown or invalid message.</td>
  </tr><tr>
</tr></table>
<p class="DESC">The Node field contains the MIOS Device ID (0-127) of the receiver, and the MS field contains bitfield 6:4 of the MIOS Device ID of the master (0, 16, 32, 48, ... 112), to which the slave will acknowledge. Accordingly, the MIOS Device ID of the master is reduced to 8 possible values. Bitfield 3:0 has to be 0!</p>
<p class="DESC">If a slave doesn't respond within 10 miliseconds, it can be assumed that it is not connected to the network. Optionally the master can retry the transmission.</p>
<p class="DESC">A master can detect a slave during runtime by sending a ping, waiting for the pong response, and checking the content of the payload (hot-plug).</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Ping Response (Device Identifier) </h2></dt>
  <dd><p class="DESC">The Ping Response ("Pong") contains an 8 byte identifier which allows the master to determine the compatibility of the detected slave.</p>
<p></p><table width="100%" border="0" cellspacing="1" cellpadding="1">
  <tr>
    <td class="TABCOLOR1" width="40"><span class="fs-small"><strong>Byte #</strong></span></td>
    <td class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
  </tr>
  <tr>
    <td class="TABCOLOR2">0</td>
    <td class="TABCOLOR2">Protocol Version - currently: 1</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">1-4</td>
    <td class="TABCOLOR2">4 Characters which identify the Slave Type.<br>Currently supported: "SID " (MIDIbox SID)</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">5</td>
    <td class="TABCOLOR2">Major Version Number of the Firmware.<br>For "SID ": 1 or 2</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">6-7</td>
    <td class="TABCOLOR2">Subversion Number of the Firmware, 16bit value, little-endian coded (low-byte first)</td>
  </tr><tr>
</tr></table>
<p class="DESC">The identifier not only allows a master to check, if a slave is compatible, e.g. with the control surface. It also allows to switch between different parameter and control structures. If for example a <a href="midibox_sid.html">MIDIbox SID</a> receives the identifier of a <a href="midibox_fm.html">MIDIbox FM</a>, it could automatically adapt the menu and encoder/button/LED functions to this different synthesizer.</p>
<p class="DESC">However, the HLP is not flexible enough for exchanging meta informations about synthesizers and control surfaces. The application must be prepared for supporting new devices. New synths will always require a firmware update (and some programming effort), so long they are not a derivative of an already supported synth.
  </p></dd>
</dl>

<dl>
  <dt><h2>  Special Service </h2></dt>
  <dd><p class="DESC">The Special Service TOS (0) can be seen as a TOS extension with up to 256 additional commands to a slave. Command 0-15 is reserved for the HLP and MIOS, whereas Command 16-127 is application specific.</p>
<p></p><table width="100%" border="0" cellspacing="1" cellpadding="1">
  <tr>
    <td class="TABCOLOR1" width="40"><span class="fs-small"><strong>Service</strong></span></td>
    <td class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
  </tr>
  <tr>
    <td class="TABCOLOR2">0</td>
    <td class="TABCOLOR2">Lock receiver for the given master (MS field).<br>The receiver will stall the main thread (interrupts still allowed) and only reply to incoming messages from the master which has requested the lock. If another master has already locked, the receiver will send a retry response.<br>This command should be used for fast bulk dumps to ensure best transfer rates with best response times.</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">1</td>
    <td class="TABCOLOR2">Unlock receiver. Once this message has been received, the receiver will continue the main thread. Upcoming messages could be acknowledged with higher latencies (typical 100 uS..1mS, up to 10 mS)</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">2, 3</td>
    <td class="TABCOLOR2">reserved for HLP specific services</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">4</td>
    <td class="TABCOLOR2">MIOS call: USER_Init - payload=0 (no parameters)</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">5</td>
    <td class="TABCOLOR2">MIOS call: USER_MPROC_DebugTrigger - payload=4 bytes (values copied into WREG and MIOS_PARAMETER[123])</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">6</td>
    <td class="TABCOLOR2">MIOS call: USER_MPROC_NotifyReceivedEvent - payload=3 bytes (values copied into MIOS_PARAMETER[123])</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">7</td>
    <td class="TABCOLOR2">MIOS call: USER_MPROC_NotifyReceivedByte - payload=1 byte (value copied into WREG and MIOS_PARAMETER1)</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">8</td>
    <td class="TABCOLOR2">MIOS call: USER_DIN_NotifyToggle - payload=2 bytes (values copied into WREG and MIOS_PARAMETER[12])</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">9</td>
    <td class="TABCOLOR2">MIOS call: USER_ENC_NotifyChange - payload=2 bytes (values copied into WREG and MIOS_PARAMETER[12])</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">10</td>
    <td class="TABCOLOR2">MIOS call: USER_AIN_NotifyChange - payload=3 bytes (values copied into WREG and MIOS_PARAMETER[123])</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">11-15</td>
    <td class="TABCOLOR2">reserved for additional MIOS calls</td>
  </tr><tr>
  </tr><tr>
    <td class="TABCOLOR2">16-127</td>
    <td class="TABCOLOR2">Application specific services</td>
  </tr><tr>
</tr></table>
<p class="DESC">MIOS calls are useful for remote-controlling a MIDIbox. Button, Pot and Encoder movements can be simulated from another MIDIbox. Note that the application has to avoid recursions by itself. It must be prevented, that a button/pot/encoder movement starts a new CAN message, which could violate the simple request/acknowledge scheme of the HLP.</p>
<p class="DESC">Note also, that remote controlling could fail, if the application takes the controller (button/encoder/pot) value from a MIOS function, instead of the passed MIOS_PARAMETERs</p>
<p class="DESC">The call of USER_NotifyReceivedByte could bypass the integrated MIDI merger, incoming MIDI bytes could be mixed up with incoming CAN messages and "confuse" e.g. the SysEx parser. Therefore these messages only work under special circumstances. The preferred solution for applications is to provide dedicated special commands for SysEx-like transactions, or to allow access to the internal memory via RAM read/write (TOS 1/2) transactions.</p>
  </dd>
</dl>

<!-- FOOTER -->
