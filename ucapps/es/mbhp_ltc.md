<!-- HEADER 3 MBHP LTC Module -->

# Plataforma de Hardware MIDIbox, M&oacute;dulo LED/Thru/COM

<div><img src="mbhp/mbhp_ltc.jpg" height="361" width="500"></div>

El m&oacute;dulo LTC (LED/Thru/COM) es una placa multi-prop&oacute;sito que provee:
- un controlador MIDI IN LED&nbsp;
- un controlador MIDI OUT LED
- un controlador de puerto MIDI THRU
- un segundo controlador de puerto MIDI OUT
- un puerto MIDIbox-to-COM (ver [p&aacute;gina MIDIbox-to-COM](midibox_to_com.html))

La mayor parte de las veces no hay que montar todos los chips. Son &uacute;tiles las siguientes dos configuraciones:

1\) Quieres monitorizar la actividad MIDI In/Out con los
LEDs y necesitas un segundo MIDI Out y/o un MIDI Thru para un
dispositivo MIDI en particular (por ej. para un segundo PC) - en este caso
el m&oacute;dulo LTC act&uacute;a como m&oacute;dulo MIDI pasivo con una **Entrada Tx** y una **Entrada Rx**.
Tienes que complementar los dos 74HC00 que manejen los LEDs y los
puertos MIDI adicionales (al lado de las resistencias y capacitadores)
<div><img src="mbhp/mbhp_ltc_passive.gif" height="534" width="454"></div>

2\) Quieres monitorizar la actividad MIDI In/Out con lso
LEDs y quieres conectar tu m&oacute;dulo core al puerto RS232 de un
PC/Mac - en ete caso, el m&oacute;dulo LTC act&uacute;a como un
m&oacute;dulo MIDI **activo** con una **Entrada Tx** y una **Salida Rx**
que suplementa la Entrada Rx del PIC. Tienes que montar un 74HC00 para
los LEDs y el MAX232 (al lado de las resistencias y capacitadores), y
tienes que quitar el optoacoplador del m&oacute;dulo Core para evitar
cortocircuitos (solo se permite un controlador para la Entrada Rx del
PIC, ya sea el 6N138, o el MAX232, o un segundo m&oacute;dulo Core)
<div><img src="mbhp/mbhp_ltc_active.gif" height="534" width="454"></div>

Aqu&iacute; un ejemplo adicional para que entiendas c&oacute;mo hay que hacer un [Enlace MIDIbox&nbsp;](midibox_link.html) serial entre dos o m&aacute;s m&oacute;dulos Core cuando se usa la opci&oacute;n To-COM&nbsp; (MAX232) :
<div><img src="mbhp/mbhp_ltc_active_mblink.gif" height="310" width="450"></div>

Y aqu&iacute; un ejemplo del funcionamiento de la opci&oacute;n To-COM con m&oacute;dulo(s) MIDIbox SID Master/Slave:
<div><img src="mbhp/mbhp_ltc_active_mbsid.gif" height="306" width="449" alt="Y aqu&iacute; un ejemplo del funcionamiento de la opci&oacute;n To-COM con m&oacute;dulo(s) MIDIbox SID Master/Slave"></div>

<dl>
  <dt></dt><h2>  Descarga </h2>
  <dd>
  </dd><dd><p class="DESC"><span class="fs-medium">los datos PCB se pueden visionar, modificar y convertir con <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a></span></p>

<!-- TABLE files bold=0 -->
! M&oacute;dulo | Esquema | Datos de Base | Vista r&aacute;pida
<i>MBHP_LTC_V1</i> | <a href="mbhp/mbhp_ltc.pdf">mbhp_ltc.pdf</a> | <a href="mbhp/mbhp_ltc_v1.brd">mbhp_ltc_v1.brd</a> | <a href="mbhp/mbhp_ltc.gif">mbhp_ltc.gif</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Informaci&oacute;n adicional
! Archivo | Tama&ntilde;o | Descripci&oacute;n
<a href="mbhp/mbhp_ltc_orderlist.txt">mbhp_ltc_orderlist.txt</a> | 1k | <a href="https://www.reichelt.de/" target="_blank">lista de pedido para Reichelt</a>
<a href="midibox_to_com.html">MIDIbox-to-COM</a> | LINK | La interfaz MIDIbox-to-COM
<!-- /TABLE -->
</dd>
</dl>

<dl>
   <dt></dt><h2>  Puertos Disponibles </h2>
   <dd>
<p class="DESC">El m&oacute;dulo LTC provee las siguientes interfaces:</p>
  </dd><dd>
<!-- TABLE pins -->
! Nombre | N&ordm; de pins | Descripci&oacute;n
J1 | 5 | Interfaz para CORE:J11 - entrada de energ&iacute;a (0/+5V) y se&ntilde;ales Rx/Tx.
J2 | 2 | +/- conexi&oacute;n al LED MIDI-IN&nbsp;.
J3 | 2 | +/- conexi&oacute;n al LED MIDI-OUT.
J4 | 3 | Puerto MIDI THRU. Ver esquema de c&oacute;mo conectar un socket MIDI en este puerto
J5 | 3 | Un segundo puerto MIDI OUT. Ver esquema de c&oacute;mo conectar un socket MIDI a este puerto.
J6 | 9 | Esta es la interfaz para el puerto COM de tu PC. hay que usar un socket 9-pole sub-d (hembra)&nbsp;.
<!-- /TABLE -->
</dd>
</dl>

<dl>
   <dt></dt><h2>  Componentes Utilizados </h2>
   <dd>
<p class="DESC">Aqu&iacute; hay una lista de los componentes utilizados. Puedes encontrar la lista de pedido completa para <a href="https://www.reichelt.de" target="_blank">Reichelt</a> siguiendo <a href="mbhp/mbhp_ltc_orderlist.txt">este enlace</a>, Lista de partes Mouser para US: ver la&nbsp; <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">Web de SmashTV</a>,
si tienes una lista de pedido para un distribuidor de tu pa&iacute;s,
si&eacute;ntete libre de publicarla en esta p&aacute;gina!</p>
  </dd><dd>
<!-- TABLE pins -->
! Nombre de Parte | Valor | Descripci&oacute;n
IC1, IC2 | 74HC00 | 4 puertas NAND, usadas como controlador para&nbsp;LEDs y puertos MIDI
IC3 | MAX232 | Un controlador de puerto RS232 que convierta 5V en +/- 12 V --- solo necesario si debe usarse la opci&oacute;n MIDIbox-to-COM&nbsp;.
R1, R2 | 470 | resistencias en serie para los LEDs. &iexcl;Sin &eacute;stas el LED se romper&iacute;a!
C5, C6 | 10uF | capacitadores de carga para el circuito monoflop. Si prefieres parpadeo r&aacute;pido, baja los valores a 1uF
C7, C8 | 100nF | Hay que colocar los capacitadores bypass adicionales en la parte inferior de la PCB, tan cerca como sea posible de la entrada de alimentaci&oacute;n de +5V del 74HC00.
R3, R4 | 100k | resistencias de descarga para el circuito monoflop, no se debe cambiar el valor para evitar corrientes de descarga altas.
R5, R6, R7, R8 | 220 | resistencias de protecci&oacute;n para los puertos MIDI, los l&iacute;mites de corriente de los puertos MIDI son reducidos por defecto.
C1, C2, C3, C4 | 100 nF | capacitadores para las bombas de carga del MAX232. No es necesario si no debes usar la opci&oacute;n to-COM del LTC.
<!-- /TABLE -->
</dd>
</dl>

<dl>
  <dt></dt><h2>  Gu&iacute;a de Soldadura </h2>
  <dd>
  </dd><dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_ltc_1.jpg" height="234" width="280" alt="Empieza soldando los 5 puentes que te evitar&aacute;n tener que hacer una placa de dos capas."> | Empieza soldando los 5 puentes que te evitar&aacute;n tener que hacer una placa de dos capas. Puedes usar las patillas cortadas de capacitadores y resistencias que ya no vayas a necesitar, antes de tirarlas :-) Recuerda que hay que usar cable aislado para uno de los puentes, ya que se cruza con otro puente.
<img src="mbhp/mbhp_ltc_2.jpg" height="200" width="280" alt="Coloca resistencias, capacitadores, sockets y conectores."> | Coloca resistencias, capacitadores, sockets y conectores.
<img src="mbhp/mbhp_ltc_7.jpg" height="221" width="280" alt="A&ntilde;ade tambi&eacute;n los dos capacitadores Bypass adicionales entre Vss y la tierra de cada&nbsp;74HC00 en la parte..."> | A&ntilde;ade tambi&eacute;n los dos capacitadores Bypass adicionales entre Vss y la tierra de cada&nbsp;74HC00 en la parte inferior de la PCB, tan cerca como sea posible de la entrada de alimantaci&oacute;n de +5V del 74HC00. Mejoran la integridad energ&eacute;tica.
<img src="mbhp/mbhp_ltc_3.jpg" height="272" width="280" alt="Conecta el LTC al m&oacute;dulo Core y comprueba los niveles de voltaje de los sockets IC: IC1:Vdd(14) - IC1:Vss(7) = 5V..."> | Conecta el LTC al m&oacute;dulo Core y comprueba los niveles de voltaje de los sockets IC:<br> IC1:Vdd(14) - IC1:Vss(7) = 5V<br> IC2:Vdd(14) - IC2:Vss(7) = 5V<br> IC3:Vdd(16) - IC3:Vss(15) = 5V
<img src="mbhp/mbhp_ltc_6.jpg" height="290" width="280" alt="Ahora coloca los dos 74HC00 si quieres usar el m&oacute;dulo LTC como se describe arriba, en la opci&oacute;n 1)"> | Ahora coloca los dos 74HC00 si quieres usar el m&oacute;dulo LTC como se describe arriba, en la opci&oacute;n 1)
<img src="mbhp/mbhp_ltc_5.jpg" height="296" width="280" alt="&iexcl;No uses el optoacoplador y el MAX232 al mismo tiempo!"> | &iexcl;No uses el optoacoplador y el MAX232 al mismo tiempo!
<img src="mbhp/mbhp_ltc_4.jpg" height="297" width="280" alt="Coloca el MAX232 si quieres usar el m&oacute;dulo LTC como se describe arriba en la opci&oacute;n 2)"> | Coloca el MAX232 si quieres usar el m&oacute;dulo LTC como se describe arriba en la opci&oacute;n 2)
<!-- /TABLE -->
</dd>
</dl>

<!-- FOOTER -->
