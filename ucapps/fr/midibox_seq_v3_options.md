<!-- HEADER 3 MIDIbox SEQ V3 Hardware Options -->

# MIDIbox SEQ V3

# Options Mat&eacute;rielles

<div><a href="midibox_seq/mbseq_v3_interconnections.pdf"><img src="midibox_seq/mbseq_v3_interconnections.gif" width="575" height="586"></a></div>

Voici quelques explications &agrave; propos des diff&eacute;rentes options mat&eacute;rielles support&eacute;es par la [MIDIbox SEQ V3](midibox_seq.html). La plupart de ces options sont configurables dans le fichier setup_mbseq_v3.asm lorsqu'elle ne sont pas activ&eacute;es par d&eacute;faut. Si vous changez une option, vous devez alors r&eacute;assembler votre application avant de l'uploader dans votre MIDIbox, la proc&eacute;dure est d&eacute;crite dans le tutoriel [MPASM](howto_tools_mpasm.html)

<!-- TOC -->

<dl>
  <dt><h2>  setup_*.asm </h2></dt>
  <dd>
   <p class="DESC">Deux setups pr&eacute;-configur&eacute;s sont disponibles dans l'archive  MIDIbox SEQ: setup_mbseq_v3.asm (configuration par d&eacute;faut de la MIDIbox SEQ V3) et setup_mbseq_tk.asm (ma propre configuration). Vous pouvez copier le fichier setup_mbseq_v3.asm vers un nouveau fichier.asm et l'adapter selon vos besoins. Ce setup pourra &ecirc;tre r&eacute;utilis&eacute; lors des mises &agrave; jour. L'ajout de nouveau param&egrave;tre sera signal&eacute; dans le fichier ChangeLog.</p>
  </dd>
</dl>

<dl>
  <dt>
    <h2>  Potars ou Encodeurs? </h2>
  </dt>
  <dd>
   <p class="DESC">A la diff&eacute;rence des versions pr&eacute;c&eacute;dentes de la  MIDIbox SEQ, la MIDIbox SEQ V3  supporte  pour l'interface utilisateur uniquement  16 encodeurs rotatif (potars sans fin) + 1 data wheel (le 17i&egrave;me encodeur).</p>
   <p class="DESC">Les potars analogiques ne sont plus support&eacute;s . En voici la raison: Si vous avez entendu  parfois dire  des potars qu'ils sont plus "vintage", "old style" ou font  plus&nbsp;"analogique", et qu'ils sont les plus adapt&eacute;s  pour faire des bonnes s&eacute;quences, cela tient plus de la  l&eacute;gende que d'autre chose! En r&eacute;alit&eacute;,  les potars  sont r&eacute;ellement utiles lorsqu'ils contr&ocirc;lent  directement  chacun un seul param&egrave;tre d'un mat&eacute;riel  analogique. Mais  dans le cas d'un s&eacute;quenceur MIDI, vous aurez besoin de  profiter  de fonctionnalit&eacute; comme le rappel total des  param&egrave;tres  (total recall) et le passage sans saut (jumpless switching) entre les  pistes, layers et patterns.</p>
   <p class="DESC">De plus, les pages menu de la MIDIbox SEQ V3 d&eacute;pendent plus souvent des encodeurs. La MIDIbox SEQ dispose d'une hi&eacute;rarchisation des menus &quot;horizontale&quot;, qui requiert que les param&egrave;tres puissent &ecirc;tre &eacute;dit&eacute;s directement - &agrave; l'aide des 16 encodeurs rotatifs.</p>
  </dd>
</dl>

<dl>
  <dt>
    <h2>  Boutons Inc/Dec ou Datawheel? </h2>
  </dt>
  <dd>
   <p class="DESC">Pour la navigation dans les menus et l'entr&eacute;e de donn&eacute;es, il est possible d'utiliser aussi bien des boutons  Inc/Dec et/ou la datawheel. La datawheel (encodeur rotatif avec un large capuchon) est &agrave; pr&eacute;f&eacute;rer pour l'&eacute;dition de param&egrave;tres sur une large plage de valeurs (comme le BPM).</p>
   <p class="DESC">Si vous r&eacute;alisez une nouvelle fa&ccedil;ade, il peut s'av&eacute;rer judicieux de pr&eacute;voir les deux- la datawheel <b>et</b> les boutons Inc/Dec, car les boutons sont parfois plus pratique pour l'&eacute;dition fine des param&egrave;tres. Les boutons Fwd/Rew peuvent &ecirc;tre utilis&eacute; comme tel, mais seulement si le mode SONG n'est pas actif.  </p></dd>
</dl>

<dl>
  <dt>
    <h2>  Encodeurs Avec ou Sans D&eacute;tente?</h2>
  </dt>
  <dd>
   <p class="DESC">A  la diff&eacute;rence de ce qui est sugg&eacute;r&eacute;  pour les  encodeurs destin&eacute;s au contr&ocirc;leurs bas&eacute;s  sur le  MIOS, pour le MIDIbox SEQ je recommande fortement des <strong>encodeurs  rotatifs avec d&eacute;tente (detended)</strong>!  C'est &agrave; dire des encodeurs qui tournent par "pas", en  faisant  des petits "click" plus ou moins perceptibles.Bien s&ucirc;r, le  MIOS  propose trois types d'encodeurs, et tous fonctionnent avec  l'application. Mais pour un s&eacute;quenceur, o&ugrave; vous  voulez  s&eacute;lectionner les notes  exactement et non "en douceur", les encodeurs rotatifs avec  d&eacute;tente sont vraiment plus adapt&eacute;s.</p>
   <p class="DESC">Notez qu'il existe deux types d'encodeurs rotatifs (voir aussi <a href="https://www.midibox.org/dokuwiki/doku.php?id=encoder_specifications">cette page du Wiki</a>). Le fichier setup_mbseq_v3.asm a &eacute;t&eacute; pr&eacute;-configur&eacute; sur "MIOS_ENC_MODE_DETENTED2", ce qui correspond au type d'encodeur le plus fr&eacute;quent (ceux propos&eacute;s par Voti/SmashTV). Si vous constatez que vos encodeurs ne fonctionne que dans une seule direction, changez le type pour "MIOS_ENC_MODE_DETENTED" &agrave; la fin du fichier setup.</p>
  </dd>
</dl>

<dl>
  <dt>
    <h2>  Combien de boutons? </h2>
  </dt>
  <dd>
   <p class="DESC">Si vous construisez une nouvelle MIDIbox SEQ, il est fortement recommand&eacute; de monter tous les boutons utilis&eacute;s dans le design original de la V3, pour vous assurer la meilleure ergonomie possible. Ce qui signifie que vous aurez besoin d'au moins 44 buttons!</p>
   <p class="DESC">Avec la  MIDIbox SEQ V3, de nouvelle fonction ont &eacute;t&eacute; impl&eacute;ment&eacute;es, &agrave; consid&eacute;rer pour la r&eacute;alisation d'une nouvelle fa&ccedil;ade. Les voici:
   </p><ul class="CL">
  <li><b>Boutons Group Select  1/2/3/4</b>: 4 boutons qui permettent un acc&eacute;s direct au 4 groupes de pistes. Combin&eacute;s aux 4 boutons &quot;Track&quot;, ils vous permettent d'acc&eacute;der rapidement &agrave; l'&eacute;dition des 16 pistes.<br>
    Avec une fa&ccedil;ade MBSEQ V2, le groupe de piste est s&eacute;lectionnable avec le bouton F4.</li>
  <li><b>Trigger Layer A/B/C:</b> Trois boutons qui permettent d'acc&eacute;der directement aux 3 layers &quot;trigger&quot;.<br>
      Avec une fa&ccedil;ade MBSEQ V2, les layer &quot;trigger&quot; sont s&eacute;lectionnable avec le bouton F3.</li>
  <li><b>Step View:</b> Pour basculer de l'affichage des pas  1-16 et 17-32.<br>
      Avec une fa&ccedil;ade MBSEQ V2, l'affichage des pas est accessible avec le bouton F2. </li>
</ul>
   <p class="DESC">Notez qu'une fonction <a href="midibox_seq/mbseqv3_remote_functions.pdf">MIDI Remote</a> est disponible, qui vous permet d'activer les fonctions des boutons depuis un clavier MIDI. Mais l'ergonomie n'est pas aussi parfaite qu'en utilisant des boutons d&eacute;di&eacute;s (notament car les LEDs indiquant l'&eacute;tat des fonctions ne sont pas pr&eacute;sentes sur un clavier MIDI), mais &ccedil;a fonctionne!</p>
   <p class="DESC">Il n'est pas obligatoire d'assigner les pins d'entr&eacute;es DIN tel qu'ils sont d'origine configur&eacute;s dans le fichier setup_mbseq_v3.asm. Vous pouvez adapter les connections aux modules DINs &agrave; votre configuration mat&eacute;rielle. Mais par souci de compatibilit&eacute; avec de future mise &agrave; jour, il est recommand&eacute; d'utiliser les m&ecirc;mes connections.</p>
   <p class="DESC"><a href="midibox_seq/mbseq_v3_din.pdf">DIN Pinning of setup_mbseq_v3</a></p>
  </dd>
</dl>

<dl>
  <dt>
    <h2>  Combien de LEDs? </h2>
  </dt>
  <dd>
   <p class="DESC">Certains  boutons requierent une LED pour vous indiquer le statut de la fonction,  statut qui n'est pas forc&eacute;ment affich&eacute; sur  l'&eacute;cran  LCD. Par exemple, la Piste et le Layer  s&eacute;lectionn&eacute;s ne sont  normalement&nbsp;pas affich&eacute;s sur le LCD, ainsi que les  statuts  des boutons Solo/Fast/All et plus particuli&egrave;rement les pas  (steps)  jou&eacute;s&nbsp;(d&eacute;mut&eacute;s)&nbsp;.</p>
   <p class="DESC">Cela  signifie que vous aurez besoin d'au moins 30 LEDs. Une LED  suppl&eacute;mentaire peut &ecirc;tre install&eacute; pour  indiquer le  beat. Et deux autres pour afficher l'activit&eacute; MIDI Rx/Tx (je  n'utilise pas ces deux LEDs sur mon propre s&eacute;quenceur).</p>
   <p class="DESC">Avec la  MIDIbox SEQ V3, quelques nouvelles LED ont &eacute;t&eacute; ajout&eacute;es, &agrave; prendre en consid&eacute;ration pour la r&eacute;alisation d'une nouvelle fa&ccedil;ade. Les voici:
</p><ul class="CL">
  <li><b>Group Select LED 1/2/3/4</b>: pour indiquer le groupe de piste s&eacute;lectionn&eacute; </li>
  <li><b>Trigger Layer A/B/C:</b> pour indiquer le layer &quot;trigger&quot; s&eacute;lectionn&eacute; </li>
  <li><b>Step View:</b> au choix une LED qui indique si les pas 17-32 sont s&eacute;lectionn&eacute;s, ou deux LEDs qui indiquent respectivement si les pas 1-16 ou 17-32 sont s&eacute;lectionn&eacute;s.</li>
</ul>
   <p class="DESC">Des LEDs pour les boutons Play/Stop/Pause sont &eacute;galement disponibles maintenant. Elles ont &eacute;t&eacute; impl&eacute;ment&eacute;es pour r&eacute;pondre &agrave; la demande de certains mais ne sont pas forc&eacute;ment requise...</p>
   <p class="DESC"><a href="midibox_seq/mbseq_v3_dout.pdf">DOUT Pinning of setup_mbseq_v3</a></p>
  </dd>
</dl>

<dl>
  <dt>
    <h2>  Matrice de Boutons/LEDs</h2>
  </dt>
  <dd>
   <p class="DESC">Par d&eacute;faut,  16 LEDs "general purpose" LEDs (situ&eacute; au dessus des 16 boutons "general purpose") indiquent l'&eacute;tat des pas. Lorsque le s&eacute;quenceur est en lecture, elles indiquent &eacute;galement la position de lecture en inversant l'&eacute;tat de la LED du pas correspondant.</p>
   <p class="DESC">La MIDIbox SEQ supporte une option pour g&eacute;rer 64 LEDs pour les 4*16 pas d'un pattern (ou groupe de 4 pistes). Cette option ne n&eacute;cessite que 4 pins DOUT suppl&eacute;mentaires qui pilotent les cathodes des lignes de LEDs.</p>
   <p class="DESC">Il est &eacute;galement possible d'utiliser des LEDs  Duo-Colour, pour que le pointeur de lecture soit indiqu&eacute; par une couleur diff&eacute;rente (plus d'inversion de l'&eacute;tat de la LED requis)</p>
   <p class="DESC">Une autre option mat&eacute;rielle permet d'utiliser  64 boutons GP au lieu de 16, ou d'utiliser 64 boutons en plus des 16 boutons16 GP.</p>
   <p class="DESC">Toutes les options disponibles , et les r&eacute;glages appropri&eacute;s sont d&eacute;cris dans les fichiers CHANGELOG.txt et setup_mbseq_v3.asm de l'application.</p>
   <p class="DESC"><a href="mbhp/button_duoled_matrix.pdf">Pinning of Button/Duo-LED matrix</a> <i>(Note: le circuit n&eacute;cessite d'&ecirc;tre am&eacute;lior&eacute; pour les LEDs de forte intensit&eacute;!)</i></p>
   <p class="DESC">J'ai construit une matrice de  Bouton/Duo-LED  dans un boitier s&eacute;par&eacute; pour ma MIDIbox SEQ, et install&eacute; juste au dessus dans mon rack- <a href="https://www.midibox.org/midibox_seq_blm_ext/">photos</a>. <b>WARNING:</b> il n'existe pas de PCB pr&eacute;-imprim&eacute;- d&eacute;conseill&eacute; donc pour les d&eacute;butants!</p>
  </dd>
</dl>

<dl>
  <dt>
    <h2>  Quelle taille d'&eacute;cran? </h2>
  </dt>
  <dd>
   <p class="DESC">Pour la  MIDIbox SEQ V3, <b>deux LCDs  2x40 LCDs sont requis </b>! Les pages des menus ne pourront &ecirc;tre affich&eacute;es int&eacute;gralement sur de plus petits LCDs, aucune version logicielle ne supporte les LCDs 2x16 ou 2x20 LCDs  (et serait tr&eacute;s difficile &agrave; r&eacute;aliser)!</p>
   <p class="DESC">Remplacer les deux LCDs 2*40 par un LCD  4x40 est possible, mais tenez compte du fait que les boutons GP et les encodeurs devront &ecirc;tre plac&eacute;s au dessus et en dessous de l'&eacute;cran, afin d'&ecirc;tre align&eacute;s avec les segments de 8*5 caract&egrave;re de l'affichage. Sans cet alignement, les entr&eacute;es du menu ne pourront &ecirc;tre &eacute;dit&eacute;es intuitivement.</p>
  </dd>
</dl>

<dl>
  <dt>
    <h2>  Modules MBHP_IIC_MIDI </h2>
  </dt>
  <dd>
    <p class="DESC">Dans la mesure ou le  PIC18F4620 est affect&eacute; par le bug EUSART  (voir aussi <a href="https://www.midibox.org/dokuwiki/doku.php?id=mios_pic18f4620">cette page du Wiki</a>), au minimum un module <a href="mbhp_iic_midi.html">MBHP_IIC_MIDI</a> doit &ecirc;tre utilis&eacute; pour la MIDIbox SEQ, pour assurer la stabilit&eacute; de la sortie MIDI.. Ce module reste &eacute;conomique, et il est tr&eacute;s simple d'en instaler jusqu'&agrave; 4 pour multiplier le nombre de sortie MIDI.</p>
    <p class="DESC">Le principal avantage d'utiliser plusieurs ports  MIDI est la r&eacute;duction de la latence(car les &eacute;v&egrave;nements MIDI peuvent &ecirc;tre envoy&eacute;s en parall&egrave;le), et cela simplifie la gestion des canaux MIDI (si chacun de vos synth&eacute;s est connect&eacute; sur un port diff&eacute;rent, vous n'avez plus &agrave; vous occuper de configuer des canaux MIDI diff&eacute;rents)</p>
    <p class="DESC">L'entr&eacute;e MIDI du module MBHP_IIC_MIDI n'est pas prise en charge, de fait la version <a href="mbhp/mbhp_iic_midi_out_only.pdf">"OUT only"</a> est suffisante.</p>
    <p class="DESC">Le diagramme suivant indique les  <a href="midibox_seq/mbseq_v3_interconnections.pdf">interconnections entre modules</a></p>
    <p class="DESC">Si vous utilisez un seul module, l'ID "10" est recommand&eacute;(for IIC0), et cette ID IIC  doit &eacute;galement &ecirc;tre sauv&eacute;e dans l'en-t&ecirc;te MIOS ID  (-> 000000100000)! Si vous avez achet&eacute; un PIC pr&eacute;-programm&eacute; avec une ID &quot;tout &agrave; z&eacute;ro&quot;, vous pouvez adapter l'ID avec l'application "change_id". Un fichier pr&eacute;-configur&eacute; "iic_midi_10.hex" est disponible dans l'archive, qui peut &ecirc;tre upload&eacute; pour faire les changements n&eacute;cessaires. Apr&eacute;s l'upload, MIOS redirigera les donn&eacute;es MIDI sortantes vers le port MIDI Out du module IIC-MIDI .</p>
    <p class="DESC">Les trois autres modules  MBHP_IIC_MIDI ne requierent pas de modifications sp&eacute;ciales de l'en-t&ecirc;te MIOS ID.</p>
    <p class="DESC">Dans tous les cas  (ind&eacute;pendamment de l'en-t&ecirc;te MIOS ID), le module sera d&eacute;tect&eacute; automatiquement par l'application  MIDIbox SEQ durant la phase de d&eacute;marrage. La connection &agrave; chaud d'un module pendant le fonctionnement de l'application n'est pas support&eacute;.  </p></dd>
</dl>

<dl>
  <dt><h2>  Banksticks </h2></dt>
  <dd>
   <p class="DESC">
   </p><ul class="CL">
      <li>La MIDIbox SEQ ne peut stocker qu'un seul pattern si aucun BankStick n'est connect&eacute;! </li>
      <li>Avec un  BankStick 32k  (24LC256) vous pouvez stocker 64 patterns</li>
      <li>Avec un  BankStick 64k  (24LC512) vous pouvez stocker128 patterns (recommend&eacute;)</li>
      <li>Jusqu'&agrave; 6 "BankSticks Pattern" sont support&eacute;s </li>
      <li>Un BankStick suppl&eacute;mentaire (24LC256 ou 24LC512 (recommend&eacute;) est requis pour stocker 16 Songs </li>
      <li>Un BankStick suppl&eacute;mentaire (24LC256 ou 24LC512, seulement 32k utilis&eacute;s) est requis pour stocker 128 mixer maps</li>
      <li>Chaque  BankStick n&eacute;cessite une adresse "chip select". Les EEPROMs Microchip sont &agrave; pr&eacute;f&eacute;rer (par exemple, les EEPROMs  ST ne supporte pas la fonction &quot;chip select&quot;, les EEPROMs Atmel ne supportent que lignes 4 CS)</li>
      <li>L'assignement des BankStick peut &ecirc;tre adapt&eacute; dans le fichier setup_mbseq_v3.asm, voici la config par d&eacute;faut:</li>
      <ul class="CL">
        <li><b>CS0:</b> 64 Patterns (32k) - installer un 64k si possible</li>
        <li><b>CS1:</b> 64 Patterns (32k) - installer un 64k si possible</li>
        <li><b>CS2:</b> Song (32k) - une prochaine version de la MBSEQ V3 prendra en charge les 64k pour 32 songs</li>
        <li><b>CS2:</b> Mixer Map (32k)</li>
        <li><b>CS4:</b> 64 Patterns (32k) - installer un 64k si possible</li>
        <li><b>CS5:</b> 64 Patterns (32k) - installer un 64k si possible</li>
        <li><b>CS6:</b> 64 Patterns (32k) - installer un  64k si possible</li>
        <li><b>CS7:</b> 64 Patterns (32k) - installer un  64k si possible</li>
      </ul>
    <li>Comme vous pouvez le constater,  les BankSticks 32k sont configur&eacute;s par d&eacute;faut. Ceci pour &eacute;viter des transactions de donn&eacute;es incoh&eacute;rentes si quelqu'un utilisait le fichier pr&eacute;-configur&eacute; pour une MIDIbox &eacute;quip&eacute;e d' EEPROMs 32k. Si votre MIDIbox est &eacute;quip&eacute;e d'EEPROMs 64k, adaptez le fichier setup_mbseq_v3.asm, afin de pouvoir utiliser l'int&eacute;gralit&eacute; de la m&eacute;moire. Apr&eacute;s ce changement, les EEPROMs peuvent &ecirc;tre de nouveau formatt&eacute;e via le menu "Format" (voir <a href="midibox_seq_manual.html">Manuel Utilisateur</a>).</li>
   </ul>
  </dd>
</dl>

<dl>
  <dt>
    <h2>  Sorties CV</h2>
  </dt>
  <dd>
   <p class="DESC">La MIDIbox SEQ V3 peut  contr&ocirc;ler jusqu'&agrave; 8 sorties analogiques  en&nbsp;connectant un module <a href="mbhp_aout.html">MBHP_AOUT</a> , ou jusqu'&agrave; 4 modules <a href="mbhp_aout_lc.html">MBHP_AOUT_LC</a> sur le module CORE.</p>
   <p class="DESC">Jusqu'&agrave; 8 triggers digitaux (gates) sont disponibles sur J5 du module CORE. Il doivent &ecirc;tre activ&eacute;s dans le fichier setup_mbseq_v3.asm  (ceci afin d'&eacute;viter un court-circuit si quelqu'un chargait le fichier .hex sur une MIDIbox avec des potars connect&eacute;s sur ce port J5)</p>
   <p class="DESC">Pour ceux &agrave; qui &ccedil;a ne suffirait pas, 48  drum triggers suppl&eacute;mentaire sont disponibles sur la cha&icirc;ne DOUT. Ils peuvent &ecirc;tre pilot&eacute;s par des num&eacute;ros de notes individuels et d&eacute;clenchent une impulsion de 1 mS. Les shift registers DOUT  doivent &ecirc;tre d&eacute;finis dans le fichier setup_mbseq_v3.asm  (DEFAULT_ENABLE_DOUT_GATE_*)</p>
   <p class="DESC">Les Pistes peuvent &ecirc;tre assign&eacute;es &agrave; ces sorties dans le menu &quot;MIDI event&quot;. Il est &eacute;galement possible d'assigner les &eacute;v&egrave;nements MIDI entrants aux sorties triggers AOUT/gate  (ce qui peut remplacer finalement une interface MIDI/CV). Le routing des canaux AOUT et trigger est d&eacute;cris dans le <a href="midibox_seq_manual.html">Manuel Utilisateur </a>.</p>
   <p class="DESC"><a href="midibox_seq/mbseq_aout_interconnections.pdf">AOUT interconnections</a>, <a href="midibox_seq/mbseq_aout_lc_interconnections.pdf">AOUT_LC interconnections</a></p>
  </dd>
</dl>

<dl>
   <dt>
     <h2>  Co&ucirc;t de Fabrication</h2>
   </dt>
   <dd>
   <p class="INFO">Voici une liste pour le setup classique de la  "MIDIbox SEQ V3"  - vous pouvez  r&eacute;duire le co&ucirc;t de revient en choisissant des  boutons plus  &eacute;conomiques, un boitier et un panneau moins cher ou en  organisant des achats collectifs sur le <a href="https://forum.midibox.org" target="_blank">MIDIbox Forum</a>!</p>
   <p class="INFO">Notez que des PCBs  pr&ecirc;ts &agrave; l'emploi peuvent &ecirc;tre  command&eacute;s sur le site <a href="https://www.mikes-elektronikseite.de/midiseite.htm" target="_blank">www.mikes-elektronikseite.de</a> ou <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">https://modularaddict.com/shop-by-brand/midibox-ucapps-de</a>. Ils propose &eacute;galement des kits complets pour les modules et d'autres composants (comme les encodeurs rotatifs).</p>
   <p class="INFO">Les prix et num&eacute;raux de commandes sont pour  <a href="https://www.reichelt.de" target="_blank">Reichelt</a> si rien n'est sp&eacute;cifi&eacute;. Une liste des magasins d'&eacute;lectronique en dehors de l'Allemagne est disponible sur le <a href="https://www.midibox.org/dokuwiki/doku.php?id=where_to_order_components">Wiki</a></p>
   <dd><table width="550" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Partie</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Prix</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_core.html">1 MBHP_CORE</a><br>module</td>
      <td class="TABCOLOR2">Le cerveau de la  MIDIbox SEQ<br>
        <b>Il doit &ecirc;tre &eacute;quip&eacute; d'un  PIC18F4620 !!!</b></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_orderlist.txt">Parts: ca. 20 EUR</a><br>
                          PCB: ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_din.html">3 DINX4</a><br>module</td>
      <td class="TABCOLOR2">Entr&eacute;es  digitales pour les boutons et les encodeurs</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx4_orderlist.txt">Parts: ca. 15 EUR</a><br>
                          PCBs: ca. 15 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_dout.html">1 DOUTX4</a><br>module</td>
      <td class="TABCOLOR2"><p>Sorties  digitales pour&nbsp; 32 LEDs</p>
        <p>&nbsp;</p></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx4_orderlist.txt">Parts: ca. 3 EUR</a><br>
                          PCB: ca. 5 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_iic_midi.html">1 IIC_MIDI</a><br>module</td>
      <td class="TABCOLOR2">au moins un pour le port  MIDI Out<br>
        Notez que la version  <a href="mbhp/mbhp_iic_midi_out_only.pdf">"OUT only"</a> est suffisante- cela r&eacute;duit le co&ucirc;t de revient!</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_iic_midi_orderlist.txt">Parts: ca. 5 EUR</a><br>
                          PCB: ca. 5 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">LCDs</td>
      <td class="TABCOLOR2">deux &eacute;crans  2x40 Displaytech "LCD 402A LED"<br>
        <i>Astuce: vous pouvez la plupart du temps trouver de tels &eacute;crans LCD sur <a href="https://www.ebay.com" target="_blank">EBay</a> pour moins de 10 EUR!</i></td>
      <td class="TABCOLOR2">ca. 50 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">BankSticks</td>
      <td class="TABCOLOR2">au moins  3 x 24LC512-I/P pour les Patterns/Song/Mixer Map, Part #4915665 chez <a href="https://www.farnell.com" target="_blank">Farnell</a>, Part #579-24LC512-I/P chez <a href="https://www.mouser.com" target="_blank">Mouser</a></td>
      <td class="TABCOLOR2">ca. 9 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">44 buttons</td>
      <td class="TABCOLOR2">par exemple  "DT 6 <i>colour</i>" (<i>couleurs</i> = BL, GN, GR, RT, SW) - en option vous pouvez ajouter 8 buttons pour les nouvelles fonctions sp&eacute;cifiques &agrave; la MIDIbox SEQ V3, voir plus haut </td>
      <td class="TABCOLOR2">ca. 19 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">32 LEDs</td>
      <td class="TABCOLOR2">par exemple  "LED 3mm St <i>couleur</i>" - en option vous pouvez ajouter 9 LEDs pour les nouvelles fonctions sp&eacute;cifiques &agrave; la MIDIbox SEQ V3, voir plus haut </td>
      <td class="TABCOLOR2">ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">17 encoders</td>
      <td class="TABCOLOR2">Par exemple  M-SW-ROT chez <a href="https://www.voti.nl/winkel/producten.html#M-SW-ROT" target="_blank">Voti</a> ou les encodeurs Bourns chez <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV's Shop</a> </td>
      <td class="TABCOLOR2">ca. 20 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">16 Knobs<br>1 datawheel</td>
      <td class="TABCOLOR2">12 x "DK13-164 black-soft", 4 x "DK13-164 gray-soft", 1 x "DK38-144" chez <a href="https://www.albs.de" target="_blank">Albs</a></td>
      <td class="TABCOLOR2">ca. 12 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">3 vectorboards</td>
      <td class="TABCOLOR2">pour monter  les Boutons/Encodeurs/LEDs: "H25PR200"</td>
      <td class="TABCOLOR2">ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">PSU</td>
      <td class="TABCOLOR2">Adaptateur  mural (Power supply) 9V / 500 mA "MW 17-GS/6"</td>
      <td class="TABCOLOR2">ca. 6 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">Case</td>
      <td class="TABCOLOR2">rack 19" 3U  #460 019 chez <a href="https://www.pollin.de" target="_blank">Pollin</a></td>
      <td class="TABCOLOR2">ca. 33 EUR</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">Panel</td>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_v3.fpd">mbseq_v3.fpd</a> chez <a href="http://www.schaeffer-apparatebau.de" target="_blank">Schaeffer Apparatebau</a><br>
        Adapter d'abord le fichier  .fpd afin de faire correspondre les diam&egrave;tres/positions de per&ccedil;age avec vos composants!</td>
      <td class="TABCOLOR2">ca. 105 EUR</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<!-- FOOTER -->
