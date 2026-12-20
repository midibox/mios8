<!-- HEADER 3 16 Pot Extension f&uuml;r MIDIbox Plus -->

---

[--> Genug von dem alten Zeug, zur&uuml;ck zur MIDIbox Hauptseite](index_main.html)

<img src="images/gb.gif" width="50">English Version [here](old_midibox_plus_ext.html)

---

# 16 Pot Extension f&uuml;r MIDIbox Plus

### Erstellt im Juni 2000

<div></div>

Mit der 16 Pot Extension kann die [MIDIbox Plus](old_midibox_plus_de.html)
sehr kosteng&uuml;nstig (zwei CMOS-Multiplexer und acht weitere Potis) auf insgesamt 16 Potis erweitert werden.
Sollen im Mixer-Layer alle 16 MIDI-Kanaele gleichzeitig angesteuert werden,
ist diese Erweiterung fast schon ein muss! :-)
<div><a name="Layers">
<dl>
   <dt><h2>  Die verf&uuml;gbaren Layer </h2></dt>
   <dd>
<p class="DESC">Es stehen die gleichen Layer wie bei der <a href="old_midibox_plus_de.html">MIDIbox Plus</a>
zur Verf&uuml;gung, lediglich die Aufteilung hat sich ge&auml;ndert:</p>
<table align="CENTER" border cellspacing="2" cellpadding="3" width="325">
<tr>
<th><p class="INFO">GP Layer</p></th>
<th><p class="INFO">Control</p></th>
</tr>
<tr>
<td><p class="SMALLDESC">01-1, 01-3, 01-5</p></td>
<td><p class="SMALLDESC">($B0 $00 $XX) - ($B0 $0F $XX)</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">01-2, 01-4, 01-6</p></td>
<td><p class="SMALLDESC">($B0 $10 $XX) - ($B0 $1F $XX)</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">02-1, 02-3, 02-5</p></td>
<td><p class="SMALLDESC">($B0 $20 $XX) - ($B0 $2F $XX)</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">02-2, 02-4, 02-6</p></td>
<td><p class="SMALLDESC">($B0 $30 $XX) - ($B0 $3F $XX)</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">03-1, 03-3, 03-5</p></td>
<td><p class="SMALLDESC">($B0 $40 $XX) - ($B0 $4F $XX)</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">03-2, 03-4, 03-6</p></td>
<td><p class="SMALLDESC">($B0 $50 $XX) - ($B0 $5F $XX)</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">04-1, 04-3, 04-5</p></td>
<td><p class="SMALLDESC">($B0 $60 $XX) - ($B0 $6F $XX)</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">04-2, 04-4, 04-6</p></td>
<td><p class="SMALLDESC">($B0 $70 $XX) - ($B0 $7F $XX)</p></td>
</tr>
</table>
<br>
<table align="CENTER" border cellspacing="2" cellpadding="3" width="525">
<tr>
<th><p class="INFO">EMU Layer</p></th>
<th><p class="INFO">1/9</p></th>
<th><p class="INFO">2/10</p></th>
<th><p class="INFO">3/11</p></th>
<th><p class="INFO">4/12</p></th>
<th><p class="INFO">5/13</p></th>
<th><p class="INFO">6/14</p></th>
<th><p class="INFO">7/15</p></th>
<th><p class="INFO">8/16</p></th>
</tr>
<tr>
<td><p class="SMALLDESC">05-1, 05-3 (Pot1-8)</p></td>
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
<td><p class="SMALLDESC">05-1, 05-3 (Pot9-16)</p></td>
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
<td><p class="SMALLDESC">05-2, 05-4 (Pot1-8)</p></td>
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
<td><p class="SMALLDESC">05-3, 05-4 (Pot9-16)</p></td>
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
<br>
<table align="CENTER" border cellspacing="2" cellpadding="3" width="525">
<tr>
<th><p class="INFO">GM Layer</p></th>
<th><p class="INFO">1/9</p></th>
<th><p class="INFO">2/10</p></th>
<th><p class="INFO">3/11</p></th>
<th><p class="INFO">4/12</p></th>
<th><p class="INFO">5/13</p></th>
<th><p class="INFO">6/14</p></th>
<th><p class="INFO">7/15</p></th>
<th><p class="INFO">8/16</p></th>
</tr>
<tr>
<td><p class="SMALLDESC">05-5, 05-6 (Pot1-8)</p></td>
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
<td><p class="SMALLDESC">05-5, 05-6 (Pot9-16)</p></td>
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
<br>
<table align="CENTER" border cellspacing="2" cellpadding="3" width="525">
<tr>
<th><p class="INFO">XG Layer</p></th>
<th><p class="INFO">1/9</p></th>
<th><p class="INFO">2/10</p></th>
<th><p class="INFO">3/11</p></th>
<th><p class="INFO">4/12</p></th>
<th><p class="INFO">5/13</p></th>
<th><p class="INFO">6/14</p></th>
<th><p class="INFO">7/15</p></th>
<th><p class="INFO">8/16</p></th>
</tr>
<tr>
<td><p class="SMALLDESC">06-1, 06-3 (Pot1-8)</p></td>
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
<td><p class="SMALLDESC">06-1, 06-3 (Pot9-16)</p></td>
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
<td><p class="SMALLDESC">06-2, 06-4 (Pot1-8)</p></td>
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
<td><p class="SMALLDESC">06-2, 06-4 (Pot9-16)</p></td>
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
<td><p class="SMALLDESC">06-3, 06-5 (Pot1-8)</p></td>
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
<td><p class="SMALLDESC">06-3, 06-5 (Pot9-16)</p></td>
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
<br>
<table align="CENTER" border cellspacing="2" cellpadding="3" width="325">
<tr>
<th><p class="INFO">Mixer Layer</p></th>
<th><p class="INFO">Control</p></th>
</tr>
<tr>
<td><p class="SMALLDESC">07-1, 08-1</p></td>
<td><p class="SMALLDESC">Volume (Channel 1-16)</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">07-2, 08-2</p></td>
<td><p class="SMALLDESC">Panorama (Channel 1-16)</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">07-3, 08-3</p></td>
<td><p class="SMALLDESC">Modulation (Channel 1-16)</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">07-4, 08-4</p></td>
<td><p class="SMALLDESC">Reverb (Channel 1-16)</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">07-5, 08-5</p></td>
<td><p class="SMALLDESC">Chorus (Channel 1-16)</p></td>
</tr>
<tr>
<td><p class="SMALLDESC">07-6, 08-6</p></td>
<td><p class="SMALLDESC">Variation (Channel 1-16)</p></td>
</tr>
</table>
   </dd>
</dl>
<dl>
   <dt><h2>  Alternative Modi </h2></dt>
   <dd>
<p class="DESC">Siehe auch <a href="old_midibox_plus_de.html">MIDIbox Plus</a>. Snapper und Relative Mode lassen sich nur w&auml;hrend des Startvorgangs einschalten. MIDI Learn und Direct Mode sind hingegen im laufenden Betrieb &uuml;ber die Superlayer 9 und 8 erreichbar.</p>
   </dd>
</dl>
</a></div>

<!-- FOOTER -->
