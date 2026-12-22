<!-- HEADER 3 MIDIbox SID V2 User Manual --- Installation -->

**[Back to main page...](midibox_sid_manual.html)**

# MIDIbox SID V2

# Manuel --- Installation

## Initial Installation of the Master Core

- **1)** Chargez le [bootloader MIOS](mios_bootstrap.html) dans le microcontr&ocirc;leur avec votre programmateur de PIC (par exemple le [MBHP_BURNER](mbhp_burner.html)). Le fichier .hex est disponible dans le r&eacute;pertoire pic18f4685/burner de [l'archive MIOS update](mios_download.html).\
  Si vous avez achet&eacute; votre PIC chez <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV</a> ou chez <a href="https://forum.midibox.org" target="_blank">Doc</a>,
  le PIC est d&eacute;j&agrave; "pr&eacute;-programm&eacute;", dans ce
  cas, vous n'avez plus qu'&agrave; uploader le code restant via MIDI
  (pas de programmateur de PIC requis)
- **2)** Installez la derni&egrave;re version du [MIOS](mios.html) &agrave; l'aide de [MIOS Studio](mios_studio.html).&nbsp;Le fichier .hex est disponible dans le r&eacute;pertoire [MIOS update package](mios_download.html)&nbsp; (dossier pic18f4685/midi)
- **3)**&nbsp;Installez la derni&egrave;re version de la [midibox_sid_v2](mios_download.html) avec [MIOS Studio](mios_studio.html).
- **4)** Si des [BankSticks](mbhp_bankstick.html)
  vierges sont connect&eacute;s au module Core ma&icirc;tre, le firmware
  lancera automatiquement le formatage de ces derniers.
  L'op&eacute;ration prends quelques se&ccedil;ondes. Apr&eacute;s le
  formatage, vous pouvez charger la banque de presets avec votre
  &eacute;diteur SysEx favori (par ex. MIDI-Ox), cette banque est
  disponible dans le r&eacute;pertoire presets/ de l'archive
  midibox_sid_v2&nbsp;.

## &nbsp;Installation initiale des Cores Esclaves

- **1)** Chargez le [MIOS Bootloader](mios_bootstrap.html)
  dans le microcontr&ocirc;leur si ce n'est d&eacute;j&agrave; fait. Si
  le logiciel de votre programmateur vous le permet, changez le PIC ID
  header, utilisez:
  - *0000000000000001* pour le premier module Slave
  - *0000000000000002*&nbsp;pour le second module Slave
  - *0000000000000003*&nbsp;pour le troisi&egrave;me module Slave

  <span class="LI">Pas de panique si vous ne trouvez pas
  cette option dans votre logiciel, vous pourrez changez l'ID plus tard,
  une fois le MIOS install&eacute;.</span>
- **2)**&nbsp;Installez la derni&egrave;re version du [MIOS](mios.html) avec [MIOS Studio](mios_studio.html)
- **3)** si l'ID mat&eacute;rielle MIOS n'a pas
  &eacute;t&eacute; adapt&eacute;e &agrave; l'installation du Bootloader,
  vous devez le faire maintenant. T&eacute;l&eacute;chargez l'application
  "change_id" disponible sur la page [MIOS Download](mios_download.html), et uploadez les fichiers .hex suivant avec [MIOS Studio](mios_studio.html):
  - *device_id_01.hex*&nbsp;pour le premier module Slave
  - *device_id_02.hex*&nbsp;pour le second module Slave
  - *device_id_03.hex*&nbsp;pour le troisi&egrave;me module Slave
- **4)**&nbsp;Installez la derni&egrave;re version de la [midibox_sid_v2](mios_download.html) avec [MIOS Studio](mios_studio.html).

**IMPORTANT:** une connection MIDI
bi-directionnelle est requise pour uploader le code vers les modules
Slaves. Normalement le port MIDI Out de votre MIDIbox SID V2 est
uniquement connect&eacute; au module Core Master. Il y a deux moyens de
relier vos modules Slaves &agrave; votre interface MIDI :
- **a)** installez temporairement le PIC dans le
  socle du module Master. C'est la solution la plus simple, notament car
  vous r&eacute;alisez ainsi l'installation sur un module
  d&eacute;j&agrave; test&eacute; (si vous avez d&eacute;j&agrave;
  uploader avec succ&eacute;s le code pour le PIC Master).
- **b)** modifiez le c&acirc;blage MIDI &agrave;
  l'interieur de votre MIDIbox. Tout d&eacute;pend de votre
  impl&eacute;mentation mat&eacute;rielle. Par exemple, sur le <a href="https://www.midibox.org/dokuwiki/wilba_mb_6582" target="_blank">circuit MB-6582</a> vous disposez de jumper vous permettant de modifier le routing des ports MIDI Out.

## Mettre le Firmware &agrave; Jour avec une Nouvelle Version

C'est simple: uploadez simplement le dernier firmware [midibox_sid_v2](mios_download.html) dans le module Master avec&nbsp; [MIOS Studio](mios_studio.html).

Une fois que le Firmware est charg&eacute;,
et que s'affiche le num&eacute;ro de version, appuyez et maintenez
enfonc&eacute; le bouton MENU de votre [Surface de Contr&ocirc;le](midibox_sid_manual_hw.html) pour "cl&ocirc;ner" le nouveau firmware via l'interface CAN.

<!-- FOOTER -->
