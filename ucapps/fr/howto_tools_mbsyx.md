<!-- HEADER 3 MIDIbox .syx configuration -->

*Cette page est consacr&eacute;e au
Firmwares des PIC18F452 bas&eacute;s sur [MIOS](mios.html).
Pour les anciens projets bas&eacute;s sur les PIC16F ,voir <a href="howto_tools_mbsyx_pic16f.html">cette page<br>
</a>*

# MIDIbox .syx configuration

Certaines applications "MIOS" ,comme la [MIDIbox64](midibox64.html), [MIDIbox64E](midibox64e_changelog.html),
[MIDIbox MF](midibox_mf_changelog.html) et la [MIDIO128](midio128_v2.html) proposent des options de
configuration additionelles integr&eacute;es aux "BANKs". A la
diff&eacute;rence du code programme,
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

**Les "Serge's editor" ne supporte
&agrave; ce jour toutes les nouvelles fonctions des** **firmwares**
**PIC18F, la m&eacute;thode d&eacute;crite ici reste donc la seule
fa&ccedil;on d'acc&eacute;der &agrave; toutes les possibilit&eacute;s
offertes par les nouveaux firmwares !**
<table align="center" cellpadding="0" cellspacing="20">
              <tbody>
                <tr>
                  <td><a href="https://www.midiox.com/" target="_blank"><img src="images/moxtitle.gif" alt="Link to the MIDI-OX site" width="160"></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM">T&eacute;l&eacute;chargez
MIDI-OX depuis <a href="https://www.midiox.com/" target="_blank">ce site</a>.</span></td>
                </tr>
                <tr>
                  <td><a href="https://www.perl.com/" target="_blank"><img src="images/lcamel.gif" alt="Link to the perl.com" height="81" width="72"></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM">T&eacute;l&eacute;chargez</span><span class="NORM"> "perl" si il n'est pas install&eacute;
sur votre ordinateur.<br>
Utilisateurs d'Unix : il est le plus souvent inclu dans votre
distribution.<br>
                  </span><span class="NORM">Utilisateurs de </span><span class="NORM">Windows :&nbsp; <a href="https://www.activestate.com/products/perl/" target="_blank">Active Perl</a>.<br>
                  </span><span class="NORM">Utilisateurs de </span><span class="NORM">Mac :&nbsp; <a href="http://www.macperl.com/" target="_blank">MacPerl</a></span></td>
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
Lancez le script mk_syx.pl en tapant : " <i>perl mk_syx.pl [ini-file]</i>."<br>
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
                  <td><a href="mios/bootstrap_sysex1.gif"><img src="mios/bootstrap_sysex1.gif" width="160" alt="R&eacute;glez &quot;Delay after F7&quot; sur 750 mS."></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM">R&eacute;glez "Delay after F7"
sur <b>750 mS</b>.<br>
                  </span><span class="NORM">R&eacute;glez </span><span class="NORM">"Low level output buffer size" sur <b>2048 bytes</b>.<br>
N'activez pas les autres d&eacute;lais comme pour les MIDIbox
bas&eacute;es sur les PIC16F - les d&eacute;lais entre chaque byte ne
sont plus n&eacute;cessaires!<br>
                  </span></td>
                </tr>
                <tr>
                  <td><a href="howto_tools/mbsyx3_pic18f.gif"><img src="howto_tools/mbsyx3_pic18f.gif" width="160" alt="Ouvrez le fichier &quot;.syx&quot;"></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM">Ouvrez le fichier ".syx"</span></td>
                </tr>
                <tr>
                  <td><a href="howto_tools/mbsyx4_pic18f.gif"><img src="howto_tools/mbsyx4_pic18f.gif" width="160" alt="Envoyez-le &agrave; la&nbsp; MIDIbox/MIDIO."></a></td>
                  <td class="gap"></td>
                  <td><span class="NORM">Envoyez-le &agrave; la&nbsp;
MIDIbox/MIDIO.</span></td>
                </tr>
              </tbody>
            </table>

# .syx Upload on a Mac

Le [SysEx Librarian](https://www.snoize.com/SysExLibrarian/)
r&eacute;alis&eacute; par [Snoize](https://www.snoize.com/)
vous permet d'uploader le fichier " .syx "sous MacOS X.\
MERCI Normen pour ce conseil ! Il utilise la configuration suivante:
<div><a href="https://www.snoize.com/SysExLibrarian/"><img src="howto_tools/macos_syx_librarian.jpg" height="361" width="431" alt="Il utilise la configuration suivante"></a></div>

<!-- FOOTER -->
