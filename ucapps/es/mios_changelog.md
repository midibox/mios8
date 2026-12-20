<!-- HEADER 3 MIOS ChangeLog -->

# Log Cambios MIOS

### &Uacute;ltima actualizaci&oacute;n: V1.9d @ 2007-02-04

- *V1.9d*
  - soporte para PIC18F4685 y PIC18F4682
  - inicializaci&oacute;n de CLCD de 4 bits sobrecargado
  - CLCD de 4bit seleccionado por defecto para PIC18F4685 y PIC18F4682
    para liberar los pins ECAN en RB2 y RB3\
    Recuerda que los pins D0-D3 del CLCD no deben ser conectados al PIC en este caso, sino fijados a tierra!
  - nuevo Bootloader (cargador de arranque) versi&oacute;n V1.2b: soporte para los nuevos PICs\
    Los controladores de salida del Puerto ^B ya no ser&aacute;n activados durante la fase de arranque&nbsp;.
- *V1.9c*
  - Cambiada la manera en
    la que MIOS hace efecto antirrebote(debouncing) en los botones. Antes
    de este cambio, se saltaba todo el escaneado de SRIO, con el resultado
    de que los registros DOUT no eran tan bien servidos. Esto provocaba
    efectos laterales indeseados como el parpadeo de matrices LED y el
    salto de los rotary encoders de grandes resoluciones. En esta
    versi&oacute;n, s&oacute;lo son "antirrebotados" los DINs que no
    est&aacute;n asignados a encoders, y el SRIO es continuado, as&iacute;
    siempre se actualizan los registros DOUT
  - MIOS_MIDI_InterfaceSet/MIOS_MIDI:
    La tasa de baudios de (E)USART solo se actualiza cuando el valor ha
    cambiado para asegurar que el generador de tasa de baudios no se
    resetear&aacute;- esto era por los bytes MIDI no v&aacute;lidos en los
    cambios r&aacute;pidos entre MBHP_IIC externo y el puerto MIDI interno
- *V1.9b*
  <ul class="CL">
     Cambios solo relevantes para PIC18F4620!
     <li>deshecha
  la modificaci&oacute;n de MIOS_EEPROM_* &nbsp;debido a temas de
  compatibilidad con &nbsp;las aplicaciones MIOS basadas en PIC18F452 (no
  inicializan EEADRH) EEADRH debe incrementarse/establecerse desde la
  aplicaci&oacute;n si es necesario.</li>
     </ul>
- *V1.9*
  - la localizaci&oacute;n
    del bootloaderse ha movido de 0x7c00-0x7fff a 0x0000-0x0400. Esto
    libera el bloque superior de 1k para aplicaciones y compara la
    localizaci&oacute;n de memoria entre PIC18F452, PIC18F4620 y los
    futuros dispositivos PIC.
  - la tipograf&iacute;a por defecto para pantallas gr&aacute;ficas se ha movido de 0x28fc a 0x7cfc
  - ambos cambios aseguran una m&aacute;xima compatibilidad con todas las aplicaciones existentes.\
    Las versiones m&aacute;s recientes de aplicaciones como MIDIbox SID, MIDIbox SEQ,
    MIDIbox FM, MIDIbox64 y MIDIbox64E asignar&aacute;n el bloque de 1k muy pronto, y ya no ser&aacute;n compatibles con
    MIOS V1.8 y versiones anteriores. Por eso la actualizaci&oacute;n a&nbsp;MIOS V1.9 &nbsp;es muy recomendable!
  - ha sido liberado un nuevo Bootloader (V1.2)
  - hay disponible un paquete de actualizaci&oacute;n para MIOS V1.9 and Bootloader V1.2 aqu&iacute;: [http://www.ucapps.de/mios/mios_update_v1_9.zip](http://www.ucapps.de/mios/mios_update_v1_9.zip).\
    hace la actualizaci&oacute;n tan f&aacute;cil y segura como es posible.
  - MIOS y Bootloader ahora soportan el m&oacute;dulo MBHP_IIC_MIDI como
    puerto de salida MIDI alternativo. La direcci&oacute;n del
    m&oacute;dulo debe ser especificada en el encabezado ID, en el byte 5\
    Ejemplo: 0000000000100000 redirige todos los mensajes de salida MIDI
    (Midi Out) al primer m&oacute;dulo MBHP_IIC_MIDI&nbsp;.\
    Esto est&aacute; hecho como un rodeo para el error silicon de los
    dispositivos PIC m&aacute;s recientes, como PIC18F4620 que contiene el
    EUSART. Recuerda que el encabezado de ID puede cambiarse con la
    aplicaci&oacute;n&nbsp;change_id sin necesidad de usar un programador
    PIC.
  - la funci&oacute;n MIOS_MIDI_InterfaceSet ahora permite cambiar al-vuelo la interfaz objetivo de MIOS_MIDI_TxBufferPut&nbsp;
  - La funci&oacute;n MIOS_IIC_ByteSend ahora devuelve la marca ACK invertida para un uso m&aacute;s f&aacute;cil bajo C.
  - La descripci&oacute;n de funciones MIOS ha sido realzada con declaraciones en C y ejemplos -&gt; [cmios_fun.html](cmios_fun.html)
  - MIOS ya no est&aacute; sujeto a licencia GPL&nbsp;. Sigue siendo
    c&oacute;digo abierto, pero su uso comercial no est&aacute; permitido
    sin mi consentimiento.
- *V1.8*
  - ahora, el handler de interrupci&oacute;n tambi&eacute;n salva&nbsp;FSR0L y FSR0H.
    Esto permite el uso de programas C compilados con SDCC.
  - ahora hay disponible un wrapper para el compilador SDCC en un paquete
    separado. Puedes encontrar m&aacute;s informaci&oacute;n en [http://www.ucapps.de/mios_c.html](mios_c.html)
  - el controlador de motorfader ha sido rehecho. El nuevo concepto trabaja
    con una "deadband din&aacute;mica" y PWM definible que puede ser usado
    una vez que el fader alcance la posici&oacute;n objetivo.\
    Se describen los detalles en [http://www.ucapps.de/mbhp_mf.html](mbhp_mf.html)
  - en una carga o descarga de MIOS, en n&uacute;mero de BankStick es ahora
    seleccionado con una extensi&oacute;n de direcci&oacute;n, que forma
    parte del comando SysEx.
  - las configuraciones de "Brown
    Out Reset" (BOR) en el sector de configuraci&oacute;n son cambiadas
    autom&aacute;ticamente cuando MIOS detecta configuraciones incorrectas-
    se sobreescribir&aacute; la celda apropiada en este sector y el
    dispositivo se resetear&aacute;.\
    Nueva configuraci&oacute;n: Brown Out Reset a 4.5V\
    Esto asegura que el PIC no acceder&aacute; a dispositivos que no puedan
    operar a &lt; 4.5V durante el apagado.(por ej. el BankStick, que
    podr&iacute;a coger un comando de escritura inesperado)
  - soporte para PIC18F4620 (dispositivo flash de&nbsp;64k)\
    Desafortunadamente, este derivado no est&aacute; cualificado para MIOS
    debido a un error en el perif&eacute;rico EUSART (rev3)
- *V1.7*
  <ul class="CL"><p>esta versi&oacute;n requiere unos
  leves cambios en el cableado del m&oacute;dulo core para mejorar el
  funcionamiento de MIOS. Ver tambi&eacute;n <a href="mios_v1_7_hardware_mods.html">esta p&aacute;gina de informaci&oacute;n</a>.</p>
     <li>las se&ntilde;ales DOUT son estables durante todo el ciclo de actualizaci&oacute;n</li>
     <li> los accesos al BankStick (IIC) ya no bloquean las interrupciones</li>
     <li>
  La carga de CPU causada por el handler del rotary encoder ha sido
  reducida para mejorar el comportamiento de MIOS en tiempo real</li></ul>
- *V1.6*
  - MIOS_MIDI_TxBufferPut es
    una nueva operaci&oacute;n at&oacute;mica para prevenir un posible mal
    funcionamiento al ejecutar esta funci&oacute;n al mismo tiempo que el
    handler Tx alcanza nuevos datos del buffer
  - MIOS_Timer_ReInit puede usarse para reiniciar el timer y/o resetear para cambios suaves de per&iacute;odo de timer.
  - MIOS_BANKSTICK_ReadPage, MIOS_EEPROM_WritePage y MIOS_EEPROM_ReadPage
    son nuevas funciones para transferencias de datos m&aacute;s veloces
  - Nuevas funciones USER_LCD_Data, USER_LCD_Cmd, USER_LCD_SpecialCharInit
    para controladores de pantalla personal
- *V1.5b*
  - Bugfix: debido a un
    registro desprotegido el receptor MIDI enviaba el byte equivocado al
    buffer MIDI Rx. Esto ocurr&iacute;a cuando se hab&iacute;a recibido un
    evento MIDI en el modo Running Status y la aplicaci&oacute;n
    hab&iacute;a sobreescrito IRQ_TMP1 dentro del atajo USER_MIDI_NotifyRx.
    El receptor MIDI ahora usa un registro&nbsp;interno.
  - soporte para CLDCs con interfaz de 4 bits, ver la descripci&oacute;n funcional de &nbsp;[MIOS_LCD_TypeSet](mios_fun.html#MIOS_LCD_TypeSet)
- *V1.5 - la primera versi&oacute;n de c&oacute;digo abierto*
  - Si
    se llama a MIOS_SRIO_TS_SensitivitySet con&nbsp;WREG == 0x00, &nbsp;el
    Pin de sensor t&aacute;ctil RD.4 (J14 &nbsp;del m&oacute;dulo core) no
    ser&aacute; gestionado por MIOS y estar&aacute; libre para otros
    prop&oacute;sitos.
  - el handler AIN ha sido optimizado a una m&aacute;quina de dos pasos con frecuencia de sampleado de 200 uS
  - arreglado el retraso de USER_MPROC_NotifyTimeout&nbsp;
  - registros internos reajustados para una mejor lectura. Las aplicaciones no deber&iacute;an verse afectadas por estos cambios
- *V1.4b*
  - el mapeado de cursor de
    LCD (MIOS_LCD_YAddressSet en conjunto con MIOS_LCD_CursorSet) no
    funcionaba correctamente en pantallas de 4 l&iacute;neas.(cursor pos
    &gt;= 0x80 era enviado a la segunda pantalla aunque las l&iacute;neas
    3&ordf;y 4&ordf; estaban mapeadas en posici&oacute;n &lt; 0x80)
  - USER_MPROC_NotifyReceivedEvent y USER_MPROC_NotifyFoundEvent: En
    eventos MIDI de 2 bytes (cambio de programa y presi&oacute;n de canal),
    el 2&ordm; byte, guardado en MIOS_PARAMETER2, ahora se copia
    tambi&eacute;n en el 3er byte (MIOS_PARAMETER3) para un mejor mnanejo
    de algunas aplicaciones MIDIbox.
  - Nueva funci&oacute;n MIOS_MF_TouchDetectionReset: resetea la
    detecci&oacute;n t&aacute;ctil implementada por software para que el
    fader sea reposicionado, est&eacute; siendo movido manualmente o no.
  - las interrupciones ya no son bloqueadas durante una escritura en
    BankStick para mejorar las capacidades en tiempo real de MIOS y,
    especialmente, evitar p&eacute;rdidas de datos MIDI durante el ciclo de
    escritura
- *V1.4*
  - Las funciones IIC ahora
    est&aacute;n abiertas al p&uacute;blico, se pueden usar para acceder a
    cualquier dispositivo compatible con IIC v&iacute;a puerto J4 en
    paralelo a los&nbsp;BankSticks. Ejemplo: ver el controlador lcd7_iic
  - Hay dos nuevos atajos disponibles que permiten monitorizar el tr&aacute;fico MIDI de entrada y salida con lacencia cero:
    USER_MIDI_NotifyRx y USER_MIDI_NotifyTx.
  - El controlador de motorfader funciona ahora mucho mejor con faders
    Panasonic.Nuevos valores de calibraci&oacute;n recomendados: Alps:
    0x0e@8V, Panasonic: 0x0c@8V
  - Se ha a&ntilde;adido efecto
    antirrebote al controlador SRIO, lo que compensa los picos temporales
    causados por botones baratos. Ver tambi&eacute;n la descripci&oacute;n
    detallada de la funci&oacute;n MIOS_SRIO_DebounceSet function. Solo hay
    que a&ntilde;adir esta funci&oacute;n al principio de tu
    aplicaci&oacute;n (bajo USER_Init) si es necesario.
  - Se ha a&ntilde;adido un nuevo tipo de pantalla #6 que redirige
    caracteres simples y secuencias hacia la interfaz MIDI. El protocolo
    utilizado est&aacute; documentado en [http://www.ucapps.de/mios/mios_sysex_implementation.txt](http://www.ucapps.de/mios/mios_sysex_implementation.txt)
  - Se ha a&ntilde;adido al procesador MIDI un receptor de mensajes de LCD.
    Los caracteres entrantes se imprimir&aacute;n 2 segundos en la
    pantalla&nbsp;.Nota:el mismo protocolo ser&aacute; soportado por
    MBHP_TV en los pr&oacute;ximos d&iacute;as
  - Ahora es
    posible escribir en el BankStick via MIDI. Esto abre la posibilidad de
    encajar el contenido del&nbsp;BankStick en la aplicaci&oacute;n
    mediante la colocaci&oacute;n de los datos en un rango de direcciones
    0x400000-0x407fff (24LC256; 32k) resp. 0x400000-0x40ffff (24LC512;
    64k). Tambi&eacute;n se soporta la carga en m&uacute;ltiples BankSticks
    con la funci&oacute;n BankStick select
  - Ahora es posible leer
    directamente de la Flash/EEPROM interna y de BankStik externo
    v&iacute;a MIDI. Esto es una estupenda ayuda contra los errores, pero
    tambi&eacute;n abre la posibilidad de crear backups y copiar (clonar)
    el contenido de un BankStick
- *V1.3*
  - Ahora es posible integrar
    un controlador de LCD propio que no est&eacute; soportado nativamente
    por MIOS. Ver tambi&eacute;n los documentos en MBHP-&gt;LCD
  - Se pueden direccionar hasta 8 BankSticks en el mismo bus IIC usando la
    funci&oacute;n MIOS_BANKSTICK_CtrlSet. Recuerda que esta
    caracter&iacute;stica no funciona con el EEPROM M24256 de ST, sino
    s&oacute;lo con el EEPROM 24LC256 de Microchip . Ver tambi&eacute;n documentos de
    MBHP-&gt;BankStick
  - la funci&oacute;n MIOS_HLP_Dec2BCD puede usarse para convertir un valor
    decimal de 16 bits en BCD (por ej. enviar los d&iacute;gitos de un
    n&uacute;mero decimal a trav&eacute;s de la interfaz MIDI o mostrar los
    n&uacute;meros en una pantalla digital de LEDs)
  - se pueden usar MIOS_LCD_PrintBCD4 y MIOS_LCD_PrintBCD5 para imprimir valores de 16 bit en forma decimal.
  - MIOS_MF_StartupSpeedSet permite dar a los motorfaders un "empujoncito"
    cuando empiezan a moverse( se puede probar con la aplicaci&oacute;n
    mf_calibration&nbsp;. La aplicaci&oacute;n&nbsp; MIDIbox LC ahora
    incluye un men&uacute; de calibraci&oacute;n)
  - han sido
    reescritos los modos de velocidad del controlador de encoder, ver la
    descripci&oacute;n de MIOS_ENC_SpeedSet para m&aacute;s detalles. La
    aplicaci&oacute;n "enc_speed_v1_3" permite testar las diferentes
    configuraciones.
- *V1.2*
  - MIOS_LCD_TypeSet ofrece par&aacute;metros adicionales
  - ahora se pueden invertir las l&iacute;neas de selecci&oacute;n de chip de pantallas basadas en KS0108 o HD61202
  - controlador adicional de GLCD para pantallas basadas en T6963c. El
    funcionamiento es muy pobre, no est&aacute; recomendado para
    aplicaciones que deban funcionar en tiempo real como&nbsp;MIDIbox LC o
    cualquier otro "receptor MIDI"
  - los pins
    habilitados de LCDs de caracteres pueden ser cambiados sobre la marcha.
    De esta manera se pueden conectar m&uacute;ltiples LCDs a un solo
    m&oacute;dulo core. La cantidad de LCDs que pueden ser manejadas por
    una aplicaci&oacute;n s&oacute;lo est&aacute; limitada por el
    n&uacute;mero de pines libres.
  - verifica escritura r&aacute;pida en&nbsp;BankStick y EEPROM w/o&nbsp;
  - escritura de p&aacute;gina en (64 bytes a la vez)
  - prioridad din&aacute;mica de sampleado para potes multiplexados.(latencia mejorada, sabido porMIDIbox Plus y MIDIbox64)
- *V1.1*
  - Se han arreglado algunas imperfecciones en el SRIO y el handler MF.
  - MIOS_HLP_16bitAddSaturate: adici&oacute;n de 16 bit con saturaci&oacute;n. &Uacute;til en conjunto con&nbsp;rotary encoders.
    Se usar&aacute; en pr&oacute;ximas aplicaciones&nbsp; (MIDIbox HN ya usa esta funci&oacute;n en hn_enc.inc)
  - soporte para encoders con ret&eacute;n (ver mios_tables.inc)
  - MIOS_DIN_PinAutoRepeatEnable, MIOS_DIN_PinAutoRepeatDisable,
    MIOS_DIN_PinAutoRepeatGet: una funci&oacute;n de autorrepetici&oacute;n
    asignable para cada bot&oacute;n. Excelente para entrada de datos.
  - MIOS_CLCD_SpecialCharInit, MIOS_CLCD_SpecialCharsInit:
    permiten inicializar los 4 caracteres especiales de una LCD.
  - MIOS_LCD_YAddressSet: permiten habilitar una segunda LCD de caracteres.
- *V1.0*
  - Versi&oacute;n Inicial

<!-- FOOTER -->
