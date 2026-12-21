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

<!-- FOOTER -->
