<!-- HEADER 3 MBHP OPL3 Module -->

# MIDIbox Hardware Platform, Le Module OPL3

<div><img src="mbhp/mbhp_opl3.jpg" height="449" width="600"></div>

Cette page
est consacr&eacute;e au d&eacute;tails techniques du module
MBHP_OPL3 , utilis&eacute; dans le projet [MIDIbox FM](midibox_fm.html)&nbsp;.

La synth&egrave;se FM est devenue vraiment populaire
dans les ann&eacute;es 80 avec la sortie du Yamaha GS1, et deux ans
plus tard du DX7,&nbsp;qui repr&eacute;sent&egrave;rent une vraie
r&eacute;volution compar&eacute;s aux synth&eacute;tiseurs bas&eacute;s
sur des composants analogiques et de fait toujours limit&eacute;s aux
possibilit&eacute;s des synth&egrave;ses additive/subtractive.&nbsp;La
synth&egrave;se FM est tr&eacute;s difficile &agrave; r&eacute;aliser
avec des composants analogiques,
car pour obtenir des r&eacute;sultats musicaux elle requiert une relation stable entre le(s) modulateur(s) et
la/les porteuse(s) (en anglais "carrier": ici se sont les&nbsp;
oscillateurs)&nbsp;. Yamaha
d&eacute;veloppa (et breveta) une solution digitale qui servira de base
pour un certain nombre de chipset. Par bonheur, Yamaha ne se contenta
pas de frabriquer ces chipsets pour leurs seuls synth&eacute;tiseurs,
mais proposa &eacute;galement une s&eacute;rie de chips OEM
destin&eacute;e aux jeux vid&eacute;o et aux ordinateurs
personnels&nbsp; - quelques exemples: le YM2149 (utilis&eacute; dans
les Atari ST, MSX, Intellivision et ZX Spectrum), le YM3812
(utilis&eacute; dans les cartes son AdLib
et plus r&eacute;cemment dans les cartes son Sound Blaster) et pour
finir le YMF262 (utilis&eacute; dans les Sound Blaster Pro 2.0 et
suivantes, jusqu'&agrave; que l'OPL3 soit abandonn&eacute; dans les
ann&eacute;es 90&nbsp;au profit de chips bas&eacute;s sur la
synth&egrave;se &agrave; table
d'onde&nbsp;) - les constructeurs d'ordinateur appr&eacute;ciaient ces
chips FM car ils &eacute;taient
&eacute;conomiques et couvraient une large gamme d'instruments.

Vous trouverez des informations plus approfondies sur la synth&egrave;se FM et l'OPL3 sur ces pages:
- <a href="http://www.angelfire.com/music/creon/bgfm.htm" target="_blank">Guide d'initiation &agrave; la synth&egrave;se FM (en anglais)&nbsp;</a>
- <a href="https://www.soundonsound.com/sos/may00/articles/synth.htm" target="_blank">Article sur la synth&egrave;se FM sur Sound-On-Sound</a>
- <a href="http://news.harmony-central.com/Newp/1998/PLG100DX.html" target="_blank">Article sur l'historique de la synth&egrave;se FM chez Yamaha</a>
- <a href="http://www.vorc.org/text/column/hally/ymxxxx.html" target="_blank">Vortexions page on sound chips</a>
- <a href="https://www.fit.vutbr.cz/%7Earnost/opl/opl3.html" target="_blank">Guide de programation des chips de synth&eacute;se Yamaha YMF 262/OPL3 FM</a>
- <a href="https://www.fit.vutbr.cz/%7Earnost/opl/lost+found/ymf262.pdf" target="_blank">Datasheet du YMF262</a>
- <a href="http://www.jaero.sk/elektro/yac512-m.pdf" target="_blank">Datasheet du YAC512</a>

<dl>
<dt></dt><h2>  D&eacute;tails Techniques </h2>
<dd>
<p class="DESC">Le
chipset sonore YMF262 est principalement disponible en boitier 24-pin
SOP, du coup il est malheureusement un peu compliqu&eacute; &agrave;
mettre en oeuvre si vous n'avez pas une bonne pratique de la
soudure. Il dispose d'une interface parall&egrave;le
8bit vers ses registres, et n&eacute;cessite une horloge source stable @14.318 MHz
et un ou deux DACs (YAC512). L'interface parall&egrave;le est directement connect&eacute;e au port "LCD" du module <a href="mbhp_core.html">MBHP_CORE</a>&nbsp;,
la plupart des pins sont partag&eacute;s avec le LCD afin de limiter le
nombre de pins I/O. Les sorties DAC sont directement connect&eacute;es
au YAC512. La plupart des cartes son sont &eacute;quip&eacute;es d'un
seul couple&nbsp;YMF/YAC (je n'ai jamais vu de carte avec deux YAC512)
ceux qui donne 2 canaux audio. Avec un YAC512 de plus, vous pouvez donc
avoir 4 canaux audio, ce qui s'av&eacute;rera surtout utile si les
sorties doivent &ecirc;tre chacune trait&eacute;e par un effet
externe diff&eacute;rent.</p>
<p class="DESC">Chaque
YAC512 n&eacute;cessite un
quad-OP amp pour les voltages de r&eacute;f&eacute;rence et les
&eacute;tages sample&amp;hold. Les sorties des &eacute;tages S&amp;H
sont "buff&eacute;ris&eacute;es" de nouveau par un troisi&egrave;me
ampli-OP, qui se comporte en filtre passe-bas, avant que le signal soit
dirig&eacute; sur les jacks audio&nbsp;.</p>
<p class="DESC">Notez
que les amplis-OP sont aliment&eacute;s par une source
sym&eacute;trique (+/- 12V). J'ai choisi ce voltage afin de pouvoir
utiliser la m&ecirc;me alimentation que celle requise pour le module <a href="mbhp_aout.html">MBHP_AOUT</a>&nbsp;. Les TL074 acceptent des voltages allant de +/-5V &agrave; +/-18V.
</p></dd></dl>

<dl>
<dt></dt><h2>  Disponibilt&eacute; </h2>
<dd>
<p class="DESC">Il n'est plus tr&eacute;s courant&nbsp;de trouver des
distributeurs qui proposent encore des YMF262/YAC512 et qui acceptent
de les vendre en
petites quantit&eacute;s (-&gt; essayez <a href="http://www.ic-distributors.com/HTML_ICD_Y.shtml" target="_blank">ce site</a>). Cependant, la communaut&eacute; MIDIbox a d&eacute;j&agrave; organis&eacute; un achat group&eacute; (<a href="https://www.midibox.org/forum/index.php?topic=3696.0">voir ce post sur le Forum</a>), et de futures commandes sont toujours possibles si suffisament de MIDIboxers sont int&eacute;ress&eacute;s.</p>
<p class="DESC">L'autre
moyen d'obtenir ces chipsets, c'est de les "cannibaliser" sur des
vieilles cartes son. C'est comme &ccedil;a que je me suis
procur&eacute; les chips pour le prototype - j'ai achet&eacute;
quelques vieilles cartes son sur <a href="https://www.ebay.com" target="_blank">Ebay</a>
pour environ 1 EUR chaque (les gens ne savent pas ce qu'ils perdent
;-)) et j'ai d&eacute;ssoud&eacute; les chips SMD (Surface
Mount Device) comme d&eacute;crit plus bas. Par contre, les
vendeurs ne sp&eacute;cifie pas si la carte embarque un chipset
OPL3 ou non, mais parfois il est possible de trouver cette information
quelque part sur le net. Voici une liste de cartes qui disposent des
chipsets recherch&eacute;s:<br>
</p><ul class="CL">
<li>Creative Soundblaster Pro II (or Soundblaster Pro 2)</li>
<li>Creative Soundblaster 16 (pas la version VALUE&nbsp;!)</li>
<li>Creative Soundblaster Pro SCSI</li>
<li>Creative Vibra 16 (CT2260)</li>
      <li>Creative Vibra 16 (CT2810)</li>
      <li>Creative Vibra 16 PnP (CT2890)</li>
<li>Media Vision Pro AudioSpectrum 16</li>
<li>Media Vision Jazz 16</li>
<li>Media Vision PAS16 LMSI 1992 (IXW-PAS16P)</li>
<li>Turtle Beach Tropez Rev 2.0</li>
<li>ESS AudioDrive</li>
<li>Aztech Sound Galaxy</li>
<li>Aztech Sound Galaxy Washington 16</li>
<li>Aztech Sound Galaxy Nova 16</li>
<li>Aztech AZT2316-S</li>
<li>Mozart ISA</li>
<li>Mediamagic ISP-16</li>
</ul><p></p>
<p class="DESC">Cartes NE DISPOSANT PAS du chipset OPL3&nbsp;:<br>
</p><ul class="CL">
<li>Creative Soundblaster 1.0, 1.5, 2.0, Pro</li>
<li>Creative Soundblaster 16 VALUE (PNP)</li>
<li>all new soundcards which are produced today</li>
<li>all PCI soundcards (search for ISA cards)</li>
</ul>
<p></p>
<p class="INFO">Tenez-moi inform&eacute; si vous trouvez ce chipset sur d'autre cartes son!</p>
</dd>
</dl>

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
<td class="TABCOLOR2"><i>MBHP_OPL3_V1</i></td>
<td class="TABCOLOR2"><a href="mbhp/mbhp_opl3.pdf">mbhp_opl3.pdf</a></td>
<td class="TABCOLOR2"><a href="mbhp/mbhp_opl3_v1b.brd">mbhp_opl3_v1.brd</a></td>
<td class="TABCOLOR2"><a href="mbhp/mbhp_opl3_v1b.png">mbhp_opl3_v1.gif</a></td>
</tr>
</tbody></table></dd>
<dd><table border="0" cellpadding="0" cellspacing="5" width="100%">
<tbody><tr>
<td colspan="4" class="TABCOLOR1"><span class="fs-medium">Informations compl&eacute;mentaires</span></td>
</tr>
<tr>
<td class="TABCOLOR1"><span class="fs-small"><strong>Fichiers</strong></span></td>
<td class="TABCOLOR1"><span class="fs-small"><strong>Taille</strong></span></td>
<td class="TABCOLOR1" nowrap="nowrap"><span class="fs-small"><strong>Description</strong></span></td>
</tr>
<tr>
<td class="TABCOLOR2"><a href="mbhp/mbhp_opl3_orderlist.txt">mbhp_opl3_orderlist.txt</a></td>
<td class="TABCOLOR2">1k</td>
<td class="TABCOLOR2">Liste de commande chez <a href="https://www.reichelt.de/" target="_blank">Reichelt</a>&nbsp;</td>
</tr>
<tr>
<td class="TABCOLOR2"><a href="mbhp/mbhp_opl3_interconnections.pdf">mbhp_opl3_interconnections.pdf</a></td>
<td class="TABCOLOR2">7k</td>
<td class="TABCOLOR2">Diagramme des interconnections des modules CORE/OPL3</td>
</tr>
<tr>
<td class="TABCOLOR2"><a href="https://www.midibox.org/dokuwiki/doku.php?id=bipolar_12v_psu">bipolar_12v_psu</a></td>
<td class="TABCOLOR2">Wiki</td>
<td class="TABCOLOR2">Wiki article about bipolar PSUs (required to get a +/- 12V voltage)</td>
    </tr>
</tbody></table></dd>
</dl>

<dl>
<dt></dt><h2>  Guide de "D&eacute;ssoudage" </h2>
<dd>
</dd><dd><table cellpadding="0" cellspacing="0">
<tbody><tr>
<td><img src="mbhp/mbhp_opl3_desolder1.jpg" border="0" height="210" width="280" alt="D&eacute;ssouder les YMF262 et YAC512 d'une vieille carte Sound Blaster (ou compatible) est l'un des points les plus..."></td>
<td class="TABCOLOR2">D&eacute;ssouder les YMF262 et YAC512 d'une
vieille carte Sound Blaster (ou compatible) est l'un des points les
plus critique dans la r&eacute;alisation de ce projet, et requiert une
certaine pratique! Le moyen le plus simple que j'ai trouv&eacute;,
c'est d'utiliser un bout de c&acirc;ble de cuivre isol&eacute; (vous
pouvez en r&eacute;cup&eacute;rer&nbsp;sur une self ou un vieux
transformateur), et de le glisser sous les petites pattes SMD du chip.</td>
</tr>
<tr>
<td><img src="mbhp/mbhp_opl3_desolder2.jpg" border="0" height="210" width="280" alt="Ajoutez&nbsp;un peu de soudure sur les&nbsp; pins et retirez-la&nbsp;ensuite &agrave; l'aide d'une pompe &agrave; dessouder."></td>
<td class="TABCOLOR2">Ajoutez&nbsp;un peu de soudure sur les&nbsp; pins et retirez-la&nbsp;ensuite
&agrave; l'aide d'une pompe &agrave; dessouder. Vous aspirerez
du coup non seulement la soudure que vous venez d'ajouter, mais aussi
celle qui s'y trouvait d&eacute;j&agrave;. Vous pouvez maintenant tirer
doucement sur le c&acirc;ble de cuivre tout en chauffant au fur et
&agrave; mesure les pattes afin qu'elles se d&eacute;collent sans
dommages du PCB!<br>
Prenez votre temps, en faisant attention &agrave; ne pas faire chauffer de trop le chip.</td>
<td class="TABCOLOR2"></td>
</tr>
<tr>
<td><img src="mbhp/mbhp_opl3_desolder3.jpg" border="0" height="210" width="280" alt="Appliquez la m&ecirc;me m&eacute;thode pour le YAC512."></td>
<td class="TABCOLOR2">Appliquez la m&ecirc;me m&eacute;thode pour le YAC512.<br>Vous pouvez mettre au point votre m&eacute;thode en vous entra&icirc;nant sur d'autres chips SMD. <br>
Vraiment important (une fois de plus): ne pas faire trop chauffer les chips!</td>
<td class="TABCOLOR2"></td>
</tr>
</tbody></table></dd>
</dl>

<dl>
<dt></dt><h2>  Guide de Soudage </h2>
<dd>
</dd><dd><table cellpadding="0" cellspacing="0">
<tbody><tr>
<td><img src="mbhp/mbhp_opl3_1.jpg" border="0" height="210" width="280" alt="Commencez par souder les chips SMD sur la face inf&eacute;rieure du PCB."></td>
<td class="TABCOLOR2">Commencez par souder les chips SMD sur la face
inf&eacute;rieure du PCB. D&eacute;posez juste un peu de soudure sur
chacune des pattes, en prenant garde &agrave; ce qu'il n'y ait pas de
surplus entre elles(!), Placez le chip sur le PCB et chauffez
rapidement chaque patte.<br><b>Note:</b> un fer &agrave; souder avec une panne tr&eacute;s fine est vraiment n&eacute;cessaire ici!</td>
</tr>
<tr>
<td><img src="mbhp/mbhp_opl3_2.jpg" border="0" height="210" width="280" alt="Le second chip YAC512 est optionnel, il permet de disposer de deux canaux audio suppl&eacute;mentaires."></td>
<td class="TABCOLOR2">Le second chip YAC512 est optionnel, il permet de
disposer de deux canaux audio suppl&eacute;mentaires. Sur une carte son
Sound Blaster classique, vous ne trouverez qu'un seul YAC512, ce qui
veux dire que vous devez en acheter deux si vous voulez quatre canaux
audio. Si vous ne poss&eacute;dez qu'un seul chip, laissez simplement
les pads du PCB pour le second YAC512 ouverts.</td>
</tr>
<tr>
<td><img src="mbhp/mbhp_opl3_3.jpg" border="0" height="210" width="280" alt="Ajoutez maintenant les 8 ponts sur l'autre face du PCB."></td>
<td class="TABCOLOR2">Ajoutez maintenant les 8 ponts sur l'autre face du PCB.</td>
</tr>
<tr>
<td><img src="mbhp/mbhp_opl3_4.jpg" border="0" height="210" width="280" alt="Montez tous les composants, except&eacute;s les&nbsp;TL074, vous devez avant v&eacute;rifier les voltages: Connectez tout..."></td>
<td class="TABCOLOR2">Montez tous les composants, except&eacute;s
les&nbsp;TL074, vous devez avant v&eacute;rifier les voltages:
Connectez tout d'abord l'alimentation +5V prise sur J2 du module CORE
et v&eacute;rifiez que la LED verte s'&eacute;claire. Si ce n'est pas
le cas, vous avez probablement un court-circuit sur le PCB! Retirez <b>imm&eacute;diatement</b> l'alimentation et v&eacute;rifiez visuellement pour d&eacute;tecter les erreurs.<br>Connectez ensuite l'alimentation +12V/-12V&nbsp;. Si la LED devient plus brillante, d&eacute;branchez <b>imm&eacute;diatement</b>
l'alimentation et cherchez les erreurs dans vos soudures. Mesurez les
voltages aux pins 4 et 11 des TL074 (voir le sch&eacute;ma).</td>
</tr>
<tr>
<td><img src="mbhp/mbhp_opl3_5.jpg" border="0" height="218" width="280" alt="Pour finir, d&eacute;connectez les alimentations, installez les TL074s dans leurs supports, et terminez les connections avec..."></td>
<td class="TABCOLOR2">Pour finir, d&eacute;connectez les alimentations,
installez les TL074s dans leurs supports, et terminez les connections
avec le module CORE comme indiqu&eacute; dans le fichier&nbsp;<a href="http://www.ucapps.de/mbhp/mbhp_opl3_interconnections.pdf">mbhp_opl3_interconnections.pdf</a>
.<br>Vous trouverez &agrave; la section <a href="mios_download.html">MIOS Download</a>
un programme pour tester votre module et les interconnections (suivez
les instructions du fichier main.asm). Ce programme permet
&eacute;galement de g&eacute;n&eacute;rer un signal test &agrave; 1kHz
sur&nbsp;les 4 canaux audio.</td>
</tr>
</tbody></table></dd>
</dl>

<!-- FOOTER -->
