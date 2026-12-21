<!-- HEADER 3 MBHP AOUT Module -->

# Plataforma de Hardware MIDIbox, M&oacute;dulo AOUT

<div><img src="mbhp/mbhp_aout_main.jpg" height="390" width="600"></div>

El m&oacute;dulo AOUT tiene 8 salidas de control de
voltaje (CV) con resoluci&oacute;n de 12 bits y dos salidas gate. se
usa en varios proyectos MIDIbox para controlar sintetizadores
anal&oacute;gicos y/o engranaje de FX.
<dl>
   <dt></dt><h2>  Descarga </h2>
   <dd>
   </dd><dd><p class="DESC"><span class="fs-medium">Los datos PCB, se pueden ver, modificar y convertir con&nbsp;<a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a></span></p>

<!-- TABLE files bold=0 -->
! M&oacute;dulo | Esquema | Datos de Fondo | Vista r&aacute;pida
<i>MBHP_AOUT_V1</i> | <a href="mbhp/mbhp_aout.pdf">mbhp_aout.pdf</a> | <a href="mbhp/mbhp_aout_v1.brd">mbhp_aout_v1.brd</a> | <a href="mbhp/mbhp_aout_v1.gif">mbhp_aout_v1.gif</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Informaci&oacute;n adicional
! Archivo | Tama&ntilde;o | Descripci&oacute;n
<a href="mbhp/mbhp_aout_orderlist.txt">mbhp_aout_orderlist.txt</a> | 1k | Lista de pedido<a href="https://www.reichelt.de/" target="_blank"> Reichelt</a>&nbsp;
<a href="https://www.midibox.org/dokuwiki/doku.php?id=bipolar_12v_psu">bipolar_12v_psu</a> | Wiki | Art&iacute;culo del Wiki sobre PSU bipolar (necesario para obtener voltaje de +/- 12V)
<a href="mbhp/mbhp_aout_balanced_cv.pdf">mbhp_aout_balanced_cv.pdf</a> | 2k | Extensi&oacute;n de salida balanceada, por ejemplo en un rango CV de -5V/+5V
<!-- /TABLE -->
</dd>
</dl>

<dl>
   <dt></dt><h2>  Conexi&oacute;n de Pines </h2>
   <dd>
   </dd><dd><p class="INFO">Los
siguientes proyectos soportam el m&oacute;dulo MBHP_AOUT&nbsp; - en
general, el&nbsp;MAX525 hay que conectarlo a J10 del m&oacute;dulo
core, algunas aplicaciones necesitan otra conexi&oacute;n diferente si
J10 est&aacute; compartido con otros m&oacute;dulos:<br>
   </p><dl>
     <dd></dd></dl>
<!-- TABLE files bold=0 -->
! Esquema | AOUT:J1:CS | AOUT:J1:SI | AOUT:J1:SC
<a href="midibox_cv/mbcv_aout_interconnections.pdf">AOUT Example</a> | <strong>CORE:J10:SO (RC5)</strong> | <strong>CORE:J10:RC (RC4)</strong> | <strong>CORE:J10:MD (RD5)</strong>
<a href="midibox_cv/mbcv_aout_interconnections.pdf">MIDIbox CV</a> | <strong>CORE:J10:SO (RC5)</strong> | <strong>CORE:J10:RC (RC4)</strong> | <strong>CORE:J10:MD (RD5)</strong>
<a href="midibox_sid/mbsid_aout_interconnections.pdf">MIDIbox SID</a> | <strong>CORE:J6:SI (RC3)</strong> | <strong>CORE:J6:SC (RC1)</strong> | <strong>CORE:J6:RC (RC0)</strong>
<a href="midibox_fm/mbfm_aout_interconnections.pdf">MIDIbox FM</a> | <strong>CORE:J6:SI (RC3)</strong> | <strong>CORE:J6:SC (RC1)</strong> | <strong>CORE:J6:RC (RC0)</strong>
<a href="midibox_seq/mbseq_aout_interconnections.pdf">MIDIbox SEQ</a> | <strong>CORE:J10:SO (RC5)</strong> | <strong>CORE:J14 (RD4)</strong> | <strong>CORE:J10:MD (RD5)</strong>
<a href="midibox/mb64_aout_interconnections.pdf">MIDIbox64 (*)</a> | <strong>CORE:J10:SO (RC5)</strong> | <strong>CORE:J10:RC (RC4)</strong> | <strong>CORE:J8:SO (RD0)</strong>
<a href="midibox16e.html">MIDIbox64E</a> | planned |  | 
<!-- /TABLE -->
<p class="INFO">(*) MIDIbox64 tambi&eacute;n soporta la extensi&oacute;n <a href="mbhp_shx8.html">MBHP_SHX8</a> para salidas de hasta 64 CV.
   </p></dd></dl>

<dl>
  <dt></dt><h2>  Gu&iacute;a de Soldadura </h2>
  <dd>
  </dd><dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_aout_1.jpg" height="213" width="280" alt="Empieza soldando los 3 puentes que te evitar&aacute;n tener que hacer una placa de dos capas."> | Empieza soldando los 3 puentes que te evitar&aacute;n tener que hacer una placa de dos capas. Puedes usar las patillas cortadas de capacitadores y resistencias , en vez de tirarlas cuando acabes todos los m&oacute;dulos! :-)
<img src="mbhp/mbhp_aout_2.jpg" height="210" width="280" alt="Monta la desviaci&oacute;n de MAX6007B a la parte trasera de la PCB. &iexcl;Ten cuidado de que no se caliente demasiado..."> | Monta la desviaci&oacute;n de MAX6007B a la parte trasera de la PCB. &iexcl;Ten cuidado de que no se caliente demasiado mientras lo sueldas!
<img src="mbhp/mbhp_aout_3.jpg" height="219" width="280" alt="Monta todas las partes excepto los ICs y revisa los voltajes de la fuente de alimentaci&oacute;n (ver esquema)."> | Monta todas las partes excepto los ICs y revisa los voltajes de la fuente de alimentaci&oacute;n (ver <a href="mbhp/mbhp_aout.pdf">esquema</a>).<br>Despu&eacute;s, pon los ICs en el socket y mide los voltajes de nuevo. Conecta la PCB a la MIDIbox - la conexi&oacute;n de pines depende de la aplicaci&oacute;n, ver arriba. Es una buena idea empezar con la aplicaci&oacute;n&nbsp;<a href="midibox_cv.html">MIDIbox CV</a> para probar el m&oacute;dulo antes de usar cualquier otra aplicaci&oacute;n, dado que esta calibraci&oacute;n es m&aacute;s f&aacute;cil.
<!-- /TABLE -->
</dd>
</dl>

<!-- FOOTER -->
