<!-- HEADER 3 MIDIbox Plus Tutorial -->

# Kleiner Einf&uuml;hrungskurs zur MIDIbox Plus

Die MIDIbox ist fertiggebaut, die Stromversorgung sichergestellt, das MIDI-Kabel angest&ouml;bselt - und was nun? Dieser kleine Einf&uuml;hrungskurs soll einen Einblick &uuml;ber die Bedienung der Box geben.

F&uuml;r einen ersten Test sollte man sich unbedingt einen MIDI-Monitor mit MIDI-Thru-Funktion f&uuml;r den PC besorgen, damit die gesendeten MIDI-Daten beobachtet und an einen Software-Synthesizer oder eine Soundkarte (AWE32/64 nat&uuml;rlich) weitergeleitet werden k&ouml;nnen. Den <a href="https://www.midiox.com" target="_blank">MIDI-OX</a> von Jamie O'Connell und Jerry Jorgenrud kann ich daf&uuml;r w&auml;rmstens empfehlen!

Sobald MIDIbox und Rechner betriebsbereit sind, kanns auch schon losgehen.
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
<tr>
<th rowspan="13"> <img src="midibox/midibox_plus_intro.jpg" width="320" height="631"> 
</th><th> <span class="MEDIUM">Nr#</span> </th>
<th> <span class="MEDIUM">Beschreibung</span> </th>
</tr>
<tr>
<td> <p class="INFO">(1,2,3)</p> </td>
<td>
<p class="DESC"><b>Menu Exec/Right/Left:</b>
Navigation durch die Men&uuml;s</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(4)</p> </td>
<td>
<p class="DESC"><b>Snapshot/Special Function Button:</b>
Kurz dr&uuml;cken um die zuletzt gespeicherten Werte abzurufen, lange dr&uuml;cken um die aktuellen Poti-Werte zu speichern.<br>In manchen Submen&uuml;s ist diese Taste mit einer speziellen Funktion belegt:<br>
<i>MIDI Learn Menu:</i> setzt den Button Modus<br>
<i>Merger menu:</i> schaltet um zwischen MIDI und MIDIbox-to-COM interface<br>
<i>SysEx Menu:</i> Sendet SysEx Dump</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(5)</p> </td>
<td>
<p class="DESC"><b>LC Display:</b>
zur Visualisierung der Poti-Werte und zur Konfiguration der Box.</p>
</td>
</tr>                                                             
<tr>
<td> <p class="INFO">(6)</p> </td>
<td>
<p class="DESC"><b>Pots:</b>
Knobs, Potis, Drehregler, Schrauben oder wie man die Dinger auch nennen mag... ;-) Man kann nat&uuml;rlich auch Fader anschliessen.</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(7)</p> </td>
<td>
<p class="DESC"><b>MIDI Trigger Buttons:</b>
hiermit k&ouml;nnen MIDI-Events wie Note On/Off, Controller, Program Change... ausgel&ouml;st werden.</p></td>
</tr>
<tr>
<td> <p class="INFO">(8)</p> </td>
<td>
<p class="DESC"><b>MIDI-IN LED:</b>
flackert auf, wenn ein MIDI-Event &uuml;ber den MIDI-IN-Port empfangen wird. Optional - die zweite H&auml;lfte des 74HC00 kann zum treiben dieser LED verwendet werden.</p></td>
</tr>
<tr>
<td> <p class="INFO">(9)</p> </td>
<td>
<p class="DESC"><b>Init Value LED:</b>
leuchtet, wenn sich das zuletzt gedrehte Poti an der Position des gespeicherten Wertes befindet. Im Snap-Modus leuchtet die LED, wenn das aktuelle Poti einen Wert sendet (also quasi eingeschnappt ist ;-) ... siehe weiter unten).</p></td>
</tr>
<tr>
<td> <p class="INFO">(a)</p> </td>
<td>
<p class="DESC"><b>MIDI-OUT LED:</b>
flackert auf, wenn ein MIDI-Event &uuml;ber den MIDI-OUT-Port gesendet wird.</p></td>
</tr>
<tr>
<td> <p class="INFO">(b)</p> </td>
<td>
<p class="DESC"><b>MIDI-IN Port:</b>
Zum Empfangen von MIDI-Events. Kann mit dem OUT-Port eines anderen MIDI-Ger&auml;tes verbunden werden (z.B f&uuml;r die MIDI-Learn und die Snap-Funktion).</p></td>
</tr>
<tr>
<td> <p class="INFO">(c)</p> </td>
<td>
<p class="DESC"><b>MIDI-OUT Port:</b>
Zum Senden von MIDI-Events. Muss mit dem IN-Port eines anderen MIDI-Ger&auml;tes verbunden werden.</p></td>
</tr>
<tr>
<td> <p class="INFO">(d)</p> </td>
<td>
<p class="DESC"><b>Bank Switches:</b>
Vier Bank-Schalter zum selektieren von einer aus 16 B&auml;nken (bin&auml;re Kodierung).</p></td>
</tr>
<tr>
<td> <p class="INFO">(e)</p> </td>
<td>
<p class="DESC"><b>Power Supply:</b>
Eingang f&uuml;r ein Steckernetzteil.</p></td>
</tr>
</table>

Nach dem Einschalten sollte beim Drehen an den Potis der MIDI-Monitor
Controller-Messages anzeigen, und zwar in der Form: *bC 0P XX* (C=channel, P=poti 0-7, XX=value), je nach verwendeten Poti und gedrehten Wert. Die gr&uuml;ne LED (1) sollte dabei aufflackern. Falls sie es nicht tut: Schaltungsaufbau &uuml;berpr&uuml;fen! Falls sich lediglich am Monitor nichts tut: MIDI-Kabel und Monitor-Einstellungen &uuml;berpr&uuml;fen, gegebenfalls &uuml;ber Wintendo oder die Soundkarte fluchen.\
**Ein englischsprachiges Debug-HowTo befindet sich [hier](howto_debug_midi_pic16f.html).**

## Das B&auml;nke-Konzept

Sechzehn Potis stehen zur Verf&uuml;gung, aber das ist nat&uuml;rlich viel zu wenig, um an komplexen Sounds
herumzubasteln. Die AWE-Soundkarte bietet zum Beispiel ueber 32 Soundparameter an, die man aber nur
selten wirklich gleichzeitig ver&auml;ndern m&ouml;chte. Deshalb reicht es v&ouml;llig aus, die
Belegung der Potis in Gruppen einzuteilen und sie umschaltbar zu machen. Diese werden B&auml;nke genannt.
Die MIDIbox bietet sechzehn frei konfigurierbare B&auml;nke. Die Bank-Setups k&ouml;nnen per SysEx Dump gesichert und ausgetauscht werden.

## Men&uuml;-Handling

Die Men&uuml;bedienung ist recht einfach gehalten. Mit den Menu-Left/Right Tasten wird die Men&uuml;seite angew&auml;hlt, mit der Menu-Exec Taste gelangt man das entsprechende Untermen&uuml; und verl&auml;sst es auch wieder.\
Im folgenden eine Vorstellung der verschiedenen Untermen&uuml;s:
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
<tr>
  <td><p><img src="midibox_tutor/mb_m_display.jpg" width="161" height="47" alt="Displaymenu"></p><p class="INFO">Display-Untermen&uuml;</p></td>
  <td>
  <p class="DESC">In diesem Untermen&uuml; lassen sich mittels der Menu-Left/Right Tasten insgesamt f&uuml;nf verschiedene Display-Modi anw&auml;hlen:</p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox_tutor/mb_d0.jpg" width="161" height="47" alt="Display Mode0"></td>
     <td><p class="INFO">Der Normalmodus. In der linken oberen Ecke wird die selektierte Bank angezeigt, das N steht f&uuml;r "normals Poti-Verhalten" (siehe weiter unten). Die Kreise auf der rechten Seite werden ausgef&uuml;llt, sobald MIDI-Tasten gedr&uuml;ckt werden. In der unteren Zeile werden Balken f&uuml;r die sechzehn Potis dargestellt.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_d1.jpg" width="161" height="47" alt="Display Mode1"></td>
     <td><p class="INFO">Im Hex-Value Modus werden die MIDI-Events der beiden zuletzt gedrehten Potis im Hexadezimalformat angezeigt.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_d2.jpg" width="161" height="47" alt="Display Mode2"></td>
     <td><p class="INFO">Im Dec-Value Modus werden die Nummern sowie die gesendeten Werte der beiden zuletzt gedrehten Potis im Dezimalformat angezeigt.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_d3.jpg" width="161" height="47" alt="Display Mode3"></td>
     <td><p class="INFO">Eine Mischung aus Normal- und Hexadezimalmodus.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_d4.jpg" width="161" height="47" alt="Display Mode4"></td>
     <td><p class="INFO">Eine Mischung aus Normal- und Dezimalmodus.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_d5.jpg" width="161" height="47" alt="Display Mode5"></td>
     <td><p class="INFO">Im MTC-Modus wird der empfangene MIDI Time Code angezeigt.</p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="midibox_tutor/mb_m_learn.jpg" width="161" height="47" alt="MIDI Learn"></p><p class="INFO">MIDI-Learn-Untermen&uuml;</p></td>
  <td>
  <p class="DESC">Mit der MIDI-Learn Funktion ist es m&ouml;glich, die B&auml;nke nach den eigenen Bed&uuml;rfnissen anzupassen. Und so funktioniert es: schliesse die MIDI-OUT-Schnittstelle eines Keyboards oder eines PCs an die MIDI-IN Schnittstelle der MIDIbox. Nach der Anwahl des Untermen&uuml;s wartet die MIDIbox auf eine Nachricht von der MIDI-Schnittstelle:</p>
  <p><img src="midibox_tutor/mb_l0.jpg" width="161" height="47" alt="MIDI Learn 0"></p>
  <p class="DESC">Sende nun einen Controller an die MIDIbox (MIDI-OX eignet sich sehr gut f&uuml;r diese Aufgabe). Die MIDIbox erkennt die ankommenden MIDI-Events und zeigt das zuletzt empfangene an:</p>
  <p><img src="midibox_tutor/mb_l1.jpg" width="161" height="47" alt="MIDI Learn 1"></p>
  <p class="DESC">M&ouml;chtest Du das Event auf ein Poti legen, so drehe das Poti einmal ganz nach rechts, danach ganz nach links. Die Tastenbelegung geht einfacher: einfach die entsprechende Taste dr&uuml;cken.</p>
  <p class="DESC">"Learn Single" bedeutet, dass der Controller nur von einem Poti oder von einer Taste gelernt wird. Es ist aber auch m&ouml;glich, den Controller auf alle Potis/Tasten gleichzeitig zu legen, und dabei die MIDI-Kanalnummer automatisch hochz&auml;hlen zu lassen. W&auml;hle dazu einfach den entsprechenden Eintrag mit den Men&uuml;tasten an:</p>
  <p><img src="midibox_tutor/mb_l2.jpg" width="161" height="47" alt="MIDI Learn 2"></p>
  <p class="DESC">Desweiteren ist es m&ouml;glich, den Controller-Wert automatisch hochz&auml;hlen zu lassen. Dies ist vor allem dann vorteilhaft, wenn die Potis oder Tasten durchgehen mit eindeutigen Controllern belegt werden sollen:</p>
  <p><img src="midibox_tutor/mb_l3.jpg" width="161" height="47" alt="MIDI Learn 3"></p>
  <p class="DESC">F&uuml;r die Tasten gibt es noch ein besonderes Feature. Das Verhalten jeder einzelner Taste l&auml;sst sich gezielter bestimmen. Dr&uuml;cke dazu einfach vor dem "Lern-Vorgang" die Snapshot-Taste um den Tastenmodus auszuw&auml;hlen:</p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox_tutor/mb_l4.jpg" width="161" height="47" alt="MIDI Learn 4"></td>
     <td><p class="INFO">Sende gelernten Wert, wenn Taste gedr&uuml;ckt, sende Wert 0, wenn Taste losgelassen.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_l5.jpg" width="161" height="47" alt="MIDI Learn 5"></td>
     <td><p class="INFO">Sende nur den gelernten Wert wenn Taste gedr&uuml;ckt.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_l6.jpg" width="161" height="47" alt="MIDI Learn 6"></td>
     <td><p class="INFO">Sende den gelernten Wert beim ersten Tastendruck, sende den Wert 0 beim zweiten Tastendruck.</p></td>
  </tr>
  </table>
  <p class="DESC">Achso, sowohl Potis als auch Tasten k&ouml;nnen nat&uuml;rlich auch andere MIDI-Events lernen, wie Note On/Off, Program Change, PitchBender, ...</p>
  <p>
    <img src="midibox_tutor/mb_l7.jpg" width="161" height="47" alt="MIDI Learn 7">
    <img src="midibox_tutor/mb_l8.jpg" width="161" height="47" alt="MIDI Learn 8">
    <img src="midibox_tutor/mb_l9.jpg" width="161" height="47" alt="MIDI Learn 9">
  </p>
  </td>
</tr>
<tr>
  <td><p><img src="midibox_tutor/mb_m_sysex.jpg" width="161" height="47" alt="SysEx"></p><p class="INFO">Speichern und Austauschen von Bank-Setups per SysEx Dump</p></td>
  <td>
    <p class="DESC">N&auml;here Informationen im <a href="howto_tools_mbsyx.html">SysEx HowTo</a>. Manche Funktionen, wie beispielsweise Min/Max-Werte f&uuml;r die Potis, lassen sich ausschliesslich via SysEx einstellen.
  </p></td>
</tr>
<tr>
  <td><p><img src="midibox_tutor/mb_m_potmode.jpg" width="161" height="47" alt="PotMode"></p><p class="INFO">Normal, Snapper and Relative Mode</p></td>
  <td>
    <p class="INFO">(Ideas to this modes were originated by <a href="mailto:frankgl@cyberway.com.sg">Frank</a> and <a href="mailto:klive@smug.adelaide.edu.au">Kieran</a>. The Descriptions are partly quoted from the Access Virus Synthesizer Manual. Copyright 2001 by <a href="http://www.access-music.de" target="_blank">Access Music GmbH</a>. See the <a href="https://forum.midibox.org">MIDIbox Forum</a> for further details)</p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox_tutor/mb_pm0.jpg" width="161" height="47" alt="PotMode 0"></td>
     <td><p class="DESC"><b>Normal Mode:</b> the parameter jumps directly and absolutely to the value determined by the current position of the knob.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_pm1.jpg" width="161" height="47" alt="PotMode 1"></td>
     <td><p class="DESC"><b>Snap Mode:</b> When you adjust a knob in Snap Mode, the original setting determines the value until the point where the movement of the knob passes beyond this position. In other words, the parameter does not jump to the value as in Normal Mode. However, keep in mind that your adjustments have no effect on the parameter until the knob "snaps" on at the position equivalent to the original parameter. In SNAP mode, an right arrow symbol appears instead of the parameter bar. It indicates in which direction the knob must be turned to exceed the current parameter value. Arrow Left implies the value is lower. The parameter bar appears when the value is "snapped".</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_pm2.jpg" width="161" height="47" alt="PotMode 2"></td>
     <td><p class="DESC"><b>Relative Mode:</b> When you adjust a knob in Relative Mode, the parameter is affected immediately but not absolutely. In other words, the parameter change from the original value to the new value now reflects precisely the amount you adjusted the given knob. ie if the knob value is +30, and when you switch over, the value is now +50, the knob continues on as if it were at the parameter-set +50 position, so when you turn the knob (even though the knob physically is at +30) the next parameter value will be +51 (even though the knob is at +31). Obvoiusly, the downside is that in an unfavorable configuration - the worst case scenario being a maximum parameter value and a knob position at the minimum value - you do not have the full control range of the knob at your disposal. To counteract this situation, you have to turn the knob in the opposite direction to adjust the physical knob position so that it is equivalent to the actual parameter value (ie. turn the knob up to maximum, which will sync it with the maximum parameter value).</p></td>
  </tr>
  <tr>   
     <td><img src="midibox_tutor/mb_pm3.jpg" width="161" height="47" alt="PotMode 3"></td>
     <td><p class="DESC"><b>Parallax Mode:</b> The name is cool, isn't it? ;-) A description regarding this mode can be found <a href="midibox/midibox_plus_parallax.gif">here</a></p></td>
  </tr>
  </table>
  </td>
</tr><tr>
</tr><tr>
  <td><p><img src="midibox_tutor/mb_m_merger.jpg" width="161" height="37" alt="Merger"></p><p class="INFO">MIDI Merger</p></td>
  <td>
    <p class="DESC">Der MIDI Merger erlaubt es zum Beispiel, die MIDIbox und ein Keyboard gleichzeitig an einen Computer anzuschliessen, ohne dass dazu eine zweite MIDI-IN Schnittstelle am Rechner ben&ouml;tigt wird. Einfach den MIDI-Out des Keyboards an die MIDI-In Schnittstelle der MIDIbox anschliessen und den MIDI-Out der MIDIbox an MIDI-In des Computers. F&uuml;r die Snapper und Relative Modi ist es jedoch zwingend notwendig, den MIDI-In der MIDIbox an den MIDI-Out des Computers zu f&uuml;hren, ansonsten funktionieren sie nicht. In diesem Fall sollte man auch darauf achten, dass der MIDI-Merger ausgeschaltet ist, um eine R&uuml;ckkopplung zu vermeiden.</p>
    <table align="CENTER" cellspacing="2" cellpadding="3">
    <tr>   
      <td><img src="midibox_tutor/mb_merger.jpg" width="161" height="37" alt="Merger Display"></td>
      <td><p class="INFO">In diesem Men&uuml; kann man ebenfalls das sogenannte MIDIbox-to-COM Interface mit dem Snapshot Button (4) aktivieren. N&auml;here Informationen hierzu gibt es auf der <a href="midibox_to_com.html">MIDIbox-to-COM Interface Page</a>!</p></td>
    </tr>
    </table>
  </td>
</tr>
</table>

## Ansteuerung von MIDI-Ger&auml;ten mit NRPN oder SysEx-Controllern

Mit fr&uuml;heren Versionen der MIDIbox Plus war es m&ouml;glich, AWE/SBlive, XG und GM Synthesizer direkt anzusteuern. Die Konvertierung der Poti-Werte zu NRPN oder SysEx-Controllern geschah intern. Dies verbrauchte viel Programmspeicher und machte es mir nahezu unm&ouml;glich, neue Features hinzuzuf&uuml;gen, denn RAM-Erweiterungen f&uuml;r PIC-Mikrocontroller gibt es leider nicht. ;-)\
Doch mit der MIDI Mapping Funktion von <a href="https://www.midiox.com" target="_blank">MIDI-OX</a> wurde alles ganz anders. Der MIDI-Mapper erlaubt es, empfangene Controller-Werte in beliebige MIDI-Events umzuwandeln. Mit Hilfe dieses Tools kann man endlich Soundkarten und Synthesizer ansteuern, die ich nie vorgesehen hatte - und in der MIDIbox wurde wieder gen&uuml;gend Speicher fuer Funktionen frei, die bei kommerziellen MIDI-Controllern schwer oder gar nicht aufzufinden sind. :)

## FAQ, Tips & Tricks

Please find the collected knowledge in the [MIDIbox Wiki](https://wiki.midibox.org) and at the [MIDIbox Forum](https://forum.midibox.org).

<!-- FOOTER -->
