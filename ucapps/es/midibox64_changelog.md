<!-- HEADER 3 ChangeLog of MIDIbox64 -->

# Lista de Cambios MIDIbox64&nbsp;

### &Uacute;ltima Versi&oacute;n: V2.4 @ 2005-05-29

- *V2.4*
  - se ha implementado un modo de parche
    que se puede selecionar como opci&oacute;n alternativa al modo de
    "banco" com&uacute;n en main.asm\
    En el modo Parche, cada BankStick
    contiene no s&oacute;lo la configuraci&oacute;n de un banco (significa:
    configuraci&oacute;n de pote/bot&oacute;n/etiqueta), sino que
    adem&aacute;s tiene 128 pantallazos! Esto te permite preparar una
    configuraci&oacute;n para tu enlace MIDI a la vez que
    almacenar/rellamar/modificar hasta 128 escenas.
  - hay dos nuevos comandos SysEx para almacenar/restaurar parches
  - Se
    pueden cambiar parches y bancos desde el exterior con un comando de
    "Program Change" (Cambio de Programa). Los canales se especifican en el
    archivo main.asm. Por defecto: Canal 16 - Bancos; Canal 15: Parches
  - algunos arreglos de defectos menores y alguna que ottra mejora
- *V2.3*
  - se han implementado tres nuevos
    comandos SysEx para simplificar la carga y descarga de los datos de
    configuraci&oacute;n. Es un formato orientado a bloques, por lo que ya
    no requiere retrasos entre cada byte. Esto significa que ahora
    tambi&eacute;n se puede hacer la carga de datos sin tener que usar
    MIDI-Ox ya que la herramienta SysEx permite insertar retrasos entre los
    bloques&nbsp;("retraso despu&eacute;s de F7") - que deber&iacute;a ser
    de 750 mS - es el mismo requisito que el necesario para las cargas de
    MIOS.\
    Puedes encontrar m&aacute;s informaci&oacute;n [aqu&iacute;](howto_tools_mbsyx.html).
  - El script mk_syx.pl se ha actualizado para soportar el nuevo formato de carga. Puedes descargarlo [aqu&iacute;](midibox/mk_syx.zip).
  - La extensi&oacute;n AMUX ahora funciona, pero a&uacute;n no est&aacute; documentada
- *V2.2*
  - Cambios entre bancos significativamente m&aacute;s r&aacute;pidos
  - soporte
    experimental para hasta 8 AOUTs (que se pueden controlar v&iacute;a
    MIDI y desde los potes, asignados a las 8 primeras posiciones de pote)
  - extensi&oacute;n
    AMUX&nbsp; (64 salidas anal&oacute;gicas usando 8 chips de muestra y
    hold&nbsp;, cada uno con 8 salidas) en preparaci&oacute;n, pero
    a&uacute;n no implementada&nbsp;
  - soporte experimental para disparadores de percusi&oacute;n- el controlador necesita algunas mejoras&nbsp;!
  - ahora se muestra el c&oacute;digo MTC o alternativamente el&nbsp; reloj MIDI + BPM en una nueva p&aacute;gina de pantalla.
  - soporte
    para ruedas de datos (rotary encoder) como reemplazo para el
    bot&oacute;n izquierdo/derecho. Para habilitarlo, establece
    DEFAULT_ENC_DATAWHEEL en 0 - conecta el rotary encoder a los pines 4 y
    5 del primer registro shift DIN, conecta el bot&oacute;n exec al pin 7
    y el bot&oacute;n de pantallazo al pin 6
  - Matthias
    Schreiber ha integrado un Modo de P&aacute;gina para las MIDIBoxes con
    solo 16 potes. Usando los botones SF puedes cambiar entre los potes
    1-16; 17-32; 33-48; 49-64 en el mismo banco. As&iacute; se pueden usar
    64 eventos de pote por cada banco en lugar de solo 16.\
    Se a&ntilde;aden los siguientes botones SF para el Modo-P&aacute;gina:\
    FF 05 10 | Decrecer banco del BankStick sin sobrecarga\
    FF 05 11 | Decrecer banco del BankStick con sobrecarga
  - FF 05 12 | Incrementa banco del BankStick sin sobrecarga\
    FF 05 13 | Incrementa banco del BankStick con sobrecarga\
    Ejemplo de base para panel:: [aqu&iacute;](https://www.midibox.org/midibox_gallery/matthias1.jpg)
  - PayC ha a&ntilde;adido algunas mejoras especiales para pantallas de&nbsp;4x16
  - archivos
    separados para LCDs de 2x16, 2x20, 4x16 y 4x20 para simplificar futuras
    mejoras para diferentes tama&ntilde;os de pantalla . Hay que
    seleccionar el tama&ntilde;o de pantalla en el archivo main.asm
    (DEFAULT_LCD_SIZE)
- *V2.1*
  - Douglas Pederick ha integrado un cuarto modo de pantalla especial para pantallas de&nbsp;4x20
  - La pantalla LCD ahora se puede centrar para diferentes modelos, las
    posiciones de cursor deben ser configuradas desde el archivo main.asm
    (busca la l&iacute;nea DEFAULT_YOFFSET_LINE\*)
  - MB64_POT_ScaleValue fijado (la direcci&oacute;n contraria no funcionaba)
  - la configuraci&oacute;n DEFAULT_BANKSTICK_CS del archivo main.asm te
    permite seleccionar para tu aplicaci&oacute;n una EEPROM dedicada o
    deshabilitar por completo el soporte BankStick. Esta
    caracter&iacute;stica es especialmente &uacute;til cuando se usan
    diferentes aplicaciones con la MIDIbox
  - los canales MIDI predefinidos almacenados en el banco ahora pueden sobre-escribirse mediante un canal global
- *V2.0 - versi&oacute;n basada en MIOS&nbsp;*
  - se ha portado a [MIOS](mios.html) el firmware completo de la MIDIbox64 y funciona ahora en un
    PIC18F452. Para nuevos proyectos es mejor cambiar al PIC18F452 por su
    mayor flexibilidad, pero tambi&eacute;n tiene sentido la
    actualizaci&oacute;n de una MIDIbox ya existente a&nbsp; MIOS para
    aprovechar las nuevas caracter&iacute;sticas - solo hay que cambiar el
    cristal y el procesador.
  - V2.0 tambi&eacute;n es
    compatible con el firmware del PIC16F, solo que el filtro jitter
    din&aacute;mico no estar&aacute; disponible.(no necesario ya que MIOS
    funciona internamente con una resoluci&oacute;n de 10bit) y la etiqueta
    de LCD de 4 l&iacute;neas se puede reemplazar por la posibilidad de
    configuraci&oacute;n libre de la pantalla (ver cs_m_display.inc), para
    que se pueda adaptar a este firmware cualquier pantalla soportada por
    MIOS.
  - Recuerda que el editor vmidibox64 de Serge&nbsp;
    (que se ha desarrollado para la versi&oacute;n&nbsp;PIC16F&nbsp;) puede
    tambi&eacute;n interactuar con la nueva implementaci&oacute;n. Hay que
    establecer la tasa de transferencia en un valor menor de 150, si no,
    &nbsp;la descarga no se recibir&aacute; completamente. Esto no es un
    error de MIOS; sino un problema relativo al PIC18F que solo puede
    guardar 64 bytes de una vez en la memoria flash interna (el PIC16F
    guarda&nbsp;2 bytes (14 bits) de una vez).
  - Al margen de la funci&oacute;n de Aprendizaje MIDI, los eventos MIDI ahora se pueden editar directamente
  - Soporte para la edici&oacute;n en-pantalla de etiquetas de potes y nombres de bancos.
  - el firmware puede manejar ahora hasta&nbsp;8 BankSticks&nbsp; (-&gt; hasta 128 bancos)
  - se pueden copiar los bancos
  - Se
    ha a&ntilde;adido una funci&oacute;n morphing que permite cambiar
    suavemente entre dos escenas de pote: la posici&oacute;n actual de los
    potes y las posiciones de pote guardadas en un pantallazo (en el banco)
  - Ahora se pueden accionar los eventos de pote v&iacute;a Control Remoto: *F0 00 00 7E 43 \[d\]9 00 \[pote\] \[valor\] F7* (\[d\] = n&uacute;mero de dispositivo (0-7), \[pote\] = n&uacute;mero de&nbsp;pote (0-63), \[valor\] = valor de pote (0-127)
  - Ahora se pueden accionar eventos de bot&oacute;n (tambi&eacute;n los botones de men&uacute;) v&iacute;a Control Remoto: *F0 00 00 7E 43 \[d\]9 01 \[bot&oacute;n\] \[valor\] F7*
    (\[d\] = n&uacute;mero de dispositivo (0-7), \[button\] = n&uacute;mero de
    bot&oacute;n (0-63), \[valor\] = valor del bot&oacute;n (0=presionado,
    1=no presionado)
  - Ahora se pueden accionar Funciones Especiales v&iacute;a Control Remoto: *F0 00 00 7E 43 \[d\]9 02 \[sfbn\] \[sfbp\] \[valor\] F7*
    (\[d\] = n&uacute;mero de dispositivo (0-7), \[sfbn\] = n&uacute;mero de
    funci&oacute;n especial (0-127), \[sfbp\] = par&aacute;metro de
    funci&oacute;n especial (0-127), \[valor\] = valor de bot&oacute;n
    (0=presionado, 1= no presionado)
  - Se ha integrado una funci&oacute;n&nbsp;MIDI Rx/Tx LED implementada por software
  - se ha actualizado el [Tutorial de MIDIbox64](midibox64_tutorial.html)
- *V1.00*
  - Se ha eliminado la parte del secuenciador y est&aacute; disponible ahora como aplicaci&oacute;n dedicada y mejorada (lee [este art&iacute;culo (copia antigua en archive.org)](https://web.archive.org/web/20260206081112/http://forum.ucapps.de/cgi-bin/yabb/YaBB.cgi?board=news;action=display;num=1035749682))
  - Tambi&eacute;n se ha separado la parte&nbsp;motorfader, <a href="mbhp_mf.html" target="_blank">ver descripci&oacute;n de m&oacute;dulo MF</a>
  - MIDIbox64 ahora soporta hasta 64 potes, 64 botones, 64 LEDs
  - Ahora
    se puede seleccionar una ID de dispositivo de 0 a 7 &nbsp;en el
    men&uacute; SysEx; esto permite direccionar MIDIboxes en una larga
    cadena MIDI v&iacute;a SysEx.(cada caja debe volverse su propia ID.)
  - los que no usen LCD podr&aacute;n seleccionar la ID de
    dispositivo y la opci&oacute;n MIDIbox-to-COM directamemnte en el
    archivo .hex antes de grabar el PIC. Puedes encontrar las instrucciones
    de parche en el README.txt inclu&iacute;do en el archivo del firmware
  - la nueva opci&oacute;n "deshabilitar botones de
    navegaci&oacute;n" se puede activar si quieres usar los 4 \`primeros
    botones como accionadores MIDI comunes
  - los botones de navegaci&oacute;n se deshabilitan autom&aacute;ticamente cuando no hay LCD conectada
  - 5 nuevos modos de pantalla disponibles
  - Se pueden&nbsp;nombrar los bancos
  - se muestra el MIDI time code (MTC) en la P&aacute;gina #5
  - muchos arreglos menores y mejoras varias
  - Nuevo script [mk_syx.zip](midibox/mk_syx.zip) y <a href="https://serge.midibox.org" target="_blank">Editor MIDIbox64</a>
- *V0.034*
  - la funci&oacute;n de transporte del
    handler de Teclado funciona ahora de la misma forma que en los
    sintetizadores monof&oacute;nicos (o en otras palabras: como el
    m&oacute;dulo SID MIDIbox SID en modo mono ;-)
  - Nuevo comando SysEx&nbsp; "Switch Bank" que permite cambiar un banco v&iacute;a MIDI (ver tambi&eacute;n [implementaci&oacute;n sysex midibox64.txt](midibox/midibox64_sysex_implementation.txt)). Se usar&aacute; en una de las pr&oacute;ximas versiones del editor de <a href="https://serge.midibox.org" target="_blank">Serge</a>
    para acceder a los bancos de manera remota. La caracter&iacute;stica
    tambi&eacute;n puede ser &uacute;til en conjunto con software de
    secuenciado como Logic Audio para cambiar a un banco dependiendo de la
    canci&oacute;n, Ventana, PlugIn VST seleccionada (tanto como el
    software soporta este tipo de automatizaci&oacute;n).
  - Nuevo comando SysEx "Partial Write" que permite escribir
    r&aacute;pidamente en localizaciones particulares de la memoria (ver
    tambi&eacute;n [midibox64_sysex_implementation.txt](midibox/midibox64_sysex_implementation.txt)). es una caracter&iacute;stica especial para el editor.
  - Optimizaci&oacute;n
    para LEDs controlables por MIDI para asegurar que no se pierdan datos
    MIDI cuando la MIDIbox recibe un flujo MIDI continuo.
    Restricci&oacute;n: para los LEDs s&oacute;lo se tendr&aacute;n en
    cuenta las asignaciones de eventos MIDI que est&aacute;n
    inclu&iacute;dos en el banco interno.
  - Se han cambiado las
    direcciones de las funciones especiales para incrementar o decrecer el
    banco para que coincidan con el formato MIDIbox16E&nbsp;. Nota: puedes
    encontrar un archivo completo de configuraci&oacute;n para el Editor de
    Serge [aqu&iacute;](midibox/vmb64presets.ini).
  - optimizaciones menores y correcciones de errores llevadas a cabo en las &uacute;ltimas semanas...
- *V0.033*
  - Creado firmware adicional para la
    Plataforma de Hardware MIDIbox con nuevo esquema de direccionamiento de
    potes que simplifica el cableado.
  - &gt;Mecanismo m&aacute;s r&aacute;pido de repetici&oacute;n de bot&oacute;n para los botones de men&uacute;.
- *V0.032*
  - Se han implementado algunas
    funciones Especiales que se pueden asignar a los botones. Estas
    funciones permiten personalizar la caja para tus propios requisitos:
    - Evento MIDI&nbsp; *o*
    - Evento META&nbsp;*o*
    - Atajo a un submen&uacute;&nbsp;*o*
    - Establecer/Incrementar/Decrecer banco de BankStick&nbsp; (opcionalmente con guardar/restaurar autom&aacute;tico) *o*
    - Almacenar/Restaurar banco actual *o*
    - Secuenciador: Mute/Unmute columna de pote *o*
    - Secuenciador: Mute/Unmute pista completa *o*
    - Secuenciador: Establecer/Incrementar/Decrecer Longitud de Bucle

    Puedes encontrar una lista completa y algunas instrucciones para la personalizaci&oacute;n en este documento: [midibox64_sfb_table.txt](midibox/midibox64_sfb_table.txt)\
    El script [mk_syx](midibox/mk_syx.zip) viene con algunos ejemplos especiales para SFB (midibox64_sfb.ini) y el Secuenciador (midibox64_seq\*.ini).\
    En el futuro habr&aacute; disponibles m&aacute;s funciones especiales.
  - El
    modo de Pantalla #4 (Est&aacute;tus de Secuenciador) ahora muestra
    informaci&oacute;n adicional: banco actual, posici&oacute;n del loop,
    longitud del loop, pistas enmudecidas (en Mute), columnas enmudecidas.
    En una pantalla de 4 l&iacute;neas tambi&eacute;n ver&aacute;s toda la
    informaci&oacute;n del modo de pantalla #3 (una l&iacute;nea y el
    controlador/nota modificado)
  - Des-rebote de bot&oacute;n
    ahora independiente del n&uacute;mero de potes - notar&aacute;s una
    respuesta m&aacute;s r&aacute;pida.
  - Se ha corregido un
    error en la rutina de recepci&oacute;n SysEx que imped&iacute;a una
    descarga r&aacute;pida y segura desde el&nbsp; <a href="https://serge.midibox.org" target="_blank">Editor de Serge y el Gestor de Descargas</a>. Ahora las tasas de descarga posibles son: 150 bytes/s (banco interno), 200 bytes/s (BankStick)
  - Muchas otras correcciones menores y mejoras
- *V0.031*
  <ul> <i>Nota: la mayor&iacute;a de las funciones nuevas requieren la actualizaci&oacute;n del script <a href="midibox/mk_syx.zip">mk_syx</a></i>
      <li>El
  comportamiento de la MIDIbox en Modo Snap ha cambiado. Antes del cambio
  era necesario mover el pote a la posici&oacute;n exacta antes de que se
  enviasen los eventos MIDI. Ahora los valores se env&iacute;an
  inmediatamente cuando el pote pasa la posici&oacute;n.</li>
      <li>nuevo
  interruptor : AUTO_SNAPSHOT. Si est&aacute; activado, y el banco se
  cambia v&iacute;a Cambio de Programa o en el submen&uacute; del Banco,
  la MIDIbox restaurar&aacute; y enviar&aacute; autom&aacute;ticamente
  las &uacute;ltimas configuraciones guardadas del nuevo banco.</li>
      <li>nuevo
  interruptor para la extensi&oacute;n del motor: MF_TOUCH_DETECTION. Si
  est&aacute; habilitado, el controlador del motor y el handler de evento
  MIDI OUT &nbsp;notar&aacute;n cuando se mueva manualmente un fader y
  reaccionar&aacute; en consecuencia.: Si la MIDIbox recibe un nuevo
  valor para un fader, los movimientos manuales del fader no se
  enviar&aacute;n por m&aacute;s o menos 1s. Si la entrada del sensor
  t&aacute;ctil es de 0V, o se mueve manualmente un motorfader, todos los
  valores entrantes para el fader que se est&aacute; moviendo se
  ignorar&aacute;n por alrededor de 1s.<br>
  NOTA: Tienes que conectar al menos una resistencia Pull-up en el pin
  RD4 (#27) del PIC, si no el firmware reaccionar&aacute; de forma
  aleatoria. Puedes encontrar m&aacute;s informaci&oacute;n aqu&iacute;: <a href="midibox/midibox64_mf_touchsensor.pdf">midibox64_mf_touchsensor.pdf</a></li>
      <li>Ahora
  disponibles 6 modos diferentes de secuenciador.: Independiente (el
  viejo modo), Combinado, Transporte, Transporte+Hold, Arpegiador,
  Arpegiador+Hold. M&aacute;s detalles en el <a href="midibox64_tutorial.html">Tutorial MIDIbox64</a>, Canciones de Muestra <a href="midibox64.html">aqu&iacute;</a></li>
    </ul>
- *V0.030*
  - Implementado con dos nuevas
    configuraciones para el controlador del motor: Velocidad de Motorfader
    (0-127) y Modo (Preciso o r&aacute;pido). Para m&aacute;s detalle, ver
    las entradas apropiadas en el archivo [midibox64.ini](midibox/mk_syx.zip).&nbsp;Con
    estas configuraciones podr&aacute;s optimizar el comportamiento del
    controlador para los motorfaders que est&eacute;s usando.
  - nuevo
    sub-men&uacute; para motorfader que permite reproducir "en
    l&iacute;nea" diferentes configuraciones de modo y velocidad&nbsp;.
  - La
    configuraci&oacute;n de CONNECTED_POTS en el archivo midibox64.ini te
    permite agilizar tu caja si hay conectados menos de 64 potes. Esta
    opci&oacute;n gustar&aacute; especialmente a los usuarios de
    motorfaders porque la caja reaccionar&aacute; m&aacute;s
    r&aacute;pidamente a los cambios de posici&oacute;n. El resto de
    usuarios no notar&aacute;n ning&uacute;n gran cambio por la
    caracter&iacute;stica de prioridades din&aacute;micas, que
    tambi&eacute;n asegura bajas latencias.
  - SNAPSHOT_AT_POWERON:
    si est&aacute; habilitado, la MIDIbox64 enviar&aacute; la
    configuraci&oacute;n del pote actual cuando &eacute;ste est&eacute;
    activado.
  - ahora tienes que pulsar el bot&oacute;n de
    pantallazo en el submen&uacute; del BankStick durante 3 segundos o
    m&aacute;s para evitar formatos de BankStick no deseados.
- *V0.029*
  - Los usuarios que tengan un bankstick
    podr&aacute;n nombrar los efectos para cada pote en cada banco.- de
    esta forma la pantalla se vuelve algo m&aacute;s "ergon&oacute;mica".
    Adem&aacute;s, se pueden mostrar tanto los valores hexadecimales como
    los decimales. Hay que definir las cadenas en el archivo midibox64.ini.
    Ver el [Tutorial MIDIbox64](midibox64_tutorial.html) para ver algunos ejemplos.
  - nuevo
    interruptor:: SEND_PC_ON_BANKCHANGE. Si est&aacute; habilitado, la
    MIDIbox env&iacute;a un Evento de Cambio de Programa en cada cambio de
    banco. Muy &uacute;til si quieres alternar autom&aacute;ticamente entre
    la configuraci&oacute;n de tu aplicaci&oacute;n MIDI y el cambio de
    banco (soportado por Logic, Cubase, MIDI-OX Mapper)
  - nuevo interruptor:
    RECEIVE_PC_FOR_BANKCHANGE. Si est&aacute; activado, el MIDIbox cambia
    el banco cuando ha recibido un Cambio de Programa en el Canal F MIDI
    (CF)
  - nuevo interruptor: MIDI_THROUGH_FILTER. debe estar
    activado para prevenir bucles retroalimentados MIDI. Todos los eventos
    MIDI que est&eacute;n asignados a los potes y botones no ser&aacute;n
    redirigidos por el MIDI merger.
- *V0.028*
  <ul> <i>ahora hace falta una resistencia PullUp de 1k en el&nbsp;</i><i>Pin
  RA4 del PIC. Actualmente la PCB no trae esta conexi&oacute;n de
  resistencias, as&iacute; que tendr&aacute;s que montarla con dos
  cables! Mira el <a href="midibox/midibox64_core.pdf">Esquema de Core MIDIbox64</a></i><li>con
  esta versi&oacute;n la MIDIbox64 es el primer controlador MIDI a nivel
  mundial con un dispositivo de almacenamiento intercambiable,
  extra&iacute;ble y de conexi&oacute;n r&aacute;pida en caliente: el <b>BankStick</b>.
  Si en los pr&oacute;ximos a&ntilde;os encuentras controladores
  comerciales con esta misma caracter&iacute;stica, ya sabes de
  d&oacute;nde vino la idea ;-)<br>Cada BankStick puede guardar hasta 16
  configuraciones diferentes. Desde que se usa un standard IIC EEPROM de
  32k, estas cositas son realmente baratas &nbsp;(alrededor de 5 EUR).
  As&iacute; que coge un stick para Reaktor, otro para Logic (o
  Cubase/Cakewalk/Sonar/Ableton ,por supuesto), algunos para tus
  sintetizadores,&nbsp;etc... :). Puedes encontrar m&aacute;s
  informaci&oacute;n sobre el BankStick en el <a href="midibox64_tutorial.html">Tutorial MIDIbox64</a>.</li>
      <li>Se
  ha vuelto a cambiar la estructura de descarga SysEx. Todos los
  par&aacute;metros son ahora configurables. &Eacute;chale un vistazo al
  script mk_syx&nbsp; <a href="midibox/mk_syx.zip">aqu&iacute;</a>.</li>
      <li>el
  modo MIDIbox-to-COM se puede configurar desde el men&uacute; MIDI
  Merger. No hace falta ning&uacute;n firmware especial para esta
  opci&oacute;n. M&aacute;s informaci&oacute;n&nbsp; <a href="midibox_to_com.html">aqu&iacute;</a>.</li>
      <li>por
  &uacute;ltimo pero no menos importante: el controlador de motor se ha
  mejorado, los faders se mueven mucho m&aacute;s suavemente.</li>
    </ul>
-
- *V0.027*
  - Se ha implementado un "Filtro MIDI
    Through" para la Extensi&oacute;n de Motor. Este filtro tiene que estar
    activado en el archivo&nbsp;midibox64.ini cuando usas motorfaders con
    Emagic Logic Audio para evitar bucles retroalimentados. Posiblemente
    este filtro tambi&eacute;n sea &uacute;til para otras aplicaciones MIDI.
  - Se
    puede habilitar un "Filtro Jitter Din&aacute;mico" en el archivo
    midibox64.ini&nbsp;. Eliminar&aacute; valores de pote inestables: los
    cambios lentos de pote s&oacute;lo ser&aacute;n procesados cuando se
    mantengan estables un m&iacute;nimo de 20 ms (sin el filtro: ca. 500
    us), los cambios r&aacute;pidos de pote se procesar&aacute;n de
    inmediato(500 us) si la diferencia de valor CC es&nbsp; &gt;= 2.\
    Normalmente
    este filtro no es necesario, pero si notas descoordinaciones en las
    entradas anal&oacute;gicas y no encuentras una soluci&oacute;n con
    hardware, prueba a usar la soluci&oacute;n de software.
  - soporte para +16 LEDs adicionales (ver [midibox64_sr.pdf](midibox/midibox64_sr.pdf)).
- *V0.026*
  - soporte para extensi&oacute;n de motor opcional (ver [midibox64_mf.pdf](midibox/midibox64_mf.pdf)).
    Puedes encontrar m&aacute;s informaci&oacute;n sobre esta
    extensi&oacute;n que posibilita manejar hasta&nbsp;64 Motorfaders
    /Motor-potes mirando [aqu&iacute;](midibox/midibox64_mf.pdf).\
    Se pueden conectar hasta 64 dispositivos a motor, hay que establecer el n&uacute;mero en el archivo .ini (ver [mk_syx.zip](midibox/mk_syx.zip)).
  - se
    ha mejorado el controlador de LED&nbsp;: se puede apagar/encender cada
    LED v&iacute;a MIDI con el mismo evento que se activa con el
    bot&oacute;n apropiado..
- *V0.025*
  - soporte para extensi&oacute;n opcional de +16 Botones (ver [midibox64_sr.pdf](midibox/midibox64_sr.pdf)). Son plenamente configurables v&iacute;a Aprendizaje MIDI o mediante el (nuevo) script [mk_syx.zip](midibox/mk_syx.zip)&nbsp;.
  - soporte
    para pantallas LCD de&nbsp;4x16. Con pantallas LCD de ese
    tama&ntilde;o, ser&aacute;n visibles de una vez las 64 barras de pote
    (Display Mode 1), los &uacute;ltimos dos eventos MIDI se
    mostrar&aacute;n juntos con la fila apropiada de pote (Display Mode 3),
    el estado del secuenciador se muestra junto con el &uacute;ltimo pote
    movido y &nbsp;la fila apropiada de pote (Display Mode 5). Todos los
    dem&aacute;s modos de pantalla solo son &uacute;tiles para pantallas
    LCD de&nbsp; 2x16.
- *V0.024*
  - Se ha revisado la rutina de
    conversi&oacute;n de entrada anal&oacute;gica para eliminar potenciales
    problemas de inestabilidad. Hasta ahora, la MIDIbox trabaja
    internamente con valores de&nbsp;8 bits.
- *V0.023*
  - Se ha mejorado el handler de pote
    para alcanzar mayor flexibilidad: los valores m&iacute;nimos y
    m&aacute;ximos son definibles para todos los potes. Los valores CC se
    escalan autom&aacute;ticamente en el rango de movimiento del pote
    dependiendo de tu configuraci&oacute;n. Esto significa que si defines
    un rango desde&nbsp; $30 hasta $4F, el valor $30 se enviar&aacute;
    cuando el pote est&eacute; en el lado izquierdo y el valor CC se
    incremente lentamente hacia $4F hasta que el pote alcance el final del
    lado derecho.
  - La estructura de bloques SysEx &nbsp;se ha
    mejorado con entradas m&iacute;nimas y m&aacute;ximas. Mira el nuevo
    script mk_syx.pl en [mk_syx.zip](midibox/mk_syx.zip).
  - Se
    ha implementado un comportamiento de hist&eacute;resis para el modo
    Snap. Con un valor de hist&eacute;resis de 0, la caja se comporta como
    antes: el pote&nbsp;"esnapea" hasta que alcanza exactamente la
    posici&oacute;n CC recibida. Con una hist&eacute;resis m&aacute;s alta,
    el pote esnapea entre el bucle de hist&eacute;resis que depende de la
    posici&oacute;n del pote y la direcci&oacute;n de movimiento.
- *V0.022*
  <ul> <i>Algunas peque&ntilde;as pero &uacute;tiles mejoras</i><li>Los
  Meta Eventos te permiten enviar datos MIDI totalmente personalizables
  (programables) en cada movimiento de pote o bot&oacute;n. Con esta nuva
  caracter&iacute;stica podr&aacute;s enviar cadenas SysEx o m&aacute;s
  de un evento de nota con un bot&oacute;n o funciones matem&aacute;ticas
  con los valores de poteo.. bueno, lo que quieras.<br><b>Desventaja:</b>
  los Meta Eventos no se pueden definir v&iacute;a Aprendizaje MIDI,
  deben ser incrustados directamente en el firmware. Todo lo que
  necesitas es el c&oacute;digo fuente del firmware (disponible
  s&oacute;lo si lo pides por mail) y el ambiente gratu&iacute;to MPLAB
  de
  Microchip. La funci&oacute;n de Meta Evento est&aacute; aislada de los
  m&oacute;dulos core principales y ser&aacute; reutilizable en
  pr&oacute;ximas versiones. Algunos ejemplos muetran los casos
  m&aacute;s comunes.<br><b>Ventaja:</b> MIDIbox64 es el &uacute;nico controlador MIDI gratu&iacute;to disponible de programaci&oacute;n libre y sin restricciones.;-)</li>
      <li>Se puede definir el n&uacute;mero de controlador de LED (de forma Bn 77 vv) v&iacute;a Descarga SysEx</li>
      <li>Como
  alternativa a la funci&oacute;n de Aprendizaje&nbsp;MIDI, la MIDIbox se
  puede configurar v&iacute;a descarga MIDI. El nuevo script mk_syx.pl
  convierte un archivo .ini basado en texto en un archivo de Descarga
  MIDI .syx. Puedes encontrarlo en <a href="http://www.uCApps.de/midibox/mk_syx.zip">http://www.uCApps.de/midibox/mk_syx.zip</a>.</li>
    </ul>
- *V0.021*
  - El Merger (fusor) ya no se apaga
    autom&aacute;ticamenteen Modo Snap. Debe hacerse a mano para evitar
    bucles retroalimentados si tu software repite cada evento MIDI
    entrante. Por otra parte, un merger MIDI activado te permite conectar
    en cascada MIDIboxes en modo Snap
  - Aprendizaje MIDI para
    los cuatro botones multiprop&oacute;sito, raramente usados. Son
    estupendos para controlar un secuenciador como Cubase (remoto MIDI)
  - se pueden controlar los 16 LEDs directamente v&iacute;a MIDI. Para apagar un LED, env&iacute;a&nbsp;Bn 77 00 (n es el
    canal/n&uacute;mero de LED, 77 hex = 119 decimal). Para encender un LED env&iacute;a
    Bn 77 7F.
- *V0.020*
  <ul> <i>Ahora disponibles todas las caracter&iacute;sticas de MIDIbox Plus (y m&aacute;s)&nbsp;</i>
      <li>Adaptado comportamiento de pote Snap/Relative/"Parallax"&nbsp;</li>
      <li>Aprendizaje MIDI mejorado:Puedes asignar a potes y botones todos los tipos de evento MIDI (Note On/Off,
  Controller, Aftertouch, PitchBend, Program Change, ...).</li>
      <li>Se puede asignar un comportamiento diferente para cada bot&oacute;n: On/Off Value, On Value, Toggle Value.</li>
      <li>Implementados
  dos nuevos modos de pantalla: "Show last sent MIDI Event and current
  Pot Row"(Mostrar &uacute;ltimo evento MIDI enviado y fila actual del
  pote) y "Sequencer Display" (Mostrar Secuenciador)</li>
      <li>Cambio
  en el comportamiento del eventos MIDI en pantalla: si un evento de pote
  ya se ha mostrado, no cambia su posici&oacute;n cuando se mueve otro
  pote</li>
      <li>El bot&oacute;n simple de pantallazo se ha mejorado,
  convirti&eacute;ndolo en un bot&oacute;n de Guardar/Rellamar . Presiona
  el bot&oacute;n durante un segundo para guardar la configuraci&oacute;n
  de ese pote, presi&oacute;nalo r&aacute;pidamente para rellamar las
  configuraciones.</li>
      <li>Funcionalidad especial de guardar/rellamar para los Modos Snap/Relative/Parallax Mode.</li>
      <li>Se
  puede hacer una descarga SysEx de la configuraci&oacute;n completa del
  banco, para despu&eacute;s transferirla a la MIDIbox64. Recuerda que
  las transferencias SysEx <b>a</b> la MIDIbox debe tener un retraso de 10 ms para cada byte.</li>
      <li>En
  modo secuenciador, los botones se usan como "Botones Mute". Esto te
  permite silenciar des-silenciar una columna completa de pote muy
  r&aacute;pido ( es guay para actuaciones en vivo)</li>
    </ul>
- *V0.011*
  <ul> <i>La versi&oacute;n '874 se ha congelado y no se mejorar&aacute; en el futuro.</i>
      <li>Arreglo para el error de la caracter&iacute;stica de "Dynamic Pot Priority" (prioridad din&aacute;mica de pote).</li>
    </ul>
- *V0.010*
  <ul>Primera versi&oacute;n beta para&nbsp;PIC16F874 y PIC16F877.<br>Se han implementado las siguientes caracter&iacute;sticas:
      <li>Control sobre 64 Potes y 24 Botones</li><li>Modo de Aprendizaje MIDI para cada pote/bot&oacute;n</li><li>Diferentes pantallas para potes y botones</li>
      <li>Men&uacute; con 2 cursores y un bot&oacute;n de ejecutar.</li>
      <li>Control de luz trasera de LCD&nbsp;</li>
      <li>Tecla de Pantallazo</li><li>Aprendizaje MIDI para &uacute;nico pote/bot&oacute;n, Canal autom&aacute;tico de fila, adici&oacute;n autom&aacute;tica de filas</li><li>Nota/Controllador Secuenciador</li><li>Env&iacute;a MIDI Sync (reloj MIDI Master)</li>
      <li>Recibe MIDI Sync (reloj MIDI Slave)</li>
      <li>Establece BPM</li>
      <li>Establece Longitud de nota</li><li>Los botones activan Notas o controladores </li>
      <li>Los pots controlan Notas (Velocidad) o Controlador (Valor)</li>
      <li>Controla los LEDs</li>
      <li>Diferentes modos de secuenciador</li>
      <li>filas de potes concatenadas, diferentes longitudes de bucle (2-64 potes)</li>
      <li>Prioridades Din&aacute;micas para los potes. El resultado es un tiempo de latencia de menos de 1 ms :-)</li>
    </ul>

<!-- FOOTER -->
