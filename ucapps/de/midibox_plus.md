<!-- HEADER 3 Low-Cost MIDI-Knobbox -->

# MIDIbox Plus

### Entstanden in den Jahren 1998-2001

<div><img src="midibox/midibox_plus_foto.jpg" width="575"></div>

<!-- TOC -->

<a name="features"></a>
<dl>
  <dt><h2>  Features </h2></dt>
  <ul class="CLBIG" type="DISC">
    <li> 8 oder 16 Potis, 8 Taster </li>
    <li> 16 frei konfigurierbare B&auml;nke </li>
    <li> sendet CC/Note/Aftertouch/PitchBender/ProgramChange </li>
    <li> Min und Max Werte, Skalierung &uuml;ber den gesamten Poti-Bereich </li>
    <li> MIDI Learn Funktion </li>
    <li> Setups austauschbar via SysEx </li>
    <li> Men&uuml; </li>
    <li> Snapshot-Taste mit Save/Recall Funktion </li>
    <li> LC-Display, verschiedene Anzeigemodi </li>
    <li> Normal, Snap, Relative und Parallax Modus </li>
    <li> MIDI-Merger </li>
    <li> Optionales RS232-Interface </li>
  </ul>
</dl>

<a name="Hardware"></a>
<dl>
   <dt><h2>  Die Hardware </h2></dt>
   <dd>
<p class="DESC">Das Herzst&uuml;ck der MIDIbox besteht aus einem PIC16F874 (oder PIC16F877) von
<a href="https://www.microchip.com" target="_blank">Microchip</a>, der mit 20 MHz getaktet ist
und somit eine ausreichend hohe Performance zum Handling der Potentiomenter
und zum Versenden der MIDI-Messages bietet. Als AD-Umsetzer kommt der interne 8-Kanal ADC zum Einsatz. Mit Hilfe zweier externer Multiplexer kann die Box auf 16 Kan&auml;le erweitert werden. Ebenfalls angeschlossen ist ein HD 44780-kompatibles LC-Display (Industriestandard).</p>
   </dd>
</dl>

<a name="Software"></a>
<dl>
   <dt><h2>  Die Firmware </h2></dt>
   <dd>
<p class="DESC">Die Firmware wurde im Laufe der Jahre immer mehr verfeinert und mit Features angereichert. Viele Ideen stammen von MIDIbox Usern aus der ganzen Welt, die ihre Box f&uuml;r die verschiedensten Aufgaben einsetzen. Die Firmware ist als .hex File verf&uuml;gbar und kann mit Hilfe eines PIC-Programmierger&auml;tes in den PIC geladen werden. Sp&auml;tere Firmware-Updates sind dank des Flash-Speichers problemlos m&ouml;glich.
   </p></dd>
</dl>

<a name="Nachbauen"></a>
<dl>
   <dt><h2>  Nachbauen </h2></dt>
   <dd>
<p class="DESC">Der Nachbau der MIDIbox d&uuml;rfte nicht allzu schwierig sein,
sofern man mit dem L&ouml;tkolben umzugehen weiss. Die Schaltung kann schrittweise aufgebaut werden, so dass der erste Erfolg nicht lange auf sich warten l&auml;sst (siehe Testschaltung).<br>
Um die Software in den PIC zu bekommen ist leider ein Programmer-Kit notwendig. Ich verf&uuml;ge gl&uuml;cklicherweise &uuml;ber ein Picstart Plus-Kit (bei Elektor gewonnen :), das jedoch nicht gerade billig ist. Es existieren aber auch Minimal-Kits im Internet, die sich &uuml;ber die Parallele oder Serielle Schnittstelle eines PCs ansteuern lassen. <a href="howtoprog.html">Hier</a> befinden sich n&auml;here Infos zu diesem Thema.<br>
Wenn Dir der Aufwand zum Bau eines Programmers dann doch zu gross ist, bin ich auch bereit, 
kostenlos einen PIC zu brennen, sofern er mir per Post zusammen mit dem R&uuml;ckporto 
zugeschickt wird.</p>
   </dd>
</dl>

<dl>
   <dt><h2>  Fertige Leiterplatte </h2></dt>
   <dd>
<p class="DESC">Die g&uuml;nstigste (aber vielleicht auch fehleranf&auml;lligste) L&ouml;sung ist der Aufbau auf einer Lochrasterplatine. In den letzten Jahren haben aber auch verschiedene Leute Leiterplattenlayouts zum &auml;tzen einer Platine erstellt (siehe Download-Sektion).<br>
Aufgrund der vielen Anfragen habe ich mich letztendlich dazu entschlossen, eine neue Leiterplatte mit der Freeware "Eagle-Light" zu layouten, so dass man die Platine nach belieben ab&auml;ndern und von einem PCB-Hersteller anfertigen lassen kann. Genauso wie die <a href="mbhp.html">MBHP</a> Module, kann man die Leiterplatte auch direkt im Online-Shop von <a href="https://www.mikes-elektronikseite.de/midiseite.htm" target="_blank">"Mikes Elektronikseite"</a> f&uuml;r gerade mal 6 Euro bestellen! :-)
   </p></dd>
</dl>

<dl>
   <dt><h2>  PIC16F874-20 oder PIC16F877-20? </h2></dt>
   <dd>
<p class="DESC">Ich empfehle, einen PIC16F877-20 zu verwenden. Mittlerweile ist der PIC16F877-20 genauso gut verf&uuml;gbar wie der PIC16F874-20. Er kostet gerade mal einen Euro mehr, bietet dafuer jedoch doppelt soviel Speicher. Die MIDIbox Plus Firmware kommt mit beiden Chips zurecht. Nur mit einem PIC16F877-20 k&ouml;nnen 16 Snapshots gespeichert werden, in das interne EEPROM des PIC16F874-20 passen lediglich 8 Snapshots (Snapshot=gespeicherte Poti-Positionen). Und noch ein Argument, das f&uuml;r einen PIC16F877-20 spricht: er kommt auch in der MIDIbox64 zum Einsatz, und es gibt bereits eine Portierung der MIDIbox64 Firmware f&uuml;r die MIDIbox16 Hardware.</p>
   </dd>
</dl>

<a name="Ergebnisse"></a>
<dl>
   <dt><h2>  Ergebnisse </h2></dt>
   <dd>
<i>FUN FUN FUN !!!</i>
<p class="DESC">Erst mit der MIDIbox ist mir klar geworden, wie sehr mich Tastatur- 
und Mausbedienung bisher am Sound-T&uuml;fteln hinderten, und wieviel man
aus Soundkarten wie die SBLive, AWE oder XG herausholen kann, ohne irgendwelche Samples zu klauen.<br>
</p><p class="DESC">Demo-Songs, die ich mit einer AWE64, SBLive Value, Yamaha AN1x und nat&uuml;rlich der MIDIbox erstellt habe, sind unter
<a href="https://www.mp3.de/home/frequencies" target="_blank">https://www.mp3.de/home/frequencies</a>
zu finden.
   </p></dd>
</dl>

<dl>
  <dt><h2>  Download </h2></dt>
  <dd><table border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Schaltpl&auml;ne</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Datei</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Gr&ouml;sse</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Beschreibung</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_8.pdf">midibox_plus_8.pdf</a></td>
      <td class="TABCOLOR2">15k</td>
      <td class="TABCOLOR2">Schaltplan der 8 Poti Version</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_test_8.pdf">midibox_plus_test_8.pdf</a></td>
      <td class="TABCOLOR2">8k</td>
      <td class="TABCOLOR2">Testschaltung der 8 Poti Version</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_16.pdf">midibox_plus_16.pdf</a></td>
      <td class="TABCOLOR217k"></td>
      <td class="TABCOLOR2">Schaltplan der 16 Poti Version</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_test_16.pdf">midibox_plus_test_16.pdf</a></td>
      <td class="TABCOLOR2">8k</td>
      <td class="TABCOLOR2">Testschaltung der 16 Poti Version</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_orderlist.txt">midibox_plus_orderlist.txt</a></td>
      <td class="TABCOLOR2">2k</td>
      <td class="TABCOLOR2">Bauteilliste</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_to_com.html">MIDIbox-to-COM</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Optional MIDIbox-to-COM Interface</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>PCBs</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_pcb_dave_v2.zip">midibox_plus_pcb_dave_v2.zip</a></td>
      <td class="TABCOLOR2">45k</td>
      <td class="TABCOLOR2">PCB Layout von <a href="mailto:g0gmk@btinternet.com">Dave Wheeler</a>.<br>Es basiert auf dem alten Design - wer bereits dieses Board aufgebaut hat und die neueste Firmware benutzen moechte, muss ein zus&auml;tzliches Kabel zwischen Pin #23 des PIC Prozessors und dem R/W Eingang des LCD l&ouml;ten (hier der <a href="midibox/midibox_plus_16_old.pdf">alte Schaltplan</a> mit der &Auml;nderung). Achtung: einige Bauteile unterscheiden sich vom aktuellen Hardware-Stand!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_pcb_shum.zip">midibox_plus_pcb_shum.zip</a></td>
      <td class="TABCOLOR2">75k</td>
      <td class="TABCOLOR2">PCB Layout von <a href="mailto:shshum65@hotmail.com">Shum Siew Hung</a>.<br>Es basiert ebenfalls auf dem alten Design - weitere Anmerkungen siehe oben!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_pcb_martin3.zip">midibox_plus_pcb_martin3.zip</a></td>
      <td class="TABCOLOR2">203k</td>
      <td class="TABCOLOR2">PCB Layout von <a href="mailto:ptiger@gmx.de">Martin Voelkel</a><br>Es basiert ebenfalls auf dem alten Design - weitere Anmerkungen siehe oben!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/mplus_pcb_v1.brd">mplus_pcb_v1.brd</a></td>
      <td class="TABCOLOR2">51k</td>
      <td class="TABCOLOR2">Dies ist das neue, gegen&uuml;ber dem finalen Schaltplan konsistente Board. Die .brd Datei kann mit <a href="https://www.cadsoft.de/cgi-bin/download.pl?page=/home/cadsoft/html_public/download.htm.de&dir=pub/program/4.0" target="_blank">Eagle Light</a> angesehen, modifiziert und konvertiert werden.</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Firmwares</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_v1910.zip">midibox_plus_v1910.zip</a></td>
      <td class="TABCOLOR2">50k</td>
      <td class="TABCOLOR2">Enth&auml;lt 4 Firmware Varianten f&uuml;r 8/16 Pots. Zur "bb" (BankButton) Variante: unterst&uuml;tzt zwei Bank Taster an RB2 und RB3 statt der vier Schalter. An RB0 und RB1 koennen zwei zus&auml;tzliche Taster zum Triggern von Double Note Events angeschlossen werden. Diese Doppel-Events sind hilfreich zum Steuern von Sequenzern wie Cubase, Logic, Cakewalk via MIDI Remote.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_plus_changelog.html">ChangeLog</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">ChangeLog of MIDIbox Plus Firmware</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>.syx File Generator</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/mk_syx.zip">mk_syx.zip</a></td>
      <td class="TABCOLOR2">11k</td>
      <td class="TABCOLOR2">Erstellt SysEx Dumps f&uuml;r die MIDIbox Plus: midibox16.ini -> midibox16.syx</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_plus_sysex_implementation.txt">sysex_implementation.txt</a></td>
      <td class="TABCOLOR2">2k</td>
      <td class="TABCOLOR2">SysEx Formatbeschreibung</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Editor &amp; Download Manager</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://serge.midibox.org" target="_blank">serge.midibox.org</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">MIDIbox Editor and Download Manager by <a href="mailto:serge@programmeert.com">Serge</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/vmbpluspresets.ini">vmbpluspresets.ini</a></td>
      <td class="TABCOLOR2">2k</td>
      <td class="TABCOLOR2">Preset file with for MPlus editor. Has to be copied into the same directory like the program.</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Misc.</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://forum.midibox.org">MIDIbox Forum</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Support at the MIDIbox Forum (English)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_tutorial_de.html">MIDIbox Tutorial</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Beschreibung zur MIDIbox Plus</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/users/heico/midibox_plus_hardware_tutorial.zip">midibox_plus_hardware_tutorial.zip</a></td>
      <td class="TABCOLOR2">6.8MB!</td>
      <td class="TABCOLOR2">Dieses sehr professionelle Tutorial wurde von <a href="mailto:contact@heicoart.de">Heico</a> erstellt. Es ist mit zahlreichen Bildern und Videos illustriert und eignet sich besonders f&uuml;r Anf&auml;nger, die vorher noch nie mit Elektronikbauteilen gebastelt haben.<br>Es basiert auf dem alten Design - wer bereits dieses Board aufgebaut hat und die neueste Firmware benutzen moechte, muss ein zus&auml;tzliches Kabel zwischen Pin #23 des PIC Prozessors und dem R/W Eingang des LCD l&ouml;ten (hier der <a href="midibox/midibox_plus_16_old.pdf">alte Schaltplan</a> mit der &Auml;nderung). Achtung: einige Bauteile unterscheiden sich vom aktuellen Hardware-Stand!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_ext.html">MIDIbox Ext</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Erweiterungsschaltungen f&uuml;r die MIDIbox</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://wiki.midibox.org" target="_blank">MIDIbox Wiki</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">A lot of additional informations on MIDIbox</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midi_thru.gif">midi_thru.gif</a></td>
      <td class="TABCOLOR2">50k</td>
      <td class="TABCOLOR2">Optionaler MIDI Thru Port</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/users/tor_arne/midibox_cubase_setup.xml.zip" target="_blank">midibox_cubase_setup.xml.zip</a></td>
      <td class="TABCOLOR2">3k</td>
      <td class="TABCOLOR2">Cubase Remote Control Setup for MIDIbox64 by <a href="mailto:torarne@utepils.com">Tor Arne</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_logic_environment.zip" target="_blank">midibox_logic_environment.zip</a></td>
      <td class="TABCOLOR2">18k</td>
      <td class="TABCOLOR2">Sample Logic Audio environment for V4 and higher.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mailto:tk@midibox.org">Source Request</a></td>
      <td class="TABCOLOR2">EMAIL</td>
      <td class="TABCOLOR2">Source Code auf Anfrage erh&auml;ltlich</td>
    </tr>
  </table></dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
<p class="DESC">Hier ein paar kurze Hinweise zum neuen <a href="midibox/mplus_pcb_v1.brd">mplus_pcb_v1.brd</a> (<a href="midibox/mplus_pcb_v1.gif">mplus_pcb_v1.gif</a>) board zum selber-&auml;tzen oder selber-bestellen auf <a href="https://www.mikes-elektronikseite.de/midiseite.htm" target="_blank">"Mikes Elektronikseite"</a>. Die Bauteile gibt es bei <a href="https://www.reichelt.de" target="_blank">Reichelt</a>, hier die <a href="midibox/midibox_plus_orderlist.txt">St&uuml;ckliste</a>.</p>
  <dd><table cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="midibox/mplus_pcb_1.jpg" width="280" height="225" border="0" alt="Start with soldering the 7 bridges and 2 isolated cables which save you from creating a 2-layer board."></td>
      <td class="TABCOLOR2">Start with soldering the 7 bridges and 2 isolated cables which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away! :-)<br>The exact location of the bridges can be seen <a href="midibox/mplus_pcb_v1.gif">here</a> in form of red tracks.</td>
    </tr>
    <tr>
      <td><img src="midibox/mplus_pcb_2.jpg" width="280" height="150" border="0" alt="The 20 MHz crystal has to be soldered at the bottom side."></td>
      <td class="TABCOLOR2">The 20 MHz crystal has to be soldered at the bottom side. Take care that the metal case doesn't get in touch with tracks; isolation can be ensured by using an adhesive tape (sticky tape, "tesa film") underneath the crystal.</td>
    </tr>
    <tr>
      <td><img src="midibox/mplus_pcb_3.jpg" width="280" height="167" border="0" alt=""></td>
      <td class="TABCOLOR2"></td>
    </tr>
    <tr>
      <td><img src="midibox/mplus_pcb_4.jpg" width="280" height="249" border="0" alt="Solder the parts except for the ICs."></td>
      <td class="TABCOLOR2">Solder the parts except for the ICs. Take care for the polarity of the diodes and caps (see <a href="midibox/mplus_pcb_v1.gif">PCB layout</a> again)!<br></td>
    </tr>
    <tr>
      <td><img src="midibox/mplus_pcb_5.jpg" width="280" height="193" border="0" alt="Apply power to the module after all parts except the ICs are mounted."></td>
      <td class="TABCOLOR2">Apply power to the module after all parts except the ICs are mounted. Check the voltage levels between the most important pins with a multimeter (analog or digital doesn't matter) before plugging the ICs into the sockets:<br>
IC1:MCLR(1) - IC1:Vss(12) = 5V<br>
IC1:Vdd(11) - IC1:Vss(12) = 5V<br>
IC1:Vdd(32) - IC1:Vss(31) = 5V
    </td></tr>
    <tr>
      <td><img src="midibox/mplus_pcb_6.jpg" width="280" height="173" border="0" alt="If it hasn't been done before: now you should program the firmware into the PIC."></td>
      <td class="TABCOLOR2">If it hasn't been done before: now you should program the firmware into the PIC. Here a picture of the <a href="mbhp_burner.html">PIC</a> programmer in action.</td>
    </tr>
    <tr>
      <td><img src="midibox/mplus_pcb_7.jpg" width="280" height="234" border="0" alt="A picture of a finished board - now it's time to connect the LEDs, buttons, pots, display, ..."></td>
      <td class="TABCOLOR2">A picture of a finished board - now it's time to connect the LEDs, buttons, pots, display, ... (<b>disconnect the power supply when you change anything on the circuit!<b>)</b></b></td>
    </tr>
    <tr>
      <td><img src="midibox/mplus_pcb_8.jpg" width="280" height="212" border="0" alt="This picture shows how the (optional) LCD display has to be connected with a ribbon cable."></td>
      <td class="TABCOLOR2">This picture shows how the (optional) LCD display has to be connected with a ribbon cable. With a "Displaytech 16*2 LCD" it's just a 1:1 connection, for other displays the order of pins may differ (refer to the appr. datasheet!).</td>
    </tr>
    <tr>
      <td><img src="midibox/mplus_pcb_9.jpg" width="280" height="172" border="0" alt="All components mounted - follow this link for the Tutorial"></td>
      <td class="TABCOLOR2">All components mounted - <a href="midibox_tutorial_de.html">follow this link</a> for the Tutorial</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<div><img src="midibox/midibox_keyboard.jpg" width="575" alt="Reduced MIDIbox Hardware built into a MIDI Keyboard from the Fleamarket (total cost for Keyboard & MIDIbox: about 40 EUR)"></div>

<!-- FOOTER -->
