<!-- HEADER 3 ChangeLog of MIDIbox SEQ -->

# MIDIbox SEQ V3: ChangeLog

### Derni&egrave;re Version:&nbsp;V3.3 @ 2008-08-03

- *V3.3*
  - La page Edit affiche maintenant "MUTED" &agrave; la place du num&eacute;ro de piste lorsque la piste est mut&eacute;e
  - Modification du format d'assignation des LEDs dans le fichier setup\_\*.asm
  - Il est maintenant possible d'inverser la
    polarit&eacute; des rails de cathodes pour les LED BLM cathode s'il
    vous est n&eacute;cessaire d'ajouter un pilote &agrave; base de
    transitor\
    (-&gt; DEFAULT_SRM_CATHODES_INV_MASK)
  - Matrice de Bouton/LED: comportement
    sp&eacute;cial pour la page Pattern: shows selected pattern, permet de
    s&eacute;lectionner un nouveau pattern (acc&eacute;s direct et vraiment
    intuitif aux s&eacute;quences des 4 groupes de patterns :)
  - un nouveau param&egrave;tre CC - NRPN/Loopback -
    ajout&eacute;: il permet de s&eacute;lectionner le pasqui doit
    &ecirc;tre jou&eacute; depuis une autre piste via Loopback (CC#64).\
    les valeurs de CC 1-32 sont utilis&eacute;es pour activer le pas suivant, la valeur 0 est ignor&eacute;e.\
    Exemple de configuration:
    - piste&nbsp;1: Loopback, Canal #2, Mode CC/CC/CC, CC#A sur 64, Length 4\
      Layer A Step 1: 2, Step 2: 0, Step 3: 7, Step 4: 15
    - piste&nbsp;2: configuration normale, programmer quelques notes ou CC pour votre synth&eacute;tiseur

    appuyez sur PLAY: la&nbsp;piste 2 va jouer les pas 2, 3, 7, 15, 2, 3, 7, 15, ... - pilot&eacute;s depuis la piste 1\
    Variations: par ex. utlisez diff&eacute;rentes valeurs de clock divider/directions/lengths pour les deux pistes
  - Fonction Tap Tempo impl&eacute;ment&eacute;e.\
    trois moyens d'acc&eacute;der &agrave; cette fonction:
    - page BPM (nouvelle entr&eacute;e dans le menu), tap tempo avec le bouton GP #8
    - pressez&maintenez le bouton MENU, tap tempo avec le bouton PLAY
    - bouton d&eacute;di&eacute; optionnel (assignable dans le fichier setup\_\*.asm)

    Pressez le bouton au moins 4 fois pour d&eacute;finir un nouveau BPM.\
    Si le s&eacute;quenceur n'est pas en lecture, la lecture se lancera automatiquement &agrave; la 5i&egrave;me pression\
    **Notez que MIOS V1.9f (ou sup&eacute;rieur) est requis pour cette fonction!**
  - Support exp&eacute;rimental pour l'enregistrement Live polyphonique en mode Event 4 (Note/Note/Note)\
    Essayez et donner votre avis!
  - il est maintenant possible de d&eacute;finir la longueur d'une mesure (-&gt; page OPTions&nbsp;)\
    La longueur est r&eacute;gl&eacute;e &agrave; 16 pas d'1/6 de temps par defaut, et peut aller de 1 &agrave; 256 pas.\
    Ce r&eacute;glage affecte:
    - la fonction synch-to-measure pour le changement de pattern (le pattern change apr&eacute;s (x) pas)
    - la fonction synch-to-measure pour la r&eacute;initialisation du clock divider
    - l'icr&eacute;menteur de boucle en mode Song
    - le m&eacute;tronome ("Meas.Note" jou&eacute;es apr&eacute;s (x) steps)
    - la position de song affich&eacute;e sur la page Song (indique la position de pas de r&eacute;f&eacute;rence)

    Note: si le nombre max. de pas est diff&eacute;rent de la longueur de
    piste, il est pr&eacute;f&eacute;rable d'activer la fonction
    synch-to-measure pour chaque piste (-&gt; page divider), afin que les
    pistes reste en synchro avec la position de pas de
    r&eacute;f&eacute;rence. Vous pouvez la laisser
    d&eacute;sctiv&eacute;es si vous souhaitez jouer vos pistes de
    fa&ccedil;on asynchrone par rapport &agrave; la position step de
    r&eacute;f&eacute;rence.
- *V3.2d*
  <ul>
                    <ul>
                      <li>BankSticks 64k maintenant
  s&eacute;lectionn&eacute; par d&eacute;faut dans l'application, vous
  devez adapter le fichier setup_*.asm si vous n'avez connect&eacute; que
  des Banksticks 32k</li>
                    </ul>
                    <li>Some minor improvements</li>
                  </ul>
- *V3.2c*
  - Prise en charge du module AOUT_NG
  - les sorties gate sur J5 fonctionnent de
    nouveau
- *V3.2b*
  - R&eacute;-&eacute;dition pour GPUTILS
- *V3.2a*
  - Le menu Record dispose maintenant d'une
    option
    "Toggle Gate" qui permet d'activer/effacer le trigger Gate du pas
    s&eacute;lectionn&eacute; - utilisez cette fonction pour
    effacer/rapeller un pas enregistr&eacute; involontairement.
  - Les touches "remotes" ne sont plus
    renvoy&eacute;es vers le gestionnaire/routeur MIDI.
  - Les r&eacute;glages du Router pour le
    second port MIDI In sont maintenant stock&eacute;s dans l'EEPROM.
  - La fonction de changement de Pattern et de
    Song
    via MIDI pr&eacute;c&eacute;demment
    impl&eacute;ment&eacute;e peut
    maintenant &ecirc;tre d&eacute;sactiv&eacute;e en
    &eacute;ditant les
    entr&eacute;es "DEFAULT_MIDI_PATTERN_CHANGE_CC" et
    "DEFAULT_MIDI_SONG_CHANGE_VIA_PC" dans le fichier setup\_\*.asm.
  - L'Arpeggiator peut maintenant jouer les
    notes
    "sans note de r&eacute;f&eacute;rence", c'est &agrave; dire
    juste en
    fonction de l'ordre dans lequel les notes ont &eacute;t&eacute;
    re&ccedil;ues.\
    Cette option peut &ecirc;tre
    activ&eacute;e/d&eacute;sactiv&eacute;e dans le menu "Track
    Mode".

<!-- -->

- *V3.2*
  - Les Songs peuvent maintenant
    &ecirc;tre s&eacute;lectionn&eacute;es via Program Change
  - les Pattern des groupes #1-#4 peuvent
    maintenant &ecirc;tre s&eacute;lectionn&eacute;s via
    CC#112..CC#115
  - Prise en charge des bases temporelles
    ternaires (Triplet)\
    L'affichage de la page "clock divider" a &eacute;t&eacute;
    refait:\
    <img class="lcd" src="midibox_seq/cs3/menu08_01.gif" alt="Clock Divider" height="38" width="962">
  - Ajout d'un mode "MIDI clock Auto" : le
    s&eacute;quenceur passe automatiquement en mode master lorsque la
    touche Play est enfonc&eacute;e. Il bascule automatiquement en mode
    slave si une MIDI clock ou des &eacute;v&egrave;nements MIDI
    Start/Stop/Continue sont re&ccedil;us.\
    Cette fonction (activ&eacute;e par d&eacute;faut) peut
    &ecirc;tre d&eacute;sactiv&eacute;e via le menu BPM.
  - Ajout d'un pin start/stop, sur le pin
    J6:SC (RC1) du module Core.
  - Prise en charge d'un second port MIDI IN
    (sur le premier module MBHP_IIC_MIDI)\
    Pour utiliser ce port, la ligne RI_N du module IIC doit &ecirc;tre
    connect&eacute;e au pin J6:SI (RC3) du module Core (-&gt; voir [ce
    sch&eacute;ma](midibox_seq/mbseq_v3_interconnections.pdf)).\
    Ce port MIDI IN peut &ecirc;tre utilis&eacute; comme
    entr&eacute;e alternative pour la r&eacute;ception de Notes
    (-&gt; Transposer/Arpeggiator), de CCs (-&gt;
    Param&egrave;tres) ou de Program Changes.\
    Ce deuxi&egrave;me port MIDI IN \*ne peut pas\* &ecirc;tre
    utilis&eacute;
    pour la r&eacute;ception d'une MIDI clock (utilisez pour
    &ccedil;a le
    port MIDI IN du module Core), ou pour recevoir/renvoyer des
    donn&eacute;es SysEx !
  - La page "MIDI config" a
    &eacute;t&eacute; refaite.\
    Le MIDI Router peut maintenant router les
    &eacute;v&egrave;nements
    re&ccedil;us sur le deuxi&egrave;me port MIDI IN vers les ports
    MIDI OUT\
    <img class="lcd" src="midibox_seq/cs3/menu19_01.gif" alt="MIDI Cfg" height="38" width="962">
  - La gamme de
    r&eacute;f&egrave;rence peut maintenant &ecirc;tre soit
    "globale" soit relative aux patterns. A la diff&eacute;rence du
    mode global (o&ugrave; la gamme est stock&eacute;e dans l'
    EEPROM interne), si la gamme de r&eacute;f&egrave;rence est
    stock&eacute;e dans un des patterns G1/G2/G3 ou G4, elle sera
    automatiquement mise &agrave; jour (si diff&eacute;rente) lors
    d'un changement de pattern.\
    Seul un des 4 groupes peut stocker la gamme de
    r&eacute;f&egrave;rence, vous pouvez choisir lequel via le menu
    UTIL-&gt;OPT\
    <img class="lcd" src="midibox_seq/cs3/menu25_01.gif" alt="Options" height="38" width="962">
  - La gamme de
    r&eacute;f&egrave;rence peut de plus
    &ecirc;tre contr&ocirc;l&eacute;e via le CC#3, donc aussi
    par le port
    Loopback. Ce qui signifie que cette gamme peut &ecirc;tre
    modifi&eacute;e
    dynamiquement par une piste envoyant le CC appropri&eacute; vers le
    port Loopback.\
    Le CC ne fonctionne que lorsque la gamme de
    r&eacute;f&egrave;rence est en mode "Global" (menu
    UTIL-&gt;OPT)
  - La fondamentale de la gamme peut
    maintenant
    &ecirc;tre modifi&eacute;e via le menu UTIL-&gt;OPT (par
    d&eacute;faut
    elle est d&eacute;finie en fonction de la note de base du
    Transposer-&gt; r&eacute;glage "KEYB" )\
    Comme pour la gamme de r&eacute;f&egrave;rence, la fondamentale
    est soit globale soit relative &agrave; un pattern.
  - Les fonctions "paste" et "clear" sont
    maintenant
    applicable soit &agrave; la piste enti&egrave;re (comme dans la
    V3.1),
    soit seulement au pas (comme dans une des pr&eacute;-version V3.0)
    "Steps only" est le r&eacute;glage par d&eacute;faut (je
    pr&eacute;f&egrave;re ce mode).\
    Le comportement de cette fonction est modifiable via le menu
    UTIL-&gt;OPT.
  - Prise en charge d'un &eacute;cran LED
    digits &agrave; trois chiffres, pour l'affichage du BPM en mode
    Master. L'&eacute;cran affiche "SLA" en mode Slave (pas de
    d&eacute;tection du BPM pour cet &eacute;cran!)\
    Vous trouverez les sch&eacute;mas ici: [MIDIbox SEQ V3 Hardware
    Options](midibox_seq_v3_options.html)
  - Corrections de bugs.
- *V3.1*
  - ajout d'une nouvelle page "Random
    Generator", qui remplace l'ancienne fonction Random du menu Utility.\
    <img class="lcd" src="midibox_seq/cs3/menu27_01.gif" alt="Random" height="38" width="962">\
    Dans cette page, l'intensit&eacute; pour les trois Layers de
    param&egrave;tres et les trois Trigger-Layers peut &ecirc;tre
    configur&eacute;e ind&eacute;pendamment
  - la fonction "Synch to
    Measure"&nbsp;remets maintenant
    &agrave; z&eacute;ro la position de lecture, et plus
    particuli&egrave;rement les param&egrave;tres de progressions -
    vous
    allez appr&eacute;cier l'effet :-)
  - Support des BankSticks 64k,
    assign&eacute;s au stockage des Songs (Mode 4)\
    Ceci permet de sauvegarder jusqu'&agrave; 32 Songs\
    Si vous utilisier un BankStick 64k en mode 32k, la partie haute ne sera
    pas initialis&eacute;e. Pour une initialisation
    compl&egrave;te, suivez la proc&eacute;dure suivante:
    - 1\) Cr&eacute;ez une sauvegarde des
      32k du BankStick que vous utilisiez. Ceci peut &ecirc;tre fait
      depuis MIDI-Ox avec la requ&ecirc;te SysEx suivante:\
      F0 00 00 7E 40 00 31 40 00 20 00 F7\
      (Note: le bit 6:4 du septi&egrave;me byte s&eacute;lectionne le
      num&eacute;ro de BankStick, il est suppos&eacute; ici que le
      BankStick est connect&eacute; sur CS3 - si ce n'est pas le cas,
      changez cette valeur, par ex. pour CS7 utilisez la valeur "71" au lieu
      de "31")\
      MIDI-Ox doit recevoir 37896 Bytes\
      NOTE: dans MIDI-Ox configurez "Delay after F7" sur 600 mS.Ce
      param&egrave;tre est accessible via le menu Setup-&gt;Configure
      de la fen&ecirc;tre SysEx Tool
    - 2\) Basculez vers le menu FORMATet
      formattez le&nbsp;BankStick Song.
    - 3\) Uploadez votre sauvegarde
      du&nbsp;BankStick 32k
  - la valeur "Loop x16" pour la fonction
    Song&nbsp; &eacute;tait manquante.Cette valeur a
    &eacute;t&eacute; rajout&eacute;e entre "x15" et "Jump
    Pos", de fait les actions "Jump Pos", "Jump Song" et "Dump Mixer Map"
    de vos Songs existantes doivent &ecirc;tre re-adapt&eacute;es!
  - le pointeur de position de Song entrant
    n'&eacute;tait pas g&eacute;r&eacute; correctement en mode
    MIDI clock "slave", le s&eacute;quenceur se
    d&eacute;synchronisait - le probl&egrave;me est
    corrig&eacute; dans cette version.
  - divers bugfixes.
- *V3.0*
  - Version initiale.
  - Les d&eacute;tails sur les changements
    par rapport &agrave; la MIDIbox SEQ V2 sont d&eacute;cris dans
    le fichier CHANGELOG.txt de l'archive de l'application.

<!-- FOOTER -->
