<!-- HEADER 3 MBHP Core Module -->

# MIDIbox Hardware Platform, Core Module

<div><img src="mbhp/mbhp_core_v3.jpg" height="400" width="550"></div>

Le module CORE est le coeur de toutes les applications
de la plateforme MBHP. Le module repose sur un composant principal : le PIC18F452, un
micro-cont&ocirc;leur fabriqu&eacute; par&nbsp;<a href="https://www.microchip.com" target="_blank">Microchip</a>.&nbsp;Il fonctionne &agrave; une fr&eacute;quence de 40 MHz
(synchronis&eacute; en externe par un crystal 10 MHz) et offre des
performances suffisantes pour g&eacute;rer tous les modules
analogiques
et num&eacute;riques avec une latence inf&eacute;rieure
&agrave; 1ms.&nbsp;Le PIC dispose d'un syst&egrave;me complet
int&eacute;gr&eacute;, c'est &agrave; dire qu'il contient
non seulement un CPU, mais aussi une m&eacute;moire-programme flash
de 32k, 1536 bytes de m&eacute;moire pour les donn&eacute;es,
256 bytes de donn&eacute;es sur une EEPROM, et beaucoup d'autres
capacit&eacute;s p&eacute;riph&eacute;riques comme un
convertisseur
AD et un mode UART (pour le MIDI).&nbsp;J'ai pris la d&eacute;cision
d'utiliser des contr&ocirc;leurs PIC pour mes applications MIDI
depuis d&eacute;j&agrave; plusieurs ann&eacute;es, et
je continue &agrave; travailler avec cette famille de produits car il sont
&eacute;conomiques et que les hobbyistes peuvent se les procurer
facilement, n'importe o&ugrave; dans le monde.&nbsp;A la
diff&eacute;rence d'autres micro-contr&ocirc;leurs (plus
modernes), le PIC reste facile &agrave; programmer, ne requiert pas
de m&eacute;moires externes et est quasi-indestructible. De plus,
les PICs sont disponibles en package DIP, et ceux qui
d&eacute;butent en &eacute;lectronique peuvent ainsi travailler
avec ce chip sans craindre de l'endommager, les petites pattes SMD
(Surface Mount Device) &eacute;tant elles plus fragiles et
n&eacute;cessitant une bonne pratique de la soudure.

Par ailleurs, Microchip consid&egrave;re
toujours de produire des puces &agrave; la connectique compatible, ce
qui offre de bonnes perspectives pour l'avenir. La MBHP a
d&eacute;but&eacute; avec un PIC16F877, maintenant c'est un PIC18F452
qui est utilis&eacute;, et pour les futurs projets n&eacute;cessitant
beaucoup de m&eacute;moire tels que les [MIDIbox SEQ V3](midibox_seq.html) ou [MIDIbox SID V2](midibox_sid.html)
, c'est un PIC18F4620/4685 qui a &eacute;t&eacute; choisi. Tant que ces mise
&agrave; jour sont possibles, basculer vers une autre famille de
produit (comme les micro-contr&ocirc;leurs <a href="http://www.atmel.com" target="_blank">Atmel</a>&nbsp;),
avec tous les avantages et d&eacute;savantages que cela
repr&eacute;sente, n'est pas n&eacute;cessaire. Et de nouvelles
applications compatibles&nbsp;au niveau logiciel et mat&eacute;riel
vont pouvoir voir le jour dans les ann&eacute;es &agrave; venir.

<!-- TOC -->

<dl>
   <dt></dt>
              <h2>  MBHP_CORE_V3 </h2>
   <dd>
                <p class="DESC">A ce jour, le module CORE en est
&agrave; sa troisi&egrave;me version, avec quelques
am&eacute;liorations dans le circuit et le layout. Malgr&eacute;s tout,
vous pouvez toujours utiliser l'anciennne version du module. A
l'attention des utilisateurs &agrave; qui il resterait une ancienne
version du circuit &agrave; monter, une&nbsp;<a href="mbhp_core_old.html">page sp&eacute;ciale</a> a &eacute;t&eacute; cr&eacute;&eacute;, elle contient toutes les informations relatives &agrave; l'ancien module.</p>
  </dd>
            </dl>

<dl>
   <dt></dt>
              <h2>  T&eacute;l&eacute;chargements </h2>
   <dd>
   </dd>
              <dd>
                <p class="DESC"><span class="fs-medium">Les mod&egrave;les de PCB peuvent &ecirc;tre ouverts, modifi&eacute;s et convertis avec</span><span class="fs-medium">&nbsp;<a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a></span></p>

<!-- TABLE files bold=0 -->
! Module | Sch&eacute;ma | Layout | Aper&ccedil;u
<i>MBHP_CORE_V3</i> | <a href="mbhp/mbhp_core_v3.pdf">mbhp_core_v3.pdf</a> | <a href="mbhp/mbhp_core_v3.brd">mbhp_core_v3.brd</a> | <a href="mbhp/mbhp_core_v3.gif">mbhp_core_v3.gif</a>
<!-- /TABLE -->
              </dd>
  <dd>
                
<!-- TABLE files bold=0 -->
# Informations compl&eacute;mentaires
! Fichier | Taille | Description
<a href="mbhp/mbhp_core_orderlist.txt">mbhp_core_orderlist.txt</a> | 1k | <a href="https://www.reichelt.de/" target="_blank">liste de commande chez </a><a href="https://www.reichelt.de/" target="_blank">Reichelt</a>
<!-- /TABLE -->
              </dd>
            </dl>

<dl>
   <dt></dt>
              <h2>  Ports Disponibles </h2>
   <dd>
                <p class="DESC">Les interfaces suivantes sont disponibles sur le module CORE :</p>
  </dd>
              <dd>
                
<!-- TABLE pins -->
! Nom | Nbre de pins | Description
J1 | 2 | Connection vers l'alimentation. La sortie d'un transformateur 7V-10V ou un adaptateur mural peuvent &ecirc;tre utilis&eacute;s. Il est recommand&eacute; d'avoir&nbsp; 500 mA, surtout lorsque vous avez un &eacute;cran r&eacute;tro-&eacute;clair&eacute;, mais le MIDIfilter et le MIDImerger fonctionneront tr&egrave;s bien avec 100 mA . Vous pouvez choisir aussi bien une alimentation DC ou AC, un pont rectifieur derri&egrave;re J1 assurant un courant DC de toute fa&ccedil;on. De fait, la polarit&eacute; n'a pas d'importance non plus.
J2 | 2 | <b>Sortie +5V</b>, qui peut &ecirc;tre utilis&eacute;e pour alimenter un autre module CORE dans un environnement multi-processeurs, dans ce cas vous n'avez besoin de monter les composants relatifs &agrave; l'alimentation (X1, IC3, C5, C6) que sur un seul module CORE. <b>Restriction:</b> Le r&eacute;gulateur 7805 chauffe beaucoup lorsqu'il d&eacute;livre un courant au dessus de 500 mA, donc seul les modules CORE sans &eacute;crans r&eacute;tro-&eacute;clair&eacute;s comme pour les MIDIO128, MIDImerger, MIDIfilter peuvent &ecirc;tre aliment&eacute;s par ce port.<br> J2 peut aussi &ecirc;tre utilis&eacute; comme <b>entr&eacute;e +5V </b>pour une alimentation stabilis&eacute;e fournissant d&eacute;j&agrave; ce voltage, ou pour alimenter le module depuis le port J2 d'un autre CORE. Dans les deux cas le r&eacute;gulateur (IC2) ne doit pas &ecirc;tre mont&eacute;, et le reste du circuit de stabilisation de J1 et J2 (X1, C5, C6) peut &ecirc;tre omis. Si le module CORE (et tous les autres modules qui y sont connect&eacute;s) n&eacute;cessitent plus de 100 mA, il est recommand&eacute; de monter C5 directement sur J2 (un petit c&acirc;ble entre les trous de montage du 7805 retir&eacute; fera l'affaire).<br> <b>Notez</b> qu'alimenter plusieurs CORE depuis un module CORE principal n'est recommand&eacute; que si l'ensemble de votre syst&egrave;me ne consomme pas plus de ~ 500 mA. Dans le cas contraire, le 7805 chauffera trop! Et plus particuli&egrave;rement si des LEDs et/ou des LCDs r&eacute;tro-&eacute;clair&eacute;s sont connect&eacute;s &agrave; chaque CORE, il sera pr&eacute;f&eacute;rable de monter un 7805 sur chaque CORE .<br> Des exemples de connections pour le port J2 sont disponibles ici : <a href="mbhp/mbhp_4xsid_c64_psu_optimized.pdf">diagramme des interconnections pour le SID</a> et <a href="midibox_lc/midibox_ng_switching_psu.pdf">exemple de PSU pour la MIDIbox LC</a>.
J3 | 3 | obsolete depuis la r&eacute;vision v3
J4 | 4 | Interface vers le&nbsp;<a href="mbhp_bankstick.html">BankStick</a>, vers les modules MBHP_IIC_* tel que le <a href="mbhp_iic_midi.html">MBHP_IIC_MIDI</a>, et <a href="midimerger.html">second port MIDI IN pour le MIDImerger</a>.
J5 | 10 | Interface vers le <a href="mbhp_ain.html">module AIN</a> pour les MIDIbox64 et MIDIbox64E. Il existe aussi quelques applications qui utilisent ces pins comme entr&eacute;es ou sorties digitales.
J6 | 5 | Interface vers le&nbsp;<a href="mbhp_ain.html">AIN module</a> pour les MIDIbox64 et MIDIbox64E
J7 | 5 | Interface vers le <a href="mbhp_mf.html">module MF</a>, &eacute;galement utilis&eacute; parfois pour les modules <a href="mbhp_aout.html">MBHP_AOUT</a> ou <a href="mbhp_aout_lc.html">MBHP_AOUT_LC</a>.
J8 | 5 | Interface vers la cha&icirc;ne de <a href="mbhp_dout.html">modules DOUT</a>.
J9 | 5 | Interface vers la cha&icirc;ne de <a href="mbhp_din.html">module DIN</a>.
J10 | 8 | Interface vers les modules sp&eacute;cifiques aux applications tels que le <a href="mbhp_sid.html">module SID</a>.
J11 | 4 | Port MIDI digital IO, interface vers le <a href="mbhp_ltc.html">module LED/Thru/COM</a>.&nbsp;Peut aussi &ecirc;tre utilis&eacute; pour cascader plusieurs modules CORE en cr&eacute;ant une chaine MIDI, (voir <a href="midibox_link.html">MIDIbox Link</a>).&nbsp;<b>Note:</b> Ne montez pas l'optocoupleur (IC2, 6N138) lorsque vous utilisez le pin J11:MI (MIDI-IN) comme entr&eacute;e, car dans ce cas l'entr&eacute;e Rx recevrait des donn&eacute;es de plusieurs sources simultan&eacute;ment, ce qui n'est pas autoris&eacute; par le protocole MIDI (point-to-point). Un <a href="midimerger.html">MIDImerger</a>&nbsp;sera n&eacute;cessaire pour combiner plusieurs sources de donn&eacute;es MIDI<br> En d'autres mots : lorsque vous utilisez le <a href="mbhp_ltc.html">module COM</a>&nbsp;ou lorsque vous connectez le port J11:MO d'un module CORE au port J11:MI d'un autre CORE, ou encore lorsque vous connectez votre CORE directement au <a href="mbhp/mbhp_midi_gameport.gif">Gameport</a>,&nbsp;l'optocoupleur de l'autre module ne doit pas &ecirc;tre mont&eacute; afin d'&eacute;viter des flux de donn&eacute;es MIDI invalides.
J12 | 3 | Port MIDI OUT. Reportez-vous aux sch&eacute;mas pour savoir comment y connecter une embase MIDI.
J13 | 3 | Port MIDI IN. Reportez-vous aux sch&eacute;mas pour savoir comment y connecter une embase MIDI.
J14 | 1 | Utilis&eacute; par le&nbsp;<a href="mios.html">MIOS</a>&nbsp;comme entr&eacute;e pour les Touch Sensors. Parfois &eacute;galement utilis&eacute; dans des proc&eacute;dures de d&eacute;buggage
J15 | 16 | Interface vers un <a href="mbhp_lcd.html">module LCD</a>.
<!-- /TABLE -->
              </dd>
            </dl>

<dl>
   <dt></dt>
              <h2>  Used Components </h2>
   <dd>
                <p class="DESC">Voici la liste des composants utilis&eacute;s. Une liste de commande compl&egrave;te chez&nbsp;<a href="https://www.reichelt.de" target="_blank">Reichelt</a>&nbsp;est disponible&nbsp;<a href="mbhp/mbhp_core_orderlist.txt">ici</a>,&nbsp;pour les U.S.A. une liste de commande chez MOUSER est disponible sur le site de <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV</a>,&nbsp;et si vous avez fait une liste pour un fournisseur dans votre pays,
n'h&eacute;sitez pas &agrave; me la faire parvenir, elle sera
publi&eacute;e ici.</p>
  </dd>
              <dd>
                
<!-- TABLE pins -->
! Nom | Valeur | Description
IC1 | PIC18F452 (or PIC16F877-20) | Le micro-contr&ocirc;leur PIC - utilisez le PIC18F452 pour les applications bas&eacute;es sur le&nbsp;<a href="mios.html">MIOS</a>.&nbsp;Il est recommand&eacute; de ne plus utiliser le PIC16F877!
C1, C2, Q1 | 2*33pF<br> 10 MHz for PIC18F462<br> 20 MHz for PIC16F877-20 | Le circuit r&eacute;sonant pour l'oscillateur interne du PIC. <b>Note:</b> Un quartz 10MHz avec <i>coupe parall&egrave;le</i> doit &ecirc;tre utilis&eacute; (PIC16F877: 20 MHz!!!). Il existe aussi des quartz pour circuit r&eacute;sonant en s&eacute;rie (ceux utilis&eacute; la plupart du temps dans les applications radio) qui ne d&eacute;livre pas une fr&eacute;quence juste pour l'oscillateur du PIC.<br>
R1 | 100 | Cette r&eacute;sistance connecte l'entr&eacute;e reset "low-active" du PIC (MCLR#) au +5V. A l'allumage, une charge "lente" assure que le reset du PIC soit correctement effectu&eacute;. Vous pouvez connecter un bouton "reset" si vous le d&eacute;sirez, ce bouton devra &ecirc;tre connect&eacute; entre le pin MCLR#-et le pin Vss (masse). Dans cette configuration, la r&eacute;sistance &eacute;vitera un court-circuit lors du reset .
R2, R12 | 1k | Ces r&eacute;sistances 1k&nbsp; sur le +5V (Pull-Up) sont n&eacute;cessaire pour l'interface IIC.&nbsp;Sans celles-ci, votre MIDIbox pourrait ne plus r&eacute;pondre, se r&eacute;initialiser fr&eacute;quemment ou encore envoyer des donn&eacute;es MIDI invalides lors des tentatives d'acc&egrave;s au mat&eacute;riel IIC&nbsp; - n'oublez donc jamais de les monter!
R3 | 10k | Pas vraiment n&eacute;cessaire ,-)
T1 | BC337 | Contr&ocirc;le le courant pour le r&eacute;tro-&eacute;clairage des &eacute;crans LCD
R4 | 1k | Prot&egrave;ge la base du BC337 de courants trop &eacute;lev&eacute;s.
P1 | 10k | Cette r&eacute;sistance variable sert au r&eacute;glage de la luminosit&eacute; du r&eacute;tro-&eacute;clairage des LCDs.
P2 | 10k | Cette r&eacute;sistance variable sert au r&eacute;glage du contraste des LCDs.
IC2 | 6N138 | Tout mat&eacute;riel MIDI dispose d'un tel optocoupleur, servant &agrave; isoler l'entr&eacute;e MIDI de l'appareil connect&eacute; &agrave; l'autre bout, afin d'&eacute;viter tout dommage &eacute;ventuel.<br> Au cas ou vous ne pourriez pas vous procurer de 6N138, vous pouvez vous servir d'un 6N139 (la connectique est compatible). Le 6N136 est &eacute;galement compatible, mais requiert une&nbsp;<a href="mbhp/mbhp_core_6n136_variant.jpg">modification</a>&nbsp;du circuit (merci Arto pour l'avoir test&eacute;!)
R5, R6 | 5.6k, 1.2k | R&eacute;sistances Pull-Ups/Downs pour l'optocoupleur, valeurs sugg&eacute;r&eacute;es par Bjorn Julin.
D1 | 1N4148 | Diode de protection de l'entr&eacute;e MIDI prot&eacute;geant l'optocoupleur si les pins du MIDI In se trouvaient invers&eacute;es par erreur.
R7, R8, R11 | 220 | R&eacute;sistances de protection des ports MIDI, elles limitent le courant si les ports MIDI sont court-circuit&eacute;s par erreur
R9, R10 | 10k | R&eacute;sistances Pull-Ups pour les entr&eacute;es digitales, elles assurent un signal stable lorsque les <a href="mbhp_din.html">modules DIN</a>&nbsp;ne sont pas connect&eacute;s.
IC3 | 7805 | Un r&eacute;gulateur de tension qui stabilise l'alimentation &agrave; 5V ind&eacute;pendament de l'intensit&eacute; et des variations de temp&eacute;rature. Il tol&egrave;re un courant de charge jusqu'&agrave; 1.0A si un radiateur ad&eacute;quat est install&eacute;, jusqu'&agrave; 500mA sans radiateur.
C5, C6 | 2200uF, 330nF | Pour lisser la tension en entr&eacute;e du r&eacute;gulateur (ripple rejection).
C3, C4 | 10uF, 100nF | Pour lisser la tension cot&eacute; circuit (ripple rejection).
C7, C8 | 100nF | Ces condensateurs de "Bypass" doivent &ecirc;tre mont&eacute;s sur l'autre face du PCB&nbsp;, aussi pr&eacute;s que possible des pins d'alimentation du PIC.
X1 | B40C800 | Un pont-redresseur pour 40V/800mA en boitier rond. Normalement, un tel pont-redresseur n'est n&eacute;cessaire que si le circuit est aliment&eacute; en AC (courant alternatif), mais il est recommand&eacute; de l'utiliser &eacute;galement si le circuit est aliment&eacute; en DC (courant continu), vous &eacute;viterez ainsi tout dommage en cas d'inversion des cables d'alimentation. Eventuellement le pont-redresseur peut &ecirc;tre remplac&eacute; par 4 diodes 1N4001, leur disposition est d&eacute;crite sur le sch&eacute;ma .
J* | * | Tous les connecteurs sont optionnels, les c&acirc;bles pouvant &ecirc;tre soud&eacute;s directement sur le circuit. Sinon je vous sugg&egrave;re d'utiliser des embases SIL&nbsp; (header sockets), telles qu'on en trouve sur les carte-m&egrave;res des PC. Elles sont &eacute;conomiques et tr&egrave;s pratiques.
DIL | SOCKETS | N'oubliez pas de vous procurer des socles (sockets) pour le PIC et l'optocoupleur. Le PIC n&eacute;cessite un socle DIL &agrave; 40 pins, l'optocoupleur un socle DIL &agrave; 8 pins.
MIDI | SOCKETS | 2 embases MIDI&nbsp; sont n&eacute;cessaires pour les ports MIDI In/Out.
<!-- /TABLE -->
              </dd>
            </dl>

<dl>
  <dt></dt>
              <h2> &nbsp;</h2>
            </dl>

## Guide de Soudage

<dl>
              <h2> </h2>
  <dd>
  </dd>
              <dd>
                
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_core_v3_1.jpg" height="358" width="280" alt="Commencez par souder les 4 ponts , ces derniers vous &eacute;vitent d'avoir &agrave; r&eacute;aliser un pcb double-face..."> | Commencez par souder les 4 ponts , ces derniers vous &eacute;vitent d'avoir &agrave; r&eacute;aliser un pcb double-face (2-layer). Utilisez pour cela le reste des pattes de vos r&eacute;sistances et condensateurs que vous avez d&eacute;j&agrave; mont&eacute;s, et attendez d'avoir fini tous vos modules avant de les jeter! :-)<br> La r&eacute;sistance 1k "R12" doit aussi &ecirc;tre soud&eacute;e au plus pr&eacute;s du PCB, car elle sera recouverte ensuite par le support 40 pins.
<img src="mbhp/mbhp_core_v3_2.jpg" height="366" width="280" alt="Montez les composants."> | Montez les composants.<br> Gardez &agrave; l'esprit, que pour les condensateurs electrolytiques C5 et C4, pour la diode D1, pour le transistor T1 et pour les deux ICs (PIC et optocoupleur), la polarit&eacute; doit &ecirc;tre respect&eacute;e. Si vous avez un doute, reportez-vous aux sch&eacute;mas, ou ouvrez le fichier .brd file avec Eagle.
<img src="mbhp/mbhp_core_v3_3.jpg" height="341" width="280" alt="Les pattes du 7805 peuvent &ecirc;tre l&eacute;g&egrave;rement pli&eacute;es comme sur la photo."> | Les pattes du 7805 peuvent &ecirc;tre l&eacute;g&egrave;rement pli&eacute;es comme sur la photo. Ce sera n&eacute;cessaire si vous utilisez un connecteur DIL pour le LCD (socket J8)
<img src="mbhp/mbhp_core_v3_4.jpg" height="353" width="280" alt="Deux cables isol&eacute;s doivent &ecirc;tre soud&eacute;s au dos&nbsp; PCB (voir aussi l'aper&ccedil;u)."> | Deux cables isol&eacute;s doivent &ecirc;tre soud&eacute;s au dos&nbsp; PCB (voir aussi l'<a href="mbhp/mbhp_core_v3.gif">aper&ccedil;u</a>). Ils sont uniquement requis pour l'utilisation de certains modules (par ex. modules IIC, module SID). Si vous &ecirc;tes certain que votre application n'a pas recours &agrave; ces modules, vous pouvez vous abstenir d'installer ces ponts.
<img src="mbhp/mbhp_core_v3_5.jpg" height="288" width="280" alt="TESTS: alimentez votre module une fois que tous les composants sont mont&eacute;s &agrave; l'exception du PIC et de..."> | TESTS: alimentez votre module une fois que tous les composants sont mont&eacute;s &agrave; l'exception du PIC et de l'optocoupleur. V&eacute;rifiez le voltage entre les principaux pins &agrave; l'aide d'un multim&egrave;tre (analogique ou digital, peu importe) avant d'installer le PIC et le 6N138 dans leur socle :<br> IC1:MCLR(1) - IC1:Vss(12) = 5V<br> IC1:Vdd(11) - IC1:Vss(12) = 5V<br> IC1:Vdd(32) - IC1:Vss(31) = 5V<br> IC2(8) - IC2:(5) = 5V
<img src="mbhp/mbhp_core_v3_6.jpg" height="363" width="280" alt="Une photo d'un module termin&eacute; - vous noterez certaines diff&eacute;rences entre ce module et les autres modules CORE..."> | Une photo d'un module termin&eacute; - vous noterez certaines diff&eacute;rences entre ce module et les autres modules CORE, c'est juste que j'en ai mont&eacute; plusieurs en essayant diff&eacute;rentes conceptions :)<br> Cette image montre la derni&egrave;re version.<br> L'&eacute;tape suivante consiste &agrave; <a href="mios_bootstrap.html">uploader le MIOS</a>, et si &ccedil;a ne fonctionne pas, &agrave; <a href="howto_debug_midi.html">d&eacute;bugguer vos connections MIDI.</a>
<!-- /TABLE -->
              </dd>
            </dl>

<dl>
  <dt></dt>
              <h2> &nbsp;</h2>
            </dl>

## Soudage des cables (&agrave; la demande de certains)

<dl>
              <dd>
              </dd>
            </dl>

<dl>
  <dd>
  </dd>
              <dd>
                
<!-- TABLE steps bold=0 -->
<img src="mbhp/cable_soldering1.jpg" height="250" width="320" alt="tout d'abord d&eacute;nudez l'extr&eacute;mit&eacute; du c&acirc;ble &agrave; l'aide d'une pince coupante"> | tout d'abord d&eacute;nudez l'extr&eacute;mit&eacute; du c&acirc;ble &agrave; l'aide d'une pince coupante
<img src="mbhp/cable_soldering2.jpg" height="250" width="320" alt="le c&acirc;ble doit &ecirc;tre &eacute;tam&eacute; afin d'assurer une bonne jonction"> | le c&acirc;ble doit &ecirc;tre &eacute;tam&eacute; afin d'assurer une bonne jonction
<img src="mbhp/cable_soldering3.jpg" height="250" width="320" alt="les connecteurs doivent &ecirc;tre eux aussi pr&eacute;alablement &eacute;tam&eacute;s"> | les connecteurs doivent &ecirc;tre eux aussi pr&eacute;alablement &eacute;tam&eacute;s
<img src="mbhp/cable_soldering4.jpg" height="250" width="320" alt="vous pouvez maintenant souder facilement vos c&acirc;bles &agrave; vos pins sans ajouter de soudure"> | vous pouvez maintenant souder facilement vos c&acirc;bles &agrave; vos pins sans ajouter de soudure
<!-- /TABLE -->
              </dd>
            </dl>

<dl>
   <dt><h2>  PCB pr&ecirc;ts &agrave; l&#39;emploi </h2></dt>
   <dd>
   <p class="INFO">Merci &agrave; Tim alias SmashTV pour la cr&eacute;ation du layout du PCB. Des PCB MBHP_CORE_V3 pr&ecirc;ts &agrave; l&#39;emploi sont disponibles dans le <a href="https://modularaddict.com/core8-pcb-midibox" target="_blank">MIDIbox Shop de Modular Addict</a>.
  </p></dd>
</dl>

<!-- FOOTER -->
