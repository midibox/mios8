<!-- HEADER 3 MBHP BankStick -->

# MIDIbox Hardware Platform, BankStick

<center><img src="mbhp/mbhp_bankstick.jpg" height="188" width="442"></center>

Le BankStick, pris en charge par la plupart
des projets MIDIbox, est un support de sauvegarde interchangeable et
"hot-plug&play". Il repose sur des EEPROMI2C 32k ou 64k (24LC256, et 24LC512).

Ces EEPROMs permettent de configurer des
adresses sp&eacute;cifiques via les pins #1, #2 et #3, il est ainsi
possible de connecter ensemble 8 EEPROMs, et d'y acc&eacute;der
individuellement depuis le module [MBHP_CORE](mbhp_core.html)&nbsp;:
<center><img src="mbhp/mbhp_multi_bankstick.gif" height="257" width="550"></center>

Les applications MIOS permettent de changer
de BankStick pendant que la MIDIbox tourne, comme on peut le faire avec
un memory stick USB&nbsp;. Pour mes propres MIDIboxes j'utilise une
fiche Sub-D, car les EEPROMs s'ins&egrave;rent sans difficult&eacute;
dans le boitier du connecteur. Mais vous pouvez utiliser d'autres types
de connecteur et/ou de boitiers pour les EEPROMs si vous le souhaitez.\
Circuit:
<center><img src="mbhp/mbhp_bankstick.gif" height="233" width="554"></center>

## Fabricants:

Les EEPROMs IIC sont principalement
fabriqu&eacute;es par Microchip, Atmel et ST. Elles sont compatibles,
mais malheureusement sont l&eacute;g&egrave;rement diff&eacute;rentes:
elles ne disposent pas toutes du m&ecirc;me nombre d'entr&eacute;es
"chip select"!
- **EEPROMs** **Microchip&nbsp;:** nomm&eacute;es "24LC256"
  (32k) et "24LC512" (64k). Elles disposent de trois entr&eacute;es "chip
  select", vous pouvez donc en installer jusqu'&agrave; 8 sur le bus IIC.
- **EEPROMs** **Atmel&nbsp;:**&nbsp;nomm&eacute;es
  "24C256", elles n'existent pas en 64k! Seulement deux entr&eacute;es
  "chip select" (A0 et A1) sont disponibles, ce qui limite le
  nombre&nbsp; de puces installable &agrave; 4.
- **EEPROMs** **ST&nbsp;:**&nbsp;nomm&eacute;es "M24256" -
  n'achetez pas celles-ci, elles ne disposent que d'une seule
  entr&eacute;es "chip select", du coup il n'est possible
  d'acc&eacute;der qu'&agrave; un seul BankStick sur le bus IIC.

## Disponibilit&eacute;:

- *24C256*, Part #ST 24C256 BN6 chez <a href="http://www.reichelt.de" target="_blank">Reichelt</a>
  , pour 1.20E (le num&eacute;ro de catalogue laisse penser qu'il s'agit
  d'EEPROM de la marque ST, mais depuis 2004 ils fournissent des puces
  ATMEL disposant d'entr&eacute;es CS (chip select)
- *24LC256-I/P*, Part #150234-14 chez&nbsp; <a href="http://www.conrad.com" target="_blank">Conrad</a> pour environ 2.80E
- *24LC256-E/P-ND* chez&nbsp; <a href="http://www.digikey.com" target="_blank">Digikey</a>&nbsp;pour environ US $2.40
- *579-24LC256-I/P* chez&nbsp; <a href="http://www.mouser.com" target="_blank">Mouser</a> pour environ US $1.70

## Prise en charge MIOS:

Le concept de BankStick a &eacute;t&eacute; int&eacute;gr&eacute; au&nbsp; [MIOS](mios.html).
Diff&eacute;rentes fonctions sont disponibles pour la lecture et
l'&eacute;criture (MIOS_BANKSTICK\_\*), vous pouvez donc utiliser les
EEPROMs comme m&eacute;moire externe non-volatile pour vos propres
applications. En utilisant les pins d'adressage A0-A2, jusqu'&agrave; 8
chips peuvent &ecirc;tre reli&eacute;es au bis IIC&nbsp; (J4 du module
Core). Ainsi, la taille m&eacute;moire maximum disponible est: 8\*32k =
256k avec des puces 24LC256, et 8\*64k = 512k avec des 24LC512. Le temps
d'acc&eacute;s: en lecture - environ 100 uS, en &eacute;criture -
environ 10 ms, "page writes" (64 byte d'un coup) - environ 10 ms.

## Choisir entre les 24LC256 et les 24LC512?

Vous pouvez utiliser les puces 24LC512 avec
les applications con&ccedil;ues pour les BankStick &agrave; base de
24LC256. Dans ce cas, seule la moiti&eacute; inf&eacute;rieure de la
m&eacute;moire sera utilis&eacute;e. Quelques applications peuvent
g&eacute;rer une puces 24LC512 comme s'il s'agissait de deux 24LC256,
mais &agrave; cause des efforts suppl&eacute;mentaires que cela
implique au niveau programmation et surtout au niveau des tests
&agrave; effectuer pour toutes les variations, dans la plupart des cas
une telle configuration n'est pas propos&eacute;e.

Pour les derni&egrave;res applications telles que [MIDIbox SID V2](midibox_sid.html), [MIDIbox SEQ V3](midibox_seq.html) ou [MIDIbox 808](midibox_808.html),
l'utilisation d'un BankStick 64k est recommand&eacute; afin de pouvoir
sauvegarder le nombre maximum de patches/patterns par bank.

Par exemple, la taille d'un patch MIDIbox
SID est de 512 bytes, et dans la mesure o&ugrave; un message MIDI
"Program Change" permet d'envoyer 128 valeurs diff&eacute;rentes,
128\*512 = 64k sont requis pour sauvegarder une Bank de 128 patchs. Avec
un 24LC256, vous ne pourrez stocker que 64 patchs par bank (la banque
elle m&ecirc;me est s&eacute;lectionn&eacute;e avec le CC#0)

<!-- FOOTER -->
