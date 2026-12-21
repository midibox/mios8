<!-- HEADER 3 MIDIbox Hardware Platform -->

# MIDIbox Hardware Platform

<div><img src="mbhp/mbhp.jpg" alt="" width="499" height="300"></div>

La MIDIbox Hardware Platform est le
r&eacute;sultat de mon travail sur les controleurs MIDI depuis
plusieurs ann&eacute;es. Cette plateforme repose sur diff&eacute;rents
"modules" interchangeables et r&eacute;utilisables en fonction du
projet &agrave; r&eacute;aliser.\
Bien s&ucirc;r, ce concept n'a rien de nouveau, vous avez sans doute
d&eacute;j&agrave; jet&eacute; un oeil &agrave; l'int&eacute;rieur d'un
vieux t&eacute;l&eacute;viseur, ou d'une chaine HIFI, d'un ordinateur,
ou - &eacute;videmment - d'un synth&eacute;tiseur analogique modulaire
? Tous sont constitu&eacute;s de petites unit&eacute;s, dont les
interactions sont g&eacute;r&eacute;s par le biais d'une interface
commune. C'est en suivant cette approche, simplifiant la
compr&eacute;hension de syst&egrave;mes techniquement complexes, que la
"MBHP" a &eacute;t&eacute; concue.

Les avantages de la plateforme:
- des modules bien distincts et tous document&eacute;s
- des circuits simples ,de petite taille
- r&eacute;alisable avec des PCBs simple couche
  (single-layer) et des platines d'&eacute;ssai
- les PCBs sont design&eacute; sur un programme CAD
  freeware
- diff&eacute;rentes applications pour
  diff&eacute;rentes configurations
- ouverte &agrave; de futures extensions pour les
  passionn&eacute;s
- de nombreux exemples de programmation dans la section
  "MIOS Download"
- **NON-COMMERCIAL!**

Voici en exemple quelques diagrammes de
configurations possibles pour diff&eacute;rentes applications ,toutes
r&eacute;alisables avec la "MBHP" - notez que ces exemples sont
bas&eacute;s sur l'ancien design des PIC16F , allez aussi voir &agrave;
la page d'introduction sur le nouveau [MIOS](mios.html) !
<dl>
              <dd>
                <table border="0" cellpadding="0" cellspacing="5" width="100%">
                  <tbody>
                    <tr>
                      <td class="TABCOLOR1"><span class="fs-small"><strong>Project</strong></span></td>
                      <td class="TABCOLOR1"><span class="fs-small"><strong>Module
Diagramm</strong></span></td>
                      <td class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
                    </tr>
                    <tr>
                      <td class="TABCOLOR2"><a href="midibox64.html">MIDIbox64</a></td>
                      <td class="TABCOLOR2"><a href="mbhp/mbhp_midibox64.gif">mbhp_midibox64.gif</a></td>
                      <td class="TABCOLOR2">Une MIDIbox64
compl&egrave;te<br>
                      </td>
                    </tr>
                    <tr>
                      <td class="TABCOLOR2"><a href="midibox64.html">MIDIbox64</a></td>
                      <td class="TABCOLOR2"><a href="mbhp/mbhp_midibox64_lc.gif">mbhp_midibox64_lc.gif</a></td>
                      <td class="TABCOLOR2">Une version
"&eacute;conomique" de la MIDIbox64</td>
                    </tr>
                    <tr>
                      <td class="TABCOLOR2"><a href="midibox16e.html">MIDIbox64E</a></td>
                      <td class="TABCOLOR2"><a href="mbhp/mbhp_midibox64e.gif">mbhp_midibox64e.gif</a></td>
                      <td class="TABCOLOR2">Une MIDIbox64E avec 16
encoders rotatifs, 16 "LED rings" et 32 boutons</td>
                    </tr>
                    <tr>
                      <td class="TABCOLOR2"><a href="midibox16e.html">MIDIbox64E</a></td>
                      <td class="TABCOLOR2"><a href="mbhp/mbhp_midibox64e_lc.gif">mbhp_midibox64e_lc.gif</a></td>
                      <td class="TABCOLOR2">Une version
"&eacute;conomique" de la MIDIbox64E avec 1 encoder rotatif et 30
boutons</td>
                    </tr>
                    <tr>
                      <td class="TABCOLOR2"><a href="midibox16e.html">MIDIbox64E</a></td>
                      <td class="TABCOLOR2"><a href="mbhp/mbhp_midibox64e_full.gif">mbhp_midibox64e_full.gif</a></td>
                      <td class="TABCOLOR2">Une autre variante de la
MIDIbox64E avec 64 encoders rotatifs et 64 "LED rings"</td>
                    </tr>
                    <tr>
                      <td class="TABCOLOR2"><a href="midio128_v2.html">MIDIO128</a></td>
                      <td class="TABCOLOR2"><a href="mbhp/mbhp_midio128.gif">mbhp_midio128.gif</a></td>
                      <td class="TABCOLOR2">Une console MIDI avec 128
boutons et 128 LEDs</td>
                    </tr>
                    <tr>
                      <td class="TABCOLOR2"><a href="midimon.html">MIDImon</a></td>
                      <td class="TABCOLOR2"><a href="mbhp/mbhp_midimon.gif">mbhp_midimon.gif</a></td>
                      <td class="TABCOLOR2">Un MIDI-Monitor</td>
                    </tr>
                    <tr>
                      <td class="TABCOLOR2"><a href="midimon.html">MIDImon</a></td>
                      <td class="TABCOLOR2"><a href="mbhp/mbhp_midimon_mtc.gif">mbhp_midimon_mtc.gif</a></td>
                      <td class="TABCOLOR2">Un MIDI-Monitor avec un
affichage du MTC <br>
                      </td>
                    </tr>
                    <tr>
                      <td class="TABCOLOR2"><a href="midimerger.html">MIDImerger</a></td>
                      <td class="TABCOLOR2"><a href="mbhp/mbhp_midimerger.gif">mbhp_midimerger.gif</a></td>
                      <td class="TABCOLOR2">Un MIDI merger</td>
                    </tr>
                    <tr>
                      <td class="TABCOLOR2"><a href="midifilter.html">MIDIfilter</a></td>
                      <td class="TABCOLOR2"><a href="mbhp/mbhp_midifilter.gif">mbhp_midifilter.gif</a></td>
                      <td class="TABCOLOR2">Un MIDIfilter/processor
programmable <br>
                      </td>
                    </tr>
                    <tr>
                      <td class="TABCOLOR2"><a href="midibox_sid.html">MIDIbox
SID</a></td>
                      <td class="TABCOLOR2"><a href="mbhp/mbhp_sid_v3.gif">mbhp_sid.gif</a></td>
                      <td class="TABCOLOR2">Un synth&eacute;tiseur MIDI</td>
                    </tr>
                  </tbody>
                </table>
              </dd>
            </dl>

Et voici les diff&eacute;rents modules
existants (notez que les liens vers les modules sont aussi
pr&eacute;sents sur la barre de navigation) :

## Available MBHP Modules

Please use the navigation bar at the left side to display the informations about the official MBHP modules.

## PCBs and Kits

Schematics and PCB layouts are published on the MBHP pages for people who want to etch the boards at home, or customize the layouts for their own purposes.

Alternatively, premade PCBs and even complete Kits can be ordered at:
- <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">Modular Addict's MIDIbox Shop</a>: located in USA (ships worldwide) - PCBs, Kits, preburned PICs and STM32, Encoders, Potentiometers, LEDs, and other MIDIbox parts.
- <a href="https://www.mikes-elektronikseite.de" target="_blank">Mikes Elektronikseite</a>: located in Germany (ships worldwide too) - PCBs, Kits, preburned PIC18F452, Parts

**Compare prices and service before ordering!**

<!-- FOOTER -->
