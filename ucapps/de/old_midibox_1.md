<!-- HEADER 3 Low-Cost MIDI-Knobbox -->

[--> Genug von dem alten Zeug, zur&uuml;ck zur MIDIbox Hauptseite](midibox_de.html)

# Low-Cost MIDI-Knobbox

# \* \* \* E X P I R E D \* \* \*

### Erstellt im Juni 1998, Ver&ouml;ffentlicht in Elektor 2/2000

<div><img src="midibox/midibox_foto.jpg" width="575"></div>

<a name="Hardware"></a>
<dl>
   <dt><h2>  Die Hardware </h2></dt>
   <dd>
<p class="DESC">Das Herzst&uuml;ck der MIDIbox besteht aus einem PIC 16F84 von
<a href="https://www.microchip.com" target="_blank">Microchip</a>, der mit 10 MHz getaktet ist
und somit eine ausreichend hohe Performance zum Handling der Potentiomenter
und zum Versenden der MIDI-Messages bietet.</p>
<p class="DESC">Als AD-Umsetzer kommt ein MAX 186 von <a href="http://www.maxim-ic.com" target="_blank">Maxim</a>
zum Einsatz, den ich eigentlich nur deshalb ausgew&auml;hlt habe, weil er sich
sehr einfach &uuml;ber wenige Pins ansteuern l&auml;sst und zudem
bereits einen 8-Kanal-Multiplexer f&uuml;r die Potis enth&auml;lt.</p>
   </dd>
</dl>

<a name="Software"></a>
<dl>
   <dt><h2>  Die Software </h2></dt>
   <dd>
<p class="DESC">Die Software war schnell geschrieben, die Testphase dauerte umso
l&auml;nger... Konzeptionell habe ich mit der Zeit einiges umgeworfen, doch
mittlerweile kann zumindest ich mit der MIDIbox ziemlich effektiv arbeiten.
Das Source-Listing der MIDIbox 1 befindet sich <a href="midibox/midibox_source.asm">hier</a>
(ACHTUNG: es gibt mittlerweile ein <a href="old_midibox_plus_de.html">komplettes Redesign!</a>).
Sorry wegen des Spagetti-Codes, aber ein PIC l&auml;sst sich aufgrund des
sehr kleinen Programmspeichers nicht so strukturiert wie gewohnt programmieren. :-(</p>
<p class="DESC">Falls sich jemand mit der PIC-Programmierung auskennt, kann er nat&uuml;rlich
jederzeit den Code erweitern, um bspw. die MIDIbox auf andere Soundkarten oder Synthesizer
abzustimmen. 
   </p></dd>
</dl>

<a name="Layers"></a>
<dl>
   <dt><h2>  Die verf&uuml;gbaren Layer </h2></dt>
   <dd>
<p class="DESC">F&uuml;r Software-Synthesizer stehen zwei Layer zur Verf&uuml;gung, dass heisst,
es k&ouml;nnen insgesamt 16 Einstellungen &uuml;ber die MIDIbox angesteuert werden. Die
Controller-Nummern von Layer 1 und 2 sind:</p>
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
<td><p class="DESC">1</p></td>
<td><p class="SMALLDESC">$10 XX</p></td>
<td><p class="SMALLDESC">$11 XX</p></td>
<td><p class="SMALLDESC">$12 XX</p></td>
<td><p class="SMALLDESC">$13 XX</p></td>
<td><p class="SMALLDESC">$14 XX</p></td>
<td><p class="SMALLDESC">$15 XX</p></td>
<td><p class="SMALLDESC">$16 XX</p></td>
<td><p class="SMALLDESC">$17 XX</p></td>
</tr>
<tr>
<td><p class="DESC">2</p></td>
<td><p class="SMALLDESC">$18 XX</p></td>
<td><p class="SMALLDESC">$19 XX</p></td>
<td><p class="SMALLDESC">$1a XX</p></td>
<td><p class="SMALLDESC">$1b XX</p></td>
<td><p class="SMALLDESC">$1c XX</p></td>
<td><p class="SMALLDESC">$1d XX</p></td>
<td><p class="SMALLDESC">$1e XX</p></td>
<td><p class="SMALLDESC">$1f XX</p></td>
</tr>
</table>
<p class="DESC">Der EMU Chip l&auml;sst sich am einfachsten &uuml;ber den MIDI-Monitor (erfordert
einen weiteren MIDI-In-Kanal zum Anspielen der Noten) oder &uuml;ber einen Sequenzer
ansteuern. Um die wichtigsten Parameter des EMU zu erreichen, br&auml;uchte man
eigentlich mehr als 8 Potis. Aus diesem Grund habe ich die Parameter in vier Gruppen eingeteilt,
die im Layer 3-6 anzuw&auml;hlen sind:</p>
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
<td><p class="DESC">3</p></td>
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
<td><p class="DESC">4</p></td>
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
<td><p class="DESC">5</p></td>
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
<td><p class="DESC">6</p></td>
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
   </dd>
</dl>

<a name="Nachbauen"></a>
<dl>
   <dt><h2>  Nachbauen </h2></dt>
   <dd>
<p class="DESC">Der Nachbau der MIDIbox d&uuml;rfte nicht allzu schwierig sein,
sofern man mit dem L&ouml;tkolben umzugehen weiss. Um die Software in den PIC
zu bekommen ist leider ein Programmer-Kit notwendig. Ich verf&uuml;ge gl&uuml;cklicherweise
&uuml;ber ein Picstart Plus-Kit (bei Elektor gewonnen :), das jedoch nicht
gerade billig ist. Meines Wissens existieren aber auch Minimal-Kits im Internet,
die sich &uuml;ber die Parallele Schnittstelle eines PCs ansteuern lassen.
Besonders empfehlenswert halte ich den <a href="https://web.archive.org/web/20161115060703/http://www.rotgradpsi.de/mc/" target="_blank">Minimal-Programmer (alte Kopie auf archive.org)</a> 
von Martin Clausen, der mit wenig Aufwand nachzubauen ist und sogar 16F87x-PICs
f&uuml;r die MIDIbox Plus brennen kann.<br>
Wenn Dir der Aufwand zum Bau eines Programmers zu gross ist, bin ich auch bereit, 
kostenlos einen PIC zu brennen, sofern er mir per Post zusammen mit dem R&uuml;ckporto 
zugeschickt wird.</p>
   </dd>
</dl>

<a name="Ergebnisse"></a>
<dl>
   <dt><h2>  Ergebnisse </h2></dt>
   <dd>
<i>FUN FUN FUN !!!</i>
<p class="DESC">Erst mit der MIDIbox ist mir klar geworden, wie sehr mich Tastatur- 
und Mausbedienung bisher am Sound-T&uuml;fteln hinderten, und wieviel man
aus einer AWE64 herausholen kann, ohne irgendwelche Samples zu klauen.<br>
Drei kleine H&ouml;rbeispiele sollen belegen, welche Sounds meine AWE64 nach l&auml;ngeren
Schrauborgien pl&ouml;tzlich ausspuckte:</p>
   <dl>
      <dt> <img src="images/bullet.gif" alt=""> <a href="http://www.ucapps.de/mp3/midibox/bsp1.mp3">bsp1.mp3</a> <span class="fs-smaller"> <i>(140k)</i> LFO-Spielereien </span></dt>
      <dt> <img src="images/bullet.gif" alt=""> <a href="http://www.ucapps.de/mp3/midibox/bsp2.mp3">bsp2.mp3</a> <span class="fs-smaller"> <i>(154k)</i> Drum-Jam </span></dt>
      <dt> <img src="images/bullet.gif" alt=""> <a href="http://www.ucapps.de/mp3/midibox/bsp3.mp3">bsp3.mp3</a> <span class="fs-smaller"> <i>(119k)</i> Techno-Sequenz (habe ich mal aus dem Radio aufgeschnappt... ;) </span></dt>
   </dl>
   </dd>
</dl>

<!-- FOOTER -->
