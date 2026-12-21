<!-- HEADER 3 MIDIbox .syx configuration -->

*Cette page est consacr&eacute;e aux*
*anciens* *Firmwares des* *PIC16F877/PIC16F874 . Pour les
nouveaux projets bas&eacute;s sur MIOS et les PIC18F ,voir [cette page](howto_tools_mbsyx_fr.html)*

# MIDIbox .syx configuration

Certaines applications des MIDIbox comme la
[MIDIbox Plus](midibox_plus.html), [MIDIbox64](midibox64.html), [MIDIbox64E](midibox64e_changelog.html),
[MIDIbox MF](midibox_mf_changelog.html) et la [MIDIO128](midio128_v2.html) proposent des options de
configuration additionelles
integr&eacute;es aux "BANKs". A la diff&eacute;rence du code programme,
ces "memory dumps" peuvent &ecirc;tre charg&eacute;s "on-the-fly" ,
pendant le fonctionement normal de la MIDIbox, et certaines des
applications permettent &eacute;galement de sauvegarder ces "dumps" sur
un [BankStick](mbhp_bankstick.html), afin de vous permettre
de passer d'un setup &agrave; l'autre tr&egrave;s rapidement.

Il y a deux fa&ccedil;on d'&eacute;diter le
contenu d'une "Bank". Vous pouvez aussi bien utiliser [mk_syx](midibox/mk_syx.zip) ou mk_midio128_syx script pour
une &eacute;dition en mode texte&nbsp; (la mani&egrave;re la plus
rapide pour changer un grand nombre de r&eacute;glages), que vous
servir des "Serge's vmidibox editors" que vous trouverez d&eacute;cris [ici](howto_tools_syxedit.html) (GUI configuration).
<table align="center" cellpadding="0" cellspacing="20">
              <tbody>
                <tr>
                  <td><a href="https://www.midiox.com/" target="_blank"><img src="images/moxtitle.gif" alt="Link to the MIDI-OX site" width="160"></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM"> </span><span class="NORM">T&eacute;l&eacute;chargez
MIDI-OX depuis</span><span class="NORM"> <a href="https://www.midiox.com/" target="_blank">this site</a>.</span></td>
                </tr>
                <tr>
                  <td><a href="https://www.perl.com/" target="_blank"><img src="images/lcamel.gif" alt="Link to the perl.com" height="81" width="72"></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM">T&eacute;l&eacute;chargez</span><span class="NORM"> "perl" si il n'est pas install&eacute; sur votre
ordinateur.<br>
Utilisateurs d'Unix : il est le plus souvent inclu dans votre
distribution.<br>
                  </span><span class="NORM">Utilisateurs de </span><span class="NORM">Windows :</span><span class="NORM"> <a href="https://www.activestate.com/products/perl/" target="_blank">Active Perl</a>.<br>
                  </span><span class="NORM">Utilisateurs de </span><span class="NORM">Mac&nbsp; </span><span class="NORM"><a href="http://www.macperl.com/" target="_blank">MacPerl</a></span></td>
                </tr>
                <tr>
                  <td><a href="howto_tools/mbsyx1.gif"><img src="howto_tools/mbsyx1.gif" width="160" alt="Ouvrez un fichier &quot; .ini&quot; avec votre &eacute;diteur de texte favori et changez les r&eacute;glages selon vos..."></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM">Ouvrez un fichier " .ini" avec
votre &eacute;diteur de texte favori et changez les r&eacute;glages
selon vos besoins.</span></td>
                </tr>
                <tr>
                  <td><a href="howto_tools/mbsyx2.gif"><img src="howto_tools/mbsyx2.gif" width="160" alt="Ouvrez une invite de commandes et placez-vous dans le r&eacute;pertoire qui contient le fichier &quot;.ini &quot;."></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM">Ouvrez une invite de commandes
et placez-vous dans le r&eacute;pertoire qui contient le fichier ".ini
".<br>
Lancez le script mk_syx.pl en tapant :<br>
                  </span><span class="NORM">&nbsp;<i>perl mk_syx.pl
[ini-file]</i>.<br>
Exemple: <i>perl mk_syx.pl midibox64.ini</i></span></td>
                </tr>
                <tr>
                  <td><a href="howtosysex/snap1.gif"><img src="howtosysex/snap1.gif" width="160" alt="Lancez maintenant MIDI-OX et configurez les ports MIDI In/Out ."></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM">Lancez maintenant MIDI-OX et
configurez les ports MIDI In/Out .</span></td>
                </tr>
                <tr>
                  <td><a href="mios/bootstrap_sysex0.gif"><img src="mios/bootstrap_sysex0.gif" width="160" alt="Assurez-vous que les &eacute;v&egrave;nements se pr&eacute;sentant au port MIDI IN ne sont pas renvoy&eacute;s au port MIDI..."></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM">Assurez-vous que les
&eacute;v&egrave;nements se pr&eacute;sentant au port MIDI IN ne sont
pas renvoy&eacute;s au port MIDI OUT</span><span class="NORM"> afin
d'&eacute;viter une boucle MIDI !</span><span class="NORM"> (la case en
bas &agrave; gauche permet de d&eacute;sactiver la connection
automatique lors de la s&eacute;lection des ports).<br>
                  </span><span class="NORM">V&eacute;rifier le routage
(mapping) des ports sur la partie droite : le </span><span class="NORM">port
                  </span><span class="NORM">MIDI In ne devrait pas
appara&icirc;tre dans la liste!</span></td>
                </tr>
                <tr>
                  <td><a href="howtosysex/snap2.gif"><img src="howtosysex/snap2.gif" width="160" alt="Assurez-vous que le SysEx est activ&eacute;."></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM">Assurez-vous que le</span><span class="NORM"> SysEx est activ&eacute;.</span></td>
                </tr>
                <tr>
                  <td><a href="howtosysex/snap3.gif"><img src="howtosysex/snap3.gif" width="160" alt="D&eacute;marrez l'outil SysEx ."></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM">D&eacute;marrez l'outil SysEx .</span></td>
                </tr>
                <tr>
                  <td><a href="howtosysex/snap4.gif"><img src="howtosysex/snap4.gif" width="160" alt="Allez dans le menu de configuration ."></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM">Allez dans le menu de
configuration .</span></td>
                </tr>
                <tr>
                  <td><a href="howto_tools/midiox_mbsyx_setup.gif"><img src="howto_tools/midiox_mbsyx_setup.gif" width="160" alt="IMPORTANT:la configuration de l'outil SysEx&nbsp; est differente de la configuration requise pour le Bootstrap Loader!"></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM"><b>IMPORTANT:</b>la
configuration de l'outil SysEx&nbsp; est <b>differente</b> de la
configuration requise pour le <a href="mios_bootstrap.html">Bootstrap
Loader</a>! Pour l'upload d'une bank, le "Low Level Output Buffer" doit
&ecirc;tre r&eacute;gl&eacute; sur&nbsp; : Size = 1
Byte, Delay = 20 ms!</span></td>
                </tr>
                <tr>
                  <td><a href="howto_tools/mbsyx3.gif"><img src="howto_tools/mbsyx3.gif" width="160" alt="Ouvrez le fichier &quot;.syx&quot;"></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM">Ouvrez le fichier ".syx"</span></td>
                </tr>
                <tr>
                  <td><a href="howtosysex/snap7.gif"><img src="howtosysex/snap7.gif" width="160" alt="Envoyez-le &agrave; la&nbsp; MIDIbox/MIDIO."></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM">Envoyez-le &agrave; la&nbsp;
MIDIbox/MIDIO.</span></td>
                </tr>
              </tbody>
            </table>

<!-- FOOTER -->
