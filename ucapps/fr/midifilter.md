<!-- HEADER 3 MIDIfilter/Processor -->

# MIDIfilter/Processor

### Date de Cr&eacute;ation: Avril 2002

<center><img src="midifilter/midifilter.jpg" width="575"></center>

J'ai r&eacute;alis&eacute; ce projet en 2002, avant d'avoir cr&eacute;er le [MIOS](mios.html)&nbsp;.
Ce boitier propose quelques fonctionnalit&eacute;s pour le traitements
des &eacute;v&egrave;nements MIDI, et constitue un bon point de
d&eacute;part pour ceux qui veulent se lancer dans la programmation des
PIC, mais finalement il y a peu de gens qui soit vraiment capable
d'impl&eacute;menter un firmware qui r&eacute;pondent &agrave; leurs
besoin, car la programmation des PIC en langage Assembleur est loin
d'&ecirc;tre facile &agrave; g&eacute;rer. Si vous &ecirc;tes
int&eacute;ress&eacute; par l'ancienne solution bas&eacute;e sur les
PIC16F, continuez&nbsp;[ici](midifilter_16f.html).

Des r&eacute;alisations plus complexes deviennent
possibles avec le MIOS, qui offre un large choix de fonction
pr&eacute;-impl&eacute;ment&eacute;es, et supporte des programmations
en [langage](mios_c.html) [C](mios_c.html) ,
langage que vous avez probablement appris &agrave; l'&eacute;cole, et
dans le cas contraire qui reste tr&eacute;s simple &agrave; apprendre.

La page [MIOS C](mios_c.html) propose une
introduction et quelques informations &eacute;l&eacute;mentaires sur ce
qui peut &ecirc;tre r&eacute;alis&eacute;. Mais comme vous le savez
probablement, pas mal d'application plus ou moins complexe sont
d&eacute;j&agrave; disponible sur la page [download](mios_download.html)
, elles vous donneront un aper&ccedil;u des possibilit&eacute;s du MIOS
(et des exemples de programmation). Les membres de la communaut&eacute;
MIDIbox &eacute;changent des conseils et ses trouvailles dans la
section [C Programming](http://www.midibox.org/forum/index.php?board=25.0) du Forum, allez voir de ce c&ocirc;t&eacute; l&agrave; aussi.

Pour un simple boitier permettant de traiter les donn&eacute;es MIDI, un module [MBHP_CORE](mbhp.html)
suffit, l'application peut ensuite &ecirc;tre charg&eacute;e dans le
PIC en suivant la proc&eacute;dure d&eacute;crite &agrave; la page [MIOS Bootstrap](mios_bootstrap.html)&nbsp;, l'installation et l'utilisation du compilateur C est d&eacute;crite &agrave; la page [MIOS C](mios_c.html)&nbsp;. Notez que l'ajout d'un [LCD](mbhp_lcd.html)
peut &ecirc;tre utile pour le d&eacute;buggage (des &eacute;crans LCD
2x16 r&eacute;tro-&eacute;clair&eacute;s se trouve pour moins de 10
EUR). En ajoutant des modules DIN, DOUT, AIN de la [MIDIbox Hardware Platform](mbhp.html),
vous serez en mesure d'impl&eacute;menter votre propre application de
contr&ocirc;leur MIDI sans trop d'effort de programmation.

Exemples de programmation&nbsp;-&gt; voir le bas de&nbsp;[cette page](mios_c.html)

<!-- FOOTER -->
