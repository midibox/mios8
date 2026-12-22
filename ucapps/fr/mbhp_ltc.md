<!-- HEADER 3 MBHP LTC Module -->

# MIDIbox Hardware Platform, Le Module LED/Thru/COM&nbsp;

<div><img src="mbhp/mbhp_ltc.jpg" height="361" width="500"></div>

Le module LTC (LED/Thru/COM) est une carte multi-fonctions qui propose:
- un pilote LED pour le MIDI IN
- un pilote&nbsp;LED pour le MIDI OUT
- un pilote pour un port MIDI THRU&nbsp;
- un second pilote MIDI OUT&nbsp;
- un port MIDIbox-to-COM&nbsp;(voir [la page MIDIbox-to-COM](midibox_to_com.html))

Dans la
plupart des cas, tous les chips n'ont pas &agrave; &ecirc;tre
mont&eacute;s. Les deux configurations suivantes seront les plus
utiles:

-Configuration n&deg;1) : vous
d&eacute;sirez contr&ocirc;ler l'activit&eacute; des ports
MIDI In/Out avec des LEDs et vous d&eacute;sirez un second
port&nbsp; MIDI Out et/ou un port MIDI Thru pour un autre appareil
MIDI (par exemple pour un second PC) - dans ce cas lemodule LTC se comporte comme un module MIDI&nbsp; **passif** avec une **Entr&eacute;e** <b>Tx&nbsp;</b>et une **Entr&eacute;e** **Rx&nbsp;**.
vous devez alors installer les deux 74HC00 qui pilotent les LEDs et les
ports MIDI suppl&eacute;mentaires (&agrave;
c&ocirc;t&eacute; des r&eacute;sistances et des
condensateurs)
<div><img src="mbhp/mbhp_ltc_passive.gif" height="534" width="454"></div>

-Configuration n&deg;2) : vous
d&eacute;sirez contr&ocirc;ler l'activit&eacute; des ports
MIDI In/Out avec des LEDs et vous souhaitez connecter votre module CORE
sur le port RS232 de votre PC/Mac - dans ce cas le module LTC se comporte comme un module MIDI **actif** avec une **Entr&eacute;e** <b>Tx&nbsp;</b>et une **Sortie** **Rx**
qui alimente l'entr&eacute;e Rx&nbsp;du PIC. Vous devez installer un
seul 74HC00 pour les LEDs et le MAX232&nbsp;(&agrave; c&ocirc;t&eacute;
des r&eacute;sistances et des condensateurs),
et vous devez retirer l'optocoupleur du module CORE afin
d'&eacute;viter un court-circuit (il n'est permis d'utiliser qu'un
seul pilote pour l'entr&eacute;e Rx du PIC, donc soit
l'optocoupleur 6N138, soit le MAX232, soit un second module CORE)
<div><img src="mbhp/mbhp_ltc_active.gif" height="534" width="454"></div>

Voici un autre exemple pour vous expliquer comment r&eacute;aliser une connection en s&eacute;rie "[MIDIbox Link](midibox_link.html)"
entre deux ou plusieurs modules CORE lorsque que vous avez choisi
d'utiliser l'option To-COM&nbsp; (MAX232 install&eacute;):
<div><img src="mbhp/mbhp_ltc_active_mblink.gif" height="310" width="450"></div>

Et voici un exemple illustrant comment fonctionne l'option To-COM avec des modules MIDIbox SID Ma&icirc;tre/esclaves:
<div><img src="mbhp/mbhp_ltc_active_mbsid.gif" height="306" width="449" alt="Et voici un exemple illustrant comment fonctionne l'option To-COM avec des modules MIDIbox SID Ma&icirc;tre/esclaves"></div>

<dl>
<dt></dt><h2>  T&eacute;l&eacute;chargements </h2>
<dd>
</dd><dd><p class="DESC"><span class="fs-medium">les mod&egrave;les de PCB peuvent &ecirc;tre ouverts, modifi&eacute;s et convertis avec</span><span class="fs-medium">&nbsp;<a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a></span></p>

<!-- TABLE files bold=0 -->
! Module | Sch&eacute;ma | Layout | Aper&ccedil;u
<i>MBHP_LTC_V1</i> | <a href="mbhp/mbhp_ltc.pdf">mbhp_ltc.pdf</a> | <a href="mbhp/mbhp_ltc_v1.brd">mbhp_ltc_v1.brd</a> | <a href="mbhp/mbhp_ltc.gif">mbhp_ltc.gif</a>
<!-- /TABLE -->
</dd>
<dd>
<!-- TABLE files bold=0 -->
# Informations Compl&eacute;mentaires
! Fichiers | Taille | Description
<a href="mbhp/mbhp_ltc_orderlist.txt">mbhp_ltc_orderlist.txt</a> | 1k | Liste de commande chez <a href="https://www.reichelt.de/" target="_blank">Reichelt</a>
<a href="midibox_to_com.html">MIDIbox-to-COM</a> | LINK | L'interface MIDIbox-to-COM
<!-- /TABLE -->
</dd>
</dl>

<dl>
<dt></dt><h2>  Compatibilit&eacute; </h2>
<dd>
<p class="DESC">Le module LTC peut &ecirc;tre utilis&eacute; avec n'importe quel firmware - &eacute;galement avec la <a href="midibox_plus.html">MIDIbox Plus</a>.</p>
</dd></dl>

<dl>
<dt></dt><h2>  Ports Disponibles </h2>
<dd>
<p class="DESC">Le module LTC dispose des interfaces suivantes:</p>
</dd><dd>
<!-- TABLE pins -->
! Nom | Nbre. de pins | Description
J1 | 5 | Interface vers le module CORE:J11 - pins d'alimentation (0/+5V) et signaux Rx/Tx&nbsp;.
J2 | 2 | Connection&nbsp;+/- pour la LED MIDI-IN.
J3 | 2 | Connection +/-&nbsp;pour la LED MIDI-OUT&nbsp;.
J4 | 3 | Port MIDI THRU. Consultez le sch&eacute;ma pour savoir comment connecter une embase MIDI socket &agrave; ce port.
J5 | 3 | Un second port MIDI&nbsp;OUT&nbsp;.&nbsp;Consultez le sch&eacute;ma pour savoir comment connecter une embase MIDI socket &agrave; ce port.
J6 | 9 | C'est l'interface vers le port COM-port de votre PC. Une embase (femelle) Sub-D 9-contacts doit &ecirc;tre utilis&eacute;e.
<!-- /TABLE -->
</dd>
</dl>

<dl>
<dt></dt><h2>  Composants Utilis&eacute;s </h2>
<dd>
<p class="DESC">Voici la liste des composants utilis&eacute;s. Une liste de commande compl&egrave;te chez&nbsp;<a href="https://www.reichelt.de" target="_blank">Reichelt</a>&nbsp;est disponible&nbsp;<a href="mbhp/mbhp_ltc_orderlist.txt">ici</a>,&nbsp;pour les U.S.A. une liste de commande chez MOUSER est disponible sur le site de <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV's</a>,&nbsp;et si vous avez fait une liste pour un fournisseur dans votre pays,
n'h&eacute;sitez pas &agrave; me la faire parvenir, elle sera
publi&eacute;e ici.</p>
</dd><dd>
<!-- TABLE pins -->
! Nom | Valeur | Description
IC1, IC2 | 74HC00 | Portes logiques (gates)&nbsp;x4 NAND&nbsp;, utilis&eacute;es pour piloter les LEDs et les ports MIDI.
IC3 | MAX232 | Un pilote de port RS232 qui convertit le 5V vers du +/- 12 V --- requis uniquement lorsque l'option MIDIbox-to-COM est utilis&eacute;e.
R1, R2 | 470 | S&eacute;rie de r&eacute;sistances pour les LEDs. Sans ces r&eacute;sistances les LED seraient d&eacute;truites!
C5, C6 | 10uF | Condensateur de charge pour le circuit "monoflop". Si vous pr&eacute;f&eacute;rez avoir des LEDs qui clignotent plus rapidement, baissez leurs valeur &agrave; 1uF
C7, C8 | 100nF | Ces condensateurs de "Bypass" doivent &ecirc;tre mont&eacute;s sur l'autre face du PCB, aussi pr&eacute;s que possible de l'entr&eacute;e +5V des 74HC00.
R3, R4 | 100k | R&eacute;sistances de d&eacute;chargement&nbsp;pour le circuit "monoflop", ces valeurs doivent &ecirc;tre respect&eacute;es afin d'&eacute;viter des courants de d&eacute;charge trop &eacute;lev&eacute;s&nbsp;.
R5, R6, R7, R8 | 220 | R&eacute;sistances de protection pour les ports MIDI, elles limitent le courant si les ports MIDI &eacute;taient court-circuit&eacute;s par erreur.
C1, C2, C3, C4 | 100 nF | Condensateurs pour la "charge pumps" du MAX232 --- requis uniquement lorsque l'option MIDIbox-to-COM est utilis&eacute;e.
DIL | SOCKETS | N'oubliez pas de vous procurer des socles (sockets) pour les 74HC00 (2*14 pins) et le MAX232 (1*16 pins)
MIDI | SOCKETS | 2 embases MIDI&nbsp; sont n&eacute;cessaires pour les ports MIDI Thru/Out.
<!-- /TABLE -->
</dd>
</dl>

<dl>
<dt></dt><h2>  Guide de soudage </h2>
<dd>
</dd><dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_ltc_1.jpg" height="234" width="280" alt="Commencez par souder les 5 ponts, ces derniers vous &eacute;vitent d'avoir &agrave; r&eacute;aliser un pcb double-face..."> | Commencez par souder les 5 ponts, ces derniers vous &eacute;vitent d'avoir &agrave; r&eacute;aliser un pcb double-face (2-layer). Utilisez pour cela le reste des pattes de vos r&eacute;sistances et condensateurs que vous avez d&eacute;j&agrave; mont&eacute;s, et attendez d'avoir fini tous vos modules avant de les jeter! :-)&nbsp;Notez que pour l'un des ponts, un c&acirc;ble isol&eacute; doit &ecirc;tre utilis&eacute;, vu qu'il croise un autre pont.
<img src="mbhp/mbhp_ltc_2.jpg" height="200" width="280" alt="Montez les r&eacute;sistances, condensateurs, socles, connecteurs."> | Montez les r&eacute;sistances, condensateurs, socles, connecteurs.
<img src="mbhp/mbhp_ltc_7.jpg" height="221" width="280" alt="Montez les deux condensateurs de &quot;bypass&quot; entre Vss et la masse de chaque 74HC00&nbsp;sur la partie..."> | Montez les deux condensateurs de "bypass" entre Vss et la masse de chaque 74HC00&nbsp;sur la partie inf&eacute;rieure du PCB aussi pr&eacute;s que possible de l'entr&eacute;e +5V des 74HC00.&nbsp;Ils am&eacute;liore la stabilit&eacute; de l'alimentation .
<img src="mbhp/mbhp_ltc_3.jpg" height="272" width="280" alt="Connectez le module LTC au&nbsp;module CORE&nbsp; et v&eacute;rifiez les voltages aux socles des ICs: IC1:Vdd(14)..."> | Connectez le module LTC au&nbsp;module CORE&nbsp; et v&eacute;rifiez les voltages aux socles des ICs:<br> IC1:Vdd(14) - IC1:Vss(7) = 5V<br> IC2:Vdd(14) - IC2:Vss(7) = 5V<br> IC3:Vdd(16) - IC3:Vss(15) = 5V
<img src="mbhp/mbhp_ltc_6.jpg" height="290" width="280" alt="Installez maintenant les deux 74HC00 si vous d&eacute;sirez utiliser le module LTC comme d&eacute;cris plus haut dans la..."> | Installez maintenant les deux 74HC00 si vous d&eacute;sirez utiliser le module LTC comme d&eacute;cris plus haut dans la configuration n&deg;1).
<img src="mbhp/mbhp_ltc_5.jpg" height="296" width="280" alt="N'utilisez pas l'optocoupleur (le 6N138 du module CORE) et le MAX232 en m&ecirc;me temps!"> | N'utilisez pas l'optocoupleur (le 6N138 du module CORE) et le MAX232 en m&ecirc;me temps!
<img src="mbhp/mbhp_ltc_4.jpg" height="297" width="280" alt="Installez le MAX232 si vous souhaitez utiliser le module LTC comme d&eacute;crit dans la configuration n&deg;2)"> | Installez le MAX232 si vous souhaitez utiliser le module LTC comme d&eacute;crit dans la configuration n&deg;2)
<!-- /TABLE -->
</dd>
</dl>

<!-- FOOTER -->
