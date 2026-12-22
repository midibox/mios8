<!-- HEADER 3 Low-Cost MIDI-Knobbox -->

---

[--> Genug von dem alten Zeug, zur&uuml;ck zur MIDIbox Hauptseite](index_main.html)

---

# Kleiner Einf&uuml;hrungskurs zur MIDI-Knobbox

Die MIDIbox ist fertiggebaut, die Stromversorgung sichergestellt, das MIDI-Kabel angest&ouml;bselt - und was nun? Dieser kleine Einf&uuml;hrungskurs soll einen Einblick &uuml;ber die Bedienung der Box geben.

F&uuml;r einen ersten Test sollte man sich unbedingt einen MIDI-Monitor mit MIDI-Thru-Funktion f&uuml;r den PC besorgen, damit die gesendeten MIDI-Daten beobachtet und an einen Software-Synthesizer oder eine Soundkarte (AWE32/64 nat&uuml;rlich) weitergeleitet werden k&ouml;nnen. Den <a href="http://www.midiox.com" target="_blank">MIDI-OX</a> von Jamie O'Connell und Jerry Jorgenrud kann ich daf&uuml;r w&auml;rmstens empfehlen!

Sobald MIDIbox und Rechner betriebsbereit sind, kanns auch schon losgehen. Hier erstmal eine kleine Skizze von der MIDIbox:
<div><img src="midibox/intro_pic.gif" alt="Hier erstmal eine kleine Skizze von der MIDIbox"></div>

<table align="CENTER" border cellspacing="2" cellpadding="3">
<tr>
<td> <p class="INFO">(1)</p> </td>
<td>
<p class="DESC"><b>MIDI Message Indicator:</b>
flackert auf, wenn eine MIDI-Message &uuml;ber den MIDI-OUT-Port gesendet wird.</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(2)</p> </td>
<td>
<p class="DESC"><b>Init Value Indicator:</b>
leuchtet, wenn am zuletzt gedrehten Poti der Initialisierungswert eingestellt wurde (bei Volume bspw. $7f, bei Panorama $40, bei Modulation $00)</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(3)</p> </td>
<td>
<p class="DESC"><b>MIDI-Channel:</b>
&uuml;ber diese vier Schalter wird der MIDI-Kanal eingestellt (bin&auml;re Codierung).
Bei MIDIbox Plus wird hiermit der Super-Layer eingestellt.</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(4)</p> </td>
<td>
<p class="DESC"><b>Knobs/Fader:</b>
Knobs, Fader, Potis, Drehregler, Schrauben oder wie man die Dinger auch nennen mag... ;-)</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(5)</p> </td>
<td>
<p class="DESC"><b>Layer-Keys:</b>
selektieren des Layers 1-6 (siehe Tabelle weiter unten).</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(6)</p> </td>
<td>
<p class="DESC"><b>Memo-Key:</b>
zuletzt modifizierte Werte im aktuellen Layer speichern.</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(7)</p> </td>
<td>
<p class="DESC"><b>Reset-Key:</b>
aktuelle Werte durch durch vordefinierte Initialisierungswerte &uuml;berschreiben.</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(8)</p> </td>
<td>
<p class="DESC"><b>LC-Display:</b>
(nur MIDIbox Plus) Anzeige der Layer und der aktuellen Poti-Werte.</p>
</td>
</tr>
</table>

Nach dem Einschalten sollte beim Drehen an den Potis der MIDI-Monitor
Controller-Messages anzeigen, und zwar in der Form: *bC 0P XX* (C=channel, P=poti 0-7, XX=value), je nach verwendeten Poti und gedrehten Wert. Die gr&uuml;ne LED (1) sollte dabei aufflackern. Falls sie es nicht tut: Schaltungsaufbau &uuml;berpr&uuml;fen! Falls sich lediglich am Monitor nichts tut: MIDI-Kabel und Monitor-Einstellungen &uuml;berpr&uuml;fen, gegebenfalls &uuml;ber Wintendo oder die Soundkarte fluchen.

## Das Layer-Konzept

Sechzehn Potis stehen zur Verf&uuml;gung, aber das ist nat&uuml;rlich viel zu wenig, um an komplexen Sounds
herumzubasteln. Die AWE-Soundkarte bietet zum Beispiel ueber 32 Soundparameter an, die man aber nur
selten wirklich gleichzeitig ver&auml;ndern m&ouml;chte. Deshalb reicht es v&ouml;llig aus, die
Belegung der Potis in Gruppen einzuteilen und sie umschaltbar zu machen: mehrschichtige
Belegungen, also "Layers". Die MIDIbox (1) bietet sechs Layer, zwei zur Ansteuerung von
Software-Synthesizern, vier f&uuml;r AWE/SBLive. Mit der MIDIbox Plus (Redesign) sind
sogar sechzehn Super-Layer verf&uuml;gbar, zwischen denen jederzeit umgeschaltet werden kann.
Auf diese Weise stehen 96 "Poti-Belegungen" und somit 786 Parameter zur Verf&uuml;gung, und wer sich in der
Programmierung von PICs ein wenig auskennt, kann diese sogar nach den eigenen Bed&uuml;rfnissen
modifizieren.

## Die MIDIbox Plus als Mischpult

Mit Superlayer 13-16 kann die MIDIbox als Mischpult betrieben werden. Im Gegensatz zu
den anderen Modi erh&auml;lt hierbei jedes Poti einen eigenen MIDI-Kanal. Die Controller
f&uuml;r Volume, Panning, Modulation, Reverb, Chorus und Variation k&ouml;nnen &uuml;ber die
Layer selektiert werden.

## Direct Mode und MIDI Learn

Der Direct Mode erlaubt es, eigene Controller auf die Potis zu legen und die Tasten als MIDI Trigger zu verwenden. Die Konfiguration erfolgt &uuml;ber eine MIDI Learn Funktion. Je nach Version (8 oder 16 Potis) gelangt man in die Modi durch:
<div>
   <table align="CENTER" border cellspacing="2" cellpadding="3">
   <tr>
   <th> <p class="INFO">Enter Mode</p> </th>
   <th> <p class="INFO">8 Pot Version, w&auml;hrend des Einschaltens</p> </th>
   <th> <p class="INFO">16 Pot Version</p> </th>
   </tr>
   <tr>
   <td> <p class="INFO"><b>Direct</b></p> </td>
   <td> <p class="INFO">...die Reset-Taste dr&uuml;cken</p> </td>
   <td> <p class="INFO">Super-Layer 9 anw&auml;hlen</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>Learn</b></p> </td>
   <td> <p class="INFO">...die Memo-Taste dr&uuml;cken</p> </td>
   <td> <p class="INFO">Super-Layer 10 anw&auml;hlen</p> </td>
   </tr>
   </table>
</div>

Und so funktioniert MIDI Learn: schliesse die MIDI-OUT-Schnittstelle eines Keyboards oder eines PCs an die MIDI-IN Schnittstelle der MIDIbox und sende eine Note oder einen Controller-Event. MIDIbox erkennt das MIDI-Event und zeigt es an. M&ouml;chtest Du das Event auf ein Poti legen, so drehe das Poti einmal ganz nach rechts, danach ganz nach links. Die Tastenbelegung geht einfacher: einfach die entsprechende Taste dr&uuml;cken. Im Direct Mode kannst Du anschliessend die neu gelernten Controller ausprobieren.

## Snapper and Relative Mode

(Ideas to this modes were originated by [Frank](mailto:frankgl@cyberway.com.sg) and [Kieran](mailto:klive@smug.adelaide.edu.au). The Descriptions are partly quoted from the Access Virus Synthesizer Manual. Copyright 2001 by <a href="http://www.access-music.de" target="_blank">Access Music GmbH</a>. See the [MIDIbox Forum](https://forum.midibox.org) for further details)

Snapper Mode: When you adjust a knob in Snapper Mode, the original setting determines the value until the point where the movement of the knob passes beyond this position. In other words, the parameter does not jump to the value as in Normal Mode. However, keep in mind that your adjustments have no effect on the parameter until the knob "snaps" on at the position equivalent to the original parameter. In SNAPPER mode, an > symbol appears instead of the parameter bar. It indicates in which direction the knob must be turned to exceed the current parameter value. &lt; implies the value is lower. The parameter bar appears when the value is "snapped".

Relative Mode: When you adjust a knob in Relative Mode, the parameter is affected immediately but not absolutely. In other words, the parameter change from the original value to the new value now reflects precisely the amount you adjusted the given knob. ie if the knob value is +30, and when you switch over, the value is now +50, the knob continues on as if it were at the parameter-set +50 position, so when you turn the knob (even though the knob physically is at +30) the next parameter value will be +51 (even though the knob is at +31). Obvoiusly, the downside is that in an unfavorable configuration - the worst case scenario being a maximum parameter value and a knob position at the minimum value - you do not have the full control range of the knob at your disposal. To counteract this situation, you have to turn the knob in the opposite direction to adjust the physical knob position so that it is equivalent to the actual parameter value (ie. turn the knob up to maximum, which will sync it with the maximum parameter value).

## Bedienung der MIDIbox

Ich habe mich bem&uuml;ht, das Handling der Box so intuitiv wie m&ouml;glich
zu gestalten. Doch ohne ein paar Tips wirds wohl doch nicht gehen:
<dl>
   <dt> <p class="INFO"><img src="images/bullet.gif"> <b>Wechseln der Layer</b></p></dt>
   <dd>
<p class="DESC">Beim Wechsel der Layer werden grunds&auml;tzlich alle zuletzt gespeicherten Werte der Potis &uuml;ber die MIDI-Schnittstelle ausgegeben. Dies hat den grossen Vorteil, dass die Parameter des Synthesizers/der AWE so zur&uuml;ckgesetzt werden, wie sie zuletzt abgespeichert wurden. Verstellt man bspw. in Layer 3 die Lautst&auml;rke, wechselt in einen anderen Layer und anschliessend wieder zur&uuml;ck zu Layer 3, nimmt die Lautst&auml;rke wieder ihren urspr&uuml;nglichen Wert an. M&ouml;chte man das verhindern, muss vor einem Layerwechsel lediglich die Memo-Taste gedr&uuml;ckt werden. Dabei werden &uuml;brigens nur die Werte abgespeichert, die nach dem letzten Layerwechsel ge&auml;ndert wurden.</p>
   </dd>
   <dt> <p class="INFO"><img src="images/bullet.gif"> <b>Wechseln der Super-Layer (nur MIDIbox Plus)</b></p></dt>
   <dd>
<p class="DESC">Super-Layer mit Schalter ausw&auml;hlen und anschliessend Layer-Taste zur Best&auml;tigung dr&uuml;cken. Falls ein Display vorhanden ist, blinken die Layer-Nummern auf, solange noch nicht best&auml;tigt wurde.</p>
   </dd>
   <dt> <p class="INFO"><img src="images/bullet.gif"> <b>Reseten der Box</b></p></dt>
   <dd>
<p class="DESC">Im Urzustand (nach einem frisch-gebrannten PIC) stehen die gespeicherten Poti-Werte jedes einzelnen Layers noch auf $ff, obwohl sie laut MIDI-Protokoll nur von $00 bis $7f gehen d&uuml;rfen. Somit sind diese Werte erstmal zu initialisieren. Dies wird durch die Reset-Taste (7) erreicht. Anschliessend k&ouml;nnen die Werte mit der Memo-Taste (6) gespeichert werden, so dass sie auch nach einem Layerwechsel wieder zur Verf&uuml;gung stehen.</p>
   </dd>
   <dt> <p class="INFO"><img src="images/bullet.gif"> <b>MIDI-Kanal einstellen</b></p></dt>
   <dd>
<p class="DESC">Mit den vier Schaltern (3) l&auml;sst sich der MIDI-Kanal (1-16) der MIDIbox einstellen. Der Wert ist bin&auml;r codiert.
   </p></dd>
   <dt> <p class="INFO"><img src="images/bullet.gif"> <b>Abspeichern der Potieinstellungen mit einem Sequenzer</b></p></dt>
   <dd>
<p class="DESC">...geht ganz easy: einfach die Record-Funktion des Sequenzers starten und die entsprechenden Layertasten nacheinander dr&uuml;cken. Die Controller-Messages werden dabei an den Sequenzer weitergegeben.</p>
   </dd>
   <dt> <p class="INFO"><img src="images/bullet.gif"> <b>Cubase VST Fader mit der MIDIbox Plus ansteuern</b></p></dt>
   <dd>
<p class="DESC">Dieser Tip kommt von <a href="mailto:dave@lizardpoint.demon.co.uk">Dave Wraight</a>: um die Cubase VST-Fader anzusteuern muss der VST Remote Mode eingeschaltet, und der Roland External Controller selektiert werden. MIDIBox Plus auf MIDI-Kanal 16 einstellen. Danach k&ouml;nnen die Fader mit den Controllern $40-$47 und $30-$37 (Superlayer 4-1 und 5-1) bewegt werden.<br>
</p><p class="DESC">Mittlerweile sind noch mehr Infos bei mir eingetroffen; folgende Mail beschreibt wie sich weitere Funktionen ansteuern lassen (Poster m&ouml;chte anonym bleiben):</p>
<hr>
<p class="INFO">Select Roland option in VST remote.  Set midibox plus to channel 16.</p>
<div>
   <table align="CENTER" border cellspacing="2" cellpadding="3">
   <tr>
   <th> <p class="INFO">Superlayer/Layer</p> </th>
   <th> <p class="INFO">Cubase Mixer Parameter</p> </th>
   </tr>
   <tr>
   <td> <p class="INFO"><b>01-1</b></p> </td>
   <td> <p class="INFO">Solo (channels 1 - 8)</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>02-3</b></p> </td>
   <td> <p class="INFO">Transport Controls ($13-rewind; $14-forward; $15-stop; $16-play; $17-record)</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>03-1</b></p> </td>
   <td> <p class="INFO">Solo (channels 9 - 16)</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>03-2</b></p> </td>
   <td> <p class="INFO">Mute (channels 1 - 8)</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>04-1</b></p> </td>
   <td> <p class="INFO">Volume (channels 9 - 16)</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>04-2</b></p> </td>
   <td> <p class="INFO">Pan (channels 9 - 16)</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>05-1</b></p> </td>
   <td> <p class="INFO">Volume (channels 1 - 8)</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>05-2</b></p> </td>
   <td> <p class="INFO">Pan (channels 1 - 8)</p> </td>
   </tr>
   <tr>
   <td> <p class="INFO"><b>06-2</b></p> </td>
   <td> <p class="INFO">Mute (channels 9 - 16)</p> </td>
   </tr>
   </table>
</div>
<p class="INFO">When altering the solo or mute or transport controls, turning the knob on the
Midibox plus switches these on - off - on - off as you turn the knob in a circle.</p>
<p class="INFO">There is a problem using VST remote if you only have one midi input on your
computer and, z.b., you are merging your keyboard with your midibox plus.
The problem is that VST remote takes up a whole midi in port.  When VST
remote is switched on, the note on/note off information from your keyboard
does not function in Cubase.  Your keyboard must be plugged into another
midi in port.</p>
<p class="INFO">I only have one midi in port, but I managed to solve this problem by using
Hubi's loopback software with multiple instances of Hubi's midi cable, to
create a new virtual midi in port.  Then I used the midi filter facility in
the Hubi software to send the VST remote information to one midi in port and
the other information (note on/off etc.) to the other.  Finally I created a
batch file to start Cubase and the Hubi cables with the saved filter
information with one mouse click.  So it can be done!</p>
<hr>
   </dd>
   <dt> <p class="INFO"><img src="images/bullet.gif"> <b>"Keyboards" Soundforum Synthesizer mit der MIDIbox/Plus/16Pot ansteuern</b></p></dt>
   <dd>
<p class="DESC">In der Ausgabe 12/2000 stellte die Zeitschrift <a href="http://www.keyboards.de" target="_blank">Keyboards</a> einen kostenlosen <a href="https://web.archive.org/web/20130729023438/http://www.keyboards.de/soundforum.htm" target="_blank">virtuellen Synthesizer (alte Kopie auf archive.org)</a> vor, der nicht zuletzt wegen des integrierten Oszilloskops so richtig zum "bewussten experimentieren" einl&auml;dt. Die Soundregler lassen sich auch &uuml;ber MIDI ansteuern, die Anpassung der MIDIbox an den Synthie ist dank einer MIDI-Learn Funktion spielend einfach. An der MIDIbox (1, Plus, 16Pot) sollte ein "General Purpose Layer" eingestellt werden. Am virtuellen Synthesizer mit der rechten Maustaste auf den gew&uuml;nschten Regler klicken und "MIDI-Learn" anw&auml;hlen. Nun an einem der 8 (bzw. 16) MIDIbox-Potis drehen und schon hat der Synthie die neue Zuweisung gelernt :-)</p>
   </dd>
</dl>

---

<address>
<p class="AUTOR" align="right">
Last update: 2000-12-12
</p>
</address>

Copyright © 1998-2001, Thorsten Klose. All rights reserved.

<!-- FOOTER -->
