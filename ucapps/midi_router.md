<!-- HEADER 3 MIDI Router -->

# MIDI Router

### Created in April 2006

<center><img src="midi_router/midi_router2.jpg" width="550" height="94"></center>

<center><a href="midi_router/midi_router_default.gif"><img src="midi_router/midi_router_default.gif" width="550" height="489"></a></center>

<center><a href="midi_router/midi_router_default.gif">Click here for full size view</a></center>

*This project is a fully customized application for my own needs. I'm using it since April 2006 to route my MIDIboxes to a single MIDI Port on my PC.\
In distance to other DIY router projects it works bidirectionally!!! And it works pretty stable! :)*

Changing the routing/filtering **requires** C programming skills!

Current button/encoder functions (can change from time to time):
- **Button A:** MBSEQ routed to MBSID/MBFM
- **Button B:** Force MIDI Channel of Keyboard to a specific Channel, Channel can be changed with rotary encoder
- **Button C:** Transpose Keyboard, Tranpose value can be changed with rotary encoder
- **Button D:** Keyboard to MBSID enable/disable
- **Button E:** Keyboard to MBFM enable/disable
- **Button F:** Keyboard to MBSEQ enable/disable

Press&Hold a button for 1 second: Panic function - send MIDI Note Off to MBSID/MBFM/MBSEQ Port on predefined channels

Important note: the J2:RI outputs of the MBHP_IIC_MIDI slaves have to be connected to J5:A0..J5:A3 of the core module (analog inputs, used as digital inputs here) - without this connection, the core could hang up, since the inputs are floating (-> random values) --- [an interconnection diagram is available here](midi_router/midi_router_interconnections.pdf).

Before using this project, you can test your [MBHP_IIC_MIDI modules](mbhp_iic_midi.html) with the iic_midi_sw_loopback application, which is available in the [MIOS download](mios_download.html) section.
<center><img src="midi_router/midi_router.jpg" width="550" height="445"></center>

<center><img src="midi_router/midi_router3.jpg" width="550" height="214"></center>

<center><img src="midi_router/midi_router4.jpg" width="550" height="233"></center>

This 19"/1HE case is available at <a href="http://www.robeshop.de/5008109850137e32b/index.php" target="_blank">Robeshop.de</a>. I like it! It's very stable, but unfortunately the backpanel cannot be removed, and the holes requires a "strong" drill. It took me one day to get a small slot free for the 8 MIDI sockets. For the 2 additional MIDI sockets to the core I lost the motivation and just drilled two 8mm holes for putting through the MIDI cables.\
The frontpanel is from <a href="http://www.schaeffer-apparatebau.de" target="_blank">Schaeffer Apparatebau</a>. As it has two design imperfections (LCD a little bit too high so that case cannot be completely closed; missing screw holes for the buttons) I don't provide a link to the .fpd file here, since people tend to download and order such a panel "blind" w/o reading the comments.

<!-- FOOTER -->
