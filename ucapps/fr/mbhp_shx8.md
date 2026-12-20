<!-- HEADER 3 MBHP SHX8 Module -->

# MIDIbox Hardware Platform, Le Module SHX8

<div><img src="mbhp/mbhp_shx8.jpg" height="377" width="600"></div>

Le module MBHP_SHX8 est une extention pour le module [MBHP_AOUT](mbhp_aout.html)
qui permets d'obtenir jusqu'&agrave;&nbsp; 64 sorties
CV&nbsp;. Il dispose de 8 chips Sample&Hold qui permetttent
un multiplexage des sorties du MAX525. Notez que ce module
n&eacute;cessite un support sp&eacute;cial de l'application qui
n'est pas toujours possible. Actuellement, seule la [MIDIbox64](midibox64.html) peut piloter ce module, avec dans le pire des cas 8 mS de latence! Un support de ce module par la [MIDIbox CV](midibox_cv.html) est pr&eacute;vu, avec une latence inf&eacute;rieure, mais sans le support des entr&eacute;es analogiques comme la MIDIbox64.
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
<td class="TABCOLOR2"><i>MBHP_SHX8_V1</i></td>
<td class="TABCOLOR2"><a href="mbhp/mbhp_shx8.pdf">mbhp_shx8.pdf</a></td>
<td class="TABCOLOR2"><a href="mbhp/mbhp_shx8_v1.brd">mbhp_shx8_v1.brd</a></td>
<td class="TABCOLOR2"><a href="mbhp/mbhp_shx8_v1.gif">mbhp_shx8_v1.gif</a></td>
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
<td class="TABCOLOR2"><a href="mbhp/mbhp_shx8_orderlist.txt">mbhp_shx8_orderlist.txt</a></td>
<td class="TABCOLOR2">1k</td>
<td class="TABCOLOR2">Liste de commande chez <a href="https://www.mouser.com/" target="_blank">Mouser</a></td>
</tr>
<tr>
<td class="TABCOLOR2"><a href="mbhp/mbhp_shx8_interconnections.pdf">mbhp_shx8_interconnections.pdf</a></td>
<td class="TABCOLOR2">9k</td>
<td class="TABCOLOR2">Diagramme de connection pour le module SHX8&nbsp;</td>
</tr>
</tbody></table></dd>
</dl>

<dl>
<dt></dt><h2>  Connections </h2>
<dd>
</dd><dd><p class="INFO">Les projets suivant supportent le module MBHP_SHX8:<br>
</p><dl>
<dd></dd></dl><table border="0" cellpadding="0" cellspacing="5" width="100%">
</table><table border="0" cellpadding="0" cellspacing="5" width="100%">
<tbody><tr>
<td class="TABCOLOR1"><span class="fs-small"><strong>Application</strong></span></td>
<td class="TABCOLOR1"><span class="fs-small"><strong>SHX8:J1:SO</strong></span></td>
<td class="TABCOLOR1"><span class="fs-small"><strong>SHX8:J1:SC</strong></span></td>
<td class="TABCOLOR1"><span class="fs-small"><strong>SHX8:J1:RC</strong></span></td>
</tr>
<tr>
<td class="TABCOLOR2"><a href="midibox64.html">MIDIbox64</a></td>
<td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J10:RC (RC4)</strong></span></td>
<td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J8:DO (RD0)</strong></span></td>
<td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J14 (RD4)</strong></span></td>
</tr>
<tr>
<td class="TABCOLOR2"><a href="midibox16e.html">MIDIbox64E</a></td>
<td class="TABCOLOR2" colspan="3"><span class="fs-small">En pr&eacute;vision</span></td>
</tr>
<tr>
<td class="TABCOLOR2"><a href="midibox_cv.html">MIDIbox CV</a></td>
<td class="TABCOLOR2" colspan="3"><span class="fs-small">En pr&eacute;vision</span></td>
</tr>
</tbody></table></dd>
</dl>

<dl>
<dt></dt><h2>  Guide de Soudage </h2>
<dd>
</dd><dd><table cellpadding="0" cellspacing="0">
<tbody><tr>
<td><img src="mbhp/mbhp_shx8_1.jpg" border="0" height="230" width="280" alt="Commencez par souder les 48 ponts (!), ces derniers vous &eacute;vitent d'avoir &agrave; r&eacute;aliser un pcb double-face..."></td>
<td class="TABCOLOR2">Commencez par souder les 48 ponts (!), ces derniers
vous &eacute;vitent d'avoir &agrave; r&eacute;aliser un pcb double-face
(2-layer). Utilisez pour cela le reste des pattes de vos
r&eacute;sistances et condensateurs que vous avez d&eacute;j&agrave;
mont&eacute;s, et attendez d'avoir fini tous vos modules avant de les
jeter! :-)</td>
</tr>
<tr>
<td><img src="mbhp/mbhp_shx8_2.jpg" border="0" height="251" width="280" alt="Montez tous les composants &agrave; l'exception des ICs et v&eacute;rifiez les tensions d'alimentation&nbsp;(voir..."></td>
<td class="TABCOLOR2">Montez tous les composants &agrave; l'exception des ICs et v&eacute;rifiez les tensions d'alimentation&nbsp;(voir <a href="mbhp/mbhp_shx8.pdf">sch&eacute;ma</a>.&nbsp;Installez ensuite les ICs dans leurs supports et mesurez &agrave; nouveau les voltages.</td>
</tr>
<tr>
<td><img src="mbhp/mbhp_shx8_3.jpg" border="0" height="198" width="280" alt="Connectez le PCB au module AOUT et &agrave; votre MIDIbox -&nbsp;les pins de connection d&eacute;pendent de votre..."></td>
<td class="TABCOLOR2">Connectez le PCB au module AOUT et &agrave; votre MIDIbox -&nbsp;les pins de connection d&eacute;pendent
de votre application,&nbsp;voir plus haut. Il peut &ecirc;tre utile de
commencer avec l'application <a href="midibox_cv.html">MIDIbox CV</a>&nbsp;pour tester le module, avant de charger votre application, son fonctionnement est plus simple.</td>
</tr>
</tbody></table></dd>
</dl>

<dl>
<dt></dt><h2>  Note </h2>
<dd>
<p class="INFO">Pour faire fonctionner le module, vous devez modifier
le setup de votre MIDIbox64. Ouvrez le fichier "main.asm" et changez
les options suivantes:</p><p>
</p><pre><tt><br>#define DEFAULT_ENABLE_AOUT 1<br>#define DEFAULT_NUMBER_AOUTS 8<br>#define DEFAULT_ENABLE_AMUX 1<br></tt></pre>
<p class="INFO">Recompilez ensuite l'application comme d&eacute;crit <a href="howto_tools_mpasm.html">ici</a>.</p><p>
</p></dd></dl>

<dl>
<dt></dt><h2>  Derni&egrave;res News </h2>
<dd>
<p class="INFO">Actuellement SmashTV (<a href="http://mbhp.coinoptech.com" target="_blank">http://mbhp.coinoptech.com</a>) travaille sur un nouveau layout avec moins de ponts (ou peut &ecirc;tre aucun)!</p>
</dd>
</dl>

<!-- FOOTER -->
