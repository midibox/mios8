<!-- HEADER 3 MIDIbox SID -->

# MIDIbox SID "Control Surface"

### Date de Cr&eacute;ation: 2003

<div><img src="midibox_sid_cs/mini_unit.jpg" height="233" width="550"></div>

La MIDIbox SID "Control surface" a pour but
de permettre une navigation ergonomique dans les menus de
l'application, afin d'avoir acc&eacute;s rapidement &agrave; tous les
param&egrave;tres &eacute;ditables. Elle est tr&eacute;s peu gourmande
en m&eacute;moire et laisse suffisament de ressources pour la
programmation de fonction d&eacute;di&eacute;es &agrave;
l'&eacute;dition des sons. Cette surface de Contr&ocirc;le supporte
diff&eacute;rentes configurations mat&eacute;rielles, permettant ainsi
&agrave; l'utilisateur de d&eacute;cider quelle somme investir dans son
synth&eacute;tiseur SID.

Si vous n'avez pas encore lu la page de [pr&eacute;sentation du MIOS](mios.html),
je vous recommande de le faire avant tout, car l'unit&eacute; de
Contr&ocirc;le n'est support&eacute;e qu'avec la version PIC18F de la
MIDIbox SID. Il n'existe aucun moyen de r&eacute;aliser cette
derni&egrave;re autour d'un Core &eacute;quip&eacute; d'un PIC16F,
cette s&eacute;rie de chip ayant de trop faibles performances. Les
modules CORE avec un PIC16F ne peuvent donc &ecirc;tre utilis&eacute;s
que pour r&eacute;aliser un module sonore sans interface et uniquement
pilotable via MIDI. Une future version permettra de piloter gr&acirc;ce
&agrave; l'option [MIDIbox link](midibox_link.html)
des modules COREs PIC16F (et PIC18F) depuis la Control Surface PIC18F.

<!-- TOC -->

## Historique:

- [**Step A:**](midibox_sid_cs.html) *termin&eacute;*
  \- une unit&eacute; de contr&ocirc;le avec quelques boutons de
  navigation et un encodeur rotatif (datawheel) optionnel pour
  l'entr&eacute;e des donn&eacute;es.
- [**Step B:**](midibox_sid_csB.html)&nbsp;*termin&eacute;* - offre la possibilit&eacute; de piloter 4 SIDs depuis la Control Surface
- [**Step C:**](midibox_sid_csC.html)&nbsp;*termin&eacute;* - la [surface](midibox_sid/mbsid_surface4.gif) [de contr&ocirc;le](midibox_sid/mbsid_surface4.gif) [compl&egrave;te](midibox_sid/mbsid_surface4.gif)

## Options Mat&eacute;rielles

Actuellement,&nbsp;les options suivantes sont
propos&eacute;es. En fonction de vos choix, vous devez configurer votre
MIDIbox SID en &eacute;ditant le fichier **main.asm**, pr&eacute;sent dans [le code source de l'application](mios_download.html):
- **LCD** **2x40**  <img src="midibox_sid_cs/2x40.gif" alt="2x40 option" height="38" width="482">\
  Avec encodeur rotatif ([2x40_enc.pdf](midibox_sid_cs/2x40_enc.pdf)) ou boutons Inc/Dec ([2x40_b.pdf](midibox_sid_cs/2x40_b.pdf)), un bouton MENU et 10 boutons de s&eacute;lection.
- **LCD** **2x20** <img src="midibox_sid_cs/2x20.gif" alt="2x20 option" height="38" width="242">\
  Avec encodeur rotatif&nbsp;([2x20_enc.pdf](midibox_sid_cs/2x20_enc.pdf))&nbsp;ou boutons Inc/Dec ([2x20_b.pdf](midibox_sid_cs/2x20_b.pdf)),&nbsp;un bouton MENU et 5 boutons de s&eacute;lection.
- **2x16 LCD** <img src="midibox_sid_cs/2x16.gif" alt="2x16 option" height="38" width="194">\
  Avec encodeur rotatif&nbsp;([2x16_enc.pdf](midibox_sid_cs/2x16_enc.pdf))&nbsp;ou boutons Inc/Dec ([2x16_b.pdf](midibox_sid_cs/2x16_b.pdf)),&nbsp;un bouton MENU et 4 boutons de s&eacute;lection.

J'ai d&eacute;cid&eacute; d'utiliser un LCD 2x20 LCD pour ma Surface de Contr&ocirc;le,
car un LCD 2x40 serait trop grand pour la fa&ccedil;ade, et de plus pas
forc&eacute;ment n&eacute;cessaire avec les encodeurs
suppl&eacute;mentaires . M&ecirc;me avec la surface de contr&ocirc;le
compl&egrave;te, l'unit&eacute; d'&eacute;dition (encodeurs, LCD,
boutons de s&eacute;lection) reste utile, notament pour &eacute;diter
les wavetables et pour configurer quelques options
(canal MIDI, num&eacute;ro de patch&nbsp;, nom de patch, etc...)

## Navigation dans les Menus

La navigation dans les menus est librement
inspir&eacute;e des fonctionnalit&eacute;s offertes pour
contr&ocirc;ler les VST par la Logic Control, et de la gestion des
menus de ma calculatrice HP48&nbsp; ;-)
<table cellpadding="0" cellspacing="20">
  <tbody><tr>
    <td><img src="midibox_sid_cs/nav1.gif" height="38" width="242" alt="Un curseur clignotant (lentement) vous indique le param&egrave;tre actuellement s&eacute;lectionn&eacute;."></td>
    <td class="gap"></td>
    <td><span class="NORM">Un curseur clignotant (lentement) vous indique le param&egrave;tre actuellement s&eacute;lectionn&eacute;. Ici: OSC</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/nav2.gif" height="38" width="242" alt="Si le param&egrave;tre qui doit &ecirc;tre &eacute;dit&eacute; n'est pas visible &agrave; l'&eacute;cran, vous pouvez faire..."></td>
    <td class="gap"></td>
    <td><span class="NORM">Si
le param&egrave;tre qui doit &ecirc;tre &eacute;dit&eacute; n'est pas
visible &agrave; l'&eacute;cran, vous pouvez faire d&eacute;filer la
liste des param&egrave;tres avec l'encodeur rotatif&nbsp; <i>(ou les
boutons Inc/Dec - par la suite il ne sera plus rappell&eacute; que
l'encodeur peut &ecirc;tre remplac&eacute; par deux boutons&nbsp;)</i></span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/nav3.gif" height="38" width="242" alt="L'encodeur fait d&eacute;filer les param&egrave;tres un par un..."></td>
    <td class="gap"></td>
    <td><span class="NORM">L'encodeur fait d&eacute;filer les param&egrave;tres un par un...</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/nav4.gif" height="38" width="242" alt="...jusqu'&agrave; ce que le dernier soit visible"></td>
    <td class="gap"></td>
    <td><span class="NORM">...jusqu'&agrave; ce que le dernier soit visible</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/nav5.gif" height="38" width="242" alt="Une fois que vous avez trouver votre param&egrave;tre, appuyez simplement sur le boutons de s&eacute;lection correspondant..."></td>
    <td class="gap"></td>
    <td><span class="NORM">Une
fois que vous avez trouver votre param&egrave;tre, appuyez simplement
sur le boutons de s&eacute;lection correspondant pour activer le mode
Edit.</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/nav6.gif" height="38" width="242" alt="Editer la valeur avec l'encodeur."></td>
    <td class="gap"></td>
    <td><span class="NORM">Editer la valeur avec l'encodeur.</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/nav7.gif" height="38" width="242" alt="Vous pouvez appuyer &agrave; n'importe quel moment sur un bouton de s&eacute;lection si vous souhaitez &eacute;diter un..."></td>
    <td class="gap"></td>
    <td><span class="NORM">Vous
pouvez appuyer &agrave; n'importe quel moment sur un bouton de
s&eacute;lection si vous souhaitez &eacute;diter un autre
param&egrave;tre.</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/nav8.gif" height="38" width="242" alt="Appuyez ensuite sur le bouton Menu pour quitter le mode Edit."></td>
    <td class="gap"></td>
    <td><span class="NORM">Appuyez ensuite sur le bouton Menu pour quitter le mode Edit.</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/main1.gif" height="38" width="242" alt="Appuyez de nouveau sur le bouton Menu pour acc&eacute;der au Menu suivant."></td>
    <td class="gap"></td>
    <td><span class="NORM">Appuyez de nouveau sur le bouton Menu pour acc&eacute;der au Menu suivant.</span></td>
  </tr>
</tbody></table>

## Description des Param&egrave;tres

Voici une&nbsp;pr&eacute;sentation rapide des
param&egrave;tres d'&eacute;dition des noms disponibles. Notez que les
versions &agrave; venir de la MIDIbox SID proposerons probablement des
options dont vous ne trouverez pas la description ici!
<table cellpadding="0" cellspacing="20">
  <tbody><tr>
    <td><img src="midibox_sid_cs/main1.gif" height="38" width="242" alt="Depuis la page principale, vous pouvez choisir d'acc&eacute;der &agrave; diff&eacute;rents sous-menus: OSC (oscillateurs)..."></td>
    <td class="gap"></td>
    <td><span class="NORM">Depuis la page principale, vous pouvez choisir d'acc&eacute;der &agrave; diff&eacute;rents sous-menus: <b>OSC</b> (oscillateurs), <b>FIL</b> (filtres), <b>LFO</b> (low frequency oscillators/oscillateur basse fr&eacute;quence), <b>ENV</b> (enveloppes), <b>MOD</b> (modulation matrix/matrice de modulation), ...</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/main2.gif" height="38" width="242" alt="WT (wavetables/tables d'ondes), CFG (configuration), SAV (sauvegarde des patchs)"></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>WT</b> (wavetables/tables d'ondes), <b>CFG</b> (configuration), <b>SAV</b> (sauvegarde des patchs)</span></td>
  </tr>
</tbody></table>

## Sous-menu OSC

<table cellpadding="0" cellspacing="20">
  <tbody><tr>
    <td><img src="midibox_sid_cs/osc1.gif" height="38" width="242" alt="OSC s&eacute;lectionne le(s) oscillateur(s)."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>OSC</b>
s&eacute;lectionne le(s) oscillateur(s). Les param&egrave;tres de
droite sont ceux de l'oscillateur s&eacute;lectionn&eacute;. Si
plusieurs oscillateurs sont s&eacute;lectionn&eacute;s, seules les
valeurs du premier sont affich&eacute;es, mais les changements de
valeur affecteront tous les Osc. s&eacute;lectionn&eacute;s.<br><b>WAV</b> : Waveform (forme d'onde)<br>
<b>S/R</b> : Sync/Ringmodulation<br>
<b>Del</b> : Delay<b><br>
Atk</b> : Attack</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/osc2.gif" height="38" width="242" alt="Dec Decay, Sus Sustain, Rel Release, PRnl Pitch Range, Trn Transpose"></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Dec</b> Decay, <b>Sus</b> Sustain, <b>Rel</b> Release, <b>PRnl</b> Pitch Range, <b>Trn</b> Transpose</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/osc3.gif" height="38" width="242" alt="Trn Transpose, Fin Finetune, Por Portamento Rate, Arp Arpeggiator Rate, PW Pulsewidth"></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Trn</b> Transpose, <b>Fin</b> Finetune, <b>Por</b> Portamento Rate, <b>Arp</b> Arpeggiator Rate, <b>PW</b> Pulsewidth</span></td>
  </tr>
</tbody></table>

## Sous-menu FIL (Filtres)

<table cellpadding="0" cellspacing="20">
  <tbody><tr>
    <td><img src="midibox_sid_cs/fil1.gif" height="38" width="242" alt="Chn : canaux assign&eacute;s aux filtres, Cut Cutoff Frequency, Res Resonance, Mod Mode (L: Lowpass, B: Bandpass, H Highpass)"></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Chn</b> : canaux assign&eacute;s aux filtres, <b>Cut</b> Cutoff Frequency, <b>Res</b> Resonance, <b>Mod</b> Mode (<b>L</b>: Lowpass, <b>B</b>: Bandpass, <b>H</b> Highpass)</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/fil2.gif" height="38" width="242" alt="Ext permet d'activer le filtre pour l'entr&eacute;e audio, 3Of d&eacute;sactive le troisi&egrave;me oscillateur."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Ext</b> permet d'activer le filtre pour l'entr&eacute;e audio, <b>3Of</b> d&eacute;sactive le troisi&egrave;me oscillateur.</span></td>
  </tr>
</tbody></table>

## Sous-menu LFO

<table cellpadding="0" cellspacing="20">
  <tbody><tr>
    <td><img src="midibox_sid_cs/lfo1.gif" height="38" width="242" alt="LFO permet de s&eacute;lectionner l'un des 6 LFOs, Wav s&eacute;lectionne sa forme d'onde (Sin sine, Tri Triangle, Saw Saw..."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>LFO</b> permet de s&eacute;lectionner l'un des 6 LFOs, <b>Wav</b> s&eacute;lectionne sa forme d'onde (<b>Sin</b> sine, <b>Tri</b> Triangle, <b>Saw</b> Saw, <b>Pul</b> Pulse), <b>Rte</b> LFO rate (vitesse), <b>Dep</b> LFO depth (intensit&eacute;), <b>Syn</b> synchronisation au &eacute;v&egrave;nements de note (le LFO red&eacute;marre &agrave; chaque note)&nbsp; (<b>no</b>: LFO libre, <b>All</b>: &agrave; chaque note, <b>Asn</b>: aux notes assign&eacute;es au m&ecirc;me canal)</span></td>
  </tr>
</tbody></table>

## Sous-menu ENV

<table cellpadding="0" cellspacing="20">
  <tbody><tr>
    <td><img src="midibox_sid_cs/env1.gif" height="38" width="242" alt="ENV permet de s&eacute;lectionner l'une des deux enveloppes"></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>ENV</b> permet de s&eacute;lectionner l'une des deux enveloppes</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/env2.gif" height="38" width="242" alt="Dep: intensit&eacute;, Atk Attack, Dec Decay, Sus Sustain, Rel Release"></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Dep</b>: intensit&eacute;, <b>Atk</b> Attack, <b>Dec</b> Decay, <b>Sus</b> Sustain, <b>Rel</b> Release</span></td>
  </tr>
</tbody></table>

## Sous-menu MOD

<table cellpadding="0" cellspacing="20">
  <tbody><tr>
    <td><img src="midibox_sid_cs/mod1.gif" height="38" width="242" alt="Mod permet de s&eacute;lectionner le param&egrave;tre cible affect&eacute; par la modulation: O[123]P: pitch des OSC..."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Mod</b> permet de s&eacute;lectionner le param&egrave;tre cible affect&eacute; par la modulation: <b>O[123]P: </b></span><span class="NORM">pitch</span><span class="NORM"> des OSC 1/2/3&nbsp;, <b>O[123]W:&nbsp;</b> </span><span class="NORM">pulsewidth</span><span class="NORM"> des OSC1/2/3&nbsp;, <b>Fil</b>: filtre</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/mod2.gif" height="38" width="242" alt="Les param&egrave;tres E1, E2 (enveloppes 1 et 2), L1, L2, L3, L4, L5, L6 (LFO 1 &agrave; 6) vous permettent d'affecter ou..."></td>
    <td class="gap"></td>
    <td><span class="NORM">Les param&egrave;tres <b>E1</b>, <b>E2</b> (enveloppes 1 et 2), <b>L1</b>, <b>L2</b>, <b>L3</b>, <b>L4</b>, <b>L5</b>, <b>L6</b>
(LFO 1 &agrave; 6) vous permettent d'affecter ou non ces sources de
modulation au param&egrave;tre cible pr&eacute;c&eacute;demment
s&eacute;lectionn&eacute;.</span></td>
  </tr>
</tbody></table>

## Sous-menu WT (Wave Tables)

<table cellpadding="0" cellspacing="20">
  <tbody><tr>
    <td><img src="midibox_sid_cs/wt2.gif" height="38" width="242" alt="Pos permet de s&eacute;lectionner le pas &agrave; &eacute;diter, Mod le mode pour ce pas (Ply: Play/jou&eacute;, Jmp..."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Pos</b> permet de s&eacute;lectionner le pas &agrave; &eacute;diter, <b>Mod</b> le mode pour ce pas (<b>Ply</b>: Play/jou&eacute;, <b>Jmp</b>: Jump/saut&eacute;, <b>End</b> end/fin). <b>#1</b>, <b>#2</b> et <b>#3</b>: &eacute;ditez ici la valeur des trois param&egrave;tres affect&eacute;s, pour ce pas.</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/wt3.gif" height="38" width="242" alt="Rte Rate (vitesse) de la table d'onde, CC1-3:&nbsp;s&eacute;lectionnez ici les num&eacute;ros de CC affect&eacute;s par le..."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Rte</b> Rate (vitesse) de la table d'onde, <b>CC1-3:&nbsp;</b>s&eacute;lectionnez ici les num&eacute;ros de CC affect&eacute;s par le s&eacute;quenceur de table d'onde.</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/wt4.gif" height="38" width="242" alt="Note: comme il est difficile de se rappeller des num&eacute;ros de CC, le nom du CC correspondant s'affichera lorsque vous..."></td>
    <td class="gap"></td>
    <td><span class="NORM">Note:
comme il est difficile de se rappeller des num&eacute;ros de CC, le nom
du CC correspondant s'affichera lorsque vous &eacute;ditez cette
entr&eacute;e.</span></td>
  </tr>
</tbody></table>

## Sous-menu CFG (configuration)

<table cellpadding="0" cellspacing="20">
  <tbody><tr>
    <td><img src="midibox_sid_cs/cfg1.gif" height="38" width="242" alt="Chn: canal MIDI, Dev: Device ID (seule l'ID de la surface de contr&ocirc;le peut &ecirc;tre modifi&eacute; par ce menu!)..."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>Chn</b>: canal MIDI, <b>Dev</b>: Device ID (seule l'ID de la surface de contr&ocirc;le peut &ecirc;tre modifi&eacute; par ce menu!), <b>Nam</b> Nom du Patch, <b>Vol</b> volume, <b>Ply</b> Play mode (<b>Mon</b> mono, <b>Leg</b> legato, <b>WTS</b> uniquement les notes jou&eacute;es par le </span><span class="NORM">s&eacute;quenceur</span><span class="NORM"> Wavetable&nbsp;, <b>Pol</b> Poly)</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/cfg2.gif" height="38" width="242" alt="SuK: SusKey on/off."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>SuK</b>: SusKey on/off.<br>
<b>Clk</b>: Clock, sources de synchro (<b>Int</b> toutes les param&egrave;tres cibles synchronis&eacute; en interne, ou (combinaisons des valeurs suivantes): <b>W:</b> Wavetable, <b>L:</b> LFOs, <b>E:</b> Envelopes, pour synchro externe de ces modulations).<br>
<b>VCC</b>: num&eacute;ro de CC assign&eacute; &agrave; la v&eacute;locit&eacute;, <b>VIn</b>:Valeur initiale, <b>VDp</b>: intensit&eacute;</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/cfg3.gif" height="38" width="242" alt="MCC:&nbsp;num&eacute;ro de CC assign&eacute; &agrave; la molette de modulation, MIn&nbsp;Valeur initiale, MDp Depth..."></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>MCC</b>:&nbsp;</span><span class="NORM">num&eacute;ro de CC assign&eacute; &agrave; la molette de modulation</span><span class="NORM">, <b>MIn</b>&nbsp;</span><span class="NORM">Valeur initiale</span><span class="NORM">, <b>MDp</b> Depth (intensit&eacute;), <b>ACC</b>&nbsp;</span><span class="NORM"></span><span class="NORM">num&eacute;ro de CC assign&eacute; &agrave; l'</span><span class="NORM">aftertouch, <b>MIn</b>&nbsp;</span><span class="NORM">Valeur initiale</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/cfg4.gif" height="38" width="242" alt="ADp intensit&eacute; de l'Aftertouch"></td>
    <td class="gap"></td>
    <td><span class="NORM"><b>ADp</b> intensit&eacute; de l'Aftertouch</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/cfg5.gif" height="38" width="242" alt="Lorsque vous s&eacute;lectionnez Nam, une nouvelle page s'affiche, vous permettant d'&eacute;diter le nom du Patch."></td>
    <td class="gap"></td>
    <td><span class="NORM">Lorsque vous s&eacute;lectionnez <b>Nam</b>, une nouvelle page s'affiche, vous permettant d'&eacute;diter le nom du Patch.</span></td>
  </tr>
</tbody></table>

## Page Principale

<table cellpadding="0" cellspacing="20">
  <tbody><tr>
    <td><img src="midibox_sid_cs/top1.gif" height="38" width="242" alt="Appuyez deux fois sur la touche Enter pour revenir &agrave; la page principale."></td>
    <td class="gap"></td>
    <td><span class="NORM">Appuyez
deux fois sur la touche Enter pour revenir &agrave; la page principale.
Vous pouvez alors s&eacute;lectionner les patchs. Informations
affich&eacute;es: <b>P</b> Num&eacute;ro de Patch, <b>C</b> canal MIDI, <b>1234</b> SIDs s&eacute;lectionn&eacute;s</span></td>
  </tr>
  <tr>
    <td><img src="midibox_sid_cs/top2.gif" height="38" width="242" alt="Note: le num&eacute;ro de Patch ainsi que les param&egrave;tres modifi&eacute;s seront envoy&eacute;s &agrave; tous..."></td>
    <td class="gap"></td>
    <td><span class="NORM">Note:
le num&eacute;ro de Patch ainsi que les param&egrave;tres
modifi&eacute;s seront envoy&eacute;s &agrave; tous les&nbsp;SIDs
s&eacute;lectionn&eacute;s</span></td>
  </tr>
</tbody></table>

## Ce n'est pas assez pour vous?

[...alors continuez par l&agrave;...](midibox_sid_csB.html)

<!-- FOOTER -->
