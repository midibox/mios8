<!-- HEADER 3 MBHP OPL3 Module -->

# MIDIbox Hardware Platform, OPL3 Module

<div><img src="mbhp/mbhp_opl3.jpg" width="600" height="449"></div>

This page describes the technical details of the MBHP_OPL3 module, which is used in the [MIDIbox FM](midibox_fm.html) project.

FM synthesis became very popular in the 80s after Yamaha released the GS1, and two years later the DX7, which was some kind of revolution these days since most synthesizers were normaly based on analogue parts and limited to the possibilities of additive/subtractive synthesis. FM synthesis is very hard to realize with analog componets, because it requires a stable relation between the modulator(s) and carrier oscillators for audible (or lets say musical) results. Yamaha developed (and patented) a digital solution which was the basis for various chipsets. Fortunately Yamaha did not only build these chips exclusively into their own synthesizers, they also started a product line of OEM chips dedicated for video games and home computers - for example YM2149 (used in the Atari ST, MSX, Intellivision and ZX Spectrum), YM3812 (used in AdLib and early Sound Blaster sound cards) and finally the YMF262 (used in Sound Blaster Pro 2.0 and later cards until the OPL3 was ousted by wavetable synth chips in the late 90s) - computer ventors preferred these FM chips since they were cheap and covered a wide range of instruments.

More in-depth informations about FM and the OPL3 can be found here:
- <a href="http://www.angelfire.com/music/creon/bgfm.htm" target="_blank">A Beginner's Guide to FM Synthesis</a>
- <a href="https://www.soundonsound.com/sos/may00/articles/synth.htm" target="_blank">Sound-On-Sound article about FM synthesis</a>
- <a href="http://news.harmony-central.com/Newp/1998/PLG100DX.html" target="_blank">A nice abstract about the history of Yamaha FM synthesis</a>
- <a href="http://www.vorc.org/text/column/hally/ymxxxx.html" target="_blank">Vortexions page on sound chips</a>
- <a href="https://www.fit.vutbr.cz/~arnost/opl/opl3.html" target="_blank">Programmer's Guide to Yamaha YMF 262/OPL3 FM Music Synthesizer</a>
- <a href="https://www.fit.vutbr.cz/~arnost/opl/lost+found/ymf262.pdf" target="_blank">YMF262 datasheet</a>
- <a href="http://www.jaero.sk/elektro/yac512-m.pdf" target="_blank">YAC512 datasheet</a>

<dl>
  <dt><h2>  Technical Details </h2></dt>
  <dd>
    <p class="DESC">The YMF262 sound chip was mostly sold in a 24-pin SOP package which is (unfortunately) hard to handle for soldering novices. It provides an 8bit parallel interface to the registers, requires a stable clock source of 14.318 MHz and one or two separate DACs (YAC512). The parallel interface is directly connected to the "LCD" port of the <a href="mbhp_core.html">MBHP_CORE</a> module, most pins are shared with the LCD in order to reduce the IO pin count. The DAC outputs are directly connected to the YAC512. Sound cards are mostly stuffed with only one YMF/YAC pair (I've never seen a card with two YAC512) which results to 2 audio channels. With an additional YAC512 four separate channels are available, which is especially useful if the outputs should be routed through different external effects.</p>
    <p class="DESC">Each YAC512 requires an quad-OP amp for reference voltages and the sample&amp;hold stage. The outputs of the S&amp;H stages are buffered again by a third OP amp, which acts as a low-pass filter, before the signal goes to the audio jacks.</p>
    <p class="DESC">Note that the OP amps are powered from a balanced voltage source (+/- 12V). I specified this large voltage range since it allows to take the same PSU like for the <a href="mbhp_aout.html">MBHP_AOUT</a> module. The TL074s can be alternatively powered from +/-5V to +/-18V.
  </p></dd>
</dl>

<dl>
  <dt><h2>  Availability </h2></dt>
  <dd>
    <p class="DESC">It isn't so easy to find a distributor who still has the YMF262/YAC512 in stock and sells them in low-quantities (-> try <a href="http://www.ic-distributors.com/HTML_ICD_Y.shtml" target="_blank">this site</a>). However, the MIDIbox community has already organized a bulk order (<a href="https://www.midibox.org/forum/index.php?topic=3696.0">see this Forum posting</a>), and future orders are feasible if enough people are interested.</p>
    <p class="DESC">Another way to get the treasured chips is to canibalize them from old soundcards. Thats how I got the chips for the prototype - I purchased some old soundcards from <a href="https://www.ebay.com" target="_blank">Ebay</a> for ca. 1 EUR each (people don't know what they miss ;-)) and desoldered the SMD chips like described below. Unfortunately the sellers normaly don't specifiy if an OPL3 chipset is on board or not, but sometimes this information is available somewhere in the web. Here a list of some cards which are known as applicable:<br>
    </p><ul class="CL">
      <li>Creative Soundblaster Pro II (or Soundblaster Pro 2)</li>
      <li>Creative Soundblaster 16 (not the VALUE version!)</li>
      <li>Creative Soundblaster Pro SCSI</li>
      <li>Creative Soundblaster 16 SCSI (CT1770)</li>
      <li>Creative Vibra 16 (CT2260)</li>
      <li>Creative Vibra 16 (CT2800)</li>
      <li>Creative Vibra 16 (CT2810)</li>
      <li>Creative Vibra 16 PnP (CT2890)</li>
      <li>Creative SB16 MCD (CT1750)</li>
      <li>Media Vision Pro AudioSpectrum 16</li>
      <li>Media Vision Jazz 16</li>
      <li>Media Vision PAS16 LMSI 1992 (IXW-PAS16P)</li>
      <li>Media Vision PROAUDIO 3D</li>
      <li>Turtle Beach Tropez Rev 2.0</li>
      <li>Turtle Beach Monte Carlo (P/N 500.2)</li>
      <li>ESS AudioDrive</li>
      <li>Aztech Sound Galaxy</li>
      <li>Aztech Sound Galaxy Washington 16</li>
      <li>Aztech Sound Galaxy Nova 16</li>
      <li>Aztech AZT2316-S</li>
      <li>Mozart ISA</li>
      <li>Mediamagic ISP-16</li>
      <li>TeleVideo teleWave Q32=/SRS (Rev.C)</li>
      <li>Televideo Telesound Pro16</li>
      <li>Adlib Gold 1000</li>
      <li>Windows SOUNDSYSTEM (rev B.)</li>
      <li>OPTi 930 Soundsystem (S0930S0010)</li>
    </ul>
    <p class="DESC">Soundcards which are known that they are not stuffed with an OPL3 chipset:<br>
    </p><ul class="CL">
      <li>Creative Soundblaster 1.0, 1.5, 2.0, Pro</li>
      <li>Creative Soundblaster 16 VALUE (PNP)</li>
      <li>all new soundcards which are produced today</li>
      <li>all PCI soundcards (search for ISA cards)</li>
    </ul>
    <p class="INFO">Please let me know if you've found an applicable soundcard which is not in the list!</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Download </h2></dt>
  <dd>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="4" class="TABCOLOR1">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Module</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Schematic</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Layout Data</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Quick-view</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_OPL3_V1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_opl3.pdf">mbhp_opl3.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_opl3_v1b.brd">mbhp_opl3_v1b.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_opl3_v1b.png">mbhp_opl3_v1b.png</a></td>
    </tr>
  </table></dd>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="4" class="TABCOLOR1"><span class="fs-medium">Additional informations</span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>File</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Size</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_opl3_orderlist.txt">mbhp_opl3_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_opl3_interconnections.pdf">mbhp_opl3_interconnections.pdf</a></td>
      <td class="TABCOLOR2">7k</td>
      <td class="TABCOLOR2">Interconnection diagram for CORE/OPL3 module</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://www.midibox.org/dokuwiki/doku.php?id=bipolar_12v_psu">bipolar_12v_psu</a></td>
      <td class="TABCOLOR2">Wiki</td>
      <td class="TABCOLOR2">Wiki article about bipolar PSUs (required to get a +/- 12V voltage)</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Desoldering Guide </h2></dt>
  <dd>
  <dd><table cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="mbhp/mbhp_opl3_desolder1.jpg" width="280" height="210" border="0" alt="Desoldering the YMF262 and YAC512 from and old soundblaster (or compatible) card is one of the most critical things in this..."></td>
      <td class="TABCOLOR2">Desoldering the YMF262 and YAC512 from and old soundblaster (or compatible) card is one of the most critical things in this project which requires some practice. The easiest way I found out is the use of an isolated copper cable (can be taken from a old coil or transformer), which has to be threaded beneath the small SMD pins.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_opl3_desolder2.jpg" width="280" height="210" border="0" alt="Add some solder-tin to the pins and remove it again with a solder sucker."></td>
      <td class="TABCOLOR2">Add some solder-tin to the pins and remove it again with a solder sucker. This will not only remove the new solder, but also the small portion of tin which was there before. Now you can pull on the copper wire while the tip of your soldering iron still heats up the pins a little to lift up the pins from the PCB without any damage!</td>
      <td class="TABCOLOR2"></td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_opl3_desolder3.jpg" width="280" height="210" border="0" alt="You have to do the same on the YAC512."></td>
      <td class="TABCOLOR2">You have to do the same on the YAC512.<br>It makes sense to train this method on some of the other SMD chips before. Very important: don't heat up the chips too much!!!</td>
      <td class="TABCOLOR2"></td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd><table cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="mbhp/mbhp_opl3_1.jpg" width="280" height="210" border="0" alt="At the beginning the SMD chips should be mounted at the bottom of the PCB."></td>
      <td class="TABCOLOR2">At the beginning the SMD chips should be mounted at the bottom of the PCB. Just solder some tin to the pads, make sure that no tin clumps are between the tracks (!), attach the chip and head up each single pin a little.<br><b>Note:</b> a soldering iron with a small tip is absolutely required!</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_opl3_2.jpg" width="280" height="210" border="0" alt="The second YAC512 is an optional chip for two additional audio channels."></td>
      <td class="TABCOLOR2">The second YAC512 is an optional chip for two additional audio channels. On a common soundblaster soundcard you will only find one YAC512, this means that you have to purchase two cards. If you have only one, just left the appr. pads of the second YAC512 open.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_opl3_3.jpg" width="280" height="210" border="0" alt="Now add the 8 bridges at the top of the PCB."></td>
      <td class="TABCOLOR2">Now add the 8 bridges at the top of the PCB.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_opl3_4.jpg" width="280" height="210" border="0" alt="Mount each part, but left out the TL074 from the sockets to test the voltages."></td>
      <td class="TABCOLOR2">Mount each part, but left out the TL074 from the sockets to test the voltages. Attach the +5V connection from J2 of the core module first and check if the green LED is lit. If it isn't, you've probably a short on the PCB! Remove the power-supply <b>immediately</b> and visually check for the error.<br>Thereafter connect the +12V/-12V power supply. If the LED gets brighter, remove it <b>immediately</b> and search for soldering errors. Measure the voltages at pin 4 and 11 of the TL074 (see schematic).</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_opl3_5.jpg" width="280" height="218" border="0" alt="Finally switch off the power-supplies, put the TL074s into the sockets, and add the additional connections like described in..."></td>
      <td class="TABCOLOR2">Finally switch off the power-supplies, put the TL074s into the sockets, and add the additional connections like described in <a href="mbhp/mbhp_opl3_interconnections.pdf">mbhp_opl3_interconnections.pdf</a><br>
In the <a href="mios_download.html">MIOS Download</a> section you can find a testprogram, which allows you to check the interconnections (follow the instructions in the the main.asm file). There is also a testtone application, which sends a 1kHz tone over all 4 channels.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<!-- FOOTER -->
