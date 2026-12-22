<!-- HEADER 3 MBHP AIN Module -->

# Plataforma de Hardware MIDIbox, M&oacute;dulo Analog IN

<div><img src="mbhp/mbhp_ainx4.jpg" height="428" width="500"></div>

El M&oacute;dulo AIN viene con los multiplexadores para
se&ntilde;ales anal&oacute;gicas 4051, cada multiplexador tiene 8
entradas. Actualmente solo se puede encontrar aqu&iacute; la base para
un m&oacute;dulo ainx4 con 4 multiplexadores (=32 entradas),
A&ntilde;adir&eacute; algunas variaciones en el futuro. Un MIDIbox64
completo con 64 potes o faders requiere dos de estos m&oacute;dulos.
<dl>
  <dt></dt><h2>  Descarga </h2>
  <dd>
  </dd><dd><p class="DESC"><span class="fs-medium">Los datos PCB se pueden visionar, modificar y convertir con <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a></span></p>

<!-- TABLE files bold=0 -->
! M&oacute;dulo | Esquema | Datos de fondo | Vista r&aacute;pida
<i>MBHP_AINX4_V2</i> | <a href="mbhp/mbhp_ainx4.pdf">mbhp_ainx4.pdf</a> | <a href="mbhp/mbhp_ainx4_v2.brd">mbhp_ainx4_v2.brd</a> | <a href="mbhp/mbhp_ainx4.gif">mbhp_ainx4.gif</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Informaci&oacute;n adicional
! Archivo | Tama&ntilde;o | Descripci&oacute;n
<a href="mbhp/mbhp_ainx4_orderlist.txt">mbhp_ainx4_orderlist.txt</a> | 1k | <a href="https://www.reichelt.de/" target="_blank">lista de pedido Reichelt</a>&nbsp;
<a href="mbhp/mbhp_ainx4_64pots.pdf">mbhp_ainx4_64pots.pdf</a> | 16k | C&oacute;mo conectar 64 potes a la <a href="midibox64.html">MIDIbox64</a> con 2 * AINX4
<a href="mbhp/auaimbctg.pdf">auaimbctg.pdf</a> | 11k | &iexcl;Recordatorio Importante!
<!-- /TABLE -->
</dd>
</dl>

<dl>
   <dt></dt><h2>  Puertos disponibles </h2>
   <dd>
<p class="DESC">El m&oacute;dulo ainx4 provee las siguientes interfaces:</p>
  </dd><dd>
<!-- TABLE pins -->
! Nombre | N&ordm;. de pins | Descripci&oacute;n
J1, J2, J3, J4 | 8 | Entradas anal&oacute;gicas de los multiplexadores 4051. Se tienen que conectar con los sliders de potes/faders, o se pueden usar como entrada&nbsp;CV (0V/5V), ver tambi&eacute;n la <a href="midibox_ext.html">P&aacute;gina de Extensiones MIDIbox</a>. Todas las entradas an&aacute;logas no utilizadas deben ser fijadas a tierra(Vss),&iexcl;si no, tu&nbsp;MIDIbox enviar&aacute; un mont&oacute;n de eventos MIDI al azar!
J5 | 6 | Interfaz a J5 del m&oacute;dulo core. J5:Vs y J5:Vd son los pines de energ&iacute;a, J5:A0..J5:A3 son las salidas anal&oacute;gicas de los multiplexadores.<br>Si dejas fuera un 4051, fija las entradas anal&oacute;gicas apropiadas (J5:A0, ... J5:A3) a tierra para evitar eventos MIDI al azar.
J6 | 3 | Interfaz a J6 del m&oacute;dulo core. Estas son las pines de direcci&oacute;n de los multiplexadores que permiten a la Midibox seleccionar una de las ocho entradas, la se&ntilde;al apropiada ser&aacute; enrutada a la salida de 4051. Matriz de conexi&oacute;n:<br>AINX4 J5:A -&gt; CORE J6:RC<br>AINX4 J5:B -&gt; CORE J6:SC<br>AINX4 J5:C -&gt; CORE J6:SI<br>Los otros dos pines de J6 del m&oacute;dulo core (J6:Vd y J6:Vs) no tienen que ser conectados al m&oacute;dulo AINX4&nbsp;.
J7 | 2 | Pines de alimentaci&oacute;n de los potes/faders
<!-- /TABLE -->
</dd></dl>

<dl><h2> Componentes Utilizados </h2>
   <dd>
<p class="DESC">Aqu&iacute; hay una lista de los componentes utilizados. Puedes encontrar una lista completa de pedido para <a href="https://www.reichelt.de" target="_blank">Reichelt</a>&nbsp; <a href="mbhp/mbhp_ainx4_orderlist.txt">aqu&iacute;</a>, lista de partes Mouser para los US: ver <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">la p&aacute;gina web de SmashTV's</a>, si tienes una lista de pedido para un distribuidor de tu pa&iacute;s, &iexcl;si&eacute;ntete libre de publicarla en esta web!</p></dd><dd>
<!-- TABLE pins -->
! Nombre de&nbsp;Parte | Valor | Descripci&oacute;n
IC1, IC2, IC3, IC4 | 4051 | Multiplexadores anal&oacute;gicos
C1-C4 | 100nF | Los capacitadores Bypass adicionales han de ser colocados en la parte inferior del PCB, tan cerca de la entrada de corriente +5V del 4051 como sea posible.
J* | * | Todos los conectores son opcionales, los cables tambi&eacute;n pueden ser soldados directamente a la placa. Si no , sugiero SIL headers (conectores header), conocidos de las placas madre de PC. Son baratos y muy &uacute;tiles.
DIL | SOCKETS | No olvides comprar sockets para los multiplexadores 4051 multiplexers. Se necesitan 4 * 16 pin sockets DIL&nbsp;.
<!-- /TABLE -->
</dd>
</dl>

<dl>
  <dt></dt><h2>  Gu&iacute;a de Soldadura </h2>
  <dd>
  </dd><dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_ain_1.jpg" height="123" width="280" alt="Empieza soldando los 9 puentes que te salvar&aacute;n de crear una placa de dos capas."> | Empieza soldando los 9 puentes que te salvar&aacute;n de crear una placa de dos capas. Puedes usar patillas cortadas de capacitadores y resistencias, antes de tirarlas cuando hayas acabado todos los m&oacute;dulos :-)
<img src="mbhp/mbhp_ain_3.jpg" height="123" width="280" alt="Monta los sockets y conectores."> | Monta los sockets y conectores.<br><b>Nota:</b> los expertos en anal&oacute;gico sugieren no usar sockets aqu&iacute;, busca las razones en la web. Sin embargo recomiendo encarecidamente su uso a los novatos!
<img src="mbhp/mbhp_ain_4.jpg" height="118" width="280" alt="Hay que conectar 4 puentes adicionales via cables aislados entre las salidas anal&oacute;gicas del 4051 y J5"> | Hay que conectar 4 puentes adicionales via cables aislados entre las salidas anal&oacute;gicas del 4051 y J5
<img src="mbhp/mbhp_ain_5.jpg" height="272" width="280" alt="Esta imagen muestra c&oacute;mo conectar dos m&oacute;dulos AINX4 juntos."> | Esta imagen muestra c&oacute;mo conectar dos m&oacute;dulos AINX4 juntos. Los enchufes de J6 (pins de direcci&oacute;n) deben ser unidos 1:1, lo mismo con los pines de alimentaci&oacute;n de J5
<img src="mbhp/mbhp_ain_10.jpg" height="126" width="280" alt="A&ntilde;ade tambi&eacute;n cuatro capacitadores de puente entre Vdd y la tierra de cada chip de la parte inferior de la PCB..."> | A&ntilde;ade tambi&eacute;n cuatro capacitadores de puente entre Vdd y la tierra de cada chip de la parte inferior de la PCB tan cerca de la entrada de energ&iacute;a de +5V del 4051 como sea posible. Mejoran la integridad de la alimentaci&oacute;n. Ya que no hay una l&iacute;nea de tierra cerca de la entrada de +5V, he usado algo llamado"shrink hose" (espa&ntilde;ol: cable&nbsp;termo-retr&aacute;ctil, en alem&aacute;n: Schrumpfschlauch) para aislar la patilla del capacitador que va a tierra.
<img src="mbhp/mbhp_ain_6.jpg" height="305" width="280" alt="Ahora a&ntilde;ade el cable de conexi&oacute;n al m&oacute;dulo core."> | Ahora a&ntilde;ade el cable de conexi&oacute;n al m&oacute;dulo core. Mira tambi&eacute;n el <a href="mbhp/mbhp_midibox64.gif">Diagrama de M&oacute;dulo MIDIbox64</a> y <a href="mbhp/mbhp_ainx4_64pots.pdf">mbhp_ainx4_64pots.pdf</a> &nbsp;para m&aacute;s detalles.
<img src="mbhp/mbhp_ain_7.jpg" height="254" width="280" alt="Conexi&oacute;n al m&oacute;dulo core."> | Conexi&oacute;n al m&oacute;dulo core.
<img src="mbhp/mbhp_ain_8.jpg" height="142" width="280" alt="Dos m&oacute;dulos AINX4 conectados con&nbsp;64 potes (parte de atr&aacute;s)"> | Dos m&oacute;dulos AINX4 conectados con&nbsp;64 potes (parte de atr&aacute;s)
<img src="mbhp/mbhp_ain_9.jpg" height="142" width="280" alt="Dos m&oacute;dulos AINX4 conectados con 64 potes (frontal)."> | Dos m&oacute;dulos AINX4 conectados con 64 potes (frontal). As&iacute; es como hay que a&ntilde;adir los m&oacute;dulos al chasis.
<!-- /TABLE -->
</dd>
  </dl>

<!-- FOOTER -->
