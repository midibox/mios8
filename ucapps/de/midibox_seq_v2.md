<!-- HEADER 3 MIDIbox SEQ -->

# MIDIbox SEQ V2

# 16-Spur Live Step- und Morph-Sequenzer + fortgeschrittener Arpeggiator

### Erstellt 2003-2004

<div><a href="midibox_seq/mbseq_panel_proto_final.gif"><img src="midibox_seq/mbseq_final1.jpg" width="574" height="285"></a></div>

**ACHTUNG:** Dieses Design ist veraltet! Im Jahre 2006 habe ich MIDIbox SEQ V3 entwickelt, welche die alte Version ersetzt. Siehe [diese Seite](midibox_seq.html) f&uuml;r weitere Details.

<!-- TOC -->

<a name="features"></a>
<dl>
  <dt><h2>  Feature-Liste V2 (alte Version!):</h2></dt>
  <ul class="CL" type="DISC">
    <li> Optimiert für Live-Betrieb und -Programmierung</li>
    <li> Jeder Parameter kann in Echtzeit verändert werden, ohne das Sequenzertiming zu beeinflussen</li>
    <li> Ein Sequenzer-Pattern besteht aus 4 unabhängigen Tracks</li>
    <li> Vier Pattern können gleichzeitig wiedergegeben werden -> entspricht 16 Tracks</li>
    <li> Jeder Track besteht aus 3 Layern, die <ul class="CL">
       <li> Notennummern, Velocity, Gate-Länge (von Noten-Events, Aftertouch, etc..) zugewiesen werden können. </li>       <li> CC-Nummer, CC-Wert, Gate-Länge (für Controller) </li>
       <li> Pitch Bend, Gate-Länge</li>
       <li> CV-Ausgänge</li>
    </ul>
    </li>
    <li> im Drum-Modus kann ein Track drei Schlagzeugspuren wiedergeben, das bedeutet: insgesamt bis zu 48 Drum-Spuren</li>
    <li> Wählbare Modi für jeden Track: Normal/Transpose/Transpose+Hold/Arpeggiator/Arp.+Hold/Drums/Controller</li>
    <li> Wählbare Abspielrichtungen für jeden Track: Forward/Backward/PingPong/Random</li>
    <li> Variable MIDI-Clock-Synchronisation für jeden Track: BPM/1, BPM/2, BPM/4, BPM/8, BPM/16, BPM/32, BPM/64 </li>
    <li> Variable Länge für jeden Track: 1-16 Steps</li>
    <li> Step-Ereignisse können mehrfach mit Delay-Werten von 1-31 (bis zu 4 Mal pro Step) getriggert werden, um Drumrolls, Ratterbeats, Flams usw. zu realisieren.</li>
    <li> Zwei Groove-Styles (Shuffle und Inverse Shuffle) vorhanden, vorbereitet für 16 Styles</li>
    <li> Zwei Morphing-Modi (Smooth und Threshold)</li>
    <li> "Enhanced Humanizer"-Funktion (zufallsgesteuerte Veränderungen von Notenwerten/Velocity/Gate-Länge)</li>
    <li> Manuelles Triggern von Steps</li>
    <li> Einfache "Step Recording"-Funktion</li>
    <li> komfortables Verschieben von Steps</li>
    <li> Stummschalten(Mute) von Tracks und einzelnen Steps</li>
    <li> Parameter können (mit einer einfachen Drehreglerbewegung) für einzelne oder mehrere Tracks und Steps gleichzeitig geändert werden</li>
    <li> Accent-/Slide-/CC-Sequenzen</li>
    <li> 8 optionale CV-Ausgänge zur Ansteuerung von Analoggeräten</li>
    <li> 128 Pattern können in jedem BankStick abgespeichert werden</li>
    <li> Zusätzlicher BankStick für bis zu 16 Songs mit 16 Parts, die aus jeweils 8 Patternsaetze bestehen</li>
    <li> Pattern können im Song-Modus geloopt und verkettet werden</li>
    <li> Zwischen den 16 Song Parts kann verzögerungsfrei umgeschaltet werden, so dass ein Song in Fills/Breaks/Refrain, etc... unterteilt werden kann. </li>
    <li> <a href="midibox_seq/mbseq_remote_functions.pdf">MIDI Remote</a>-Funktionen</li>
    <li> 48-255 BPM (MIDI-Clock Master)</li>
    <li> Synchronisation zu anderen MIDI-Geräten (MIDI-Clock Slave)</li>
    <li> Betrieb mit vierfacher MIDI-Clock-Auflösung (96 ppqn)</li>
    <li> Mehrere <a href="midibox_seq_v3_options.html">Hardware-Optionen</a> (vom "Vintage Design" mit 64 Potis bis zum ergonomischen Design mit zwei 2x40 LCDs und 17 Endlosdrehreglern)</li>
  </ul>
</dl>

<dl><dt><h2>  Sequenzer-Demos </h2></dt>
   <dl> <p class="INFO">Beispiele für alle, die mehr über die Vorteile eines Hardware-Stepsequenzers wissen möchten. Zu beachten ist, dass die Stücke grösstenteils live an einem Abend ohne besonderes Augenmerk auf Klangqualität eingespielt wurden. Ihr seht: Man kommt schnell zu Ergebnissen, die auch noch interessant klingen... :)</p>
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr>
    <td> <a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_v2_demo1.mp3">MP3</a> <i>(693k)</i> </td>
    <td> <span class="NORM">Sehr experimentell (das Original ist etwa 3 Stunden lang, aber ich habe vergessen, es mitzuschneiden ;-), viele Fx wurden benutzt, einige wurden vom Sequenzer via CC gesteuert. Alle Pattern wurden mit dem MIDIbox SEQ gemacht und mit Logic aufgenommen, als sie fertig waren (bedeutet: Der MIDIbox SEQ hat nicht den ganzen Beispielsong wiedergegeben, weil der Song-Modus zu diesem Zeitpunkt noch nicht implementiert war)</span></td>
  </tr>                                                             
  <tr>
    <td> <a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_v2_demo2.mp3">MP3</a> <i>(828k)</i> </td>
    <td> <span class="NORM">Nicht mehr, als ein Arpeggiator-Test - editiert in 5 Minuten. Ich habe ein paar Zufallsakkorde gespielt und die besten genommen... ;-)</span></td>
  </tr>                                                             
  <tr>
    <td> <a href="http://www.ucapps.de/mp3/midibox_seq/mbseq_v2_demo3.mp3">MP3</a> <i>(300k)</i> </td>
    <td> <span class="NORM">Dieses Beispiel demonstriert den "Shuffle"-Groove Style, bei dem jeder zweite Step bis zu 15 Microticks (@96 ppqn) verschoben werden kann - das Shuffle-Feeling kann während der Sequenzerwiedergabe kontinuierlich verändert werden ohne das Timing zu beeinflussen!</span></td>
  </tr>                                                             
  <tr>
    <td> <a href="http://www.ucapps.de/mp3/midibox_fm/mbfm_demo1.mp3">MP3</a> <i>(1.7 MB)</i> </td>
    <td> <span class="NORM">Eine gemorphte Arpeggiator-Textur, die aus zwei 4-spurigen Pattern besteht. Einige Dreifinger-Akkorde wurden mit dem Keyboard eingespielt und das Modulationsrad "morpht" zwischen den beiden Pattern, während der Sequenzer läuft. Die entstandenen Variationen sind so interessant und ausdrucksstark, das keine weitere Bearbeitung mehr nötig ist.</span></td>
  </tr>                                                             
  <tr>
    <td><a href="midibox_seq_tutorial1.html">DOC</a> </td>
    <td> <span class="NORM">Eine Tutorial-Sequenz, die die Möglichkeiten des Arpeggiators demonstiert, findet ihr <a href="midibox_seq_tutorial1.html">hier.</a></span></td>
  </tr>                                                             
  <tr>
    <td><a href="midibox_seq_tutorial2.html">DOC</a> </td>
    <td> <span class="NORM">Ein Einführungs-Tutorial für die beiden Morphing-Modi findet ihr <a href="midibox_seq_tutorial2.html">hier.</a></span></td>
  </tr>                                                             
  <tr>
    <td><a href="midibox_seq_tutorial3.html">DOC</a> </td>
    <td> <span class="NORM">Ein Tutorial für den Drum-Modus und "Mehrfach-Events pro Step"-Funktion findet ihr <a href="midibox_seq_tutorial3.html">hier.</a></span></td>
  </tr>                                                             
  <tr>
    <td><a href="midibox_seq_tutorial4.html">DOC</a> </td>
    <td> <span class="NORM">Ein Tutorial für Multi-Arp Events findet ihr <a href="midibox_seq_tutorial4.html">hier.</a></span></td>
  </tr>                                                             
  </table></dl>
</dl>

<dl>
   <dt><h2>  Hardware-Kosten </h2></dt>
   <dd>
   <p class="INFO">Der MIDIbox SEQ kann schrittweise von der Minimalkonfiguration bis zur kompletten Kontrolloberfläche ausgebaut werden.<br>
   Bitte beachtet auch die <a href="midibox_seq_v3_options.html">Diskussion bezüglich der unterschiedlichen Hardware-Optionen</a> bevor ihr die Bauteile aussucht!</p>
   <p class="INFO">Hier eine Liste für die komplette "MIDIbox SEQ V2"-Option - durch die Auswahl billigerer Knöpfe, eines billigeren Gehäuses/Bedienpanels oder über organisierte Sammelbestellungen im <a href="https://forum.midibox.org" target="_blank">MIDIbox Forum</a> kann man hier Kosten einsparen!</p>
   <p class="INFO">Vorgefertigte Platinen könnt ihr bei <a href="https://www.mikes-elektronikseite.de/midiseite.htm" target="_blank">www.mikes-elektronikseite.de</a> oder <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">https://modularaddict.com/shop-by-brand/midibox-ucapps-de</a> bekommen. SmashTV verkauft ausserdem komplette Bausätze der CORE/DINX4- und DOUTX4-Module!!!</p>
   <p class="INFO">Preise und Bestellnummern beziehen sich auf <a href="https://www.reichelt.de" target="_blank">Reichelt</a>, wenn nicht anders angegeben. Eine Liste alternativer Elektronikshops findet ihr auf der Bezugsquellen-Seite.</p>
   <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Part</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Beschreibung</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Preis</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_core.html">1 MBHP_CORE</a><br>Modul</td>
      <td class="TABCOLOR2">Das "Hirn" des MIDIbox SEQ</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_orderlist.txt">Bauteile: ca. 20 EUR</a><br>
                          PCB: ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_din.html">3 DINX4</a><br>Modul</td>
      <td class="TABCOLOR2">Digitale Eingänge für Knöpfe und Encoder</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx4_orderlist.txt">Bauteile: ca. 15 EUR</a><br>
                          PCBs: ca. 15 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_dout.html">1 DOUTX4</a><br>Modul</td>
      <td class="TABCOLOR2">Digitale Ausgänge für 32 LEDs</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx4_orderlist.txt">Bauteile: ca. 3 EUR</a><br>
                          PCB: ca. 5 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">LCDs</td>
      <td class="TABCOLOR2"><b>billig</b>: ein 1x16 Displaytech "LCD 162C LED"<br>
                          <b>deluxe</b>: zwei 2x40 Displaytech "LCD 402A LED"</td>
      <td class="TABCOLOR2">ca. 11 / 49 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">BankSticks</td>
      <td class="TABCOLOR2">2 x 24C256, Bestellnr. #ST 24C256 BN6 von <a href="https://www.reichelt.de" target="_blank">Reichelt</a><br>
                          oder 1 x 24LC512 I/P, Part #579-24LC512-I/P von <a href="https://www.mouser.com" target="_blank">Mouser</a></td>
      <td class="TABCOLOR2">ca. 4 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">44 Taster</td>
      <td class="TABCOLOR2">z.B. "DT 6 <i>Farbe</i>" (<i>Farbe</i> = BL, GN, GR, RT, SW)</td>
      <td class="TABCOLOR2">ca. 19 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">32 LEDs</td>
      <td class="TABCOLOR2">z.B. "LED 3mm St <i>Farbe</i>"</td>
      <td class="TABCOLOR2">ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">17 Encoder (Drehgeber)</td>
      <td class="TABCOLOR2">z.B. M-SW-ROT von <a href="https://www.voti.nl/winkel/producten.html#M-SW-ROT" target="_blank">Voti</a> oder der Bourns-Encoder von <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV's Shop</a> </td>
      <td class="TABCOLOR2">ca. 20 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">16 Knöpfe/Kappen<br>1 Datenrad (Jog-Dial)</td>
      <td class="TABCOLOR2">12 x "DK13-164 black-soft", 4 x "DK13-164 gray-soft", 1 x "DK38-144" von <a href="https://www.albs.de" target="_blank">Albs</a></td>
      <td class="TABCOLOR2">ca. 12 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">3 Lochrasterplatinen</td>
      <td class="TABCOLOR2">für den Einbau der Tasten/Encoders/LEDs: "H25PR200"</td>
      <td class="TABCOLOR2">ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">Netzteil</td>
      <td class="TABCOLOR2">Steckernetzteil (Stromversorgung) 9V / 500 mA "MW 17-GS/6"</td>
      <td class="TABCOLOR2">ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">Gehäuse</td>
      <td class="TABCOLOR2">19" 3HE Rackgehäuse #460 019 von <a href="https://www.pollin.de" target="_blank">Pollin</a></td>
      <td class="TABCOLOR2">ca. 33 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">Frontplatte</td>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_v2.fpd">mbseq_v2.fpd</a> von <a href="http://www.schaeffer-apparatebau.de" target="_blank">Schaeffer Apparatebau</a></td>
      <td class="TABCOLOR2">ca. 100 EUR</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Download </h2></dt>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Schaltpläne &amp; PCBs</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Datei</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Grösse</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Beschreibung</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp.html">MBHP</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">siehe MIDIbox Hardware-Plattform</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_din_v2.pdf">mbseq_din_v2.pdf</a></td>
      <td class="TABCOLOR2">26k</td>
      <td class="TABCOLOR2">Standard-DIN-Pinzuweisung für die "setup_mbseq_v2"-Option</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_dout_v2.pdf">mbseq_dout_v2.pdf</a></td>
      <td class="TABCOLOR2">11k</td>
      <td class="TABCOLOR2">Standard-DOUT-Pinzuweisung für die "setup_mbseq_v2"-Option</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_din_vintage.pdf">mbseq_din_vintage.pdf</a></td>
      <td class="TABCOLOR2">26k</td>
      <td class="TABCOLOR2">Standard-DIN-Pinzuweisung für die "setup_mbseq_vintage"-Option</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_dout_v2.pdf">mbseq_dout_vintage.pdf</a></td>
      <td class="TABCOLOR2">11k</td>
      <td class="TABCOLOR2">Standard-DOUT-Pinzuweisung für die "setup_mbseq_vintage"-Option</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/midibox_seq_photos/">Bilder</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Einige Bilder vom Innenleben eines MIDIbox SEQ</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_v2.fpd">mbseq_v2.fpd</a></td>
      <td class="TABCOLOR2">3k</td>
      <td class="TABCOLOR2">Frontplattenlayout für den Frontplattendesigner von <a href="http://www.schaeffer-apparatebau.de" target="_blank">Schaeffer Apparatebau</a></td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Firmware</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mios_download.html">MIOS Download</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">MIOS basierende firmware f&uuml;r PIC18F mit Quellcode</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Dokumentation</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq_v3_options.html">Optionen</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Beschreibung der verschiedenen Hardwareoptionen</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq_manual.html">Handbuch</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Benutzerhandbuch</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq_tutorial1.html">Tutorial #1</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Tutorial #1</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq_tutorial2.html">Tutorial #2</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Tutorial #2</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq_tutorial3.html">Tutorial #3</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Tutorial #3</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq_tutorial4.html">Tutorial #4</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Tutorial #4</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_remote_functions.txt">mbseq_remote_functions.txt</a></td>
      <td class="TABCOLOR2">2k</td>
      <td class="TABCOLOR2">MIDI Remote-Funktionen des MIDIbox SEQ</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_remote_functions.pdf">mbseq_remote_functions.pdf</a></td>
      <td class="TABCOLOR2">2k</td>
      <td class="TABCOLOR2">Grafischer Überblick über die MIDI Remote-Funktionen des MIDIbox SEQ</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_cc_implementation.txt">mbseq_cc_implementation.txt</a></td>
      <td class="TABCOLOR2">12k</td>
      <td class="TABCOLOR2">CC-Implementation des MIDIbox SEQ</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_sysex_implementation.txt">mbseq_sysex_implementation.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2">SysEx-Implementation des MIDIbox SEQ</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Verschiedenes</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://forum.midibox.org">MIDIbox Forum</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Support im MIDIbox Forum</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://wiki.midibox.org" target="_blank">MIDIbox Wiki</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Jede Menge Zusatzinformationen zu MIDIbox und MIOS.</td>
    </tr>
  </table></dd>
</dl>

<a name="features"></a>
<dl>
  <dt><h2>  Zukünftige Features</h2></dt>
  <p class="DESC">Die neue V3 Firmware ist bereits in Arbeit: <a href="midibox_seq_v3.html">MIDIbox SEQ V3 Wishlist</a>.
</p></dl>

<a name="alternative_apps"></a>
<dl>
  <dt><h2>  Alternative Anwendungen</h2></dt>
  <ul class="CL" type="DISC">
     <li>Die <a href="midibox64.html">MIDIbox64</a> Anwendung läuft auch auf dem MIDIbox SEQ Vintage.</li>
     <li>Die <a href="midibox16e.html">MIDIbox64E</a> Anwendung läuft auch auf dem MIDIbox SEQ V2.0.</li>
     <li>Eine spezielle Anpassung für <a href="midibox_lc.html">MIDIbox LC</a> (Logic/Mackie Control-Emulation) ist geplant.</li>
  </ul>
</dl>

# MIDIbox SEQ V2

# Hardware-Optionen

Diese Seite stellt unterschiedliche Auswahlmöglichkeiten beim Aufbau der [MIDIbox SEQ](midibox_seq.html)-Hardware vor. Alle zugehörigen Einstellungen können in der Datei main.asm, bzw. in der vorkonfigurierten Datei setup\_\*.asm vorgenommen werden. Sobald eine Einstellung geändert wurde, muss der Code, wie im [MPASM](howto_tools_mpasm.html)-Tutorial beschrieben, neu assembliert und zur MIDIbox hochgeladen werden.
<dl>
  <dt><h2>  Potis oder Encoder? </h2></dt>
  <dd>
   <p class="DESC">Der MIDIbox SEQ erlaubt das Ändern von Step-Werten mit Drehgebern (Endlos-Drehknöpfe/Rotary Encoder) oder Potis.</p>
   <p class="DESC">Weil Potisteuerung den Klang von "Vintage", "Old Style" und "Analogsequenzer" hat, und möglicherweise suggeriert, dass Potis die beste Lösung für perfekte Sequenzen wären, möchte ich euch davor warnen, dass dies nur ein populärer Irrtum ist und nichts weiter! Tatsächlich sind Potis nur für Sequenzer geeignet, die analoge Geräte direkt ansteuern, aber für einen MIDI-Sequenzer wünscht man sich definitiv Features wie "Total Recall" und "Sprungfreies Umschalten" zwischen Tracks, Layern und Pattern.</p>
   <p class="DESC">Deshalb sollte man auf jeden Fall <b>Encodern</b> (Drehgebern) beim Bau des MIDIbox SEQ den Vorzug geben!</p>
   <p class="DESC">Es gibt zwei Gründe, warum der MIDIbox SEQ Potis unterstützt: 1) Potis wurden bei der ersten PIC16F-basierten Implementation (MIDIbox SEQ V1) benutzt - User, die diesen Sequenzer bereits gebaut haben, können durch einen Austausch des PIC und des Quarzes auf V2 "upgraden", um auch in den Genuss aller neuen Features zu kommen. 2) User, die die MIDIbox64-Hardware gebaut haben, können die MIDIbox SEQ-Firmware hochladen, um eine Menge zusätzlichen Spass zu bekommen :-)</p>
  </dd>
</dl>

<dl>
  <dt><h2>  setup_*.asm </h2></dt>
  <dd>
   <p class="DESC">Zwei vorkonfigurierte Setups sind im MIDIbox SEQ-Paket bereits enthalten: setup_mbseq_vintage.asm (Konfiguration mit Potis, im Weiteren MIDIbox SEQ Vintage genannt) und setup_mbseq_v2.asm (Konfiguration mit Encodern, im Weiteren MIDIbox SEQ V2 genannt). Ihr könnt ein vorhandenes Setup in eine neue .asm-Datei kopieren und, wenn benötigt, euren Erfordernissen anpassen. Behaltet im Hinterkopf, dass das Ändern des .asm-Dateinamen auch eine Anpassung des Skripts convert.bat erforderlich macht, welches die .hex-Binärdatei in eine .syx-Datei konvertiert.<br>
   <i>Das dritte Setup "main.asm" entspricht setup_mbseq_v2.asm, jedoch mit anderen Encodertypen - diese Datei ist auf meine eigene Hardware abgestimmt.</i></p>
  </dd>
</dl>

<dl>
  <dt><h2>  Wie viele Taster? </h2></dt>
  <dd>
   <p class="DESC">Um das beste ergonomische Handling zu garantieren, ist es höchst ratsam, zumindest die Taster zu installieren, die im Original-V2-Design benutzt werden, wenn ihr einen neuen MIDIbox SEQ baut. Das heisst, ihr wollt mindestens 44 Taster!</p>
   <p class="DESC">Aber das heisst keinesfalls, dass ihr den MIDIbox SEQ nicht auch ohne diese Knöpfe benutzen könnt. Die <a href="midibox_seq/mbseq_remote_functions.pdf">MIDI Remote</a>-Funktion ermöglicht euch das Ansteuern der übrigen Funktionen mit einem MIDI-Keyboard. Natürlich ist das Handling nicht so perfekt, wie mit dedizierten Tastern (insbesondere, weil auf einem Masterkeyboard die LED's fehlen), aber es funktioniert!</p>
   <p class="DESC">Es ist auch nicht nötig, dass die Taster den selben DIN-Eingangspins, wie in den Setup-Dateien vordefiniert, zugeordnet sind. Ihr könnt die Zuordnung für eure (vorhandene) Hardware anpassen. Wenn ihr jedoch kompatibel bleiben wollt, benutzt exakt die gleiche Zuordnung wie ich.</p>
   <p class="DESC"><a href="midibox_seq/mbseq_din_vintage.pdf">DIN-Pinkonfiguration für setup_mbseq_vintage</a>,<br>
                 <a href="midibox_seq/mbseq_din_v2.pdf">DIN-Pinkonfiguration für setup_mbseq_v2</a></p>
  </dd>
</dl>

<dl>
  <dt><h2>  Wie viele LEDs? </h2></dt>
  <dd>
   <p class="DESC">Einige Tastenfunktionen benötigen eine LED für Rückmeldungen, die nicht über das LCD sichtbar sind. Z.B. werden die ausgewählten Tracks und Layer normalerweise nicht im LCD angezeigt, ebensowenig Solo/Fast/All und insbesondere die wiedergegebenen (nicht gemuteten) Steps.</p>
   <p class="DESC">Das bedeutet, dass man mindestens 30 LEDs haben möchte. Eine zusätzliche LED kann man als Beat-Indikator verwenden. Zwei weitere, um MIDI Rx/Tx-Aktivitäten anzuzeigen. (In meinem eigenen Design benutze ich diese beiden LEDs nicht.)</p>
   <p class="DESC">Per Voreinstellung zeigen die 16 "Mehrzweck"-LEDs (die zu den 16 "Mehrzeck"-Tastern gehören) den Mute-Status des aktuell ausgewählten Tracks an. Während der Sequenzer läuft, wird ausserdem die aktuelle Sequenzerposition durch Invertierung  der entsprechenden Step-LED angezeigt. MIDIbox SEQ unterstützt auch 64 LEDs für alle 4*16 Steps eines Pattern (der aus 4 Tracks besteht) für diejenigen, die das für nützlich halten. Für diese Option werden nur 4 zusätzliche DOUT-Pins benötigt, um die 
Kathoden der LED-Reihen zu steuern. (Die LED-Reihen werden, wie bei den LED-Ringen der MIDIbox64E zeitmultiplext.)</p>
   <p class="DESC"><a href="midibox_seq/mbseq_dout_vintage.pdf">DOUT-Pinkonfiguration des setup_mbseq_vintage</a>,<br>
                 <a href="midibox_seq/mbseq_dout_vintage_ledmatrix.pdf">"Vintage Design" mit 4x16 LED-Matrix</a>,<br>
                 <a href="midibox_seq/mbseq_dout_v2.pdf">DOUT-Pinkonfiguration des setup_mbseq_v2</a>,<br>
                 <a href="midibox_seq/mbseq_dout_v2_ledmatrix.pdf">V2-Design mit 4x16 LED-Matrix</a></p>
   <p class="DESC">Achtung: die LED-Matrix muss im benutzten .asm-Setup aktiviert werden!</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Welche Anzeigengrösse? </h2></dt>
  <dd>
   <p class="DESC">MIDIbox SEQ V1 unterstützte nur eine 2x16-Anzeige, aber es hat sich herausgestellt, dass dies nicht genügt, wenn man den Überblick über zumindest 4 Beats behalten möchte. Deshalb unterstützt MIDIbox SEQ V2 bis zu 2x80 Zeichen (zwei 2x40-Displays).</p>
   <p class="DESC">Weil sich insbesondere die verwendeten LCDs einiger fertiger MIDIboxen sehr unterschiedlich sind, unterstützt MIDIbox SEQ folgende Grössen:
  </p><ul class="CL">
    <li> <b>Zwei 2x40 LCD</b> <a href="midibox_seq/mbseq_lcd_two_2x40.gif"><img src="midibox_seq/mbseq_lcd_two_2x40.gif" alt="two 2x40 option" width="482" height="19"></a><br>
         Alle 16 Steps sind auf der Anzeige sichtbar.</li>
    <li> <b>2x40 LCD</b> <img src="midibox_seq/mbseq_lcd_2x40.gif" alt="2x40 option" width="482" height="38"><br>
         Nur 8 Steps sind auf der Anzeige sichtbar (sichtbare Beats werden durch den letzten geänderten Wert bestimmt).</li>
    <li> <b>2x20 LCD</b> <img src="midibox_seq/mbseq_lcd_2x20.gif" alt="2x20 option" width="242" height="38"><br>
         Nur 4 Steps auf der Anzeige sichtbar (sichtbare Beats werden durch den letzten geänderten Wert bestimmt).</li>
    <li> <b>2x16 LCD</b> <img src="midibox_seq/mbseq_lcd_2x16.gif" alt="2x16 option" width="194" height="38"><br>
         Nur 4 Steps sind auf der Anzeige sichtbar (komprimiert ohne Leerzeichen, sichtbare Beats werden durch den letzten geänderten Wert bestimmt).</li>
  </ul>
  <p class="DESC">Menüseiten sind immer noch für 2x16 Zeichen ausgelegt, um die Anwendungsentwicklung zu vereinfachen. <i>Für zukünftige Releases sind ausführlichere Ansichten für grössere Anzeigen geplant.</i>
  </p><ul class="CL">
    <li> <b>Zwei 2x40 LCD</b> <a href="midibox_seq/mbseq_lcd_menu_two_2x40.gif"><img src="midibox_seq/mbseq_lcd_menu_two_2x40.gif" alt="two 2x40 option" width="482" height="19"></a><br>
         Menüseiten werden an der rechten Seite des ersten LCDs ausgerichtet.</li>
    <li> <b>2x40 LCD</b> <img src="midibox_seq/mbseq_lcd_menu_2x40.gif" alt="2x40 option" width="482" height="38"><br>
         Menüseiten werden an der rechten Seite des LCDs ausgerichtet.</li>
    <li> <b>2x20 LCD</b> <img src="midibox_seq/mbseq_lcd_menu_2x20.gif" alt="2x20 option" width="242" height="38"><br>
         Menüseiten werden auf der Anzeige zentriert.</li>
    <li> <b>2x16 LCD</b> <img src="midibox_seq/mbseq_lcd_menu_2x16.gif" alt="2x16 option" width="194" height="38"><br>
         Die ganze Menüseite ist auf der Anzeige sichtbar.</li>
  </ul>
  </dd>
</dl>

<dl>
  <dt><h2>  Links-/Rechts-Knöpfe oder Datenrad? </h2></dt>
  <dd>
   <p class="DESC">Für die Menü-Navigation und Dateneingabe können sowohl Links-/Rechts-Knöpfe als auch ein Datenrad benutzt werden. Das Datenrad (Encoder mit grossem Drehknopf) sollte aufgrund der Tatsache, das die Auswahl von Parametern mit grossem Wertebereich (wie BPM) vereinfacht wird, die bevorzugte Lösung sein.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Banksticks </h2></dt>
  <dd>
   <p class="DESC">
   </p><ul class="CL">
      <li>MIDIbox SEQ kann nur einen einzigen Pattern speichern, wenn kein BankStick angeschlossen ist!</li>
      <li>Mit einem 32k BankStick (24LC256) kann man bereits 128 Pattern speichern.</li>
      <li>Ein zusätzlicher BankStick (24LC256) wird zum Speichern von 16 Songs benötigt.</li>
      <li>Optional kann man einen  64k BankStick (24LC512) zum Speichern von 128 Pattern und 16 Songs in einem einzigen EEPROM verwenden. Das ist die Lösung, die ich für meine eigene MIDIbox verwende.</li>
      <li>Mehrere BankSticks für mehr als 128 Pattern und 16 Songs werden noch nicht unterstützt, sind aber in Planung.</li>
      <li>Denkt daran, dass jeder Song aus 128 Position besteht, die bis zu 16 Mal geloopt werden können. Durch das Setzen von Sprungmarken ist es möglich, einen einzelnen Song in mehrere Parts zu splitten!</li>
  </ul></dd>
</dl>

<dl>
  <dt><h2>  Gerasterte oder ungerasterte Encoder? </h2></dt>
  <dd>
   <p class="DESC">Im Gegensatz zu den Empfehlungen für MIOS-basierte MIDI-Controller empfehle ich wärmstens <b>gerasterte Encoder</b> für den MIDIbox SEQ! Natürlich bietet MIOS drei Typen zur Auswahl an, die alle funktionieren. Für einen Sequenzer, bei dem man die Noten exakt und nicht "weich" eingeben möchte, sind gerasterte Encoders aber eindeutig zu bevorzugen.</p>
   <p class="DESC">Für Potis habe ich dieses "Problem" durch eine Reduktion des Wertebereichs der Notenwerte von 128 auf 32 gelöst. (Für die Auswahl der Oktaven muss die Transponierungsfunktion benutzt werden.) Diese Lösung kann auch für nichtgerasterte Encoder angewendet werden, aber dies kann nur eine Art "Notlösung" sein und ist nicht das, was man für einen Sequenzer wirklich will.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  CV-Ausgänge </h2></dt>
  <dd>
   <p class="DESC">Der MIDIbox SEQ kann bis zu 8 analoge Ausgänge durch Anschliessen eines AOUT(<a href="mbhp/mbhp_aout.pdf">mbhp_aout.pdf</a>)-Moduls an den Core steuern. Die Verkabelungen weichen ein wenig vom Schaltplan ab, weil J10:RC bereits zum Ansteuern des zweiten 2x40 LCDs benutzt wird:
   </p><ul class="CL">
      <li>AOUT J1:Vs -> CORE J10:Vs</li>
      <li>AOUT J1:Vd -> CORE J10:Vd</li>
      <li>AOUT J1:CS -> CORE J10:SO</li>
      <li>AOUT J1:DIN -> CORE J14 (abweichend zur Standard-Verkabelung)</li>
      <li>AOUT J1:SC -> CORE J10:MD (vorher J10:SC, wurde in V2.1 geändert!)</li>
   </ul>
   <p class="DESC">Tracks können im MIDI-Ereignismenü den Ausgängen zugewiesen werden. Die AOUT-"Kanäle" routen die Ereignisse an folgende CV-Ausgänge:
   </p><ul class="CL">
      <li>Kanal 1 wird auf CV-Ausgang #1 und #2 geroutet und setzt das Gate #1 (für Noten)</li>
      <li>Kanal 2 wird auf CV-Ausgang #3 und #4 geroutet und setzt das Gate #2 (für Notes)</li>
      <li>Kanal 3 wird auf CV-Ausgang #5 und #6 geroutet und setzt das Gate #3 (für Noten)</li>
      <li>Kanal 4 wird auf CV-Ausgang #7 und #8 geroutet und setzt das Gate #4 (für Noten)</li>
      <li>Kanal 5 wird auf CV-Ausgang #1 und #2 geroutetund setzt das Gate #1  (für CCs)</li>
      <li>Kanal 6 wird auf CV-Ausgang #3 und #4 geroutet und setzt das Gate #2  (für CCs)</li>
      <li>Kanal 7 wird auf CV-Ausgang #5 und #6 geroutet und setzt das Gate #3  (für CCs)</li>
      <li>Kanal 8 wird auf CV-Ausgang #7 und #8 geroutet und setzt das Gate #4  (für CCs)</li>
      <li>Die Kanäle 9-16 werden auf die CV-Ausgänge #1-8 geroutet (an den AOUT wird nur das zweite MIDI-Byte gesendet)</li>
   </ul>
   <p class="DESC">Weil das AOUT-Modul nur zwei Gate-Ausgänge bereitstellt, sind die übrigen Gates an Pin RC0 (CORE::J6::RC) und RC1 (CORE::J6::SC) des PIC verfügbar.</p>
  </dd>
</dl>

# MIDIbox SEQ V2

# "Benutzerhandbuch"

Das halbfertige Manual fuer V2 ist leider nur auf [Denglish](midibox_seq_v2.html) verf&uuml;gbar.

**ACHTUNG:** Dieses Design ist veraltet! Im Jahre 2006 habe ich MIDIbox SEQ V3 entwickelt, welche die alte Version ersetzt. Siehe [diese Seite](midibox_seq.html) f&uuml;r weitere Details.

<!-- FOOTER -->
