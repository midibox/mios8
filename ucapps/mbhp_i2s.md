<!-- HEADER 3 MBHP_I2S -->

# MIDIbox Hardware Platform, I2S Audio DACs

**This page is under construction!**

Some [MIOS32](mios.html) based synthesizers get use of I2S based Audio DACs to output stereo sounds at high sample rates.

We are still in progress to find the best DIY friendly solution.

E.g. a TDA1543 is very popular in the DIY community, since it's available in a 8 pin DIP package and can be easily canibalized from old CD players. But this chip isn't produced anymore. If you've luck you will find some at EBay, but they are mostly sold for too much money compared to the alternative solutions. The sound quality is bad compared to chips which are produced today.

I tried a PCM1725 as well and I'm happy with the audio quality. This chip has an integrated interpolation filter which works at 8x oversampling rate. Unfortunately it's only available as SMD!

Here are schematics for both chips - it has to be connected to J28 of the [MBHP_CORE_LPC17](mbhp_core_lpc17.html) module.
<dl>
   <dt><h2>  Download </h2></dt>
   <dd>
   <dd><p class="DESC">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</p>

<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data | Quick-view
<i>MBHP_I2S_TDA1543</i> | <a href="mbhp/mbhp_i2s_tda1543.pdf">mbhp_i2s_tda1543.pdf</a> | not available yet | -
<i>MBHP_I2S_PCM1725</i> | <a href="mbhp/mbhp_i2s_pcm1725.pdf">mbhp_i2s_pcm1725.pdf</a> | not available yet | -
<!-- /TABLE -->
</dd>
</dd></dl>

<dl>
   <dt><h2 id="parts">  Parts List </h2></dt>
   <dd>
<p class="DESC">Parts for the two circuits. There is no PCB layout available yet, so that a prototype board is required. The PCM1725 additionally needs a SO-14 to DIP adapter board. The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. If a distributor sells a part in a different size, the number of pieces is noted in front of the link.</p>
  <dd>
<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
# MBHP_I2S_PCM1725
IC1 | 1 | PCM1725U audio DAC, SO-14 package (SMD). Marked as "End of Life" at Mouser | - | [PCM1725U](https://www.mouser.com/c/?q=PCM1725U)
R1-R4 | 4 | Resistor 100k, 1/4W | [1/4W 100K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4w_5_100_kilo-ohms-1337) | [CFR-25JB-52-100K](https://www.mouser.com/c/?q=CFR-25JB-52-100K)
C1, C2, C5 | 3 | Electrolytic capacitor 10 uF, 35V or more, radial, 2 or 2.5 mm pitch, 5 mm diameter | [RAD 10/35](https://www.reichelt.com/de/en/shop/product/electrolytic_capacitor_5_x_11_mm_spacing_2_0_mm-23716) | [ECA-1HM100](https://www.mouser.com/c/?q=ECA-1HM100)
C3 | 1 | Electrolytic capacitor 1000 uF, 16V, radial, 5 mm pitch | [M-A 1000U 16](https://www.reichelt.com/de/en/shop/product/e-cap_radial_1000_f_16_v_rm_5_85_c_2000_h_20_-228234) | [UVR1C102MPD](https://www.mouser.com/c/?q=UVR1C102MPD)
C4 | 1 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
# MBHP_I2S_TDA1543
IC1 | 1 | TDA1543 audio DAC, DIP-8 package. Not produced anymore, take it from an old CD player | - | -
for IC1 | 1 | IC socket, 8 pins (DIP-8) | [GS 8](https://www.reichelt.com/de/en/ic-socket-8-pin-double-spring-contact-gs-8-p8230.html) | [1-2199298-2](https://www.mouser.com/c/?q=1-2199298-2)
R1, R3, R5 | 3 | Resistor 1k, 1/4W | [1/4W 1,0K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_1_0_kilo-ohms-1315) | [CFR-25JB-52-1K](https://www.mouser.com/c/?q=CFR-25JB-52-1K)
R2, R4 | 2 | Resistor 100k, 1/4W | [1/4W 100K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4w_5_100_kilo-ohms-1337) | [CFR-25JB-52-100K](https://www.mouser.com/c/?q=CFR-25JB-52-100K)
C1, C2 | 2 | Electrolytic capacitor 10 uF, 35V or more, radial, 2 or 2.5 mm pitch, 5 mm diameter | [RAD 10/35](https://www.reichelt.com/de/en/shop/product/electrolytic_capacitor_5_x_11_mm_spacing_2_0_mm-23716) | [ECA-1HM100](https://www.mouser.com/c/?q=ECA-1HM100)
C3 | 1 | Electrolytic capacitor 1000 uF, 16V, radial, 5 mm pitch | [M-A 1000U 16](https://www.reichelt.com/de/en/shop/product/e-cap_radial_1000_f_16_v_rm_5_85_c_2000_h_20_-228234) | [UVR1C102MPD](https://www.mouser.com/c/?q=UVR1C102MPD)
C4 | 1 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
# Connectors and cable for both versions
J28 | 1 | Box header 2x5, straight, 2.54 mm pitch (German: "Wannenstecker") for the connection to J28 of the core module | [WSL 10G](https://www.reichelt.com/de/en/shop/product/box_connector_10-pin_straight-22816) | [61201021621](https://www.mouser.com/c/?q=61201021621)
J2 | 1 | Pin header 1x36, straight, 2.54 mm pitch. Cut off 1 piece with 3 pins, the remaining pins are spares | [SL 1X36G 2,54](https://www.reichelt.com/de/en/shop/product/36-pin_header_straight_pitch_2_54-19504) | [68000-136HLF](https://www.mouser.com/c/?q=68000-136HLF)
Cable | 2 | IDC socket 2x5, 2.54 mm pitch (German: "Pfostenbuchse") | [PFL 10](https://www.reichelt.com/de/en/shop/product/10-pin_idc_socket_with_strain_relief-14571) | [61201023021](https://www.mouser.com/c/?q=61201023021)
Cable | 1 | Ribbon cable, 10 wires, 1.27 mm pitch, 3 m (Mouser sells it per foot) | [AWG 28-10G 3M](https://www.reichelt.com/de/en/shop/product/flat_ribbon_cable_awg_28_10-pin_grey_3-m_ring-47637) | 10 x [3365/10FT](https://www.mouser.com/en/ProductDetail/3M-Electronic-Solutions-Division/3365-10-CUT-LENGTH?qs=IOh0O5QtZ92VWnFEwLTckA%3D%3D)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<!-- FOOTER -->
