<!-- HEADER 3 MIDIbox OSC Server/Client -->

# MIDIbox OSC Server/Client

OSC stands for <a href="https://opensoundcontrol.stanford.edu/" target="_blank">"Open Sound Control"</a>. This protocol becomes more and more popular these days, especially with the advent of gadgets such as iPhone and iPad which provide a touchscreen and wireless network interface, perfectly suitable for remote controlling musical gear. But the protocol allows much more usecases of course! It's especially more flexible than the MIDI protocol, which was tailored around the capabilities of synths developed in the 80s, and therefore has certain limitations (e.g. number of channels, resolution, the way how frequencies of notes are controlled).

<!-- TOC -->

## OSC vs. MIDI

As somebody who developed programs for MIDI since the early 90s (started on a C64) I would like to give my personal opinions first before describing the OSC features provided by MIDIbox.

**Speed:** very often you will read that OSC is faster than MIDI as informations are typically sent over fast ethernet interfaces.\
This statement is true as long as MIDI devices are connected through a common MIDI interface running at a baudrate of 31.25kbaud. Accordingly, the transmission of a single (unoptimized) MIDI event (3 bytes) will take ca. 1 mS, while over an ethernet line a bundle of OSC messages could be transmitted in a fraction of this time.\
This statement is not true once MIDI events are sent over a different physical interface, such as USB.\
If OSC is processed by a common microcontroller, USB-MIDI is even faster - see also the results of <a href="https://forum.midibox.org/t/mbseq-v4-midi-out-performance/12675" target="_blank">these experiments</a>!

**Speed2:** sometimes I also read the argument that MIDI is so outdated that people don't understand why it hasn't been replaced by more modern protocol yet. From my experiences with using MIDI with low-cost microcontrollers: I'm very happy that it still exists! The usage of MIDI is uncomplicated and still leads to better performance compared to OSC; OSC can never beat it in these terms since the protocol requires more hardware and more computing power. Of course, today even cheap microcontrollers of the typical DIY range are powerful enough to send/receive OSC messages (if not via ethernet, then via RS232 resp. COM devices), but developers quickly run into problems once multiple tasks should run in parallel.\
Not only that OSC increases the CPU load, it also leads to the requirement to process incoming packets much faster than with MIDI messages to avoid buffer overruns.\
In other words: while with a common MIDI connection it was guaranteed that the application won't receive more than one MIDI event per mS (resp. 640 uS for running status optimized event), with OSC a huge bundle of messages could be received at the same time. This makes OSC applications less robust!\
The reliability can be improved by transporting OSC messages via TCP/IP (a handshake protocol) instead of UDP, but this slows down the communication and adds some overhead (especially for embedded devices) so that the overall transfer speed could even be slower than 31.25kbaud!

**Flexibility:** OSC standardizes value types, formats and the addressing of entities. The same results could be achieved with MIDI (e.g. by using SysEx messages), but it isn't standardized! Extensions to the MIDI protocol are always proprietary and bound to custom applications.

**Usability:** Unfortunately OSC is still not supported by major DAWs such as Logic, Cubase, Sonar, Pro Tools, Ableton Live, etc! Especially when connecting control devices it would provide so many benfits, but it seems that the big companies are sleeping since years! There is still only a small number of applications which are supporting OSC, such as Reaktor and Max/MSP (to name the most favourite ones).

**Personal conclusion:** although OSC isn't the best performance option for a MIDI sequencer, I found already usecases which are very helpful for me, such as connection to an iPad based controller or transfer of MIDI events via WiFi (embedded into OSC messages), e.g. to a notebook. My hope is, that OSC will be supported in future versions of major DAWs - MIDIbox is prepared for this step! :-)

## Ethernet Hardware

MIDIbox sends OSC packets over a "real ethernet device" (and not via COM has it can be found on many DIY projects). Accordingly, no computer is required for a communication to another device which provides OSC applications as well, such as iPhone and iPad. In these particular cases, just connect your MIDIbox to a wireless router and it will work!

The [MBHP_CORE_LPC17](mbhp_core_lpc17.html) module provides an integrated Ethernet port, so that the OSC option can be used without additional hardware!

OSC is also supported by the [MBHP_CORE_STM32](mbhp_core_stm32.html) variant of the firmware if the [MBHP_ETH](mbhp_eth.html) module is connected to the SPI port J16 of the (in parallel to the SD Card).

## OSC-ready Applications

The OSC protocol is only supported by [MIOS32](mios.html) based applications, and they have to reference the standard <a href="https://github.com/midibox/mios32/tree/master/modules/uip_task_standard" target="_blank">OSC Server/Client</a> which can be seen as some kind of "plug-in".

It's currently included in applications like:
- [MIDIbox SEQ V4](midibox_seq.html)
- [MIDIbox SEQ V4 Lite](midibox_seq_lite.html)
- [MIDIO128](midio128.html)
- [MIDIbox KB](midibox_kb.html)
- upcoming [MIDIbox NG](midibox_ng.html)
- upcoming [MIDIbox CV V2](https://forum.midibox.org/t/midibox-cv-v2-concept/16126)

Please note: since these applications also include the MIDI router "plug-in", it's possible to use the MIDIboxes as OSC&lt;-&gt;MIDI translator as well. See the appr. configuration example below.

If you would like to include OSC into your self-developed application, then have a look into [Tutorial #028 (Simple OSC Server and Client)](mios32_c.html)

## Ethernet Configuration

The way how the ethernet interface and OSC server/client can be configured depends on the MIDIbox project, e.g. [MIDIbox SEQ](midibox_seq.html) provides a special configuration page for this:
<div><img class="lcd" src="midibox_seq/cs4/eth1.gif" width="962" height="38" alt="Ethernet"></div>

Alternatively all applications can be configured from the MIOS Terminal, which is part of [MIOS Studio](mios_studio.html). Therefore below I will only refer to this possibility to keep this documentation generic.

All available terminal commands can be displayed by typing *help* in the MIOS Terminal:
<div><tt><pre>
Following commands are available:
...
  network:                          print network info
  set dhcp &lt;on|off&gt;:                enables/disables DHCP
  set ip &lt;address&gt;:                 changes IP address
  set netmask &lt;mask&gt;:               changes netmask
  set gateway &lt;address&gt;:            changes gateway address
  set osc_remote &lt;con&gt; &lt;address&gt;:   changes OSC Remote Address
  set osc_remote_port &lt;con&gt; &lt;port&gt;: changes OSC Remote Port (1024..65535)
  set osc_local_port &lt;con&gt; &lt;port&gt;:  changes OSC Local Port (1024..65535)
  set osc_mode &lt;con&gt; &lt;mode&gt;:        changes OSC Transfer Mode (0..4)
  set udpmon &lt;0..4&gt;:                enables UDP monitor (verbose level: 0)
...
</pre></tt></div>

With the *network* command the current configuration will be displayed:
<div><tt><pre>
Ethernet cable connected: yes
Ethernet MAC address: 00:5F:00:00:70:C4
Ethernet services running: yes
DHCP: enabled
IP address: 192.168.1.103
Netmask: 255.255.255.0
Default Router (Gateway): 192.168.1.1
OSC1 Remote address: 192.168.1.101
OSC1 Remote port: 8001
OSC1 Local port: 8000
OSC1 Transfer Mode: 0 - MIDI Messages       
OSC2 Remote address: 192.168.1.101
OSC2 Remote port: 8001
OSC2 Local port: 8000
OSC2 Transfer Mode: 0 - MIDI Messages       
OSC3 Remote address: 192.168.1.101
OSC3 Remote port: 8001
OSC3 Local port: 8000
OSC3 Transfer Mode: 0 - MIDI Messages       
OSC4 Remote address: 192.168.1.101
OSC4 Remote port: 8001
OSC4 Local port: 8000
OSC4 Transfer Mode: 0 - MIDI Messages       
UDP Monitor: verbose level #0
</pre></tt></div>

Network related commands:
- *set dhcp &lt;on|off&gt;*: if enabled via *set dhcp on* (default), the Host IP, Network Mask and Gateway address will be requested from a DHCP Daemon (e.g. your wireless router) automatically whenever the ethernet cable is connected. The configuration could take some seconds depending on the responsiveness of your router.
  *set dhcp off* will disable this function, so that the IP settings can be specified directly.
- *set ip &lt;address&gt;*: allows to enter the IP address of your MIDIbox manually if DHCP is disabled.\
  Example: *set ip 192.168.1.180*
- *set netmask &lt;mask&gt;*: allows to enter the netmask of your MIDIbox manually if DHCP is disabled.\
  Example: *set netmask 255.255.255.0*
- *set gateway &lt;address&gt;*: allows to enter the gateway of the ethernet network manually if DHCP is disabled.\
  Example: *set gateway 192.168.1.1*

OSC related commands:
- *set osc_remote &lt;con&gt; &lt;address&gt;*: defines the remote IP assigned to the given OSC connection (e.g. the IP of your iPad).\
  *&lt;con&gt;* ranges from 1..4 and is displayed as OSC1..OSC4.\
  Example: *set osc_remote 1 192.168.1.110*
- *set osc_remote_port &lt;con&gt; &lt;port&gt;*: defines the remote port to which OSC packets will be sent.\
  Example: *set osc_remote_port 1 10001*
- *set osc_local_port &lt;con&gt; &lt;port&gt;*: defines the local port from which OSC packets will be received.\
  Example: *set osc_local_port 1 10000*
- *set osc_mode &lt;con&gt; &lt;mode&gt;*: defines the packet format which should be used.\
  If you omit *&lt;mode&gt;*, the supported transfer formats will be listed:
  - **0: MIDI Messages:** MIDI events are bundled into MIDI elements
  - **1: Text Msg (Integer):** uses human readable pathes, values are in integer format
  - **2: Text Msg (Float):** uses human readable pathes, values are in float format
  - **3: MPP (Pianist Pro):** selects format which is used by <a href="http://moocowmusic.com/PianistPro/index.html" target="_blank">Pianist Pro</a>
  - **4: TOSC (TouchOSC):** selects format which is used by <a href="https://hexler.net/software/touchosc" target="_blank">TouchOSC</a>

## Supported OSC Packet Formats

Following <a href="http://opensoundcontrol.org" target="_blank">OSC</a> formats are supported by the application - the list of supported formats will be enhanced on request:
- **MIDI:** MIDI events are bundled into MIDI elements, so that they can be forwarded with a MIDI proxy running on a computer. Currently only a <a href="https://github.com/midibox/mios32/tree/master/tools/osc_midi_proxy" target="_blank">selfwritten proxy for MacOS exists</a>, but it should be possible to port it to other operating systems as well (if somebody is interested: step forward!)\
  The proxy supports common MIDI events, but also SysEx streams (!!!) embedded into "blobs".\
  OSC packets are sent to the path "/midi1" ... "/midi4" depending on the OSC port number.
- **Text Msg (Integer or Float):** MIDI events will be converted into human readable pathes. Values are either in integer or float format (e.g. float is the only type which is supported by <a href="https://www.native-instruments.com/#/en/products/producer/reaktor-5/" target="_blank">NI Reaktor</a>.\
  List of Events:
  - **Note Events:** /&lt;chn&gt;/note &lt;key-number&gt; &lt;velocity&gt;
  - **Polypressure Events:** /&lt;chn&gt;/polypressure &lt;key-number&gt; &lt;velocity&gt;
  - **CC Events:** /&lt;chn&gt;/cc &lt;cc-number&gt; &lt;cc-value&gt;
  - **NRPN Events:** /&lt;chn&gt;/nrpn &lt;nrpn-number&gt; &lt;14bit-value&gt;
  - **Program Change Events:** /&lt;chn&gt;/programchange &lt;program-number&gt;
  - **Aftertouch Events:** /&lt;chn&gt;/aftertouch &lt;key-number&gt;
  - **Pitchbend Events:** /&lt;chn&gt;/pitchbend &lt;pitch&gt;
- **Pianist Pro:** MIDI events will be converted into the format which is used by <a href="http://moocowmusic.com/PianistPro/index.html" target="_blank">Pianist Pro</a>:
  - **Note Events:** /mcmpp/key/&lt;chn&gt;/&lt;key-number&gt; &lt;velocity&gt;
  - **Polypressure Events:** /mcmpp/polypressure/&lt;chn&gt;/&lt;key-number&gt; &lt;velocity&gt;
  - **CC Events:** /mcmpp/cc/&lt;chn&gt;/&lt;cc-number&gt; &lt;cc-value&gt;
  - **Program Change Events:** /mcmpp/programchange/&lt;chn&gt;/&lt;program-number&gt;
  - **Aftertouch Events:** /aftertouch/&lt;chn&gt; &lt;key-number&gt;
  - **Pitchbend Events:** /pitch/&lt;chn&gt; &lt;pitch&gt;
- **TouchOSC:** MIDI events will be converted into the format which is compatible to <a href="https://hexler.net/software/touchosc" target="_blank">TouchOSC</a>:
  - **Note Events:** /&lt;chn&gt;/note\_&lt;key-number&gt; &lt;velocity&gt;
  - **Polypressure Events:** /&lt;chn&gt;/polypressure\_&lt;key-number&gt; &lt;velocity&gt;
  - **CC Events:** /&lt;chn&gt;/cc\_&lt;cc-number&gt; &lt;cc-value&gt;
  - **Program Change Events:** /&lt;chn&gt;/programchange\_&lt;program-number&gt;
  - **Aftertouch Events:** /&lt;chn&gt;/aftertouch &lt;key-number&gt;
  - **Pitchbend Events:** /&lt;chn&gt;/pitchbend &lt;pitch&gt;

  A simple example configuration for iPad can be downloaded [from here](midio128/midio128_v3_touchosc_patches.zip).\
  **Update:** this format is also the best choice for newer <a href="https://www.native-instruments.com/#/en/products/producer/reaktor-5/" target="_blank">Native Instruments Reaktor</a> versions meanwhile, because it's natively supported (nice word game ;-)) - see also the configuration example at the end of this page.

Please note: local and remote port have to be swapped when two devices communicate together. It's like connecting the "MIDI OUT" to the "MIDI IN" port. In other words: the "local port" of your MIDIbox has to be set to the "remote port" of the remote host, and vice versa.

Please note also that the MIDIbox implementation allows to use the same port number for "local" and "remote", but unfortunately most other applications don't support this simplified setup.

## Visualize OSC data on a PC/Mac

The [OSC Tool of MIOS Studio](mios_studio.html) allows to send and receive OSC datagrams:
<div><img src="mios_studio/mios_studio_osc.png" width="853" height="553" alt="The OSC Tool of MIOS Studio allows to send and receive OSC datagrams"></div>

Similar to the SysEx window, there is one frame to enter data that should be sent, and another frame which displays received messages.

Enter the remote host and port over which datagrams should be sent. You can either enter the IP address or the host name of the host that should receive outgoing data (such as "localhost" to send data internally on your PC/Mac).

The local port is the one which receives OSC datagrams from any IP. It's allowed to set the local port to the same number as the remote port if your application requires this.

If no data is received in the monitor, it makes sense to check the IP address of your MIDIbox from your PC/Mac.\
This can be done from the command line (Windows: run 'cmd', MacOS: search for 'terminal' in Spotlight).\
Example:
<div><img src="midibox_seq/midibox_seq_eth_ping1.png" width="589" height="261" alt="Ethernet Ping1"></div>

Note that with a WiFi connection the latency could be much higher:
<div><img src="midibox_seq/midibox_seq_eth_ping2.png" width="606" height="274" alt="Ethernet Ping2"></div>

So: *ping* is also a nice tool to determine the network performance!

## Visualize OSC data on your MIDIbox

An integrated UDP packet monitor can be enabled in the MIOS Terminal with different verbose levels:
- *set udpmon 4*: maximum verbose level, displays all received and sent packets:
  <div><tt><pre>
  Set UDP monitor level to 4 (all received and sent packets)
  [UDP:DHCP] from 0.0.0.0:0 to port 0 (0 bytes)
  [UDP:DHCP] from 0.0.0.0:0 to port 0 (0 bytes)
  [UDP:DHCP] from 0.0.0.0:65165 to port 10901 (0 bytes)
  [UDP:DHCP] from 0.0.0.0:65165 to port 10901 (0 bytes)
  [UDP:OSC_RECEIVED] from 192.168.1.110:63152 to port 10000 (20 bytes)
  00000000  2F 31 2F 6E 6F 74 65 5F 35 32 00 00 2C 66 00 00  /1/note_52..,f..
  00000010  3F 80 00 00                                      ?...
  [UDP:DHCP] from 192.168.1.110:63152 to port 10000 (0 bytes)
  [UDP:DHCP] from 192.168.1.110:63152 to port 10000 (0 bytes)
  [UDP:DHCP] from 192.168.1.110:63152 to port 10000 (0 bytes)
  [UDP:DHCP] from 0.0.0.0:65165 to port 10901 (0 bytes)
  [UDP:DHCP] from 0.0.0.0:65165 to port 10901 (0 bytes)
  [UDP:DHCP] from 0.0.0.0:65165 to port 10901 (0 bytes)
  [UDP:OSC_RECEIVED] from 192.168.1.110:63152 to port 10000 (20 bytes)
  00000000  2F 31 2F 6E 6F 74 65 5F 35 32 00 00 2C 66 00 00  /1/note_52..,f..
  00000010  00 00 00 00                                      ....
  [UDP:OSC_RECEIVED] from 192.168.1.110:63152 to port 10000 (20 bytes)
  00000000  2F 31 2F 6E 6F 74 65 5F 35 36 00 00 2C 66 00 00  /1/note_56..,f..
  00000010  3F 80 00 00                                      ?...
  [UDP:OSC_RECEIVED] from 192.168.1.110:63152 to port 10000 (20 bytes)
  00000000  2F 31 2F 6E 6F 74 65 5F 35 36 00 00 2C 66 00 00  /1/note_56..,f..
  00000010  00 00 00 00                                      ....
  [UDP:OSC_RECEIVED] from 192.168.1.110:63152 to port 10000 (20 bytes)
  00000000  2F 31 2F 6E 6F 74 65 5F 35 38 00 00 2C 66 00 00  /1/note_58..,f..
  00000010  3F 80 00 00                                      ?...
  </pre></tt></div>
- *set udpmon 3*: displays all received and sent packets with port number >= 1024.
- *set udpmon 2*: displays all received and sent packets which are assigned to OSC1..OSC4
- *set udpmon 1*: displays all received packets which are assigned to OSC1..OSC4
- *set udpmon 0*: disables the monitor (default)

## Usage Example: MIDI to OSC

We want to use the integrated MIDI router to translate MIDI events from an external MIDI device (e.g. a MIDI keyboard) into OSC packets. The OSC packets should be transmitted to a Reaktor patch running on a PC or Mac.
- determine the IP address of your PC/Mac; we assume it's 192.168.1.113:
  <div><tt><pre><i>set osc_remote 1 192.168.1.113</i></pre></tt></div>
- define a remote to which Reaktor will listen, and local port to which your MIDIbox will listen, e.g.:
  <div><tt><pre><i>set osc_remote_port 1 10001</i>
  <i>set osc_local_port 1 10000</i></pre></tt></div>
- check the OSC transfer modes which are available:
  <div><tt><pre><i>set osc_mode 1</i></pre></tt></div>

  will output:
  <div><tt><pre>
  Expecting OSC transfer mode 0..4
  Transfer Mode Mapping:
  0: MIDI Messages       
  1: Text Msg (Integer)  
  2: Text Msg (Float)
  3: Pianist Pro (iPad)  
  4: TouchOSC    (*)    
  </pre></tt></div>
- select the transfer mode which is suitable for Reaktor, e.g. 4 (TouchOSC)
  <div><tt><pre><i>set osc_mode 1 4</i></pre></tt></div>
- now configure the integrated MIDI merger, so that it forwards MIDI events received from IN1 to OSC1, and MIDI events received from OSC1 to OUT1:
  <div><tt><pre><i>set router 1 IN1 all OSC1 all</i>
  <i>set router 2 OSC1 all OUT1 all</i></pre></tt></div>
- type following command to check the setup:
  <div><tt><pre><i>router</i></pre></tt></div>

  It should display:
  <div><tt><pre>
  MIDI Router Nodes (change with 'set router &lt;in-port&gt; &lt;channel&gt; &lt;out-port&gt; &lt;channel&gt;)
     1  SRC:IN1  all  DST:OSC1 all
     2  SRC:OSC1 all  DST:OUT1 all
     3  SRC:USB1 off  DST:OUT1 all
     4  SRC:USB1 off  DST:OUT1 all
     5  SRC:USB1 off  DST:OUT1 all
     6  SRC:USB1 off  DST:OUT1 all
     7  SRC:USB1 off  DST:OUT1 all
     8  SRC:USB1 off  DST:OUT1 all
     9  SRC:USB1 off  DST:OUT1 all
    10  SRC:USB1 off  DST:OUT1 all
    11  SRC:USB1 off  DST:OUT1 all
    12  SRC:USB1 off  DST:OUT1 all
    13  SRC:USB1 off  DST:OUT1 all
    14  SRC:USB1 off  DST:OUT1 all
    15  SRC:USB1 off  DST:OUT1 all
    16  SRC:USB1 off  DST:OUT1 all
  </pre></tt></div>
- enable the UDP monitor to display outgoing packets:
  <div><tt><pre><i>set udpmon 2</i></pre></tt></div>

  and move the modulation wheel on your MIDI keyboard. The MIOS terminal should display:
  <div><tt><pre>
  [UDP:OSC_SEND] to 192.168.1.103:10001 from port 10000 (16 bytes)
  00000000  2F 31 2F 63 63 5F 31 00 2C 66 00 00 3E D9 B3 67  /1/cc_1.,f..>..g
  [UDP:OSC_SEND] to 192.168.1.103:10001 from port 10000 (16 bytes)
  00000000  2F 31 2F 63 63 5F 31 00 2C 66 00 00 3E E5 CB 97  /1/cc_1.,f..>...
  [UDP:OSC_SEND] to 192.168.1.103:10001 from port 10000 (16 bytes)
  00000000  2F 31 2F 63 63 5F 31 00 2C 66 00 00 3E E9 D3 A7  /1/cc_1.,f..>...
  [UDP:OSC_SEND] to 192.168.1.103:10001 from port 10000 (16 bytes)
  00000000  2F 31 2F 63 63 5F 31 00 2C 66 00 00 3E ED DB B7  /1/cc_1.,f..>...
  [UDP:OSC_SEND] to 192.168.1.103:10001 from port 10000 (16 bytes)
  00000000  2F 31 2F 63 63 5F 31 00 2C 66 00 00 3E F9 F3 E8  /1/cc_1.,f..>...
  [UDP:OSC_SEND] to 192.168.1.103:10001 from port 10000 (16 bytes)
  00000000  2F 31 2F 63 63 5F 31 00 2C 66 00 00 3F 01 02 04  /1/cc_1.,f..?...
  [UDP:OSC_SEND] to 192.168.1.103:10001 from port 10000 (16 bytes)
  00000000  2F 31 2F 63 63 5F 31 00 2C 66 00 00 3F 03 06 0C  /1/cc_1.,f..?...
  </pre></tt></div>
- turn the UDP monitor off again to save performance:
  <div><tt><pre><i>set udpmon 0</i></pre></tt></div>
- start Reaktor on your PC/Mac, and open the OSC configuration (File-&gt;OSC Settings)\
  Activate OSC, select the local port 10001 (remember: you've configured 10001 as remote port on your MIDIbox which is the right choice!).
  Enable the OSC Monitor ("Append Lines") and move the modulation wheel on your keyboard again. You should see:\
  <img src="midibox_osc/midibox_osc_reaktor_cfg.png" width="339" height="539">\
  If you don't see incoming packets, check that no other application on your PC/Mac listens to the same port (this won't work!) - check especially that the OSC monitor of MIOS Studio is disconnected - Reaktor won't notify this conflict and won't receive packets!\
  Finally you should add your device to the device list (here: MIDIbox 192.168.1.103 10000)
- Integrate a synth into the Reaktor ensemble, select a knob and display the preferences.\
  Select the Connect tab and then the OSC event to which the knob shut listen (here: CutOff to cc_1):
  <img src="midibox_osc/midibox_osc_reaktor_cutoff.png" width="601" height="630" alt="Select the Connect tab and then the OSC event to which the knob shut listen (here: CutOff to cc_1)">\
  -&gt;done! :-)

## Usage Example: MIDIbox to MIDIbox via Ethernet

We want to connect two MIDIboxes via Ethernet, and transfer MIDI streams between the MIDI IN/OUT ports.
- we assume that MIDIbox A has IP address 192.168.1.112, and MIDIbox B the IP address 192.168.1.103.\
  Configure MIDIbox A to send to MIDIbox B:
  <div><tt><pre><i>set osc_remote 1 192.168.1.103</i>
  <i>set osc_remote_port 1 10000</i>
  <i>set osc_local_port 1 10001</i>
  <i>set osc_mode 1 0</i>
  <i>set osc_remote 2 192.168.1.103</i>
  <i>set osc_remote_port 2 10002</i>
  <i>set osc_local_port 2 10003</i>
  <i>set osc_mode 2 0</i></pre></tt></div>

  And configure MIDIbox B to send to MIDIbox A:
  <div><tt><pre><i>set osc_remote 1 192.168.1.112</i>
  <i>set osc_remote_port 1 10001</i>
  <i>set osc_local_port 1 10000</i>
  <i>set osc_mode 1 0</i>
  <i>set osc_remote 2 192.168.1.112</i>
  <i>set osc_remote_port 2 10003</i>
  <i>set osc_local_port 2 10002</i>
  <i>set osc_mode 2 0</i></pre></tt></div>

  In both cases we select OSC transfer mode 0 (MIDI events), which will even work for SysEx streams!
- now configure the integrated MIDI merger, so that it forwards MIDI events received from IN1 to OSC1 + IN2 to OSC2, and MIDI events received from OSC1 to OUT1 + OSC2 to OUT2:
  <div><tt><pre><i>set router 1 IN1 all OSC1 all</i>
  <i>set router 2 OSC1 all OUT1 all</i>
  <i>set router 3 IN2 all OSC2 all</i>
  <i>set router 4 OSC2 all OUT2 all</i></pre></tt></div>

  This has to be done for both MIDIbox devices!
- type following command to check the setup:
  <div><tt><pre><i>router</i></pre></tt></div>

  It should display:
  <div><tt><pre>
  MIDI Router Nodes (change with 'set router &lt;in-port&gt; &lt;channel&gt; &lt;out-port&gt; &lt;channel&gt;)
     1  SRC:IN1  all  DST:OSC1 all
     2  SRC:OSC1 all  DST:OUT1 all
     3  SRC:IN2  all  DST:OSC2 all
     4  SRC:OSC2 all  DST:OUT2 all
     5  SRC:USB1 off  DST:OUT1 all
     6  SRC:USB1 off  DST:OUT1 all
     7  SRC:USB1 off  DST:OUT1 all
     8  SRC:USB1 off  DST:OUT1 all
     9  SRC:USB1 off  DST:OUT1 all
    10  SRC:USB1 off  DST:OUT1 all
    11  SRC:USB1 off  DST:OUT1 all
    12  SRC:USB1 off  DST:OUT1 all
    13  SRC:USB1 off  DST:OUT1 all
    14  SRC:USB1 off  DST:OUT1 all
    15  SRC:USB1 off  DST:OUT1 all
    16  SRC:USB1 off  DST:OUT1 all
  </pre></tt></div>
- done! You've now a bidirectional connection between two MIDIboxes via Ethernet! :-)\
  Use the udpmon to troubleshoot the connections for the case that MIDI data won't be forwarded!

## Usage Example: Bridging a MIDIbox IN/OUT port to a Mac via Ethernet

We want send MIDI events to a computer via Ethernet, and they should be converted back to MIDI events and forwarded to an internal (virtual) MIDI bus. Such a "proxy" currently only exists for MacOS. The source code can be found <a href="https://github.com/midibox/mios32/tree/master/tools/osc_midi_proxy" target="_blank">in the GIT repository</a>. It should be possible to port it to other operating systems as well (if somebody is interested: step forward!)

A prebuilt binary is available as well: [osc_midi_proxy_v1.zip](midibox_osc/osc_midi_proxy_v1.zip)
- determine the IP address of your Mac; we assume it's 192.168.1.113:
  <div><tt><pre><i>set osc_remote 1 192.168.1.113</i></pre></tt></div>
- define a remote to which your Mac will listen, and local port to which your MIDIbox will listen, e.g.:
  <div><tt><pre><i>set osc_remote_port 1 10001</i>
  <i>set osc_local_port 1 10000</i></pre></tt></div>
- check the OSC transfer modes which are available:
  <div><tt><pre><i>set osc_mode 1</i></pre></tt></div>

  will output:
  <div><tt><pre>
  Expecting OSC transfer mode 0..4
  Transfer Mode Mapping:
  0: MIDI Messages           (*)
  1: Text Msg (Integer)  
  2: Text Msg (Float)
  3: Pianist Pro (iPad)  
  4: TouchOSC
  </pre></tt></div>
- select the MIDI transfer mode 0, because it will support SysEx streams as well!
  <div><tt><pre><i>set osc_mode 1 0</i></pre></tt></div>
- now configure the integrated MIDI merger, so that it forwards MIDI events received from IN1 to OSC1, and MIDI events received from OSC1 to OUT1:
  <div><tt><pre><i>set router 1 IN1 all OSC1 all</i>
  <i>set router 2 OSC1 all OUT1 all</i></pre></tt></div>
- type following command to check the setup:
  <div><tt><pre><i>router</i></pre></tt></div>

  It should display:
  <div><tt><pre>
  MIDI Router Nodes (change with 'set router &lt;in-port&gt; &lt;channel&gt; &lt;out-port&gt; &lt;channel&gt;)
     1  SRC:IN1  all  DST:OSC1 all
     2  SRC:OSC1 all  DST:OUT1 all
     3  SRC:USB1 off  DST:OUT1 all
     4  SRC:USB1 off  DST:OUT1 all
     5  SRC:USB1 off  DST:OUT1 all
     6  SRC:USB1 off  DST:OUT1 all
     7  SRC:USB1 off  DST:OUT1 all
     8  SRC:USB1 off  DST:OUT1 all
     9  SRC:USB1 off  DST:OUT1 all
    10  SRC:USB1 off  DST:OUT1 all
    11  SRC:USB1 off  DST:OUT1 all
    12  SRC:USB1 off  DST:OUT1 all
    13  SRC:USB1 off  DST:OUT1 all
    14  SRC:USB1 off  DST:OUT1 all
    15  SRC:USB1 off  DST:OUT1 all
    16  SRC:USB1 off  DST:OUT1 all
  </pre></tt></div>
- enable the UDP monitor to display outgoing packets:
  <div><tt><pre><i>set udpmon 2</i></pre></tt></div>

  and move the modulation wheel on your MIDI keyboard. The MIOS terminal should display:
  <div><tt><pre>
  [UDP:OSC_SEND] to 192.168.1.103:10001 from port 10000 (16 bytes)
  00000000  2F 31 2F 63 63 5F 31 00 2C 66 00 00 3E D9 B3 67  /1/cc_1.,f..>..g
  [UDP:OSC_SEND] to 192.168.1.103:10001 from port 10000 (16 bytes)
  00000000  2F 31 2F 63 63 5F 31 00 2C 66 00 00 3E E5 CB 97  /1/cc_1.,f..>...
  [UDP:OSC_SEND] to 192.168.1.103:10001 from port 10000 (16 bytes)
  00000000  2F 31 2F 63 63 5F 31 00 2C 66 00 00 3E E9 D3 A7  /1/cc_1.,f..>...
  [UDP:OSC_SEND] to 192.168.1.103:10001 from port 10000 (16 bytes)
  00000000  2F 31 2F 63 63 5F 31 00 2C 66 00 00 3E ED DB B7  /1/cc_1.,f..>...
  [UDP:OSC_SEND] to 192.168.1.103:10001 from port 10000 (16 bytes)
  00000000  2F 31 2F 63 63 5F 31 00 2C 66 00 00 3E F9 F3 E8  /1/cc_1.,f..>...
  [UDP:OSC_SEND] to 192.168.1.103:10001 from port 10000 (16 bytes)
  00000000  2F 31 2F 63 63 5F 31 00 2C 66 00 00 3F 01 02 04  /1/cc_1.,f..?...
  [UDP:OSC_SEND] to 192.168.1.103:10001 from port 10000 (16 bytes)
  00000000  2F 31 2F 63 63 5F 31 00 2C 66 00 00 3F 03 06 0C  /1/cc_1.,f..?...
  </pre></tt></div>
- turn the UDP monitor off again to save performance:
  <div><tt><pre><i>set udpmon 0</i></pre></tt></div>
- on your Mac, open the command line terminal by searching for "terminal" in Spotlight.
- change to the Download directory where you downloaded the [prebuilt binary](midibox_osc/osc_midi_proxy_v1.zip):
  <div><tt><pre><i>cd ~/Downloads/osc_midi_proxy_v1/macos</i></pre></tt></div>
- execute the tool without arguments to see the syntax:
  <div><tt><pre><i>./osc_midi_proxy</i>
  SYNTAX: ./osc_midi_proxy &lt;remote-host&gt; &lt;remote-port&gt; [&lt;local-port&gt;]
             [--in &lt;in-port-number&gt;] [--out &lt;out-port-number&gt;]</pre></tt></div>
- type:
  <div><tt><pre><i>./osc_midi_proxy 192.168.1.103 10000 10001</i></pre></tt></div>

  (note that local/remote ports have to be swapped here!)\
  ...and go through the dialog:
  <div><tt><pre>
  Connecting to 192.168.1.103 on port 10000
  Receiving on port 10001
  [ 0] CoreMIDI, USB-MIDI-Ger?t Anschluss 1 (default input)
  [ 1] CoreMIDI, USB-MIDI-Ger?t Anschluss 2 (input)
  [ 2] CoreMIDI, USB-MIDI-Ger?t Anschluss 3 (input)
  [ 3] CoreMIDI, USB-MIDI-Ger?t Anschluss 4 (input)
  [ 4] CoreMIDI, USB-MIDI-Ger?t Anschluss 5 (input)
  [ 5] CoreMIDI, LPC17 Core 2 (input)
  [ 6] CoreMIDI, MIDIbox SEQ V4 Anschluss 1 (input)
  [ 7] CoreMIDI, MIDIbox SEQ V4 Anschluss 2 (input)
  [ 8] CoreMIDI, MIDIbox SEQ V4 Anschluss 3 (input)
  [ 9] CoreMIDI, MIDIbox SEQ V4 Anschluss 4 (input)
  [10] CoreMIDI, IAC-Treiber IAC-Bus 1 (input)
  [11] CoreMIDI, IAC-Treiber IAC-Bus 2 (input)
  [12] CoreMIDI, Daemon Input 0 (input)
  [13] CoreMIDI, Daemon Input 1 (input)
  [14] CoreMIDI, Daemon Input 2 (input)
  [15] CoreMIDI, Daemon Input 3 (input)
  [16] CoreMIDI, Daemon Input 4 (input)
  [17] CoreMIDI, Daemon Input 5 (input)
  [18] CoreMIDI, Daemon Input 6 (input)
  [19] CoreMIDI, Daemon Input 7 (input)
  [20] CoreMIDI, MidiKeys (input)
  Type input number: <i>10</i>
  [21] CoreMIDI: USB-MIDI-Ger?t Anschluss 1 (default output)
  [22] CoreMIDI: USB-MIDI-Ger?t Anschluss 2 (output)
  [23] CoreMIDI: USB-MIDI-Ger?t Anschluss 3 (output)
  [24] CoreMIDI: USB-MIDI-Ger?t Anschluss 4 (output)
  [25] CoreMIDI: USB-MIDI-Ger?t Anschluss 5 (output)
  [26] CoreMIDI: LPC17 Core 2 (output)
  [27] CoreMIDI: MIDIbox SEQ V4 Anschluss 1 (output)
  [28] CoreMIDI: MIDIbox SEQ V4 Anschluss 2 (output)
  [29] CoreMIDI: MIDIbox SEQ V4 Anschluss 3 (output)
  [30] CoreMIDI: MIDIbox SEQ V4 Anschluss 4 (output)
  [31] CoreMIDI: IAC-Treiber IAC-Bus 1 (output)
  [32] CoreMIDI: IAC-Treiber IAC-Bus 2 (output)
  [33] CoreMIDI: Daemon Output 0 (output)
  [34] CoreMIDI: Daemon Output 1 (output)
  [35] CoreMIDI: Daemon Output 2 (output)
  [36] CoreMIDI: Daemon Output 3 (output)
  [37] CoreMIDI: Daemon Output 4 (output)
  [38] CoreMIDI: Daemon Output 5 (output)
  [39] CoreMIDI: Daemon Output 6 (output)
  [40] CoreMIDI: Daemon Output 7 (output)
  Type output number: <i>32</i>
  HINT: next time you could select the MIDI In/Out port from command line with:
     ./osc_midi_proxy 192.168.1.103 10000 10001 --in 10 --out 32
  MIDI IN 'CoreMIDI: IAC-Treiber IAC-Bus 1' opened.
  MIDI OUT 'CoreMIDI: IAC-Treiber IAC-Bus 2' opened.
  Proxy is running!
  </pre></tt></div>
- done! You've now a bidirectional MIDI connection between a MIDIbox and your computer via Ethernet! :-)\
  Note that the osc_midi_proxy even allows to forward MIDI events to physical MIDI IN/OUT ports connected to your computer!\
  Use the udpmon to troubleshoot the connections for the case that MIDI data won't be forwarded!

<!-- FOOTER -->
