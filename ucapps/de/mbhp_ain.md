<!-- HEADER 3 MBHP AIN Modul -->

# MIDIbox Hardware Platform, Analog IN Modul

<div><img height="428" src="mbhp/mbhp_ainx4.jpg" width="500"></div>

Das AIN Modul ist mit 4051 Multiplexern für analoge
Signale bestückt; jeder Multiplexer hat 8 Eingänge. Gegenwärtig gibt es nur
das AINx4-Modul mit 4 Multiplexern (=32 Eingänge). Mehr Variationen
sind in ferner Zukunft geplant. Eine voll ausgestattete MIDIbox64 mit
64 Potis benötigt 2 von diesen Modulen.
<dl>
              <dt>
              <h2>
               Download </h2>
              <dd>
              <dd>
              <table cellspacing="5" cellpadding="0" width="100%" border="0">
                <tbody>
                <tr>
                  <td class="TABCOLOR1" colspan="4"><span class="fs-medium">Platinenlayout, 
                  kann mit <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a> editiert werden </span></td></tr>
                <tr>
                  <td class="TABCOLOR1"><span class="fs-small"><strong>Modul</strong></span></td>
                  <td class="TABCOLOR1"><strong>Schaltplan</strong></td>
                  <td class="TABCOLOR1"><span class="fs-small"><strong>Platinen-Layout 
                    </strong></span></td>
                  <td class="TABCOLOR1"><strong>Schnellansicht</strong></td></tr>
                <tr>
                  <td class="TABCOLOR2"><i>MBHP_AINX4_V2</i></td>
                  <td class="TABCOLOR2"><a href="http://ucapps.de/mbhp/mbhp_ainx4.pdf">mbhp_ainx4.pdf</a></td>
                  <td class="TABCOLOR2"><a href="http://ucapps.de/mbhp/mbhp_ainx4_v2.brd">mbhp_ainx4_v2.brd</a></td>
                  <td class="TABCOLOR2"><a href="http://ucapps.de/mbhp/mbhp_ainx4.gif">mbhp_ainx4.gif</a></td></tr></tbody></table>
              <dd>
              <table cellspacing="5" cellpadding="0" width="100%" border="0">
                <tbody>
                <tr>
                  <td class="TABCOLOR1" colspan="4"><span class="fs-medium">Zusätzliche 
                  Informationen</span></td></tr>
                <tr>
                  <td class="TABCOLOR1"><strong>Datei</strong></td>
                  <td class="TABCOLOR1"><strong>Größe</strong></td>
                  <td class="TABCOLOR1" nowrap><b>Beschreibung</b></td></tr>
                <tr>
                  <td class="TABCOLOR2"><a href="http://ucapps.de/mbhp/mbhp_ainx4_orderlist.txt">mbhp_ainx4_orderlist.txt</a></td>
                  <td class="TABCOLOR2">1k</td>
                  <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> Bestelliste</td></tr>
                <tr>
                  <td class="TABCOLOR2"><a href="http://ucapps.de/mbhp/mbhp_ainx4_64pots.pdf">mbhp_ainx4_64pots.pdf</a></td>
                  <td class="TABCOLOR2">16k</td>
                  <td class="TABCOLOR2">Anschlussplan von&nbsp; 64 Potis an eine <a href="http://ucapps.de/midibox64.html">MIDIbox64</a> mit 2 
                    * AINX4 - Modulen </td></tr>
                <tr>
                  <td class="TABCOLOR2"><a href="http://ucapps.de/mbhp/auaimbctg.pdf">auaimbctg.pdf</a></td>
                  <td class="TABCOLOR2">11k</td>
                  <td class="TABCOLOR2">Masseverbindung bei weniger als 32 Potis pro 
                  AIN-Modul</td></tr></tbody></table></dd></dd></dd></dt></dl>

<dl>
              <dt>
              <h2>
              Kompatibilität</h2>
              <p>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Das 
              AIN-Modul kann für folgende Applikationen verwendet werden : <a href="http://ucapps.de/midibox64.html">MIDIbox64</a> und <a href="http://ucapps.de/mios.html">MIOS</a>.</p>
              </dt></dl>

<dl>
              <dt>
              <h2>
              Vorhandene Anschlüsse</h2>
              <dd>
              <p class="DESC">Folgende Schnittstellen bietet das AINx4-Modul an :</p>
              <dd>
              <table class="BOX" cellspacing="5" cellpadding="0" width="100%" border="1">
                <tbody>
                <tr>
                  <td class="TABCOLOR1"><span class="fs-small"><strong>Name</strong></span></td>
                  <td class="TABCOLOR1"><strong>Anzahl der Pins</strong></td>
                  <td class="TABCOLOR1" nowrap><strong>Beschreibung</strong></td></tr>
                <tr>
                  <td class="TABCOLOR2">J1, J2, J3, J4</td>
                  <td class="TABCOLOR2">8</td>
                  <td class="TABCOLOR2">Die analogen Eingänge von den 4051er 
                  Multiplexern. Sie werden mit den&nbsp;Steuerpins der Potis/Faders 
                  verbunden, man kann sie auch als CV Eingänge (0V/5V) benutzen, 
                  siehe <a href="http://ucapps.de/midibox_ext.html">MIDIbox Extensions 
                    Page</a>. 
                  <p><b>Alle unbenutzten Eingänge werden mit der Masse (Vss) 
                  verbunden, da sonst unkontrollierte Midi-Signale auftreten !</b></p></td></tr>
                <tr>
                  <td class="TABCOLOR2">J5</td>
                  <td class="TABCOLOR2">6</td>
                  <td class="TABCOLOR2">Anschluss zu J5 auf dem CORE-Modul. J5:VS 
                  und J5Vd sind die Stromanschlüsse, J5:A0...J5:A3 sind die 
                  analogen Ausgänge von den Multiplexern.<p><b>Falls Du einen 
                  oder mehrere 4051er nicht benutzt, verbinde den/die nicht 
                  benutzten analogen Ausgänge (J5:A0, ... J5:A3) mit der Masse, 
                  da sonst unkontrollierte Midi-Signale auftreten !</b></p></td></tr>
                <tr>
                  <td class="TABCOLOR2">J6</td>
                  <td class="TABCOLOR2">3</td>
                  <td class="TABCOLOR2">Anschluß zu J6 auf dem CORE-Modul. Das 
                  sind die Adress-Anschlüsse von den Multiplexern, welche der 
                  Midibox erlauben, einen der 8 Eingänge auszusuchen, das 
                  verwendete Signal wird dann zum Ausgang des 4051ers geleitet<p>Anschluß Matrix :</p>
                  <p>AINX4 J5:A -&gt; CORE J6:RC<br>AINX4 J5:B -&gt; 
                    CORE J6:SC<br>AINX4 J5:C -&gt; CORE J6:SI</p>
                  <p>Die anderen 2 Pins von J6 auf dem CORE (J6:Vd und J6:Vs) 
                  werden nicht mit dem AIN verbunden.</p>
                  </td></tr>
                <tr>
                  <td class="TABCOLOR2">J7</td>
                  <td class="TABCOLOR2">2</td>
                  <td class="TABCOLOR2">Stromanschluß für die Potis/Faders.</td></tr></tbody></table></dd></dd></dt></dl>

<dl>
              <dt>
              <h2>
              Benutzte Komponenten</h2>
              <dd>
              <p class="DESC">Hier ist die Liste der benutzten Komponenten. Eine 
              komplette Bestellliste für <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> gibt es <a href="http://ucapps.de/mbhp/mbhp_ainx4_orderlist.txt">hier.</a></p>
              <dd>
              <table class="BOX" cellspacing="5" cellpadding="0" width="100%" border="1" height="369">
                <tbody>
                <tr>
                  <td class="TABCOLOR1" height="32"><span class="fs-small"><strong>Part 
                    Name</strong></span></td>
                  <td class="TABCOLOR1" height="32"><strong>Wert</strong></td>
                  <td class="TABCOLOR1" nowrap height="32"><strong>Beschreibung</strong></td></tr>
                <tr>
                  <td class="TABCOLOR2" height="32">IC1, IC2, IC3, IC4</td>
                  <td class="TABCOLOR2" height="32">4051</td>
                  <td class="TABCOLOR2" height="32">Die analogen Multiplexer.</td></tr>
                <tr>
                  <td class="TABCOLOR2" height="32">C1-C4</td>
                  <td class="TABCOLOR2" height="32">100nF</td>
                  <td class="TABCOLOR2" height="32">Die zusätzlichen 
                  Bypass-Kondensatoren werden an der Unterseite der Platine 
                  gelötet, und zwar so nah wie es geht an den +5V Stromanschluss 
                  jedes 4051er.</td></tr>
                <tr>
                  <td class="TABCOLOR2" height="152">J*</td>
                  <td class="TABCOLOR2" height="152">*</td>
                  <td class="TABCOLOR2" height="152">Alle Verbindungen sind 
                  optional, die Kabel können aber auch direkt an die Platine 
                  gelötet werden.<p>Ansonsten empfehle ich Stiftleisten, welche 
                  auf Motherboards etc. zu finden sind. Sie sind billig und sehr 
                  praktisch :)</p></td></tr>
                <tr>
                  <td class="TABCOLOR2" height="86">DIL</td>
                  <td class="TABCOLOR2" height="86">SOCKETS</td>
                  <td class="TABCOLOR2" height="86">Vergesst nicht IC-Fassungen (16-polig) zu 
                  benutzen, wer weniger als 32 Potspro AIN-Modul benutzen will, kann dementsprechend die 
                  unbenutzten 4051er-Chips entfernen.</td></tr></tbody></table></dd></dd></dt></dl>

<dl>
              <dt>
              <h2>
              Lötanleitung</h2>
              <dd>
              <dd>
              <table cellspacing="0" cellpadding="0">
                <tbody>
                <tr>
                  <td><img height="123" src="mbhp/mbhp_ain_1.jpg" width="280" border="0" alt="Beginnt nun zuerst die 9 Brücken zu löten, die euch davor bewahren, eine 2-Schichtige Platine zu erstellen."></td>
                  <td class="TABCOLOR2">Beginnt nun zuerst die 9 Brücken zu löten, die euch davor 
                  bewahren, eine 2-Schichtige Platine zu erstellen. Dafür könnt 
                  ihr die abgeknipsten Beinchen von Widerständen und 
                  Kondensatoren verwenden ;)</td></tr>
                <tr>
                  <td><img height="123" src="mbhp/mbhp_ain_3.jpg" width="280" border="0" alt="Lötet nun die IC-Fassungen und die Stiftleisten.Hinweis : Experten empfehlen hier keine IC-Fassungen zu verwenden, für..."></td>
                  <td class="TABCOLOR2">Lötet nun die IC-Fassungen und die 
                  Stiftleisten.<p><b>Hinweis</b> :  Experten empfehlen 
                  hier keine IC-Fassungen zu verwenden, für Einsteiger aber 
                  empfehle ich sie zu benutzen.</p>
                  </td></tr>
                <tr>
                  <td><img height="118" src="mbhp/mbhp_ain_4.jpg" width="280" border="0" alt="4 zusätzliche Brücken mit isolierten Kabeln zwischen den analogen Ausgängen der 4051er und Anschluss J5 müssen noch auf der..."></td>
                  <td class="TABCOLOR2">4 zusätzliche Brücken mit isolierten 
                  Kabeln zwischen den analogen Ausgängen der 4051er und 
                  Anschluss 
                  J5 müssen noch auf der Rückseite der Platine gelötet werden.</td></tr>
                <tr>
                  <td><img height="272" src="mbhp/mbhp_ain_5.jpg" width="280" border="0" alt="Dieses Bild zeigt euch wie man nun 2 von den AINx4-Modulen zusammenfügt.Der J6 Anschluss wird 1:1 verbunden, selbiges gilt..."></td>
                  <td class="TABCOLOR2">Dieses Bild zeigt euch wie man nun 2 von 
                  den AINx4-Modulen zusammenfügt.<p>Der J6 Anschluss wird 1:1 
                  verbunden, selbiges gilt für den Stromanschluss an der J5 
                  Stiftleiste.</p>
                  </td></tr>
                <tr>
                  <td><img height="126" src="mbhp/mbhp_ain_10.jpg" width="280" border="0" alt="Als letztes lötet Ihr die 4 zusätzlichen Bypass-Kondensatoren an die Unterseite der Platine zwischen Vss und Masse jedes..."></td>
                  <td class="TABCOLOR2">Als letztes lötet Ihr die 4 zusätzlichen 
                  Bypass-Kondensatoren an die Unterseite der Platine zwischen Vss und Masse jedes 4051er Chips. Sie verbessern die 
                  Stromstabilität.<p>Um Kurzschlüsse zu vermeiden verwendet ihr 
                  für das lange Beinchen des Kondensators etwas 
                  Schrumpfschlauch.</p></td></tr>
                <tr>
                  <td><img height="305" src="mbhp/mbhp_ain_6.jpg" width="280" border="0" alt="Nun verbindet das Anschlusskabel an das Core-Modul, nähere Informationen dazu findet ihr im MIDIbox64 Module Diagramm und..."></td>
                  <td class="TABCOLOR2">Nun verbindet das Anschlusskabel an das 
                  Core-Modul, nähere Informationen dazu findet ihr im <a href="http://ucapps.de/mbhp/mbhp_midibox64.gif">MIDIbox64 
                    Module Diagramm</a> und <a href="http://ucapps.de/mbhp/mbhp_ainx4_64pots.pdf">mbhp_ainx4_64pots.pdf</a></td></tr>
                <tr>
                  <td><img height="254" src="mbhp/mbhp_ain_7.jpg" width="280" border="0" alt="Anschluss an das Core-Modul"></td>
                  <td class="TABCOLOR2">Anschluss an das Core-Modul</td></tr>
                <tr>
                  <td><img height="142" src="mbhp/mbhp_ain_8.jpg" width="280" border="0" alt="2 AINx4 Module verbunden mit 64 Potis (Rückseite)"></td>
                  <td class="TABCOLOR2">2 AINx4 Module verbunden mit 64 Potis 
                  (Rückseite)</td></tr>
                <tr>
                  <td><img height="142" src="mbhp/mbhp_ain_9.jpg" width="280" border="0" alt="2 AINx4 Module verbunden mit 64 Potis (Vorderseite)."></td>
                  <td class="TABCOLOR2">2 AINx4 Module verbunden mit 64 Potis 
                  (Vorderseite). Es ist euch überlassen, wie ihr die 
                  Module an das Gehäuse anbringen wollt.</td></tr></tbody></table></dd></dd></dt></dl>

---

<!-- FOOTER -->
