<!-- HEADER 3 ChangeLog of MIDIbox FM -->

# MIDIbox FM Change Log

### Derni&egrave;re Version: V1.1c @ 2008-03-23

- *V1.1c*
  - adresse de d&eacute;part de la table pour les encodeurs
    corrig&eacute;e (les encodeurs ne fonctionnaient pas sur les nouvelles
    installations)
- *V1.1b*
  - prise en charge d'un buffer RAM &agrave; acc&eacute;s direct via SysEx
    (-&gt; voir doc/midibox_fm_sysex_implementation.txt)
  - prise en charge des modules AOUT_NG
- *V1.1*
  - cette version requiert MIOS V1.9 ou sup&eacute;rieure!\
    Elle ne fonctionnera pas avec les anciennes versions du MIOS, car les adresses m&eacute;moire&nbsp;
    &gt;= 0x7c00 sont allou&eacute;es
  - le mapping AOUT&nbsp; est maintenant sauvegard&eacute; dans
    le premier BankStick lorsque vous quittez le menu AOUT. Les valeurs
    sont restaur&eacute;es lors de la phase de d&eacute;marrage.
  - une vue alternative a &eacute;t&eacute;
    impl&eacute;ment&eacute;e pour la page principale, affichant des infos
    plus explicites sur l'instrument en cours d'&eacute;dition (en
    particulier le nom de patch en entier), au lieu de chiffre parfois
    moins parlant.\
    Vous pouvez sur l'ancienne vue ("full") dans le menu CFG. La vue par
    d&eacute;faut peut &ecirc;tre configur&eacute;e dans le fichier
    main.asm/setup\_\*.asm&nbsp;
  - L'&eacute;diteur WT interne permet maintenant de modifier
    tous les param&egrave;tres d'une piste simultan&eacute;ment, ce qui
    acc&eacute;l&egrave;re l'initialisation d'une nouvelle s&eacute;quence
    WT. S&eacute;lectionnez simplement la position step au del&agrave; de
    31 ("All" s'affiche) et modifiez unes des colonnes Mod #1, #2 or #3
  - l'&eacute;diteur WT affiche d&eacute;sormais un '!'
    &agrave; c&ocirc;t&eacute; des param&egrave;tres tant qu'ils n'ont pas
    &eacute;t&eacute; sauvegard&eacute; dans l' EEPROM
  - quelques corrections de bugs mineures, et quelques optimisations...
- *V1.0*
  - version initiale

<!-- FOOTER -->
