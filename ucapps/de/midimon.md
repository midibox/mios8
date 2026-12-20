<!-- HEADER 3 MIDImon -->

# MIDI Monitor

### Erstellt im Februar 2000

<div><img src="midimon/midimon.jpg" width="575"></div>

Der MIDI-Monitor zeigt Events, die &uuml;ber eine MIDI-Leitung
geschickt werden, im Klartext an. Er ist gerade dann sehr hilfreich, wenn man
keinen Computer zur Hand hat (z.B on Stage), und sein MIDI-Equipment testen m&ouml;chte.
Ich pers&ouml;nlich nutze ihn zum Debuggen meiner eigenen Applikationen.

Auf dem 20\*4 Zeichen Display werden angezeigt: MIDI-Kanal,
Note On/Off, Aftertouch, Controller, Program Change, Pitch Bend im Klartext
sowie SysEx-Daten im Hexadezimal-Format. Mit den zwei Tasten kann in der
Historie vor- und zur&uuml;ckgebl&auml;ttert werden. Empf&auml;ngt der Monitor sog. MIDI-Time-Code (MTC), so wird dieser in der obersten Zeile dargestellt. Alternativ wird auch die aktuelle Songposition sowie die BPM angezeigt, sobald ein MIDI Clock empfangen wird.

Optional kann ein 8-Digit LED Display angeschlossen werden, dass ebenfalls den MIDI-Time-Code, bzw. die Songposition anzeigt. Wer die Schaltung lediglich als MTC-Monitor nutzen m&ouml;chte, kann das LC-Display auch einfach weglassen.
<div><img src="midimon/midimon_mtc.jpg" width="575"></div>

<table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midimon/midimon_disp_strings.jpg" width="320" height="110" alt="Controler Strings"></td>
     <td><p class="INFO">Seit Version V1.010 werden Controller optional in Textform ausgegeben.</p></td>
  </tr>
  <tr>   
     <td><img src="midimon/midimon_disp_mtc.jpg" width="320" height="110" alt="MTC Display"></td>
     <td><p class="INFO">MTC wird stets in die obersten Zeile eingeblendet, damit die restlichen Events nicht aus der Bildfl&auml;che verschwinden.</p></td>
  </tr>
  <tr>   
     <td><img src="midimon/midimon_disp_mc.jpg" width="320" height="110" alt="MIDI Clock Display"></td>
     <td><p class="INFO">Bei einer Synchronisation via MIDI-Clock wird dieser statt des MIDI Time Codes in die oberste Zeile eingeblendet, zus&auml;tzlich werde die Beats-Per-Minute angezeigt. <i>Einschr&auml;nkung: </i> MIDI Clock und MTC koennen niemals gleichzeitig angezeigt werden, da sie Software-Intern auf die gleichen Register-Resourcen zur&uuml;ckgreifen.</p></td>
  </tr>
</table>

<dl>
  <dt><h2>  Download </h2></dt>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Schaltpl&auml;ne</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Datei</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Gr&ouml;sse</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Beschreibung</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midimon/midimon.pdf">midimon.pdf</a></td>
      <td class="TABCOLOR2">13k</td>
      <td class="TABCOLOR2">Schaltplan des MIDImons</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midimon/mtc_extension.pdf">mtc_extension.pdf</a></td>
      <td class="TABCOLOR2">12k</td>
      <td class="TABCOLOR2">Schaltplan der optionalen MTC LED Display Erweiterung</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx4_mtc.pdf">mbhp_doutx4_mtc.pdf</a></td>
      <td class="TABCOLOR2">12k</td>
      <td class="TABCOLOR2">Verbindungsplan zum <a href="mbhp_dout.html">DOUTX4</a> modul</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>PCBs</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp.html">MBHP</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">siehe MIDIbox Hardware Platform</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Firmwares</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mios_download.html">MIOS Download</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">MIOS basierende firmware f&uuml;r PIC18F mit Quellcode</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="pic16f_firmwares.html">PIC16F Firmwares</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Firmware fuer den PIC16F877 (veraltet - nicht mehr fuer neue Projekte verwenden!)</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Misc.</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midimon/midimon_resarray.jpg">midimon_resarray.jpg</a></td>
      <td class="TABCOLOR2">11k</td>
      <td class="TABCOLOR2">Dieses Bild zeigt, wie ein Widerstands-Array (<a href="https://www.reichelt.de" target="_blank">Reichelt</a> Bestellnummer: SIL9-8 10k, EUR 0.12) an das <a href="mbhp_core.html">MBHP_CORE</a> Modul angeschlossen wird.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://wiki.midibox.org" target="_blank">MIDIbox Wiki</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">A lot of additional informations on MIDIbox and MIOS</td>
    </tr>
  </table></dd>
</dl>

<!-- FOOTER -->
