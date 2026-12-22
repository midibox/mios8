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
   </dd><dd><p class="DESC"><span class="fs-medium">Los datos PCB se pueden ver, modificar y convertir con <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a></span></p>

<!-- TABLE files bold=0 -->
! M&oacute;dulo | Esquema | Datos de base | Vista R&aacute;pida
<i>MBHP_SHX8_V1</i> | <a href="mbhp/mbhp_shx8.pdf">mbhp_shx8.pdf</a> | <a href="mbhp/mbhp_shx8_v1.brd">mbhp_shx8_v1.brd</a> | <a href="mbhp/mbhp_shx8_v1.gif">mbhp_shx8_v1.gif</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Informaci&oacute;n adicional
! Archivo | Tama&ntilde;o | Descripci&oacute;n
<a href="mbhp/mbhp_shx8_orderlist.txt">mbhp_shx8_orderlist.txt</a> | 1k | <a href="https://www.mouser.com/" target="_blank">Lista de pedido para Mouser</a>
<a href="mbhp/mbhp_shx8_interconnections.pdf">mbhp_shx8_interconnections.pdf</a> | 9k | Diagrama de conexi&oacute;n para el m&oacute;dulo SHX8
<!-- /TABLE -->
</dd></dl>

<dl><h2>  Pinning </h2>
   <dd>
   </dd><dd><p class="INFO">Los siguientes proyectos soportan el m&oacute;dulo MBHP_SHX8&nbsp;:<br>
   </p><dl>
     <dd></dd></dl>
<!-- TABLE files bold=0 -->
! Aplicaci&oacute;n | SHX8:J1:SO | SHX8:J1:SC | SHX8:J1:RC
<a href="midibox64.html">MIDIbox64</a> | <strong>CORE:J10:RC (RC4)</strong> | <strong>CORE:J8:DO (RD0)</strong> | <strong>CORE:J14 (RD4)</strong>
<a href="midibox16e.html">MIDIbox64E</a> | en el futuro |  | 
<a href="midibox_cv.html">MIDIbox CV</a> | en el futuro |  | 
<!-- /TABLE -->
</dd>
   </dl>

<dl>
  <dt></dt><h2>  Gu&iacute;a de Soldadura </h2>
  <dd>
  </dd><dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_shx8_1.jpg" height="230" width="280" alt="Empieza soldando los 48 (!) puentes que te evitar&aacute;n el tener que crear una placa de dos capas."> | Empieza soldando los 48 (!) puentes que te evitar&aacute;n el tener que crear una placa de dos capas. Puedes usar las patillas cortadas de capacitadores y resistencias, antes de tirarlos! :-)
<img src="mbhp/mbhp_shx8_2.jpg" height="251" width="280" alt="Monta todas las partes excepto los ICs y revisa los voltajes de la fuente de alimentaci&oacute;n (ver esquema)."> | Monta todas las partes excepto los ICs y revisa los voltajes de la fuente de alimentaci&oacute;n (ver <a href="mbhp/mbhp_shx8.pdf">esquema</a>). Despu&eacute;s pon los ICs en los sockets y vuelve a medir los voltajes.
<img src="mbhp/mbhp_shx8_3.jpg" height="198" width="280" alt="Conecta la PCB al m&oacute;dulo AOUT y a tu MIDIbox- El pinning depende de la aplicaci&oacute;n, ver arriba."> | Conecta la PCB al m&oacute;dulo AOUT y a tu MIDIbox- El pinning depende de la aplicaci&oacute;n, ver arriba. Es buena idea empezar con la aplicaci&oacute;n <a href="midibox_cv.html">MIDIbox CV</a> para probar el m&oacute;dulo antes de usar otra aplicaci&oacute;n, ya que su uso es m&aacute;s f&aacute;cil.
<!-- /TABLE -->
</dd></dl>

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
     <p class="INFO">Actualmente, SmashTV (<a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">https://modularaddict.com/shop-by-brand/midibox-ucapps-de</a>) crea una base alternativa con muchos menos puentes (o puede que ninguno) !</p>
  </dd>
</dl>

<!-- FOOTER -->
