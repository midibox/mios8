<!-- HEADER 3 MBHP IIC SpeakJet Module -->

# MIDIbox Hardware Platform, IIC SpeakJet Module

**This module is [expired](mbhp_expired.html), as the SpeakJet chip can be directly connected to the [MBHP_CORE_LPC17](mbhp_core_lpc17.html) module!**

Short comments to the features of this module:
- SpeakJet accessible via IIC, device ID 0x20, 0x22, 0x24 or 0x26 (selectable via two jumpers at J2)
- In addition, the SpeakJet can be controlled from a COM port. The two serial streams are merged within PIC16F88
- For debugging, the received IIC data is forwarded to COM Rx as well
- SpeakJet baudrate configured to 19200 baud during startup
- Audio Amp circuit not part of schematic yet - a good solution will be part of the final schematic

<dl>
  <dt><h2>  MIDIbox SpeakJet Application</h2></dt>
  <dd>
    <p class="INFO">Audiocommander has developed an application for this module! Details, firmware and an improved circuit can be found in the <a href="https://www.midibox.org/dokuwiki/doku.php?id=midibox_speakjet">MIDIbox Wiki</a>.</p>
  </dd>
  <dt><h2>  For Programmers: MBHP_IIC_SPEAKJET access algorithm </h2></dt>
  <dd>
    <p class="DESC">With MIOS V1.9 and higher, the MBHP_IIC_SPEAKJET module can be accessed in the following transmit functions:</p>
<tt><pre>
// allowed IDs: 0x20, 0x22, 0x24 or 0x26 
// (selectable with J2 of the MBHP_IIC_SPEAKJET module)
#define SPEAKJET_SLAVE_ID 0x20
<!---->
// this variable contains the current slave number
unsigned char slave;
<!---->
/////////////////////////////////////////////////////////////////////////////
// This function initializes the interface to MBHP_IIC_SPEAKJET
/////////////////////////////////////////////////////////////////////////////
void IIC_SPEAKJET_Init(void) __wparam
{
  MIOS_IIC_Stop();  // init IIC interface
<!---->
  slave = 0xff;     // set invalid slave number
}
<!---->
<!---->
/////////////////////////////////////////////////////////////////////////////
// This function starts a serial transfer to SpeakJet
// it terminates with 0 if the IIC device is busy or not available
/////////////////////////////////////////////////////////////////////////////
unsigned char IIC_SPEAKJET_TransmitStart(unsigned char _slave) __wparam
{
  unsigned char retry_ctr;
<!---->
  // invalidate slave number
  // (to avoid that TransmitByte will send something if slave not available)
  slave = 0xff;
<!---->
  // start IIC access
  MIOS_IIC_Start();
<!---->
  // send address
  retry_ctr = 0;
  while( !MIOS_IIC_ByteSend((SPEAKJET_SLAVE_ID &amp; 0xfe) + (_slave << 1)) ) {
    // slave has sent a NAK - retry 255 times
    MIOS_IIC_Stop();
    if( ++retry_ctr == 255 )
      return 0;
    MIOS_IIC_Start();
  }
<!---->
  // store slave number
  slave = _slave;
<!---->
  return 1;
}
<!---->
/////////////////////////////////////////////////////////////////////////////
// This function sends a byte to the SpeakJet
// the transfer must be initiated via IIC_SPEAKJET_TransmitStart first
// it terminates with 0 if the IIC device is busy or not available
/////////////////////////////////////////////////////////////////////////////
unsigned char IIC_SPEAKJET_TransmitByte(unsigned char value) __wparam
{
  unsigned char retry_ctr;
<!---->
  if( slave == 0xff )
    return 0;
<!---->
  // send byte
  retry_ctr = 0;
  while( !MIOS_IIC_ByteSend(value) ) {
    // slave has sent a NAK - retry
    // the address needs to be sent again!
    if( !IIC_SPEAKJET_TransmitStart(slave) )
      return 0;
  }
<!---->
  // the complete package has been transmitted
  return 1;
}
<!---->
/////////////////////////////////////////////////////////////////////////////
// This function finishes a transfer to the SpeakJet
/////////////////////////////////////////////////////////////////////////////
void IIC_SPEAKJET_TransmitStop(void) __wparam
{
  // stop IIC access
  MIOS_IIC_Stop();
<!---->
  // invalidate slave number
  // (to avoid that slave will send something before transfer has been started)
  slave = 0xff;
}
</pre></tt>
    <p class="DESC">Example which just forwards incoming Note Events to the SpeakJet:</p>
<tt><pre>
/////////////////////////////////////////////////////////////////////////////
// This function is called by MIOS after startup to initialize the 
// application
/////////////////////////////////////////////////////////////////////////////
void Init(void) __wparam
{
  // init interface to MBHP_IIC_SPEAKJET
  IIC_SPEAKJET_Init();
}
<!---->
/////////////////////////////////////////////////////////////////////////////
//  This function is called by MIOS when a complete MIDI event has been received
/////////////////////////////////////////////////////////////////////////////
void MPROC_NotifyReceivedEvnt(
  unsigned char evnt0, unsigned char evnt1, unsigned char evnt2) __wparam
{
  if( evnt0 == 0x90 ) {
    IIC_SPEAKJET_TransmitStart(0);
    IIC_SPEAKJET_TransmitByte(evnt1 | 0x80);
    IIC_SPEAKJET_TransmitStop();
  }
}
</pre></tt>
<dl>
   <dt><h2>  Download </h2></dt>
   <dd>
   <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="4" class="TABCOLOR1">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Module</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Schematic</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Layout Data</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Quick-view</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_IIC_SPEAKJET</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_iic_speakjet_prelim.pdf">mbhp_iic_speakjet_prelim.pdf</a></td>
      <td class="TABCOLOR2">final layout under construction</td>
      <td class="TABCOLOR2">-</td>
    </tr>
  </table></dd>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="4" class="TABCOLOR1"><span class="fs-medium">Firmware</span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>File</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Size</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_iic_speakjet_v1_0b.zip">mbhp_iic_speakjet_v1_0b.zip</a></td>
      <td class="TABCOLOR2">20k</td>
      <td class="TABCOLOR2">This package contains the precompiled firmware and the source code for PIC16F88</td>
    </tr>
  </table></dd>
  </dd>
</dl>
<p class="DESC"><b>Imortant note for MBHP_CORE_V2 users:</b> an additional 1k pull-up resistor is required between the Vd and SC line, it has to be directly soldered at CORE::J4 in order to allow "clock stretching". Thats a method to delay serial transfers when a slave cannot response immediately on a master request. The pull-up resistor for the SD line is already available at the core module (CORE::R2).<br>
MBHP_CORE_V3 users will notice, that both pull-up resistors are already available - no additional resistor needs to be added!</p>
</dd></dl>

<!-- FOOTER -->
