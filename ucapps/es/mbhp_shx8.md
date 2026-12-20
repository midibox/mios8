<!-- HEADER 3 MBHP SHX8 Module -->

# Plataforma de Hardware MIDIbox, M&oacute;dulo SHX8

<div><img src="mbhp/mbhp_shx8.jpg" height="377" width="600"></div>

El m&oacute;dulo MBHP_SHX8 expande [MBHP_AOUT](mbhp_aout.html)
&nbsp;para conseguir salidas de hasta 64 CV. Consiste en 8 chips
Sample&Hold que multiplexan las salidas anal&oacute;gicas del
MAX525. Reuerda que este m&oacute;dulo requiere un soporte especial de
la aplicaci&oacute;n que no es posible en todos los casos. Actualmente
solo la [MIDIbox64](midibox64.html) puede manejar el
m&oacute;dulo, y la latencia , en el peor de los casos, es de 8mS!
Planeamos dar una opci&oacute;n en el futuro para&nbsp; [MIDIbox CV](midibox_cv.html) con una latencia mucho menor, pero sin las caracter&iacute;sticas de entrada anal&oacute;gica de MIDIbox64.
<dl>
   <dt></dt><h2>  Descarga </h2>
   <dd>
   </dd><dd><table border="0" cellpadding="0" cellspacing="5" width="100%">
    <tbody><tr>
      <td colspan="4" class="TABCOLOR1"><span class="fs-medium">Los datos PCB se pueden ver, modificar y convertir con <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>M&oacute;dulo</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Esquema</strong></span></td><td class="TABCOLOR1"><span class="fs-small"><strong>Datos de base</strong></span></td><td class="TABCOLOR1"><span class="fs-small"><strong><span style="font-style: italic;">Vista R&aacute;pida</span></strong></span></td></tr><tr><td class="TABCOLOR2"><i>MBHP_SHX8_V1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_shx8.pdf">mbhp_shx8.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_shx8_v1.brd">mbhp_shx8_v1.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_shx8_v1.gif">mbhp_shx8_v1.gif</a></td>
    </tr>
  </tbody></table></dd>
  <dd><table border="0" cellpadding="0" cellspacing="5" width="100%">
    <tbody><tr>
      <td colspan="4" class="TABCOLOR1"><span class="fs-medium">Informaci&oacute;n adicional</span></td></tr><tr><td class="TABCOLOR1"><span class="fs-small"><strong>Archivo</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Tama&ntilde;o</strong></span></td>
      <td class="TABCOLOR1" nowrap="nowrap"><span class="fs-small"><strong>Descripci&oacute;n</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_shx8_orderlist.txt">mbhp_shx8_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.mouser.com/" target="_blank">Lista de pedido para Mouser</a> </td></tr><tr><td class="TABCOLOR2"><a href="mbhp/mbhp_shx8_interconnections.pdf">mbhp_shx8_interconnections.pdf</a></td>
      <td class="TABCOLOR2">9k</td>
      <td class="TABCOLOR2">Diagrama de conexi&oacute;n para el m&oacute;dulo SHX8</td></tr></tbody></table></dd></dl>

<dl><h2>  Pinning </h2>
   <dd>
   </dd><dd><p class="INFO">Los siguientes proyectos soportan el m&oacute;dulo MBHP_SHX8&nbsp;:<br>
   </p><dl>
     <dd></dd></dl><table border="0" cellpadding="0" cellspacing="5" width="100%">
</table><table border="0" cellpadding="0" cellspacing="5" width="100%">
     <tbody><tr>
       <td class="TABCOLOR1"><span class="fs-small"><strong>Aplicaci&oacute;n</strong></span></td><td class="TABCOLOR1"><span class="fs-small"><strong>SHX8:J1:SO</strong></span></td>
       <td class="TABCOLOR1"><span class="fs-small"><strong>SHX8:J1:SC</strong></span></td>
       <td class="TABCOLOR1"><span class="fs-small"><strong>SHX8:J1:RC</strong></span></td>
     </tr>
     <tr>
       <td class="TABCOLOR2"><a href="midibox64.html">MIDIbox64</a></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J10:RC (RC4)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J8:DO (RD0)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J14 (RD4)</strong></span></td>
     </tr>
     <tr>
       <td class="TABCOLOR2"><a href="midibox16e.html">MIDIbox64E</a></td>
       <td class="TABCOLOR2" colspan="3"><span class="fs-small">en el futuro</span></td>
     </tr>
     <tr>
       <td class="TABCOLOR2"><a href="midibox_cv.html">MIDIbox CV</a></td>
       <td class="TABCOLOR2" colspan="3"><span class="fs-small">en el futuro</span></td>
     </tr>
     </tbody></table></dd>
   </dl>

<dl>
  <dt></dt><h2>  Gu&iacute;a de Soldadura </h2>
  <dd>
  </dd><dd><table cellpadding="0" cellspacing="0">
    <tbody><tr>
      <td><img src="mbhp/mbhp_shx8_1.jpg" border="0" height="230" width="280" alt="Empieza soldando los 48 (!) puentes que te evitar&aacute;n el tener que crear una placa de dos capas."></td>
      <td class="TABCOLOR2">Empieza
soldando los 48 (!) puentes que te evitar&aacute;n el tener que crear
una placa de dos capas. Puedes usar las patillas cortadas de
capacitadores y resistencias, antes de tirarlos! :-)</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_shx8_2.jpg" border="0" height="251" width="280" alt="Monta todas las partes excepto los ICs y revisa los voltajes de la fuente de alimentaci&oacute;n (ver esquema)."></td>
      <td class="TABCOLOR2">Monta todas las partes excepto los ICs y revisa los voltajes de la fuente de alimentaci&oacute;n (ver <a href="mbhp/mbhp_shx8.pdf">esquema</a>). Despu&eacute;s pon los ICs en los sockets y vuelve a medir los voltajes.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_shx8_3.jpg" border="0" height="198" width="280" alt="Conecta la PCB al m&oacute;dulo AOUT y a tu MIDIbox- El pinning depende de la aplicaci&oacute;n, ver arriba."></td>
      <td class="TABCOLOR2">Conecta
la PCB al m&oacute;dulo AOUT y a tu MIDIbox- El pinning depende de la
aplicaci&oacute;n, ver arriba. Es buena idea empezar con la
aplicaci&oacute;n <a href="midibox_cv.html">MIDIbox CV</a> para probar el m&oacute;dulo antes de usar otra aplicaci&oacute;n, ya que su uso es m&aacute;s f&aacute;cil.</td></tr></tbody></table></dd></dl>

<dl><h2>  Nota </h2>
  <dd>
     <p class="INFO">Para
hacer que el m&oacute;dulo funcione, tienes que modificar la
configuraci&oacute;n de la MIDIbox64. Abre el archivo main.asm y cambia
las siguientes opciones:</p><p>
     </p><pre><tt>
#define DEFAULT_ENABLE_AOUT 1
#define DEFAULT_NUMBER_AOUTS 8
#define DEFAULT_ENABLE_AMUX 1
     </tt></pre>
     <p class="INFO">Despu&eacute;s, reconstruye tu aplicaci&oacute;n como se describe <a href="howto_tools_mpasm.html">aqu&iacute;</a>.</p><p>
</p></dd></dl>

<dl>
  <dt></dt><h2>  &Uacute;ltimas noticias </h2>
  <dd>
     <p class="INFO">Actualmente, SmashTV (<a href="http://mbhp.coinoptech.com" target="_blank">http://mbhp.coinoptech.com</a>) crea una base alternativa con muchos menos puentes (o puede que ninguno) !</p>
  </dd>
</dl>

<!-- FOOTER -->
