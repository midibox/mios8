<!-- HEADER 3 MBHP AOUT Module -->

# MIDIbox Hardware Platform, Le Module AOUT

<div><img src="mbhp/mbhp_aout_main.jpg" height="390" width="600"></div>

Le module
AOUT fournit 8 sorties "Control Voltage" (CV) d'une
r&eacute;solution de 12 bit et 2 sorties "Gate". Le
module vous permet de contr&ocirc;ler avec votre MIDIbox des
synth&eacute;tiseurs analogiques et/ou des p&eacute;riph&eacute;riques
d'effets disposant d'entr&eacute;es gate et/ou CV.
<dl>
<dt></dt><h2>  T&eacute;l&eacute;chargements </h2>
<dd>
</dd><dd><p class="DESC"><span class="fs-medium">Les mod&egrave;les de PCB peuvent &ecirc;tre ouverts, modifi&eacute;s et convertis avec</span><span class="fs-medium">&nbsp;<a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a></span></p>

<!-- TABLE files bold=0 -->
! Module | Sch&eacute;ma | Layout | Aper&ccedil;u
<i>MBHP_AOUT_V1</i> | <a href="mbhp/mbhp_aout.pdf">mbhp_aout.pdf</a> | <a href="mbhp/mbhp_aout_v1.brd">mbhp_aout_v1.brd</a> | <a href="mbhp/mbhp_aout_v1.gif">mbhp_aout_v1.gif</a>
<!-- /TABLE -->
</dd>
<dd>
<!-- TABLE files bold=0 -->
# Informations compl&eacute;mentaires
! Fichiers | taille | Description
<a href="mbhp/mbhp_aout_orderlist.txt">mbhp_aout_orderlist.txt</a> | 1k | liste de commande chez <a href="https://www.reichelt.de/" target="_blank">Reichelt</a>&nbsp;
<a href="https://www.midibox.org/dokuwiki/doku.php?id=bipolar_12v_psu">bipolar_12v_psu</a> | Wiki | Wiki article about bipolar PSUs (required to get a +/- 12V voltage)
<a href="mbhp/mbhp_aout_balanced_cv.pdf">mbhp_aout_balanced_cv.pdf</a> | 2k | extension pour une sortie sym&eacute;trique, par exemple pour un CV de -5V/+5V
<!-- /TABLE -->
</dd>
</dl>

<dl>
<dt></dt><h2>  Connections avec module CORE </h2>
<dd>
</dd><dd><p class="INFO">Les projets suivants supportent le module
MBHP_AOUT&nbsp; - en g&eacute;n&eacute;ral le MAX525 doit &ecirc;tre
connect&eacute; au port J10 du module CORE, mais certaines applications
requi&egrave;rent une connection diff&eacute;rente si J10 est partag&eacute;
avec d'autres modules:<br>
</p><dl>
<dd></dd></dl>
<!-- TABLE files bold=0 -->
! Schematic | AOUT:J1:CS | AOUT:J1:SI | AOUT:J1:SC
<a href="midibox_cv/mbcv_aout_interconnections.pdf">AOUT Example</a> | <strong>CORE:J10:SO (RC5)</strong> | <strong>CORE:J10:RC (RC4)</strong> | <strong>CORE:J10:MD (RD5)</strong>
<a href="midibox_cv/mbcv_aout_interconnections.pdf">MIDIbox CV</a> | <strong>CORE:J10:SO (RC5)</strong> | <strong>CORE:J10:RC (RC4)</strong> | <strong>CORE:J10:MD (RD5)</strong>
<a href="midibox_sid/mbsid_aout_interconnections.pdf">MIDIbox SID</a> | <strong>CORE:J6:SI (RC3)</strong> | <strong>CORE:J6:SC (RC1)</strong> | <strong>CORE:J6:RC (RC0)</strong>
<a href="midibox_fm/mbfm_aout_interconnections.pdf">MIDIbox FM</a> | <strong>CORE:J6:SI (RC3)</strong> | <strong>CORE:J6:SC (RC1)</strong> | <strong>CORE:J6:RC (RC0)</strong>
<a href="midibox_seq/mbseq_aout_interconnections.pdf">MIDIbox SEQ</a> | <strong>CORE:J10:SO (RC5)</strong> | <strong>CORE:J14 (RD4)</strong> | <strong>CORE:J10:MD (RD5)</strong>
<a href="midibox/mb64_aout_interconnections.pdf">MIDIbox64 (*)</a> | <strong>CORE:J10:SO (RC5)</strong> | <strong>CORE:J10:RC (RC4)</strong> | <strong>CORE:J8:SO (RD0)</strong>
<a href="midibox16e.html">MIDIbox64E</a> | planned |  | 
<!-- /TABLE -->
<p class="INFO">(*) la MIDIbox64 prend aussi en charge le module <a href="mbhp_shx8.html">MBHP_SHX8</a> pour avoir jusqu'&agrave; 64 sorties CV.
</p></dd></dl>

<dl>
<dt></dt><h2>  Guide de soudage </h2>
<dd>
</dd><dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_aout_1.jpg" height="213" width="280" alt="Commencez par souder les 3 ponts , ces derniers vous &eacute;vitent d'avoir &agrave; r&eacute;aliser un pcb double-face..."> | Commencez par souder les 3 ponts , ces derniers vous &eacute;vitent d'avoir &agrave; r&eacute;aliser un pcb double-face (2-layer). Utilisez pour cela le reste des pattes de vos r&eacute;sistances et condensateurs que vous avez d&eacute;j&agrave; mont&eacute;s, et attendez d'avoir fini tous vos modules avant de les jeter! :-)
<img src="mbhp/mbhp_aout_2.jpg" height="210" width="280" alt="Montez le &quot;shunt&quot; MAX6007B du c&ocirc;t&eacute; piste du PCB."> | Montez le "shunt" MAX6007B du c&ocirc;t&eacute; piste du PCB. Prenez garde &agrave; ce qu'il ne chauffe pas trop lors du soudage!
<img src="mbhp/mbhp_aout_3.jpg" height="219" width="280" alt="Montez tous les composants &agrave; l'exception des ICs et v&eacute;rifiez les tensions d'alimentation (voir sch&eacute;ma)."> | Montez tous les composants &agrave; l'exception des ICs et v&eacute;rifiez les tensions d'alimentation (voir <a href="mbhp/mbhp_aout.pdf">sch&eacute;ma</a>).<br>Installez ensuite les ICs dans leurs supports et mesurez &agrave; nouveau les voltages.<br>Connectez le PCB &agrave; votre MIDIbox - les pins de connection d&eacute;pendent de votre application - voir plus haut. Il peut &ecirc;tre utile de commencer avec l'application <a href="midibox_cv.html">MIDIbox CV</a> pour tester le module, avant de charger votre application, son fonctionnement est plus simple.
<!-- /TABLE -->
</dd>
</dl>

<!-- FOOTER -->
