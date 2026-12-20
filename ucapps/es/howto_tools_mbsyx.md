<!-- HEADER 3 MIDIbox .syx configuration -->

*Esta p&aacute;gina se ha
escrito para firmwares PIC18F452 basados en* *&nbsp;[MIOS](mios.html).&nbsp;Para
proyectos con el viejo PIC16F ver* *[esta p&aacute;gina](howto_tools_mbsyx_pic16f.html)*

# Configuraci&oacute;n MIDIbox .syx&nbsp;

Algunas aplicaciones MIOS como&nbsp;[MIDIbox64](midibox64.html), [MIDIbox64E](midibox64e_changelog.html), [MIDIbox MF](midibox_mf_changelog.html) y [MIDIO128](midio128.html)&nbsp;nos dan
opciones de configuraci&oacute;n adicional que son parte de un
"Banco". A diferencia del c&oacute;digo de programa, estos bloques
de
memoria pueden ser cargados al vuelo durante el tiempo de
funcionamiento y algunas de las aplicaciones tambi&eacute;n
permiten el
almacenaje de estos bloques en un&nbsp;[BankStick](mbhp_bankstick.html),
para que puedas cambiar entre diferentes configuraciones muy
r&aacute;pido.

Hay dos maneras de editar el
contenido del banco. Puedes usar el script [mk_syx](midibox/mk_syx.zip)
o el mk_midio128_syx
para una configuraci&oacute;n basada en texto (que es la forma
m&aacute;s r&aacute;pida de personalizar un gran
n&uacute;mero de
configuraciones), o puedes usar los editores Serge's vmidibox que se
describen&nbsp; [aqu&iacute;](howto_tools_syxedit.html)
(configuraci&oacute;n basada en GUI).

**&iexcl; El editor de Serge
todav&iacute;a no soporta
las nuevas caracter&iacute;sticas de los firmwares&nbsp;PIC18F,
as&iacute; que el m&eacute;todo descrito aqu&iacute; es la
&uacute;nica
manera de tener acceso a todas las posibilidades!**
<table style="width: 837px; height: 2178px;" align="center" cellpadding="0" cellspacing="20"> <tbody><tr>
<td><a href="https://www.midiox.com" target="_blank"><img src="images/moxtitle.gif" alt="Link to the MIDI-OX site" width="160"></a></td> <td class="gap"></td>
<td><span class="NORM"> Descarga MIDI-OX desde <a href="https://www.midiox.com/" target="_blank">este
sitio</a>.</span></td> </tr> <tr> <td><a href="https://www.perl.com" target="_blank"><img src="images/lcamel.gif" alt="Link to the perl.com" height="81" width="72"></a></td> <td class="gap"></td>
<td><span class="NORM"> Descarga Perl si no lo
tienes instalado a&uacute;n.<br>Usuarios Unix: viene
inclu&iacute;do en la mayor&iacute;a de distribuciones.<br>Usuarios
Windows: Coge </span><span class="NORM"><a href="https://www.activestate.com/products/perl/" target="_blank">Active Perl</a>.</span><span class="NORM">.<br>Usuarios Mac: Coge&nbsp;</span><span class="NORM"></span><a href="http://www.macperl.com/" target="_blank">MacPerl</a></td>
</tr> <tr> <td><a href="howto_tools/mbsyx1.gif"><img src="howto_tools/mbsyx1.gif" width="160" alt="Abre un archivo .ini con tu editor de texto favorito y cambia las configuraciones en funci&oacute;n de lo que necesites."></a></td>
<td class="gap"></td> <td><span class="NORM">
Abre un archivo .ini con tu editor de texto favorito y cambia las
configuraciones en funci&oacute;n de lo que necesites.</span></td>
</tr> <tr> <td><a href="howto_tools/mbsyx2.gif"><img src="howto_tools/mbsyx2.gif" width="160" alt="Abre una ventana de comandos y cambia el directorio que contiene el archivo .ini."></a></td>
<td class="gap"></td> <td><span class="NORM">Abre
una ventana de comandos y cambia el directorio que contiene el archivo
.ini. Inicia el script mk_syx.pl script con <i>perl mk_syx.pl
[ini-file]</i>.<br>Ejemplo: <i>perl mk_syx.pl
midibox64.ini</i></span></td> </tr> <tr>
<td><a href="howtosysex/snap1.gif"><img src="howtosysex/snap1.gif" width="160" alt="Ahora inicia MIDI-OX y configura los puertos MIDI In/Out."></a></td>
<td class="gap"></td> <td><span class="NORM">
Ahora inicia MIDI-OX y configura los puertos MIDI In/Out.</span></td>
</tr> <tr> <td><a href="mios/bootstrap_sysex0.gif"><img src="mios/bootstrap_sysex0.gif" width="160" alt="&iexcl; Aseg&uacute;rate de que el flujo de datos del puerto MIDI In no est&aacute; siendo redirigido hacia el puerto MIDI..."></a></td> <td class="gap"></td>
<td><span class="NORM">&iexcl;
Aseg&uacute;rate de que el flujo de datos del puerto MIDI In no
est&aacute; siendo redirigido hacia el puerto MIDI Out para evitar
un
loop de origen! Deselecciona el Auto-switch en la esquina inferior
izquierda antes de seleccionar un puerto MIDI In/Out para que esta
conexi&oacute;n no se efect&uacute;e
autom&aacute;ticamente. Comprueba
el mapeado de puertos a la derecha: &iexcl; El puerto MIDI In NO
deber&iacute;a aparecer en la lista!</span></td> </tr>
<tr> <td><a href="howtosysex/snap2.gif"><img src="howtosysex/snap2.gif" width="160" alt="Aseg&uacute;rate de que SysEx est&eacute; activado."></a></td>
<td class="gap"></td> <td><span class="NORM">
Aseg&uacute;rate de que SysEx est&eacute; activado.</span></td>
</tr> <tr> <td><a href="howtosysex/snap3.gif"><img src="howtosysex/snap3.gif" width="160" alt="Inicia la herramienta SysEx."></a></td>
<td class="gap"></td> <td><span class="NORM">
Inicia la herramienta SysEx.</span></td> </tr> <tr>
<td><a href="howtosysex/snap4.gif"><img src="howtosysex/snap4.gif" width="160" alt="Ve al men&uacute; de configuraci&oacute;n."></a></td>
<td class="gap"></td> <td><span class="NORM">
Ve al men&uacute; de configuraci&oacute;n.</span></td>
</tr> <tr> <td><a href="mios/bootstrap_sysex1.gif"><img src="mios/bootstrap_sysex1.gif" width="160" alt="Establece &quot;Delay after F7&quot; en 750 mS."></a></td> <td class="gap"></td>
<td><span class="NORM"> Establece "Delay after F7"
en <b>750 mS</b>.<br>Establece "Low level output
buffer size" en <b>2048 bytes</b>.<br>&iexcl; No
actives otros retrasos como para las MIDIboxes basadas en PIC16F- los
retrasos entre cada byte ya no son importantes!</span></td>
</tr> <tr> <td><a href="howto_tools/mbsyx3_pic18f.gif"><img src="howto_tools/mbsyx3_pic18f.gif" width="160" alt="Carga el archivo .syx&nbsp;"></a></td>
<td class="gap"></td> <td><span class="NORM">
Carga el archivo .syx&nbsp;</span></td> </tr> <tr>
<td><a href="howto_tools/mbsyx4_pic18f.gif"><img src="howto_tools/mbsyx4_pic18f.gif" width="160" alt="Env&iacute;alo al&nbsp;MIDIbox/MIDIO."></a></td>
<td class="gap"></td> <td><span class="NORM">
Env&iacute;alo al&nbsp;MIDIbox/MIDIO.</span></td> </tr>
</tbody></table>

# Carga de .syx en un Mac

La&nbsp;[Librer&iacute;a
SysEx](https://www.snoize.com/SysExLibrarian/), hecha por [Snoize](https://www.snoize.com/),
permite la carga de archivos .syx bajo MacOS X.\
Normen, gracias por este truco! &Eacute;l usa la
siguiente configuraci&oacute;n:
<div><a href="https://www.snoize.com/SysExLibrarian/"><img src="howto_tools/macos_syx_librarian.jpg" height="361" width="431"></a></div>

<!-- FOOTER -->
