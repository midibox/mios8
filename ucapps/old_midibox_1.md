<!-- HEADER 3 Low-Cost MIDI Knobbox (expired) -->

[--> Enough from the old stuff, go back to the MIDIbox page](midibox.html)

# Low-Cost MIDI-Knobbox

# \* \* \* E X P I R E D \* \* \*

### Created in June 1998, published in Elektor 2/2000

<div><img src="midibox/midibox_foto.jpg" width="575"></div>

<a name="Hardware"></a>
<dl>
   <dt><h2>  The Hardware </h2></dt>
   <dd>
<p class="DESC">The main part of the MIDIbox is the Microcontroller PIC 16F84 by 
<a href="https://www.microchip.com" target="_blank">Microchip</a>, which is clocked
with 10 MHz. It gives enough performance to handle the potentiometers and to
send MIDI data. The AD converter MAX 186 by <a href="http://www.maxim-ic.com" target="_blank">Maxim</a>
is used to measure the voltage from the potentiometers and convert it into
digital data streams. And thats nearly all of the Box. Yeah, its really simple. :)
   </p></dd>
</dl>

<a name="Software"></a>
<dl>
   <dt><h2>  The Software </h2></dt>
   <dd>
<p class="DESC">The software was developed very quickly, the test phase took much
longer. New concepts, new routines... but now the handling is very
effective. The final source code of MIDIbox 1 is <a href="midibox/midibox_source.asm">here</a>.
But look up for the <a href="old_midibox_plus.html">completly re-design</a>!
I appologize for the spagetti code, but compress a complex program into 1k
program memory must take compromises. If you are firm with PIC programming, you
can extend the source code by your needs.
   </p></dd>
</dl>

<a name="Layers"></a>
<dl>
   <dt><h2>  Available Layers </h2></dt>
   <dd>
<p class="DESC">Two layers are available for software synthesizers. This mean, you can change 16 parameters with your MIDIbox. The Layer 1 and 2 Map:</p>
<table align="CENTER" border cellspacing="2" cellpadding="3" width="525">
<tr>
<th><p class="INFO">Layer</p></th>
<th><p class="INFO">Pot1</p></th>
<th><p class="INFO">Pot2</p></th>
<th><p class="INFO">Pot3</p></th>
<th><p class="INFO">Pot4</p></th>
<th><p class="INFO">Pot5</p></th>
<th><p class="INFO">Pot6</p></th>
<th><p class="INFO">Pot7</p></th>
<th><p class="INFO">Pot8</p></th>
</tr>
<tr>
<td><p class="DESC">1</p></td>
<td><p class="SMALLDESC">$10 XX</p></td>
<td><p class="SMALLDESC">$11 XX</p></td>
<td><p class="SMALLDESC">$12 XX</p></td>
<td><p class="SMALLDESC">$13 XX</p></td>
<td><p class="SMALLDESC">$14 XX</p></td>
<td><p class="SMALLDESC">$15 XX</p></td>
<td><p class="SMALLDESC">$16 XX</p></td>
<td><p class="SMALLDESC">$17 XX</p></td>
</tr>
<tr>
<td><p class="DESC">2</p></td>
<td><p class="SMALLDESC">$18 XX</p></td>
<td><p class="SMALLDESC">$19 XX</p></td>
<td><p class="SMALLDESC">$1a XX</p></td>
<td><p class="SMALLDESC">$1b XX</p></td>
<td><p class="SMALLDESC">$1c XX</p></td>
<td><p class="SMALLDESC">$1d XX</p></td>
<td><p class="SMALLDESC">$1e XX</p></td>
<td><p class="SMALLDESC">$1f XX</p></td>
</tr>
</table>
<p class="DESC">Also the MIDIbox supports controlling soundcards with EMU chip like AWE and Soundblaster Live! You can play with your EMU soundcard over a MIDI monitor with MIDI thru function or with a sequencer. The Map for the EMU Chip is:</p>
<table align="CENTER" border cellspacing="2" cellpadding="3" width="525">
<tr>
<th><p class="INFO">Layer</p></th>
<th><p class="INFO">Pot1</p></th>
<th><p class="INFO">Pot2</p></th>
<th><p class="INFO">Pot3</p></th>
<th><p class="INFO">Pot4</p></th>
<th><p class="INFO">Pot5</p></th>
<th><p class="INFO">Pot6</p></th>
<th><p class="INFO">Pot7</p></th>
<th><p class="INFO">Pot8</p></th>
</tr>
<tr>
<td><p class="DESC">3</p></td>
<td><p class="SMALLDESC">Volume</p></td>
<td><p class="SMALLDESC">Panorama</p></td>
<td><p class="SMALLDESC">Expression</p></td>
<td><p class="SMALLDESC">Modulation</p></td>
<td><p class="SMALLDESC">LP CutOff</p></td>
<td><p class="SMALLDESC">LP Reson.</p></td>
<td><p class="SMALLDESC">Chorus</p></td>
<td><p class="SMALLDESC">Reverb</p></td>
</tr>
<tr>
<td><p class="DESC">4</p></td>
<td><p class="SMALLDESC">LFO1 Delay</p></td>
<td><p class="SMALLDESC">LFO1 Freq.</p></td>
<td><p class="SMALLDESC">LFO1->Pitch</p></td>
<td><p class="SMALLDESC">LFO1->Vol.</p></td>
<td><p class="SMALLDESC">LFO1->CutOff</p></td>
<td><p class="SMALLDESC">LFO2 Delay</p></td>
<td><p class="SMALLDESC">LFO2 Freq.</p></td>
<td><p class="SMALLDESC">LFO2->Pitch</p></td>
</tr>
<tr>
<td><p class="DESC">5</p></td>
<td><p class="SMALLDESC">Env1 Delay</p></td>
<td><p class="SMALLDESC">Env1 Attack</p></td>
<td><p class="SMALLDESC">Env1 Hold</p></td>
<td><p class="SMALLDESC">Env1 Decay</p></td>
<td><p class="SMALLDESC">Env1 Sustain</p></td>
<td><p class="SMALLDESC">Env1 Release</p></td>
<td><p class="SMALLDESC">Env1->Pitch</p></td>
<td><p class="SMALLDESC">Env1->CutOff</p></td>
</tr>
<tr>
<td><p class="DESC">6</p></td>
<td><p class="SMALLDESC">Env2 Delay</p></td>
<td><p class="SMALLDESC">Env2 Attack</p></td>
<td><p class="SMALLDESC">Env2 Hold</p></td>
<td><p class="SMALLDESC">Env2 Decay</p></td>
<td><p class="SMALLDESC">Env2 Sustain</p></td>
<td><p class="SMALLDESC">Env2 Release</p></td>
<td><p class="SMALLDESC">- </p></td>
<td><p class="SMALLDESC">-</p></td>
</tr>
</table>
   </dd>
</dl>

<a name="How to build it"></a>
<dl>
   <dt><h2>  Nachbauen </h2></dt>
   <dd>
<p class="DESC">Its easy to build the Box, you can do it yourself without
much effort, if you know the right end of the soldering iron. To put
the software into the PIC, you need the PICplus programmer kit or one
of the minimal programmer, which are available in the internet. I would
comment the <a href="https://web.archive.org/web/20161115060703/http://www.rotgradpsi.de/mc/" target="_blank">minimal programmer (old copy from archive.org)</a>
by Martin Clausen which is easy to build and can also burn the
16F87x for MIDIbox Plus!<br>
Anyway, if you see no chance to program the PIC, I can do it for you. You only
have to send a PIC to me. I will get no money for this, but don't forget 
to send me also some stamps for shipping.
   </p></dd>
</dl>

<a name="Results"></a>
<dl>
   <dt><h2>  Ergebnisse </h2></dt>
   <dd>
<i>FUN FUN FUN !!!</i>
<p class="DESC">With the MIDIbox I realize, that keyboard and mouse is
only a handicap when making music. Now I create my own sounds without
stole it from soundfont archives. Yeah, its really cool. :)
Here are some examples which were recorded at the first week after
the MIDIbox was running:</p>
   <dl>
      <dt> <img src="images/bullet.gif" alt=""> <a href="http://www.ucapps.de/mp3/midibox/bsp1.mp3">bsp1.mp3</a> <span class="fs-smaller"> <i>(140k)</i> LFO experiments </span></dt>
      <dt> <img src="images/bullet.gif" alt=""> <a href="http://www.ucapps.de/mp3/midibox/bsp2.mp3">bsp2.mp3</a> <span class="fs-smaller"> <i>(154k)</i> Drum Jam </span></dt>
      <dt> <img src="images/bullet.gif" alt=""> <a href="http://www.ucapps.de/mp3/midibox/bsp3.mp3">bsp3.mp3</a> <span class="fs-smaller"> <i>(119k)</i> Techno-Sequence (melody taken from radio... ;) </span></dt>
   </dl>
   </dd>
</dl>

<!-- FOOTER -->
