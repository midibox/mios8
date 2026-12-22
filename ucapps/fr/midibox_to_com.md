<!-- HEADER 3 MIDIbox-to-COM Interface -->

# MIDIbox-to-COM Interface

### Date de Cr&eacute;ation: Janvier 2002

L'interface MIDIbox-to-COM vous permet de connecter
votre MIDIbox sur un port COM (RS232) au lieu d'utiliser un port MIDI
standart. Elle vous permet ainsi de conserver le port MIDI-IN et un
port MIDI-OUT pour vos &eacute;quipements MIDI. Les donn&eacute;es sont
transmises environ 20% plus rapidement que via MIDI.

<a name="Hardware"></a>
<dl>
   <dt></dt><h2>  Mat&eacute;riel Requis </h2>
   <dd>
<p class="DESC">L'interface MIDI de la MIDIbox doit &ecirc;tre
remplac&eacute;e par une interface RS232. Le chip MAX232 effectue cette
t&acirc;che, il transpose simplement les niveaux des tension TTL du PIC
vers les niveaux de tension de -12/+12 V du port RS232.</p>
    <div><a href="midibox/midibox_com_schematic.gif"><img src="midibox/midibox_com_schematic.gif" width="500"></a></div>
   </dd>
</dl>

<a name="Driver"></a>
<dl>
   <dt></dt><h2>  Pilotes requis </h2>
   <dd>
<p class="DESC">J'ai test&eacute; l'interface RS232 avec le <a href="https://web.archive.org/web/20060926121145/http://www.yamaha.co.uk/xg/html/software/s_serial.htm" target="_blank">pilote CBX serial port (ancienne copie sur archive.org)</a> de Yamaha et je n'ai rencontr&eacute; aucun probl&egrave;me. :)<br>Le <a href="https://web.archive.org/web/20090228050809/http://www.edirol.com/index.php?option=com_content&task=view&id=67&Itemid=394" target="_blank">pilote Roland (ancienne copie sur archive.org)</a> fonctionne aussi tr&eacute;s bien (chercher "serial MIDI driver")!<br>Et il existe un troisi&egrave;me pilote, fournit par <a href="https://web.archive.org/web/20090123043534/https://www.kawaius.com/archive/download_archive.html">Kawai pour les  (ancienne copie sur archive.org)</a><a href="https://www.kawai.de/downloads_en.htm">workstation</a><a href="http://www.kawaius-tsd.com/"> K5000</a>.
Nenad nous a rapport&eacute; que les deux premiers pilotes n'ont pas
fonctionn&eacute; sur son ordinateur, mais que le pilote Kawai (le plus
simple) lui fonctionne tr&eacute;s bien.</p>
   </dd>
</dl>

<a name="Firmware"></a>
<dl>
   <dt></dt><h2>  Firmware Requis </h2>
   <dd>
<p class="DESC"><b>PIC16F</b>: L'interface RS232 est support&eacute;e
par la MIDIbox Plus &agrave; partir de la version v1.908, MIDIbox64,
MIDIbox16E, MIDIbox64SEQ et MIDIO128.</p>
<p class="DESC"><b>PIC18F (MIOS)</b>: l'interface MIDIbox-to-COM est
int&eacute;gr&eacute;e au syst&egrave;me d'exploitation. Voir aussi la
description de la fonction <a href="http://www.ucapps.de/mios_fun.html#MIOS_MIDI_InterfaceSet">MIOS_MIDI_InterfaceSet</a>.</p>
   </dd>
</dl>

<a name="second"></a>
<dl>
   <dt></dt><h2>  Comment connecter un appareil MIDI &agrave; une MIDIbox avec l'interface MIDIbox-to-COM</h2>
   <dd>
<p class="DESC">Ceci peut fonctionner avec le projet <a href="midimerger.html">MIDI Merger</a>.
Pour utiliser le Merger comme convertisseur de baudrate, changez
simplement les lignes suivantes dans le code-source du MIDI Merger:</p>
<pre>;; code located in init.inc, function: Init_USART:<br>;;<br>        SWITCHBANK_0_1<br>        movlw   (1 &lt;&lt; TXEN)     ; set baudrate: 31250<br>        movwf   TXSTA<br>        movlw   0x09<br>        movwf   SPBRG<br>        SWITCHBANK_1_0<br><br>must be changed to:<br><br>        SWITCHBANK_0_1<br>        movlw   (1 &lt;&lt; TXEN) | (1 &lt;&lt; BRGH) ; set baudrate: 38400<br>        movwf   TXSTA<br>        movlw   0x20<br>        movwf   SPBRG<br>        SWITCHBANK_1_0<br></pre>
<p class="DESC">Ainsi, le port UART physique est cadenc&eacute; &agrave; 38400 baud, mais le UART logiciel est lui cadenc&eacute; au  baudrate MIDI&nbsp;. Les interconnections suivantes sont n&eacute;cessaires:</p>
<ul class="CL">
  <li><i>MIDI In1</i> du Merger au MIDI-Out de l'appareil&nbsp; MIDI (par ex. un clavier MIDI)</li>
  <li><i>MIDI In2</i>&nbsp;du Merger directement - sans optocoupleur - &agrave; la sortie du MAX232 (Pin 12)</li>
  <li><i>MIDI Out</i> du Merger directement -&nbsp;sans optocoupleur - au port Rx du MIDIbox-PIC.
</li></ul>
   </dd>
</dl>

<dl>
  <dt></dt><h2>  T&eacute;l&eacute;chargements </h2>
  <dd><table border="0" cellpadding="0" cellspacing="5" width="100%">
    <tbody><tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Sch&eacute;mas/PCB</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Fichier</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Taille</strong></span></td>
      <td class="TABCOLOR1" nowrap="nowrap"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_com_schematic.gif">midibox_com_schematic.gif</a></td>
      <td class="TABCOLOR2">9k</td>
      <td class="TABCOLOR2">Interface RS232</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_ltc.html">MBHP LTC</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Ce PCB fournit un port MIDIbox-to-COM</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Test de l'interface RS232</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="howto_debug_midi.html">PIC16F MIDI Troubleshooting</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Comment d&eacute;bugguer l'interface MIDI</td>
    </tr>
  </tbody></table></dd>
</dl>

<!-- FOOTER -->
