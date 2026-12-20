<!-- HEADER 3 MBHP USB Module -->

# MIDIbox Hardware Platform, Le Module USB&nbsp;

<!-- TOC -->

## NOTE: UN NOUVEAU MODULE USB PLUS ECONOMIQUE EST&nbsp;[EN DEVELOPPEMENT](mbhp_usb_pic.html)!

<div><img src="mbhp/mbhp_usb.jpg" height="384" width="512"></div>

Le module USB&nbsp; propose 2 ports MIDI In et 2 ports
MIDI Out&nbsp;reli&eacute;s &agrave; l'ordinateur via le port USB. Le
pilote USB est bas&eacute; sur la norme officielle "[Device Class Definition](https://www.usb.org/sites/default/files/midi10.pdf)"&nbsp;de&nbsp; <a href="https://www.usb.org" target="_blank">www.usb.org</a> et fonctionnera avec tout les syst&egrave;mes supportant cette norme: WinME, Win2k, WinXP, Mac OS X, Linux, <a href="http://www.pegasosppc.com/" target="_blank">Pegasos</a>, MorphOS ou OS4.\
<i>Note: la classe mat&eacute;rielle MIDI-USB&nbsp;**n'est pas** support&eacute;e par Win95, Win98, Win98SE, OS/2 ou Mac OS9!</i>

Le module n'a pour l'instant &eacute;t&eacute;
test&eacute; qu'avec WinME, WinXP et Linux (v2.4.21), je ne peux
garantir qu'il fonctionnera avec d'autres syst&egrave;mes, m&ecirc;me
si ils supportent cette classe de pilote. Lors de son
d&eacute;veloppement j'ai constat&eacute; quelques anomalies lors desquelles
le pilote
Microsoft ne r&eacute;pondait pas aux sp&eacute;cifications de la classe
ou entra&icirc;nait un crash du firmware ou du syst&egrave;me (par
exemple si les mod&egrave;les de descripteurs des Spec sont
utilis&eacute;s tels quels, WinME freeze imm&eacute;diatement ;-).
Dans le m&ecirc;me temps, j'ai pu trouver des "workarounds" qui
permettent &agrave; l'impl&eacute;mentation actuelle de fonctionner
sans&nbsp; crasher. Il reste malgr&egrave;s tout trois
imperfections qui doivent &ecirc;tre prise en compte avant de se lancer
dans la construction de ce module:
- Le pilote Microsoft n'est pas multi-client.
  Cela signifie que plusieurs applications ne pourront acc&eacute;der au
  port MIDI simultan&eacute;ment.
- Le pilote Microsoft n'est
  pas capable d'envoyer une commande SysEx splitt&eacute;e et
  renvoy&eacute;e via&nbsp; plusieurs buffers sans erreur. La commande
  SysEx
  compl&egrave;te doit &ecirc;tre envoy&eacute;e depuis un seul buffer
  (cela affecte plus particuli&egrave;rement le download du
  MIOS,&nbsp;dans le [menu](mios/bootstrap_sysex1.gif) [de configuration des ports de MIDI-Ox&nbsp;](mios/bootstrap_sysex1.gif), vous aurez &agrave; augmenter la taille du buffer "Low level Output" de 256 &agrave; 2048).
- Le pilote Microsoft
  n'autorise pas le module USB &agrave; changer le nom du
  p&eacute;riph&eacute;rique. Dans la distribution en allemand de
  Windows, les ports sont simplement appell&eacute;s&nbsp; ["Audiogeraet" (Audio Device)](mbhp/mbhp_usb_proto1_3.gif). Utilisez&nbsp;"regedit" et recherchez l'entr&eacute;e portant ce nom puis renommez-la en&nbsp;"MBHP_USB"

Mis &agrave; part ces probl&egrave;mes, le module
fonctionne tr&egrave;s bien (sous WinME et Linux...). si vous
construisez ce module, n'h&eacute;sitez pas &agrave; me faire part de
vos exp&eacute;riences!

Mais il y a aussi des bonnes nouvelles:
- Le pilote Linux est multiclient et n'a aucun probl&egrave;me avec les longues commandes SysEx .

...et juste quelques pr&eacute;cisions ;-)

Le firmware USB firmware est &eacute;crit en C, en "open source", pour ceux qui voudraient am&eacute;liorer le pilote ou juste mettre
un premier pied dans le monde de l'USB. Le code a &eacute;t&eacute;
d&eacute;velopp&eacute; avec la chaine d'outils gratuite EZ-USB
t&eacute;l&eacute;chargeable sur le site <a href="https://www.cypress.com/" target="_blank">Cypress</a>&nbsp; (Design Resources-&gt;Developer Kits-&gt;Universal Serial
Bus-&gt;Full Speed Peripherals-&gt;AN2131-DK001 EZ-USB Development
Kit-&gt;EZ-USB Development Tools V2.61.700 - 62 MB!).\
Notez
que ces outils ne sont pas requis pour faire fonctionner le module MBHP USB, le
panneau de contr&ocirc;le qui permet l'upload du firmware est inclus
dans l'archive
mbhp_usb_v1_2.zip&nbsp;!

Le coeur de ce module est le AN2131SC de [Cypress](https://www.cypress.com),
un&nbsp;d&eacute;riv&eacute; du 8051 int&eacute;grant un
p&eacute;riph&eacute;rique USB&nbsp;. l'avantage de ce chip est sa
disponibilit&eacute; pour les hobbyistes ([Reichelt](https://www.reichelt.de): 10.50 EUR, [DigiKey](https://www.digikey.com/):
US $10.50), la m&eacute;moire 8k SRAM embarqu&eacute;e qui vous
&eacute;vite d'avoir &agrave; y adjoindre une m&eacute;moire externe,
le bootloader IIC qui permet de charger le firmware depuis une
EEPROM (24LC64) dans la SRAM au d&eacute;marrage, et bien s&ucirc;r le
kit de d&eacute;veloppement gratuit
EZ-USB&nbsp;.

D&eacute;savantage de ce chip: il n'est disponible qu'en boitier SMD&nbsp;! Cela suppose que vous disposiez:
- d'une certaine exp&eacute;rience en
  soudure&nbsp; (soyez tr&eacute;s prudent si vous d&eacute;butez et que
  vous d&eacute;sirez construire ce module!!!)
- d'un bon fer
  &agrave; souder ou d'une station avec une panne assez fine! un fer avec
  une r&eacute;gulation de la temp&eacute;rature est recommand&eacute;
  (la temp&eacute;rature de soudure doit &ecirc;tre d'environ 310&deg;
  Celsius/590
  Fahrenheit).
- d'une pompe &agrave; d&eacute;ssouder au cas
  o&ugrave; vous soudiez malencontreusement&nbsp;deux pins c&ocirc;te &agrave;
  c&ocirc;te&nbsp;

Du fait de ces contraintes, le module USB n'est pas
forc&eacute;ment une alternative plus &eacute;conomique que les
interfaces MIDI propos&eacute;es dans le commerce, bien que les
composants ne co&ucirc;tent pas plus de 20 Euro! Il est plus
destin&eacute; aux passion&eacute;s d'&eacute;lectronique ou &agrave;
ceux ayant d&eacute;j&agrave; r&eacute;alis&eacute; tous les modules
MBHP avec succ&eacute;s et cherchant un nouveau projet &agrave;
r&eacute;aliser ;-)\
Si vous cherchez une interface &eacute;conomique, achetez une <a href="https://www.m-audio.com" target="_blank">M-Audio MIDIsport 2x2</a> (environ 90 EUR), ou allez faire un tour sur <a href="https://www.ebay.de" target="_blank">EBay</a>
pour trouvez quelque chose d'&eacute;quivalent, ou cherchez une
carte-son d'occasion avec des ports MIDI int&eacute;gr&eacute;s.
<dl>
<dt></dt><h2>  T&eacute;l&eacute;chargements </h2>
<dd>
</dd><dd><table border="0" cellpadding="0" cellspacing="5" width="100%">
<tbody><tr>
<td colspan="4" class="TABCOLOR1"><span class="fs-medium">Les mod&egrave;les de PCB peuvent &ecirc;tre ouverts, modifi&eacute;s et convertis avec</span><span class="fs-medium">&nbsp;<a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a></span></td>
</tr>
<tr>
<td class="TABCOLOR1"><span class="fs-small"><strong>Module</strong></span></td>
<td class="TABCOLOR1"><span class="fs-small"><strong>Sch&eacute;ma</strong></span></td>
<td class="TABCOLOR1"><span class="fs-small"><strong>Layout</strong></span></td>
<td class="TABCOLOR1"><span class="fs-small"><strong>Aper&ccedil;u</strong></span></td>
</tr>
<tr>
<td class="TABCOLOR2"><i>MBHP_USB_V1</i></td>
<td class="TABCOLOR2"><a href="mbhp/mbhp_usb.pdf">mbhp_usb.pdf</a></td>
<td class="TABCOLOR2"><a href="mbhp/mbhp_usb_v1b.brd">mbhp_usb_v1b.brd</a></td>
<td class="TABCOLOR2"><a href="mbhp/mbhp_usb_v1b.gif">mbhp_usb_v1b.gif</a></td>
</tr>
<tr>
<td colspan="4" class="TABCOLOR2"><b>Note:</b>
la diff&eacute;rence entre les versions mbhp_usb_v1 et
mbhp_usb_v1b: nous avions oubli&eacute; d'ex&eacute;cuter la commande
"ratsnest" avant d'enregistrer le fichier, du coup la masse et les
connections entre les pins 3 et 4 de l'
IC2 n'&eacute;taient pas visibles. si vous gravez vous
m&ecirc;me le PCB, assurez-vous que ces pins sont
connect&eacute;s &agrave; la masse. Si vous commandez un PCB
sur le site de Mike, vous constaterez que ces connections y sont
d&eacute;j&agrave;.</td></tr>
<tr>
<td class="TABCOLOR2"><i>MBHP_USB mini</i></td>
<td class="TABCOLOR2"><a href="mbhp/mbhp_usb_mini.pdf">mbhp_usb_mini.pdf</a></td>
<td class="TABCOLOR2">---</td>
<td class="TABCOLOR2">---</td>
</tr>
</tbody></table></dd>
<dd><table border="0" cellpadding="0" cellspacing="5" width="100%">
<tbody><tr>
<td colspan="4" class="TABCOLOR1"><span class="fs-medium">Firmware</span></td>
</tr>
<tr>
<td class="TABCOLOR1"><span class="fs-small"><strong>Fichier</strong></span></td>
<td class="TABCOLOR1"><span class="fs-small"><strong>Taille</strong></span></td>
<td class="TABCOLOR1" nowrap="nowrap"><span class="fs-small"><strong>Description</strong></span></td>
</tr>
<tr>
<td class="TABCOLOR2"><a href="mbhp/mbhp_usb_v1_2.zip">mbhp_usb_v1_2.zip</a></td>
<td class="TABCOLOR2">453k</td>
<td class="TABCOLOR2">Cette archive contient le firmware pr&eacute;compil&eacute;, le code-source et le panneau de contr&ocirc;le
EZ-USB. Notez que l'application EZ-USB ne vous permet de "br&ucirc;ler" l' EEPROM que sous Windows.<br>Nouveau:
la version v1_2 contient un fichier .syx qui peut &ecirc;tre
charg&eacute; via un Core MIOS. Une description des
diff&eacute;rents fichiers pr&eacute;sents dans l'archive a
&eacute;t&eacute; ajout&eacute;e. Diff&eacute;rence
entre v1_1 et v1_2: chaque
port est maintenant "buffris&eacute;" avec 128 bytes&nbsp;!</td>
</tr>
</tbody></table></dd>
<dd><table border="0" cellpadding="0" cellspacing="5" width="100%">
<tbody><tr>
<td colspan="4" class="TABCOLOR1"><span class="fs-medium">Informations Compl&eacute;mentaires</span></td>
</tr>
<tr>
<td class="TABCOLOR1"><span class="fs-small"><strong>Fichier</strong></span></td>
<td class="TABCOLOR1"><span class="fs-small"><strong>Taille</strong></span></td>
<td class="TABCOLOR1" nowrap="nowrap"><span class="fs-small"><strong>Description</strong></span></td>
</tr>
<tr>
<td class="TABCOLOR2"><a href="mbhp/mbhp_usb_orderlist.txt">mbhp_usb_orderlist.txt</a></td>
<td class="TABCOLOR2">1k</td>
<td class="TABCOLOR2">Liste de commande chez <a href="https://www.reichelt.de/" target="_blank">Reichelt</a>&nbsp;</td>
</tr>
<tr>
<td class="TABCOLOR2"><a href="mbhp/mbhp_usb_connections_case1.pdf">mbhp_usb_connections_case1.pdf</a></td>
<td class="TABCOLOR2">5k</td>
<td class="TABCOLOR2">Comment connecter un module CORE et un clavier MIDI</td>
</tr>
<tr>
<td class="TABCOLOR2"><a href="mbhp/mbhp_usb_connections_case2.pdf">mbhp_usb_connections_case2.pdf</a></td>
<td class="TABCOLOR2">5k</td>
<td class="TABCOLOR2">Comment connecter&nbsp;2 modules CORE</td>
</tr>
<tr>
<td class="TABCOLOR2"><a href="mbhp/mbhp_usb_connections_case3.pdf">mbhp_usb_connections_case3.pdf</a></td>
<td class="TABCOLOR2">5k</td>
<td class="TABCOLOR2">Comment utiliser le module en "standalone"</td>
</tr>
<tr>
<td class="TABCOLOR2"><a href="mbhp/mbhp_usb_connections_case4.pdf">mbhp_usb_connections_case4.pdf</a></td>
<td class="TABCOLOR2">5k</td>
<td class="TABCOLOR2">Comment alimenter un module CORE via USB</td>
</tr>
</tbody></table></dd>
</dl>

<dl>
<dt></dt><h2>  Ports Disponibles </h2>
<dd>
<p class="DESC">Les interfaces suivantes sont disponibles sur le module USB:</p>
</dd><dd><table class="BOX" border="1" cellpadding="0" cellspacing="5" width="100%">
<tbody><tr>
<td class="TABCOLOR1"><span class="fs-small"><strong>Nom</strong></span></td>
<td class="TABCOLOR1"><span class="fs-small"><strong>Nbre de pins</strong></span></td>
<td class="TABCOLOR1" nowrap="nowrap"><span class="fs-small"><strong>Description</strong></span></td>
</tr>
<tr>
<td class="TABCOLOR2">J1</td>
<td class="TABCOLOR2">2</td>
<td class="TABCOLOR2">Port pour une alimentation externe. Il peut
&ecirc;tre utilis&eacute; pour alimenter le module USB depuis une
source externe si le Vout de votre ordinateur (pour les portables en
particulier)n'est pas suffisant (dans ce cas le jumper "Power Supply"
&agrave; c&ocirc;t&eacute; du port USB doit &ecirc;tre ouvert!)
ou&nbsp;servir &agrave; alimenter un module CORE&nbsp;(dans ce cas le jumper "Power Supply" &agrave; c&ocirc;t&eacute; du port USB doit &ecirc;tre ferm&eacute;!)</td>
</tr>
<tr>
<td class="TABCOLOR2">J2</td>
<td class="TABCOLOR2">2</td>
<td class="TABCOLOR2">Connection pour une Power-LED. Recommend&eacute; pour le d&eacute;bogage!</td>
</tr>
<tr>
<td class="TABCOLOR2">J3</td>
<td class="TABCOLOR2">4</td>
<td class="TABCOLOR2">Port IIC pour de futures extensions (e.g un mat&eacute;riel audio)</td>
</tr>
<tr>
<td class="TABCOLOR2">J4</td>
<td class="TABCOLOR2">2</td>
<td class="TABCOLOR2">LED d'activit&eacute; pour le MIDI-In du port #1</td>
</tr>
<tr>
<td class="TABCOLOR2">J5</td>
<td class="TABCOLOR2">2</td>
<td class="TABCOLOR2">LED d'activit&eacute; pour le MIDI-Out du port #1</td>
</tr>
<tr>
<td class="TABCOLOR2">J6</td>
<td class="TABCOLOR2">2</td>
<td class="TABCOLOR2">LED d'activit&eacute; pour le MIDI-In du port #2</td>
</tr>
<tr>
<td class="TABCOLOR2">J7</td>
<td class="TABCOLOR2">2</td>
<td class="TABCOLOR2">LED d'activit&eacute; pour le MIDI-Out du port #2</td>
</tr>
<tr>
<td class="TABCOLOR2">J8</td>
<td class="TABCOLOR2">4</td>
<td class="TABCOLOR2">Lien direct vers le port #1 @ J11&nbsp;du module
CORE. Note: le pin Vd (+5V) ne doit pas &ecirc;tre connect&eacute; afin
d'&eacute;viter d'&eacute;ventuels probl&egrave;mes. Si vous
d&eacute;sirez alimenter le&nbsp;module CORE, utilisez J1.</td>
</tr>
<tr>
<td class="TABCOLOR2">J9</td>
<td class="TABCOLOR2">4</td>
<td class="TABCOLOR2">Lien direct vers le port #2 @ J11&nbsp;du module CORE</td>
</tr>
</tbody></table></dd>
</dl>

<dl>
<dt></dt><h2> &nbsp;</h2></dl>

## Composants Utilis&eacute;s

<dl>
<dd>
<p class="DESC">Voici la liste des composants utilis&eacute;s. Une liste de commande compl&egrave;te chez&nbsp;<a href="https://www.reichelt.de" target="_blank">Reichelt</a>&nbsp;est disponible&nbsp;<a href="mbhp/mbhp_usb_orderlist.txt">ici</a>,&nbsp;pour les U.S.A. une liste de commande chez MOUSER est disponible sur le site de <a href="http://mbhp.coinoptech.com" target="_blank">SmashTV's</a>,&nbsp;et si vous avez fait une liste pour un fournisseur dans votre pays,
n'h&eacute;sitez pas &agrave; me la faire parvenir, elle sera
publi&eacute;e ici.</p>
</dd>
            </dl>

<dl>
<dt></dt><h2> &nbsp;</h2></dl>

## Guide de Soudage

<dl>
<dd>
<p class="DESC">Voici quelques photos du premier prototype. Notez que
le layout final "mbhp_usb_v1" est un peu diff&eacute;rent. Des
commentaires seront ajout&eacute;s d&eacute;s que j'aurais soud&eacute;
le PCB de Mike.</p>
</dd><dd><table cellpadding="0" cellspacing="0">
<tbody><tr>
<td><img src="mbhp/mbhp_usb_1.jpg" alt="" border="0" height="384" width="512"></td>
</tr>
<tr>
<td><img src="mbhp/mbhp_usb_2.jpg" alt="" border="0" height="384" width="512"></td>
</tr>
<tr>
<td><img src="mbhp/mbhp_usb_3.jpg" alt="" border="0" height="384" width="512"></td>
</tr>
<tr>
<td><img src="mbhp/mbhp_usb_4.jpg" alt="" border="0" height="384" width="512"></td>
</tr>
<tr>
<td><img src="mbhp/mbhp_usb_5.jpg" alt="" border="0" height="384" width="512"></td>
</tr>
<tr>
<td><img src="mbhp/mbhp_usb_6.jpg" alt="" border="0" height="384" width="512"></td>
</tr>
<tr>
<td><img src="mbhp/mbhp_usb_7.jpg" alt="" border="0" height="384" width="512"></td>
</tr>
<tr>
<td><img src="mbhp/mbhp_usb_8.jpg" alt="" border="0" height="384" width="512"></td>
</tr>
<tr>
<td><img src="mbhp/mbhp_usb_9.jpg" alt="" border="0" height="384" width="512"></td>
</tr>
<tr>
<td><img src="mbhp/mbhp_usb_10.jpg" alt="" border="0" height="384" width="512"></td>
</tr>
<tr>
<td><img src="mbhp/mbhp_usb_11.jpg" alt="" border="0" height="384" width="512"></td>
</tr>
<tr>
<td><img src="mbhp/mbhp_usb_12.jpg" alt="" border="0" height="384" width="512"></td>
</tr>
<tr>
<td><img src="mbhp/mbhp_usb_13.jpg" alt="" border="0" height="384" width="512"></td>
</tr>
</tbody></table></dd>
            </dl>

<dl>
<dt></dt><h2>  Guide d'Installation </h2>
<dd>
<p class="DESC">Pas encore &eacute;crit! Malgr&eacute;s tout, c'est tr&eacute;s simple: connectez votre&nbsp; PC Windows
au module USB,une fois le module d&eacute;tect&eacute;, vous serez
invit&eacute; &agrave; intaller le pilote EZ-USB ,vous le trouverez
dans l'archive "mbhp_usb_v1_2". Une fois le pilote install&eacute;,
vous pourrez uploader le firmware depuis le panneau de contr&ocirc;le
de EZ-USB&nbsp;. Vous serez aussi en mesure de br&ucirc;ler le
firmware&nbsp; dans l'EEPROM 24LC64&nbsp;. En faisant ceci, le module
pourra d&eacute;marrer sans le pilote EZ-USB et sur d'autres
syst&egrave;mes d'exploitation</p>
</dd>
</dl>

<dl>
<dt></dt><h2>  Performance </h2>
<dd>
<p class="DESC">Aucun probl&egrave;me de ce c&ocirc;t&eacute; ;-) Voir aussi <a href="https://www.midibox.org/forum/index.php?topic=2342.0">the Benchmark Results</a></p>
</dd>
</dl>

<dl>
<dt></dt><h2>  Cr&eacute;dits </h2>
<dd><p class="DESC">Un grand merci &agrave; SmashTV qui m'a
donn&eacute; pleins de conseils pour la conception et &agrave;
r&eacute;alis&eacute; le layout du PCB du module USB - il a aussi
r&eacute;alis&eacute; les deux cartes
prototypes pour moi! :-)</p><p>
</p></dd></dl>

<!-- FOOTER -->
