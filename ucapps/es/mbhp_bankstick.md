<!-- HEADER 3 MBHP BankStick -->

# Plataforma de Hardware MIDIbox, BankStick

<div><img src="mbhp/mbhp_bankstick.jpg" height="188" width="442"></div>

MIDIbox64, MIDIbox64SEQ, MIDIbox16E y MIDIbox SID son
los primeros controladores MIDI en todo el mundo en incluir un
dispositivo de almacenamiento de bancos intercambiable, de
conexi&oacute;n y reproducci&oacute;n r&aacute;pidas: el **BankStick**.
Si encuentras controladores comerciales con las mismas
caracter&iacute;sticas en los pr&oacute;ximos a&ntilde;os, ya sabes de
d&oacute;nde vino la idea :-)

Cada BankStick es capaz de almacenar16 (MIDIbox64) o 32
(MIDIbox16E) o 128 (MIDIbox64SEQ, MIDIbox SID y MIDIbox FM)
configuraciones diferentes. Desde que se utiliza el standard 32kb IIC
EEPROM, estas peque&ntilde;as cositas son realmente baratas (alrededor
de 2-3 EUR). Necesitas un stick para Reaktor, uno para Logic (o
Cubase/Cakewalk/Sonar/Ableton desde luego), alguno de tus
sintetizadores, etc... :).

Aqu&iacute; est&aacute; el diagrama del circuito simple para un BankStick:
<div><img src="mbhp/mbhp_bankstick.gif" height="233" width="554" alt="Aqu&iacute; est&aacute; el diagrama del circuito simple para un BankStick"></div>

Lemonhorse escribi&oacute; un&nbsp; <a href="https://web.archive.org/web/20050308002013/https://www.subfrequenz.net/techlog/mbox64b.htm" target="_blank">reporte (copia antigua en archive.org)</a>
sobre un interruptor mec&aacute;nico para m&uacute;ltiples BankSticks,
integrado en una MIDIbox. Este interruptor es &uacute;til para
MIDIboxes basadas en el PIC16F que no soportan la selecci&oacute;n de
EEPROM basada en software.

**Disponibilidad del 24LC256 de Microchip y 24C256 de Atmel:**
- *24C256*, Parte #ST 24C256 BN6 en <a href="https://www.reichelt.de" target="_blank">Reichelt</a>
  por 2.10 &euro; (el n&uacute;mero de parte implica que esto es un
  EEPROM de ST, pero desde el 2004 env&iacute;an un dispositivo Atmel con
  entradas CS (selecci&oacute;n de chip)
- *24LC256-I/P*, Parte #150234-14 en <a href="https://www.conrad.com" target="_blank">Conrad</a> por alrededor de 2.80 &euro;
- *24LC256-E/P-ND* en <a href="https://www.digikey.com" target="_blank">Digikey</a> por unos US $2.40
- *579-24LC256-I/P* en <a href="https://www.mouser.com" target="_blank">Mouser</a> por unos US $1.70

Alternativamente se puede usar una EEPROM *M24256 de*
ST&nbsp;, pero recuerda que este dispositivo no dota de las entradas de
selecci&oacute;n de chip que le hacen falta a MIOS para direccionar uno
de los ocho BankSticks. &iexcl;La direcci&oacute;n del M24256 se fija
en 0!

Recuerda tambi&eacute;n que el *Atmel 24C256* solo
tiene dos entradas de selecci&oacute;n de chip (A0 and A1) lo que
limita el n&uacute;mero m&aacute;ximo a&nbsp; 4. Parece que solo los
derivados de Microchip tienen 3 selectores de chip.

El concepto de BankStick tambi&eacute;n se ha integrado en&nbsp; [MIOS](mios.html).
Est&aacute;n disponibles numerosas funciones de sistema para lectura y
escritura (MIOS_BANKSTICK\_\*), para que puedas usar la EEPROM como
memoria externa no vol&aacute;til para tus propias aplicaciones. Usando
los pines de direcci&oacute;n A0-A2, se pueden a&ntilde;adir hasta 8
chips al bus IIC (J4 del m&oacute;dulo Core). De esta manera el
tama&ntilde;o m&aacute;ximo de memoria disponible es 8\*32kb = 256kb.
Los tiempos de acceso: lee - sobre 100 uS, escribe - alrededor de 10
ms, escritura de p&aacute;gina (64 byte a la vez) - alrededor de 10 ms.
<div><img src="mbhp/mbhp_multi_bankstick.gif" height="257" width="550"></div>

Recuerda que puedes reemplazar el 24LC256 por un
24LC512. Aunque a&uacute;n no haya ninguna aplicaci&oacute;n que
soporte esta EEPROM de 64k, MIOS puede acceder al espacio completo de
direcci&oacute;n de 16-bit. Poniendo 8 \* 24LC512, hay disponibles hasta
512k.
<div><img src="mbhp/mbhp_bankstick_pcb.jpg" height="222" width="500"></div>

<s>Mike</s> ha creado un PCB para una placa de&nbsp;8 BankStick.

<!-- FOOTER -->
