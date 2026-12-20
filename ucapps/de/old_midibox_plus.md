<!-- HEADER 3 Low-Cost MIDI-Knobbox -->

[--> Genug von dem alten Zeug, zur&uuml;ck zur MIDIbox Hauptseite](midibox_de.html)

# MIDIbox Plus

### Erstellt im Januar 2000

<div><img src="midibox/midibox_plus_foto.jpg" width="575"></div>

Die MIDIbox Plus ist ein komplettes Re-Design der ersten
MIDIbox mit besserer Hardware (PIC16F874) und neuen Funktionen:

<a name="features"></a>
<dl>
<dd> <img src="images/bullet.gif" alt="">16 &uuml;bergeordnete Superlayer
<dd> <img src="images/bullet.gif" alt="">768 abspeicherbare Poti-Einstellungen
<dd> <img src="images/bullet.gif" alt="">Spezielle Layer f&uuml;r AWE/SBLive, XG, GM, Softwaresynthesizer und Mixer
<dd> <img src="images/bullet.gif" alt="">Optionaler Snapper and Relative Mode
<dd> <img src="images/bullet.gif" alt="">(simpler) MIDI Learn Mode
<dd> <img src="images/bullet.gif" alt="">LC-Display
<dd> <img src="images/bullet.gif" alt="">MIDI-Merger
</dd></dd></dd></dd></dd></dd></dd></dl>

Die Superlayer bieten eine weitere M&ouml;glichkeit, zwischen den Layern zu
wechseln. Sie erweitern die MIDIbox auf insgesamt 96 Layer:
<table align="CENTER" border cellspacing="2" cellpadding="3" width="525">
<tr>
<td> <p class="INFO">Superlayer 1-8</p> </td>
<td>
<p class="DESC"><b>Alle Controller von 0 bis 127, ideal f&uuml;r Softwaresynthesizer. Jeder
Controller ist in jeweils 3 Layern vorhanden, so kann bequem zwischen verschiedenen
Soundeinstellungen hin- und hergeschaltet werden.</b>
</p></td>
</tr>
<tr>
<td> <p class="INFO">Superlayer 9.1-4 und 10.1-4</p> </td>
<td>
<p class="DESC"><b>4 Layer AWE/Soundblaster Live</b>
</p></td>
</tr>
<tr>
<td> <p class="INFO">Superlayer 9.5-6 und 10.5-6</p> </td>
<td>
<p class="DESC"><b>2 Layer GM Synthesizer</b>
</p></td>
</tr>
<tr>
<td> <p class="INFO">Superlayer 11 und 12</p> </td>
<td>
<p class="DESC"><b>6 Layer XG Synthesizer</b>
</p></td>
</tr>
<tr>
<td> <p class="INFO">Superlayer 13-16</p> </td>
<td>
<p class="DESC"><b>6 Layer Mixer-Einstellungen (Volume, Panning, Modulation, Effekte) f&uuml;r alle 16 MIDI-Kan&auml;le</b>
</p></td>
</tr>
<tr>
<td> <p class="INFO">Direct Mode</p> </td>
<td>
<p class="DESC"><b>Mit den Potis und Buttons k&ouml;nnen NoteOn und Controller Events gesendet werden. Die Konfiguration erfolgt &uuml;ber eine MIDI Learn Funktion.</b>
</p></td>
</tr>
</table>

Ein LC-Display sorgt f&uuml;r eine bessere &Uuml;bersicht, es kann jedoch
auf Wunsch auch weggelassen werden, wenn daf&uuml;r kein Geld mehr &uuml;brig ist.
Es gibt zwei Anzeigemodi: den Fader-Modus und den Value-Modus. Zwischen den beiden Modi
kann durch Doppelklick auf einer beliebigen Layertaste umgeschaltet werden.
<table align="CENTER" border cellspacing="2" cellpadding="3">
<tr>
   <td>
      <p class="INFO">Fader Mode</p>
      <img src="midibox/midibox_plus_display1.jpg" width="250" height="75" alt="Value Mode">
   </td>
   <td>
      <p class="INFO">Value Mode</p>
      <img src="midibox/midibox_plus_display2.jpg" width="250" height="75">
   </td>
</tr>
</table>

Ebenfalls integriert ist ein MIDI-Merger. Mit ihm ist es m&ouml;glich,
weitere MIDI-Ger&auml;te an die MIDIbox anzuschliessen und deren Datenstrom mit dem
der MIDIbox zusammenzuf&uuml;hren, was eine zweite MIDI-Schnittstelle einspart.
Ausserdem kann die Box auf diese Weise kaskadiert werden, falls man 16, 24, 32 oder
mehr Regler braucht. :-)

<a name="Layers"></a>
<dl>
   <dt><h2>  Die verf&uuml;gbaren Layer </h2></dt>
   <dd>
<p class="DESC">F&uuml;r Software-Synthesizer stehen insgesamt 64 Layer zur Verf&uuml;gung, dass heisst,
es k&ouml;nnen insgesamt 512 Einstellungen &uuml;ber die MIDIbox angesteuert werden. Die
Controller-Nummern der einzelnen Layer sind:</p>
<table align="CENTER" border cellspacing="2" cellpadding="3" width="525">
<tr>
<th><p class="INFO">Layer</p></th>
<th><p class="INFO">Pot1</p></th>
<th><p class="INFO">Pot2</p></th>
<th><p class="INFO">Pot3</p></th>
<th><p class="INFO">Pot4</p></th>
<th><p class="INFO">Pot5</p></th>
<th><p class="INFO">Pot6</p></th>
<th><p class="INFO">Pot7</p></th>
<th><p class="INFO">Pot8</p></th>
</tr>
<tr>
<td><p class="SMALLDESC">01-1, 01-3, 01-5</p></td>
<td><p class="SMALLDESC">$00 XX</p></td>
<td><p class="SMALLDESC">$01 XX</p></td>
<td><p class="SMALLDESC">$02 XX</p></td>
<td><p class="SMALLDESC">$03 XX</p></td>
<td><p class="SMALLDESC">$04 XX</p></td>
<td><p class="SMALLDESC">$05 XX</p></td>
<td><p class="SMALLDESC">$06 XX</p></td>
<td><p class="SMALLDESC">$07 XX</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">01-2, 01-4, 01-6</p></td>
<td><p class="SMALLDESC">$08 XX</p></td>
<td><p class="SMALLDESC">$09 XX</p></td>
<td><p class="SMALLDESC">$0a XX</p></td>
<td><p class="SMALLDESC">$0b XX</p></td>
<td><p class="SMALLDESC">$0c XX</p></td>
<td><p class="SMALLDESC">$0d XX</p></td>
<td><p class="SMALLDESC">$0e XX</p></td>
<td><p class="SMALLDESC">$0f XX</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">02-1, 02-3, 02-5</p></td>
<td><p class="SMALLDESC">$10 XX</p></td>
<td><p class="SMALLDESC">$11 XX</p></td>
<td><p class="SMALLDESC">$12 XX</p></td>
<td><p class="SMALLDESC">$13 XX</p></td>
<td><p class="SMALLDESC">$14 XX</p></td>
<td><p class="SMALLDESC">$15 XX</p></td>
<td><p class="SMALLDESC">$16 XX</p></td>
<td><p class="SMALLDESC">$17 XX</p></td>
</tr>
<td><p class="SMALLDESC">02-2, 02-4, 02-6</p></td>
<td><p class="SMALLDESC">$18 XX</p></td>
<td><p class="SMALLDESC">$19 XX</p></td>
<td><p class="SMALLDESC">$1a XX</p></td>
<td><p class="SMALLDESC">$1b XX</p></td>
<td><p class="SMALLDESC">$1c XX</p></td>
<td><p class="SMALLDESC">$1d XX</p></td>
<td><p class="SMALLDESC">$1e XX</p></td>
<td><p class="SMALLDESC">$1f XX</p></td>
<tr>
<td><p class="SMALLDESC">03-1, 03-3, 03-5</p></td>
<td><p class="SMALLDESC">$20 XX</p></td>
<td><p class="SMALLDESC">$21 XX</p></td>
<td><p class="SMALLDESC">$22 XX</p></td>
<td><p class="SMALLDESC">$23 XX</p></td>
<td><p class="SMALLDESC">$24 XX</p></td>
<td><p class="SMALLDESC">$25 XX</p></td>
<td><p class="SMALLDESC">$26 XX</p></td>
<td><p class="SMALLDESC">$27 XX</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">03-2, 03-4, 03-6</p></td>
<td><p class="SMALLDESC">$28 XX</p></td>
<td><p class="SMALLDESC">$29 XX</p></td>
<td><p class="SMALLDESC">$2a XX</p></td>
<td><p class="SMALLDESC">$2b XX</p></td>
<td><p class="SMALLDESC">$2c XX</p></td>
<td><p class="SMALLDESC">$2d XX</p></td>
<td><p class="SMALLDESC">$2e XX</p></td>
<td><p class="SMALLDESC">$2f XX</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">04-1, 04-3, 04-5</p></td>
<td><p class="SMALLDESC">$30 XX</p></td>
<td><p class="SMALLDESC">$31 XX</p></td>
<td><p class="SMALLDESC">$32 XX</p></td>
<td><p class="SMALLDESC">$33 XX</p></td>
<td><p class="SMALLDESC">$34 XX</p></td>
<td><p class="SMALLDESC">$35 XX</p></td>
<td><p class="SMALLDESC">$36 XX</p></td>
<td><p class="SMALLDESC">$37 XX</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">04-2, 04-4, 04-6</p></td>
<td><p class="SMALLDESC">$38 XX</p></td>
<td><p class="SMALLDESC">$39 XX</p></td>
<td><p class="SMALLDESC">$3a XX</p></td>
<td><p class="SMALLDESC">$3b XX</p></td>
<td><p class="SMALLDESC">$3c XX</p></td>
<td><p class="SMALLDESC">$3d XX</p></td>
<td><p class="SMALLDESC">$3e XX</p></td>
<td><p class="SMALLDESC">$3f XX</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">05-1, 05-3, 05-5</p></td>
<td><p class="SMALLDESC">$40 XX</p></td>
<td><p class="SMALLDESC">$41 XX</p></td>
<td><p class="SMALLDESC">$42 XX</p></td>
<td><p class="SMALLDESC">$43 XX</p></td>
<td><p class="SMALLDESC">$44 XX</p></td>
<td><p class="SMALLDESC">$45 XX</p></td>
<td><p class="SMALLDESC">$46 XX</p></td>
<td><p class="SMALLDESC">$47 XX</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">05-2, 05-4, 05-6</p></td>
<td><p class="SMALLDESC">$48 XX</p></td>
<td><p class="SMALLDESC">$49 XX</p></td>
<td><p class="SMALLDESC">$4a XX</p></td>
<td><p class="SMALLDESC">$4b XX</p></td>
<td><p class="SMALLDESC">$4c XX</p></td>
<td><p class="SMALLDESC">$4d XX</p></td>
<td><p class="SMALLDESC">$4e XX</p></td>
<td><p class="SMALLDESC">$4f XX</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">06-1, 06-3, 06-5</p></td>
<td><p class="SMALLDESC">$50 XX</p></td>
<td><p class="SMALLDESC">$51 XX</p></td>
<td><p class="SMALLDESC">$52 XX</p></td>
<td><p class="SMALLDESC">$53 XX</p></td>
<td><p class="SMALLDESC">$54 XX</p></td>
<td><p class="SMALLDESC">$55 XX</p></td>
<td><p class="SMALLDESC">$56 XX</p></td>
<td><p class="SMALLDESC">$57 XX</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">06-2, 06-4, 06-6</p></td>
<td><p class="SMALLDESC">$58 XX</p></td>
<td><p class="SMALLDESC">$59 XX</p></td>
<td><p class="SMALLDESC">$5a XX</p></td>
<td><p class="SMALLDESC">$5b XX</p></td>
<td><p class="SMALLDESC">$5c XX</p></td>
<td><p class="SMALLDESC">$5d XX</p></td>
<td><p class="SMALLDESC">$5e XX</p></td>
<td><p class="SMALLDESC">$5f XX</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">07-1, 07-3, 07-5</p></td>
<td><p class="SMALLDESC">$60 XX</p></td>
<td><p class="SMALLDESC">$61 XX</p></td>
<td><p class="SMALLDESC">$62 XX</p></td>
<td><p class="SMALLDESC">$63 XX</p></td>
<td><p class="SMALLDESC">$64 XX</p></td>
<td><p class="SMALLDESC">$65 XX</p></td>
<td><p class="SMALLDESC">$66 XX</p></td>
<td><p class="SMALLDESC">$67 XX</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">07-2, 07-4, 07-6</p></td>
<td><p class="SMALLDESC">$68 XX</p></td>
<td><p class="SMALLDESC">$69 XX</p></td>
<td><p class="SMALLDESC">$6a XX</p></td>
<td><p class="SMALLDESC">$6b XX</p></td>
<td><p class="SMALLDESC">$6c XX</p></td>
<td><p class="SMALLDESC">$6d XX</p></td>
<td><p class="SMALLDESC">$6e XX</p></td>
<td><p class="SMALLDESC">$6f XX</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">08-1, 08-3, 08-5</p></td>
<td><p class="SMALLDESC">$70 XX</p></td>
<td><p class="SMALLDESC">$71 XX</p></td>
<td><p class="SMALLDESC">$72 XX</p></td>
<td><p class="SMALLDESC">$73 XX</p></td>
<td><p class="SMALLDESC">$74 XX</p></td>
<td><p class="SMALLDESC">$75 XX</p></td>
<td><p class="SMALLDESC">$76 XX</p></td>
<td><p class="SMALLDESC">$77 XX</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">08-2, 08-4, 08-6</p></td>
<td><p class="SMALLDESC">$78 XX</p></td>
<td><p class="SMALLDESC">$79 XX</p></td>
<td><p class="SMALLDESC">$7a XX</p></td>
<td><p class="SMALLDESC">$7b XX</p></td>
<td><p class="SMALLDESC">$7c XX</p></td>
<td><p class="SMALLDESC">$7d XX</p></td>
<td><p class="SMALLDESC">$7e XX</p></td>
<td><p class="SMALLDESC">$7f XX</p></td>
</tr>
</table>
<p class="DESC">Der EMU Chip l&auml;sst sich am einfachsten &uuml;ber den MIDI-Monitor (erfordert
einen weiteren MIDI-In-Kanal zum Anspielen der Noten) oder &uuml;ber einen Sequenzer
ansteuern. Um die wichtigsten Parameter des EMU zu erreichen, br&auml;uchte man
eigentlich mehr als 8 Potis. Aus diesem Grund habe ich die Parameter in vier Gruppen eingeteilt,
die im Superlayer 9 und 10 anzuw&auml;hlen sind:</p>
<table align="CENTER" border cellspacing="2" cellpadding="3" width="525">
<tr>
<th><p class="INFO">Layer</p></th>
<th><p class="INFO">Pot1</p></th>
<th><p class="INFO">Pot2</p></th>
<th><p class="INFO">Pot3</p></th>
<th><p class="INFO">Pot4</p></th>
<th><p class="INFO">Pot5</p></th>
<th><p class="INFO">Pot6</p></th>
<th><p class="INFO">Pot7</p></th>
<th><p class="INFO">Pot8</p></th>
</tr>
<tr>
<td><p class="SMALLDESC">09-1, 10-1</p></td>
<td><p class="SMALLDESC">Volume</p></td>
<td><p class="SMALLDESC">Panorama</p></td>
<td><p class="SMALLDESC">Expression</p></td>
<td><p class="SMALLDESC">Modulation</p></td>
<td><p class="SMALLDESC">LP CutOff</p></td>
<td><p class="SMALLDESC">LP Reson.</p></td>
<td><p class="SMALLDESC">Chorus</p></td>
<td><p class="SMALLDESC">Reverb</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">09-2, 10-2</p></td>
<td><p class="SMALLDESC">LFO1 Delay</p></td>
<td><p class="SMALLDESC">LFO1 Freq.</p></td>
<td><p class="SMALLDESC">LFO1->Pitch</p></td>
<td><p class="SMALLDESC">LFO1->Vol.</p></td>
<td><p class="SMALLDESC">LFO1->CutOff</p></td>
<td><p class="SMALLDESC">LFO2 Delay</p></td>
<td><p class="SMALLDESC">LFO2 Freq.</p></td>
<td><p class="SMALLDESC">LFO2->Pitch</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">09-3, 10-3</p></td>
<td><p class="SMALLDESC">Env1 Delay</p></td>
<td><p class="SMALLDESC">Env1 Attack</p></td>
<td><p class="SMALLDESC">Env1 Hold</p></td>
<td><p class="SMALLDESC">Env1 Decay</p></td>
<td><p class="SMALLDESC">Env1 Sustain</p></td>
<td><p class="SMALLDESC">Env1 Release</p></td>
<td><p class="SMALLDESC">Env1->Pitch</p></td>
<td><p class="SMALLDESC">Env1->CutOff</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">09-4, 10-4</p></td>
<td><p class="SMALLDESC">Env2 Delay</p></td>
<td><p class="SMALLDESC">Env2 Attack</p></td>
<td><p class="SMALLDESC">Env2 Hold</p></td>
<td><p class="SMALLDESC">Env2 Decay</p></td>
<td><p class="SMALLDESC">Env2 Sustain</p></td>
<td><p class="SMALLDESC">Env2 Release</p></td>
<td><p class="SMALLDESC">- </p></td>
<td><p class="SMALLDESC">-</p></td>
</tr>
</table>
<p class="DESC">GM-Synthesizer k&ouml;nnen mit der MIDIbox Plus im Superlayer 9 und 10 angesteuert werden:</p>
<table align="CENTER" border cellspacing="2" cellpadding="3" width="525">
<tr>
<th><p class="INFO">Layer</p></th>
<th><p class="INFO">Pot1</p></th>
<th><p class="INFO">Pot2</p></th>
<th><p class="INFO">Pot3</p></th>
<th><p class="INFO">Pot4</p></th>
<th><p class="INFO">Pot5</p></th>
<th><p class="INFO">Pot6</p></th>
<th><p class="INFO">Pot7</p></th>
<th><p class="INFO">Pot8</p></th>
</tr>
<tr>
<td><p class="SMALLDESC">09-5, 10-5</p></td>
<td><p class="SMALLDESC">Volume</p></td>
<td><p class="SMALLDESC">Panorama</p></td>
<td><p class="SMALLDESC">Expression</p></td>
<td><p class="SMALLDESC">Modulation</p></td>
<td><p class="SMALLDESC">Portamento</p></td>
<td><p class="SMALLDESC">Chorus</p></td>
<td><p class="SMALLDESC">Reverb</p></td>
<td><p class="SMALLDESC">-</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">09-6, 10-6</p></td>
<td><p class="SMALLDESC">Attack</p></td>
<td><p class="SMALLDESC">Decay</p></td>
<td><p class="SMALLDESC">Release</p></td>
<td><p class="SMALLDESC">Vib. Delay</p></td>
<td><p class="SMALLDESC">Vib. Rate</p></td>
<td><p class="SMALLDESC">Vib. Depth</p></td>
<td><p class="SMALLDESC">CutOff</p></td>
<td><p class="SMALLDESC">Resonance</p></td>
</tr>
</table>
<p class="DESC">XG-Synthesizer k&ouml;nnen mit der MIDIbox Plus im Superlayer 11 und 12 angesteuert werden:</p>
<table align="CENTER" border cellspacing="2" cellpadding="3" width="525">
<tr>
<th><p class="INFO">Layer</p></th>
<th><p class="INFO">Pot1</p></th>
<th><p class="INFO">Pot2</p></th>
<th><p class="INFO">Pot3</p></th>
<th><p class="INFO">Pot4</p></th>
<th><p class="INFO">Pot5</p></th>
<th><p class="INFO">Pot6</p></th>
<th><p class="INFO">Pot7</p></th>
<th><p class="INFO">Pot8</p></th>
</tr>
<tr>
<td><p class="SMALLDESC">11-1, 12-1</p></td>
<td><p class="SMALLDESC">Volume</p></td>
<td><p class="SMALLDESC">Panorama</p></td>
<td><p class="SMALLDESC">Expression</p></td>
<td><p class="SMALLDESC">Modulation</p></td>
<td><p class="SMALLDESC">Portamento</p></td>
<td><p class="SMALLDESC">Chorus</p></td>
<td><p class="SMALLDESC">Reverb</p></td>
<td><p class="SMALLDESC">Variation</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">11-2, 12-2</p></td>
<td><p class="SMALLDESC">Attack</p></td>
<td><p class="SMALLDESC">Decay</p></td>
<td><p class="SMALLDESC">Release</p></td>
<td><p class="SMALLDESC">Vib. Delay</p></td>
<td><p class="SMALLDESC">Vib. Rate</p></td>
<td><p class="SMALLDESC">Vib. Depth</p></td>
<td><p class="SMALLDESC">CutOff</p></td>
<td><p class="SMALLDESC">Resonance</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">11-3, 12-3</p></td>
<td><p class="SMALLDESC">Pitch Init</p></td>
<td><p class="SMALLDESC">Pitch Attack</p></td>
<td><p class="SMALLDESC">Pitch Release</p></td>
<td><p class="SMALLDESC">Pitch Rel. Time</p></td>
<td><p class="SMALLDESC">Vel. Limit Low</p></td>
<td><p class="SMALLDESC">Vel. Limit High</p></td>
<td><p class="SMALLDESC">-</p></td>
<td><p class="SMALLDESC">-</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">11-4, 12-4</p></td>
<td><p class="SMALLDESC">Bender Pitch</p></td>
<td><p class="SMALLDESC">Filter</p></td>
<td><p class="SMALLDESC">Amplitude</p></td>
<td><p class="SMALLDESC">LFO PMOD</p></td>
<td><p class="SMALLDESC">FMOD Depth</p></td>
<td><p class="SMALLDESC">AMOD</p></td>
<td><p class="SMALLDESC">-</p></td>
<td><p class="SMALLDESC">-</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">11-5, 12-5</p></td>
<td><p class="SMALLDESC">Modul. Pitch</p></td>
<td><p class="SMALLDESC">Filter</p></td>
<td><p class="SMALLDESC">Amplitude</p></td>
<td><p class="SMALLDESC">LFO PMOD</p></td>
<td><p class="SMALLDESC">FMOD Depth</p></td>
<td><p class="SMALLDESC">AMOD</p></td>
<td><p class="SMALLDESC">-</p></td>
<td><p class="SMALLDESC">-</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">11-6, 12-6</p></td>
<td><p class="SMALLDESC">PAT Pitch</p></td>
<td><p class="SMALLDESC">Filter</p></td>
<td><p class="SMALLDESC">Amplitude</p></td>
<td><p class="SMALLDESC">LFO PMOD</p></td>
<td><p class="SMALLDESC">FMOD Depth</p></td>
<td><p class="SMALLDESC">AMOD</p></td>
<td><p class="SMALLDESC">-</p></td>
<td><p class="SMALLDESC">-</p></td>
</tr>
</table>
<p class="DESC">&Uuml;ber Superlayer 13-16 stehen Mixer-Funktionen zur Verf&uuml;gung:</p>
<table align="CENTER" border cellspacing="2" cellpadding="3" width="525">
<tr>
<th><p class="INFO">Layer</p></th>
<th><p class="INFO">Pot1</p></th>
<th><p class="INFO">Pot2</p></th>
<th><p class="INFO">Pot3</p></th>
<th><p class="INFO">Pot4</p></th>
<th><p class="INFO">Pot5</p></th>
<th><p class="INFO">Pot6</p></th>
<th><p class="INFO">Pot7</p></th>
<th><p class="INFO">Pot8</p></th>
</tr>
<tr>
<td><p class="SMALLDESC">13-1, 15-1: Volume Lo</p></td>
<td><p class="SMALLDESC">Chn1</p></td>
<td><p class="SMALLDESC">Chn2</p></td>
<td><p class="SMALLDESC">Chn3</p></td>
<td><p class="SMALLDESC">Chn4</p></td>
<td><p class="SMALLDESC">Chn5</p></td>
<td><p class="SMALLDESC">Chn6</p></td>
<td><p class="SMALLDESC">Chn7</p></td>
<td><p class="SMALLDESC">Chn8</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">14-1, 16-1: Volume Hi</p></td>
<td><p class="SMALLDESC">Chn9</p></td>
<td><p class="SMALLDESC">Chn10</p></td>
<td><p class="SMALLDESC">Chn11</p></td>
<td><p class="SMALLDESC">Chn12</p></td>
<td><p class="SMALLDESC">Chn13</p></td>
<td><p class="SMALLDESC">Chn14</p></td>
<td><p class="SMALLDESC">Chn15</p></td>
<td><p class="SMALLDESC">Chn16</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">13-2, 15-2: Panning Lo</p></td>
<td><p class="SMALLDESC">Chn1</p></td>
<td><p class="SMALLDESC">Chn2</p></td>
<td><p class="SMALLDESC">Chn3</p></td>
<td><p class="SMALLDESC">Chn4</p></td>
<td><p class="SMALLDESC">Chn5</p></td>
<td><p class="SMALLDESC">Chn6</p></td>
<td><p class="SMALLDESC">Chn7</p></td>
<td><p class="SMALLDESC">Chn8</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">14-2, 16-2: Panning Hi</p></td>
<td><p class="SMALLDESC">Chn9</p></td>
<td><p class="SMALLDESC">Chn10</p></td>
<td><p class="SMALLDESC">Chn11</p></td>
<td><p class="SMALLDESC">Chn12</p></td>
<td><p class="SMALLDESC">Chn13</p></td>
<td><p class="SMALLDESC">Chn14</p></td>
<td><p class="SMALLDESC">Chn15</p></td>
<td><p class="SMALLDESC">Chn16</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">13-3, 15-3: Modulation Lo</p></td>
<td><p class="SMALLDESC">Chn1</p></td>
<td><p class="SMALLDESC">Chn2</p></td>
<td><p class="SMALLDESC">Chn3</p></td>
<td><p class="SMALLDESC">Chn4</p></td>
<td><p class="SMALLDESC">Chn5</p></td>
<td><p class="SMALLDESC">Chn6</p></td>
<td><p class="SMALLDESC">Chn7</p></td>
<td><p class="SMALLDESC">Chn8</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">14-3, 16-3: Modulation Hi</p></td>
<td><p class="SMALLDESC">Chn9</p></td>
<td><p class="SMALLDESC">Chn10</p></td>
<td><p class="SMALLDESC">Chn11</p></td>
<td><p class="SMALLDESC">Chn12</p></td>
<td><p class="SMALLDESC">Chn13</p></td>
<td><p class="SMALLDESC">Chn14</p></td>
<td><p class="SMALLDESC">Chn15</p></td>
<td><p class="SMALLDESC">Chn16</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">13-4, 15-4: Reverb Lo</p></td>
<td><p class="SMALLDESC">Chn1</p></td>
<td><p class="SMALLDESC">Chn2</p></td>
<td><p class="SMALLDESC">Chn3</p></td>
<td><p class="SMALLDESC">Chn4</p></td>
<td><p class="SMALLDESC">Chn5</p></td>
<td><p class="SMALLDESC">Chn6</p></td>
<td><p class="SMALLDESC">Chn7</p></td>
<td><p class="SMALLDESC">Chn8</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">14-4, 16-4: Reverb Hi</p></td>
<td><p class="SMALLDESC">Chn9</p></td>
<td><p class="SMALLDESC">Chn10</p></td>
<td><p class="SMALLDESC">Chn11</p></td>
<td><p class="SMALLDESC">Chn12</p></td>
<td><p class="SMALLDESC">Chn13</p></td>
<td><p class="SMALLDESC">Chn14</p></td>
<td><p class="SMALLDESC">Chn15</p></td>
<td><p class="SMALLDESC">Chn16</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">13-5, 15-5: Chorus Lo</p></td>
<td><p class="SMALLDESC">Chn1</p></td>
<td><p class="SMALLDESC">Chn2</p></td>
<td><p class="SMALLDESC">Chn3</p></td>
<td><p class="SMALLDESC">Chn4</p></td>
<td><p class="SMALLDESC">Chn5</p></td>
<td><p class="SMALLDESC">Chn6</p></td>
<td><p class="SMALLDESC">Chn7</p></td>
<td><p class="SMALLDESC">Chn8</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">14-5, 16-5: Chorus Hi</p></td>
<td><p class="SMALLDESC">Chn9</p></td>
<td><p class="SMALLDESC">Chn10</p></td>
<td><p class="SMALLDESC">Chn11</p></td>
<td><p class="SMALLDESC">Chn12</p></td>
<td><p class="SMALLDESC">Chn13</p></td>
<td><p class="SMALLDESC">Chn14</p></td>
<td><p class="SMALLDESC">Chn15</p></td>
<td><p class="SMALLDESC">Chn16</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">13-6, 15-6: Variation Lo</p></td>
<td><p class="SMALLDESC">Chn1</p></td>
<td><p class="SMALLDESC">Chn2</p></td>
<td><p class="SMALLDESC">Chn3</p></td>
<td><p class="SMALLDESC">Chn4</p></td>
<td><p class="SMALLDESC">Chn5</p></td>
<td><p class="SMALLDESC">Chn6</p></td>
<td><p class="SMALLDESC">Chn7</p></td>
<td><p class="SMALLDESC">Chn8</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">14-6, 16-6: Variation Hi</p></td>
<td><p class="SMALLDESC">Chn9</p></td>
<td><p class="SMALLDESC">Chn10</p></td>
<td><p class="SMALLDESC">Chn11</p></td>
<td><p class="SMALLDESC">Chn12</p></td>
<td><p class="SMALLDESC">Chn13</p></td>
<td><p class="SMALLDESC">Chn14</p></td>
<td><p class="SMALLDESC">Chn15</p></td>
<td><p class="SMALLDESC">Chn16</p></td>
</tr>
</table>
   </dd>
</dl>

<dl>
   <dt><h2>  Alternative Modi </h2></dt>
   <dd>
<p class="DESC">Drei alternative Modi stehen zur Verf&uuml;gung, die speziell zur Ansteuerung von heutzutage g&auml;ngigen Sequenzern und Software-Synthesizern eingebaut wurden. Sie lassen sich w&auml;hrend des Einschaltvorgangs selektieren: MIDIbox ausschalten, entsprechende Taste dr&uuml;cken, MIDIbox wieder einschalten. Eine genaue Erkl&auml;rung der Modi befindet sich im <a href="old_midibox_intro_de.html">Tutorial</a>.
</p><div>
   <table align="CENTER" border cellspacing="2" cellpadding="3">
   <tr>
   <th> <p class="INFO">Taste</p> </th>
   <th> <p class="INFO">Funktion</p> </th>
   </tr>
   <tr>
   <td> <p class="INFO"><b>Layer 5</b></p> </td>
   <td> <p class="INFO">Relative Mode</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>Layer 6</b></p> </td>
   <td> <p class="INFO">Snapper Mode</p></td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>Memo</b></p> </td>
   <td> <p class="INFO">MIDI Learn Mode (->Direct Mode)<br>Mit der 16 Pot Version direkt anw&auml;hlbar</p></td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>Reset</b></p> </td>
   <td> <p class="INFO">Direct Mode<br>Mit der 16 Pot Version direkt anw&auml;hlbar</p></td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>Layer 5 + Reset</b></p> </td>
   <td> <p class="INFO">Relative &amp; Direct Mode</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>Layer 6 + Reset</b></p> </td>
   <td> <p class="INFO">Snapper &amp; Direct Mode</p></td>
   </tr>
   </table>
</div>
   </dd>
</dl>

<dl>
   <dt><h2>  Demo-Song </h2></dt>
   <dd>
<p class="DESC">Demo-Songs, die ich mit einer AWE64, SBLive Value und nat&uuml;rlich der MIDIbox erstellt habe, sind unter
<a href="https://www.mp3.de/home/frequencies" target="_blank">https://www.mp3.de/home/frequencies</a>
zu finden.
   </p></dd>
</dl>

<!-- FOOTER -->
