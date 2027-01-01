<!-- HEADER 3 MBHP BankStick -->

# MIDIbox Hardware Platform, BankStick

<div><img class="full" src="mbhp/mbhp_bankstick.jpg" width="442" height="188"></div>

The BankStick is supported by many MIDIbox projects as exchangeable, hot plug&playable storage device. It consists of a 32k or 64k I2C EEPROM (24LC256, resp. 24LC512).

These EEPROMs allow to configure an address at the three chip select pins #1, #2 and #3, so that up to 8 EEPROMs can be connected together, and accessed individually by the [MBHP_CORE](mbhp_core.html) module:
<div><img src="mbhp/mbhp_multi_bankstick.gif" width="550" height="257"></div>

([link to .pdf](mbhp/mbhp_multi_bankstick.pdf)).\
When multiple EEPROMs are put on the same "chain", pins 4-8 will be connected together (like you have in this picture)... but E0/E1/E2 must be different, they give that IC it's "ID". It's simplified a bit... you would connect up the 5V and ground pins also... this means you can join many pins of one IC together and then just connect each IC to a common wire.\
You can remove any of the ICs in this schematic.... ie. you can have just two, one with ID=0 and one with ID=7 (for MB-SID this is good, ID=7 is used for the "ensemble" storage, ID=0 to ID=6 is for patches).

MIOS applications allow to swap a BankStick during runtime on a similar way like known from USB memory sticks. For my own MIDIboxes I'm mostly using a Sub-D socket, since the EEPROM fits nice into the case. But you are free to use a different plug type and/or case for the EEPROM if you like.\
Circuit:
<div><img src="mbhp/mbhp_bankstick.gif" width="554" height="233"></div>

## Manufactures

IIC EEPROMs are mainly manufactured by Microchip, Atmel and ST. They are compatible, but unfortunately have a small, but annoying difference: the number of available chip select inputs!
- **Microchip EEPROMs:** named "24LC256" (32k) and "24LC512" (64k). They provide three chip select inputs, so that you are able to attach up to 8 devices on the IIC bus.
- **Atmel EEPROMs:** named "24C256", there is no 64k device! Only two chip select inputs (A0 and A1) are provided, which limits the maximum number to 4.
- **ST EEPROMs:** named "M24256" - don't buy them, they only have a single chip select input, so that only a single BankStick can be accessed on the IIC bus.

<h2 id="parts">Parts List</h2>

Parts for one BankStick. The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. See the last section for the choice between 24LC256 and 24LC512.

<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
EEPROM | 1 | 24LC512-I/P from Microchip, 64k, DIP-8 package | [24LC512-I/P](https://www.reichelt.com/de/en/serial-i2c-eeprom-512-kb-64-k-x-8-2-5--5-5-v-dip-8-24lc512-i-p-p96564.html) | [24LC512-I/P](https://www.mouser.com/ProductDetail/Microchip-Technology/24LC512-I-P?qs=JmwSjbzn2OL8zYUOM6epRw%3D%3D)
or | 1 | 24LC256-I/P from Microchip, 32k, DIP-8 package | [24LC256-I/P](https://www.reichelt.com/de/en/shop/product/eeprom_256_kb_32_k_x_8_i_c_400_khz_2_5_5_5_v_dip-8-96561) | [24LC256-I/P](https://www.mouser.com/en/ProductDetail/Microchip-Technology/24LC256-I-P?qs=wJ05WdDZ4qSE4f7vrKy23Q%3D%3D)
for the EEPROM | 1 | IC socket, 8 pins (DIP-8). Optional | [GS 8](https://www.reichelt.com/de/en/ic-socket-8-pin-double-spring-contact-gs-8-p8230.html) | [1-2199298-2](https://www.mouser.com/c/?q=1-2199298-2)
BankStick | 1 | Sub-D connector, 9 pins, female, solder cup. Optional, only required for the exchangeable version | [D-SUB BU 09](https://www.reichelt.com/de/en/shop/product/d-sub_socket_9-pin_solder_bucket-6948) | [L77SDE09S](https://www.mouser.com/c/?q=L77SDE09S)
MIDIbox | 1 | Sub-D connector, 9 pins, male, solder cup. Optional, only required for the exchangeable version | [D-SUB ST 09](https://www.reichelt.com/de/en/shop/product/d-sub_plug_9-pin_solder_bucket-6985) | [L717SDE09P](https://www.mouser.com/c/?q=L717SDE09P)
<!-- /TABLE -->

## MIOS Support

The BankStick concept has been integrated into [MIOS](mios.html). Several system functions are available for reading and writing (MIOS_BANKSTICK\_\*), so that you are able to use the EEPROM as external non-volatile memory for your own applications. By using the address pins A0-A2, up to 8 chips can be attached to the IIC bus (J4 of the core module). In this way the maximum available memory size is 8\*32k = 256k with 24LC256 devices, resp. 8\*64k = 512k with 24LC512 devices. The access times: reads - about 100 uS, writes - about 10 ms, page writes (64 byte at once) - about 10 ms.

## Should I buy a 24LC256 or 24LC512?

You can use 24LC512s with applications, which were made for 24LC256 based BankSticks. In such a case, only the lower half of the memory will be accessed. A small number of applications can handle a single 24LC512 like two 24LC256, but due to the programming and especially testing effort for all the variations, such an option is mostly not provided.

For newer applications like [MIDIbox SID V2](midibox_sid.html), [MIDIbox SEQ V3](midibox_seq.html) or [MIDIbox 808](midibox_808.html), the usage of 64k BankSticks is recommended to store the full number of patches/patterns per bank.

For example, the MIDIbox SID V2 patch size is 512 bytes, and since the "Program Change" MIDI event allows to send 128 different values, 128\*512 = 64k are required to store a bank of 128 patches. With a 24LC256, you could only store 64 patches per bank (the bank itself is selected with CC#0)

<!-- FOOTER -->
