<!-- HEADER 3 MIDIbox64E V2.x Tutorial -->

# MIDIbox64E Tutorial V2.x

MIDIbox64E is built, the power supply is switched on, the MIDI cable is connected - and now? This lesson shows you, how to operate with the Box.

For a first test you should get a MIDI monitor with MIDI Thru function for the PC to look for the incoming MIDI signals. Most MIDI monitors provide the possibility to forward MIDI data to another MIDI device like your soundcard or software synthesizer. I recommend the <a href="https://www.midiox.com" target="_blank">MIDI-OX</a> tool from Jamie O'Connell and Jerry Jorgenrud which is really great!

<img src="midibox64e/midibox64e_intro_pic.jpg" alt="MIDIbox64E" width="720" height="423">
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
<tr>
<td> <p class="INFO">(1,2,3)</p> </td>
<td>
<p class="DESC"><b>Menu Exec/Right/Left:</b>
Navigation through the menus, can be optionally disabled so that the buttons are available as MIDI triggers if the menu functions are not required for your box.</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(4)</p> </td>
<td>
<p class="DESC"><b>Snapshot/Special Function Button:</b>
Press it shortly to recall the last settings, press it long to save the current pot and button settings.<br>The purpose of this button alternates in some submenus:<br>
<i>In Bank menu:</i> Format Bank<br>
<i>In MIDI Learn menu:</i> set button mode<br>
<i>In Morphing menu:</i> select morph group<br>
<i>In Edit menus:</i> set cursor<br>
<i>In Copy menu:</i> copy bank<br>
<i>In MIDI config menu:</i> switch between MIDI and MIDIbox-to-COM interface<br>
<i>In SysEx menu:</i> Send SysEx Dump</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(5, 7)</p> </td>
<td>
<p class="DESC"><b>SFB and MIDI Trigger Buttons:</b>
to trigger MIDI events like Note On/Off, Controller, Program Change and to exec special functions which are described <a href="midibox64e/midibox64e_sfb_table.txt">here</a>... free assignable via MIDI Learn, on-screen editor or SysEx Dump<br>
<i>In Bank Select and Copy Menu:</i> used to select one of 8 banks quickly (requires BankStick)<br>
<b>Note that MIOS allows to connect up to 128 buttons, but the MIDIbox64E application only handles with 64 buttons maximum to keep the SysEx dump compatible with the old PIC16F implementation.</b><br>
By default the four blue buttons are assigned to following <a href="midibox64e/midibox64e_sfb_table.txt">special functions</a>:<br>
<i>F1:</i> FF 08 41 - select group and bank<br>
<i>F2:</i> FF 08 40 - select one of 128 parameters<br>
<i>F3:</i> FF 08 11 - all encoders in fast mode<br>
<i>F4:</i> FF 08 21 - all encoders in slow mode<br>
<b>(7) not shown here: up to 64 buttons and 64 LEDs can be handled by the MIDIbox64E like known from the MIDIbox64</b>
</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(6)</p> </td>
<td>
<p class="DESC"><b>Encoders with LED rings:</b>
Up to <b>64 rotary encoders</b> can be connected, <b>64 optional LED rings</b> with up to 16 LEDs for each are also supported.
</p></td>
</tr>
<tr>
<td> <p class="INFO">(8)</p> </td>
<td>
<p class="DESC"><b>LC Display:</b>
for the visualization of pot values and for the configuration. Any display which is supported by MIOS can be used, some examples are listed at the <a href="mbhp_lcd.html">MBHP_LCD</a> page, but also a self-written driver can be used. The screen layout can be customized in cs_m_display.inc</p>
</td>
</tr>                                                             
<tr>
<td> <p class="INFO">(9)</p> </td>
<td>
<p class="DESC"><b>Bankstick:</b>
optional, exchangable memory extension</p>
</td>
</tr>                                                             
</table>

After switching on the box the MIDI monitor should show the controller messages like this: *bn 07 XX* (E=pot 0-16, XX=value). If not: check the circuit, the cable, your Wintendo installation. If this doesnt help, curse Wintendo and your soundcard!\
**A Debug HowTo can be found [here](howto_debug_midi.html).**

## Menu Handling

The menu handling is quite simple. The menu page is selected by the Menu-Left/Right Button, and with the Menu-Exec Button the submenu can be invoked and leaved. Below an introduction of the different submenus:
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
<tr>
  <td><p><img src="midibox64e_tutor/cs04.gif" width="194" height="38" alt="Displaymenu"></p><p class="INFO">Display Submenu</p></td>
  <td>
  <p class="DESC">In this submenu three different display pages are selectable by the Menu-Left/Right buttons:</p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox64e_tutor/cs15.gif" width="194" height="38" alt="Display Page 1/1"></td>
     <td><p class="INFO">The first page shows the current bank (here: INT=Internal) and the encoder group (with 16 encoders: group 1-8 = 128 virtual knobs). It shows also the last sent MIDI event. The format (label and number) of a encoder event can be customized for every single encoder, button events are only displayed in standard format.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs16.gif" width="194" height="38" alt="Display Page 1/2"></td>
     <td><p class="INFO"></p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs17.gif" width="194" height="38" alt="Display Page 2"></td>
     <td><p class="INFO">The second page shows an overview of the encoder and button row from where the last event has been sent.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs18.gif" width="194" height="38" alt="Display Page 3/1"></td>
     <td><p class="INFO">The third page is a mix between the first and the second page: encoder and button events are only displayed in short hex format, the encoder/button row status is displayed at the second line.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs19.gif" width="194" height="38" alt="Display Page 3/2"></td>
     <td><p class="INFO"></p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64e_tutor/cs05.gif" width="194" height="38" alt="Bankmenu"></p><p class="INFO">Bank Submenu</p></td>
  <td>
  <p class="DESC">The MIDIboxes are the worldwide first MIDI controllers with an exchangable, hot plug&amp;playable bank storage device: the <b>BankStick</b>. If you find commercial controllers with the same feature in some years, you know from where the idea comes from. <br>Every BankStick is capable of storing 8 different setups. Since a standard 32k IIC EEPROM is used, these sweet little things are really cheap (about 5 EUR). So just take one stick for Reaktor, one for Logic (or Cubase/Cakewalk/Sonar/Ableton of course), some for your Synthesizers, etc... :)<br>The simple circuit diagramm for the BankStick can be found <a href="mbhp_bankstick.html">here</a>.</p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox/midibox64_bankstick.jpg" width="161" height="69" alt="The BankStick"></td>
     <td><p class="INFO">An opened BankStick case. I'm using 9 pol SubD plugs, but you can also decide to use another type of plug with at least 4 pins.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs20.gif" width="194" height="38" alt="No Stick found"></td>
     <td><p class="INFO">An asterisk (*) is added to the bank number if no BankStick is available. The MIDIbox switches automatically to the internal bank.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs22.gif" width="194" height="38" alt="Stick found"></td>
     <td><p class="INFO">The asterisk (*) disappears immediately as soon as you plug the BankStick into the socket. Now you are able to select the bank with the Left/Right Menu buttons.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/mb_bankshort1.jpg" width="161" alt="Bank LED"></td>
     <td><p class="INFO">One of 16 LED lights up, depending on the selected bank.</p></td>
  </tr>
     <td><img src="midibox64e_tutor/mb_bankshort2.jpg" width="161" alt="Manual Select"></td>
     <td><p class="INFO">You are also able to select a bank directly with the lower MIDI Trigger Buttons - only in this menu.</p></td>
  <tr>   
     <td><img src="midibox64e_tutor/cs25.gif" width="194" height="38" alt="BankStick Format"></td>
     <td><p class="INFO">By pressing the snapshot button <i>for 2 seconds</i> the BankStick will be formated.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs26.gif" width="194" height="38" alt="BankStick Format"></td>
     <td><p class="INFO">The formatting procedure copies the internal bank into the external bank</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs24.gif" width="194" height="38" alt="Multiple BankSticks"></td>
     <td><p class="INFO">Note that with V2.x up to 8 BankSticks can be connected to the MIDIbox, so that up to 64 Banks are available.<br>A bank can also be selected via MIDI (-> Program Change command)</p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64e_tutor/cs05_5.gif" width="194" height="38" alt="GlobalChnmenu"></p><p class="INFO">Global Channel Submenu</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox64e_tutor/cs61.gif" width="194" height="38" alt="Global Channel --"></td>
     <td><p class="INFO">When <b>--</b> is displayed, all events will be sent over the predefined channels which are stored in the Bank.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs62.gif" width="194" height="38" alt="Global Channel 3"></td>
     <td><p class="INFO">Use the Cursor Left/Right button to select a global MIDI channel which will be used for all encoder and button events instead of the predefined channels.</p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64e_tutor/cs06.gif" width="194" height="38" alt="MIDI Learn"></p><p class="INFO">MIDI Learn Submenu</p></td>
  <td>
  <p class="DESC">The MIDI Learn function allows to customize the encoders and buttons for your own needs. How does it work: plug a MIDI cable from the MIDI IN port of the MIDIbox to the MIDI Out port of your keyboard or PC. Enter the MIDI Learn Mode. Now, the box waits for a message from MIDI IN:</p>
  <p><img src="midibox64e_tutor/cs27.gif" width="194" height="38" alt="MIDI Learn 0"></p>
  <p class="DESC">Send a controller to the MIDIbox (just use your Synth or MIDI-OX for this). The MIDIbox regogninzes all MIDI events and displays the last received one:</p>
  <p><img src="midibox64e_tutor/cs28.gif" width="194" height="38" alt="MIDI Learn 1"></p>
  <p class="DESC">If you want to assign the event to a encoder, just rotate it shortly. If a button should learn the event, just push the button.</p>
  <p class="DESC">"Learn Single" means, that the controller will be learned from one Encoder or Button, only. But sometimes, it is usefull to assign all encoders or buttons with the same controller but for different channels. MIDIbox offers a special function for this, just select it with the menu buttons:</p>
  <p><img src="midibox64e_tutor/cs29.gif" width="194" height="38" alt="MIDI Learn 2"></p>
  <p class="DESC">It is also possible to increment the controller value automatically. This is favorable, if all encoders or buttons should be quickly assigned to unique numbers:</p>
  <p><img src="midibox64e_tutor/cs30.gif" width="194" height="38" alt="MIDI Learn 3"></p>
  <p class="DESC">A special feature is implemented for the buttons: the behaviour of every button can be specified with the Snapshot Button before a event will be assigned to it:</p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox64e_tutor/cs31.gif" width="194" height="38" alt="MIDI Learn 4"></td>
     <td><p class="INFO">Send learned value when button pressed, send zero when button released.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs32.gif" width="194" height="38" alt="MIDI Learn 5"></td>
     <td><p class="INFO">Send learned value only when button pressed, don't send a zero value when button released.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs33.gif" width="194" height="38" alt="MIDI Learn 6"></td>
     <td><p class="INFO">Send learned value with the first keypress, send zero value with the second keypress.</p></td>
  </tr>
  </table>
  <p class="DESC">Beside of controller events, Note On/Off, Program Change, PitchBender, ... can be learned:</p>
  <p>
    <img src="midibox64e_tutor/cs34.gif" width="194" height="38" alt="MIDI Learn 7">
    <img src="midibox64e_tutor/cs35.gif" width="194" height="38" alt="MIDI Learn 8">
    <img src="midibox64e_tutor/cs36.gif" width="194" height="38" alt="MIDI Learn 9">
    <img src="midibox64e_tutor/cs37.gif" width="194" height="38" alt="MIDI Learn 10">
    <img src="midibox64e_tutor/cs39.gif" width="194" height="38" alt="MIDI Learn 11">
    <img src="midibox64e_tutor/cs40.gif" width="194" height="38" alt="MIDI Learn 12">
  </p>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64e_tutor/cs07.gif" width="194" height="38" alt="Morphing Fun"></p><p class="INFO">Morhphing Function</p></td>
  <td>
    <p class="INFO">The morphing function allows you to fade smoothly between two encoder scenes - between the current position of the encoders and the position which are saved in a bank - with a single encoder.
  </p><table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox64e_tutor/cs41.gif" width="194" height="38" alt="Morhping"></td>
     <td><p class="DESC">Once you enter this menu, the encoders will change their purpose. The 8 first encoders are used to fade between 8 groups, every group exists of 16 parameters (virtual knobs).</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs42.gif" width="194" height="38" alt="Morhping"></td>
     <td><p class="DESC">Just play with the encoders and check the MIDI output (note: MIDI-Ox comes with a nice MIDI status screen which gives you the best overview).</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs43.gif" width="194" height="38" alt="Morhping"></td>
     <td><p class="DESC">Use the 9th encoder to fade all 128 parameters at once</p></td>
  </tr>
     <td><img src="midibox64e_tutor/mb_bankshort2.jpg" width="161" alt="Morph Bank Select"></td>
     <td><p class="INFO">By pressing one of the 16 bank select buttons you can morph between different setups which are saved in the BankStick. By holding the bank select button for 2 seconds, the current pot positions will overtaken to realize jumpless parameter moves.</p></td>
  </table>
  </td>
</tr><tr>
</tr><tr>
  <td><p><img src="midibox64e_tutor/cs08.gif" width="194" height="38" alt="Encoder Mode"></p><p class="INFO">Encoder Mode</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox64e_tutor/cs46.gif" width="194" height="38" alt="EncMode"></td>
     <td><p class="DESC">First of all you have to turn the encoder which should be configured (here: entry #128: last encoder of group 8<br>
     The appr. setting appears: "absolute" values. Absolute means, that the encoder will send a MIDI command which contains a value between min and max (normaly 0 and 127). Most MIDI equipment only works with such events. Disadvantage: merely a 7bit value range is possible and a feedback connection is required for jumpless parameterchanges in case that a parameter is not only controlled by the MIDIbox64E, but also by the target device (e.g a synthesizer which changes his internal parameters on program changes).</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs47.gif" width="194" height="38" alt="EncMode"></td>
     <td><p class="DESC">Press the "Right" button to change the mode. Here "40 +/- speed" is selected. In all relative modes the MIDIbox64E doesn't know the absolute value anymore <b>(*)</b>, it only sends the commands which increment or decrement the value on the target device. All known variants are available: here 40 +/- speed, which can be handled by software synthesizers from <a href="http://www.nativeinstruments.com" target="_blank">Native Instruments</a>.<br><b>(*)</b> LED-Rings can still be updated by incoming MIDI events which contain the absolute value. See Reaktor configuration example below.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs48.gif" width="194" height="38" alt="EncMode"></td>
     <td><p class="DESC">00 +/- speed can be handled by <a href="https://www.steinberg.de" target="_blank">Steinberg</a> products.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs49.gif" width="194" height="38" alt="EncMode"></td>
     <td><p class="DESC">40 +/- 1 can be selected if the target device cannot handle with the speed value. That means: in this mode the encoder sends 3F for decrementing and 41 for incrementing, with a speed setting it could also send 3D or 43 if you turn the encoder very fast.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs50.gif" width="194" height="38" alt="EncMode"></td>
     <td><p class="DESC">Similar, but with 00 +/- 1. The encoder will send 7F for decrementing and 01 for incrementing.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs50_1.gif" width="194" height="38" alt="EncMode"></td>
     <td><p class="DESC">A special relative mode which sends increment/decrement events like described in the <a href="https://www.midi.org" target="_blank">MIDI specification</a>: Bn 60 xx for incrementing and Bn 61 xx for decrementing (n = channel number, xx = parameter number).</p></td>
  </tr>
  </table>
  </td>
</tr><tr>
</tr><tr>
  <td><p><img src="midibox64e_tutor/cs08_1.gif" width="194" height="38" alt="Encoder Speed"></p><p class="INFO">Encoder Speed</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox64e_tutor/cs50_2.gif" width="194" height="38" alt="EncModeN"></td>
     <td><p class="DESC">Turn the encoder to select an entry, thereafter change the speed with the cursor left/right buttons. In normal speed mode an encoder will send the values from 00 to 7F on a 360° revolution.
  </p></td></tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs50_3.gif" width="194" height="38" alt="EncModeS"></td>
     <td><p class="DESC">In slow mode an encoder will increment/decrement a value on every 8th step only.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs50_4.gif" width="194" height="38" alt="EncModeF"></td>
     <td><p class="DESC">In fast mode an encoder will increment/descrement with higher values, so that you can sweep from the minimum to the maximum value about 4 times faster.</p></td>
  </tr>
  </table>
  <p class="INFO"><b>Note:</b> the speed of all encoders can also be varied at once by assigning the special functions ""FF 08 00", "FF 08 10" and "FF 08 20" to buttons, see the <a href="midibox64e/midibox64e_sfb_table.txt">SFB table</a>.</p></td>
</tr><tr>
</tr><tr>
  <td><p><img src="midibox64e_tutor/cs08_2.gif" width="194" height="38" alt="LED Patterns"></p><p class="INFO">LED Patterns</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox64e_tutor/cs50_5.gif" width="194" height="38" alt="LED Pattern"></td>
     <td><p class="DESC">Turn the encoder to select 1 of 4 LED patterns for each entry separately. The pattern will be displayed on the LEDring, and it will be "sweeped" automatically from the minimum to the maximum position. Note: the patterns can be customized by using the mk_syx script or Serge's MIDIbox64E editor.
  </p></td></tr>
  </table>
  </td>
</tr><tr>
</tr><tr>
  <td><p><img src="midibox64e_tutor/cs09.gif" width="194" height="38" alt="Edit Bankname"></p><p class="INFO">Integrated bankname editor</p></td>
  <td>
    <p class="DESC">In this menu page the bankname of the current selected bank can be edited. Use the left/right button to change the character and use the snapshot button to move the cursor.<br>
    <img src="midibox64e_tutor/cs50.gif" width="194" height="38" alt="Edit Bankname">
    </p>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64e_tutor/cs10.gif" width="194" height="38" alt="Edit Events"></p><p class="INFO">Integrated MIDI event editor</p></td>
  <td>
    <p class="DESC">In this menu page the MIDI events assigned to the encoders and buttons can be edited directly. Select the encoder or button by moving (touching) it, use the left/right button to change the value and use the snapshot button to move the cursor.<br>
    <img src="midibox64e_tutor/cs51.gif" width="194" height="38" alt="Edit Encoder Event">
    <img src="midibox64e_tutor/cs52.gif" width="194" height="38" alt="Edit Button Event">
    </p>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64e_tutor/cs11.gif" width="194" height="38" alt="Edit Lable"></p><p class="INFO">Integrated encoder label editor</p></td>
  <td>
    <p class="DESC">In this menu page the labels and number formats can be edited for every single encoder. Select the encoder by moving it, use the left/right button to change the characters/number format and use the snapshot button to move the cursor.<br>
    <img src="midibox64e_tutor/cs53.gif" width="194" height="38" alt="Edit Label">
    </p>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64e_tutor/cs12.gif" width="194" height="38" alt="Copy Bank"></p><p class="INFO">Copy submenu</p></td>
  <td>
    <p class="INFO">In this menu the current bank can be copied to another bank.</p>
    <table align="CENTER" cellspacing="2" cellpadding="3">
    <tr>   
      <td><img src="midibox64e_tutor/cs54.gif" width="194" height="38" alt="Copy select"></td>
      <td><p class="DESC">The target bank can either be select with the left/right buttons...</p></td>
    </tr>
      <td><img src="midibox64e_tutor/mb_bankshort2.jpg" width="161" alt="Copy Buttons"></td>
      <td><p class="INFO">...or with the bank select buttons.</p></td>
    <tr>   
      <td><img src="midibox64e_tutor/cs55.gif" width="194" height="38" alt="Copy start"></td>
      <td><p class="DESC">Hold the snapshot button for 2 seconds to start the copy procedure.</p></td>
    </tr>
  </table>
  </td>
</tr><tr>
</tr><tr>
  <td><p><img src="midibox64e_tutor/cs13.gif" width="194" height="38" alt="MIDIMenu"></p><p class="INFO">MIDI Config. submenu</p></td>
  <td>
    <table align="CENTER" cellspacing="2" cellpadding="3">
    <tr>   
      <td><img src="midibox64e_tutor/cs56.gif" width="194" height="38" alt="Merger0"></td>
      <td><p class="DESC">The MIDI merger allows you to plug the MIDIbox and a keyboard to a computer w/o the need for a second MIDI In interface. Just plug the MIDI Out of your keyboard to the MIDI In of MIDIbox and the MIDI Out of the MIDIbox to the MIDI In of your computer.</p>
    </td></tr>
    <tr>   
      <td><img src="midibox64e_tutor/cs57.gif" width="194" height="38" alt="Merger1"></td>
      <td><p class="DESC">If you connect the MIDI In of the MIDIbox with MIDI Out of your computer, you should disable the MIDI merger in order to avoid endless feedback loops.</p>
   </td></tr>
    <tr>   
      <td><img src="midibox64e_tutor/cs59.gif" width="194" height="38" alt="Merger2"></td>
      <td><p class="DESC">If multiple MIDIboxes should be cascaded based on the <a href="midibox_link.html">MIDIbox Link</a> concept, all MIDIboxes have to be declared as MIDIbox Link Forwarding Point...</p>
   </td></tr>
    <tr>   
      <td><img src="midibox64e_tutor/cs58.gif" width="194" height="38" alt="Merger3"></td>
      <td><p class="DESC">except for the last MIDIbox which has to be declared as MIDIbox Link Endpoint.</p>
   </td></tr>
   </table>
   <p class="DESC"><b>Note:</b> In this menu, you are also able to enable the MIDIbox-to-COM option with the snapshot button (4). Find more informations at the <a href="midibox_to_com.html">MIDIbox-to-COM Interface Page</a>!</p>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64e_tutor/cs14.gif" width="194" height="38" alt="SysEx"></p><p class="INFO">SysEx submenu</p></td>
  <td>
    <p class="DESC">In this submenu the device ID can be selected, and a SysEx dump can be triggered manually by using the Snapshot button.<br>
      <img src="midibox64e_tutor/cs60.gif" width="194" height="38" alt="SysEx menu"><br>
      See also the <a href="howto_tools_mbsyx.html">SysEx HowTo</a> for further informations.
    </p>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64e_tutor/cs63.gif" width="194" height="38" alt="SelPar"></p><p class="INFO">Change Parameter</p></td>
  <td>
    <p class="INFO">When you press a button which is assigned to <a href="midibox64e/midibox64e_sfb_table.txt">SFB</a> "FF 08 40", you are able to change the mapping of the 128 parameters (which are predefined in the the 8 groups). This enables you to exceed the group borders and to change the parameters on-the-fly without changing the whole bank setup.<br>
Following example demonstrates, how to work with the parameter selection mode - the sample/midibox64e_sid.ini setup of the <a href="midibox/mk_syx.zip">mk_syx</a> archive is used here to control the <a href="midibox_sid.html">MIDIbox SID</a>:<br>
<img src="midibox64e_tutor/selparameter.jpg" width="320" height="228" alt="SelParPic"></p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox64e_tutor/cs64.gif" width="194" height="38" alt="SelPar1"></td>
     <td><p class="DESC">The "Select" button is pressed and the display shows: Map 1 (<i>Group 1</i>) . 1 (<i>Encoder 1</i>), -> (<i>is assigned to</i>), 1 (<i>Parameter #1</i>). Below the parameter name and value is displayed "Transpose V1 00"</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs65.gif" width="194" height="38" alt="SelPar2"></td>
     <td><p class="DESC">While the last encoder E16 is turned the new parameter will be selected - this encoder will control the "ENV1 Depth" of the MIDIbox SID.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs66.gif" width="194" height="38" alt="SelPar3"></td>
     <td><p class="DESC">Encoder E15 will control the "Filter Resonance"</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64e_tutor/cs67.gif" width="194" height="38" alt="SelPar4"></td>
     <td><p class="DESC">Encoder E14" the "Filter CutOff" frequency.<br>Release the Select Button - ready!</p></td>
  </tr>
  </table>
    <p class="INFO">Result: with this feature you can assemble your bank setup quickly for temporary use. There are a lot of thinkable usemodels:<br>
  </p><ul class="CL">
    <li>use only one group with the most important settings like Volume, Panorama, EQs, and use the last encoder as variable control element for all the other Fx parameters</li>
    <li>assign 16 parameters from different banks to the 16 encoders just to get access over it without bankswitching during your synthesizer session. This saves your from the tiresome SysEx configuration procedure.</li>
    <li>Built a MIDIbox64E with only 1 LCD, 8 buttons and 1 encoder to get access over up to 128 parameters - it works! :)</li>
   </ul>
   <p class="INFO">Remark: this feature requires a LCD!</p>
  </td>
</tr><tr>
</tr><tr>
  <td><p><img src="midibox64e_tutor/cs68.gif" width="194" height="38" alt="SelBP"></p><p class="INFO">Select Group/Bank</p></td>
  <td>
    <p class="INFO">Some <a href="midibox64e/midibox64e_sfb_table.txt">Special Function Buttons</a> are available to switch between different groups and banks. 
  </p><table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox64e_tutor/cs69.gif" width="194" height="38" alt="SelBP"></td>
     <td><p class="DESC">Once you press on such a button, the bank info screen will pop up which displays your selection</p></td>
  </tr>
  </table>
    <p class="INFO">Think about the best solution for your personal workflow before starting with building a MIDIbox64E, here some examples:<br>
  </p><ul class="CL">
    <li><b>the minimal solution:</b> use one "group increment" button only to switch between the 8 groups. It works, but the handling will be slowed down once you miss the group you tried to select (<a href="midibox64e/midibox64e_sfb_table.txt">SFB</a> "FF 01 13")</li>
    <li><b>the better solution:</b> use one "group increment" and one "group decrement" button (<a href="midibox64e/midibox64e_sfb_table.txt">SFB</a> "FF 01 12" and "FF 01 10")</li>
    <li><b>the preferred solution:</b> use 8 "group select" buttons to access the groups with a single touch (<a href="midibox64e/midibox64e_sfb_table.txt">SFB</a> "FF 01 00" to "FF 01 07")</li>
    <li><b>the superb solution:</b> use 8 "group select" and 8 "bank select" buttons to select also the banks with a single touch (<a href="midibox64e/midibox64e_sfb_table.txt">SFB</a> "FF 01 00" to "FF 01 07" and "FF 02 00" to "FF 02 07")</li>
    <li><b>the deluxe solution:</b> use 2 * 8 additional LEDs and map the appr. DOUT shift registers to the group and bank number.</li>
    <li><b>the extraordinary solution:</b> use <a href="midibox64e/midibox64e_sfb_table.txt">SFB</a> "FF 08 41" to select the group and the bank with the first two encoders so long as the button is pressed</li>
  </ul></td>
</tr><tr>
</tr></table>

## Configuration via SysEx Dump

See the [SysEx HowTo](howto_tools_mbsyx.html) for further informations. Note that some features like Min/Max values for the encoders, or patterns for the LEDs, ... can only be configured via SysEx.

## Configuration example for Reaktor (or any other software synthesizer by <a href="http://www.nativeinstruments.com" target="_blank">NI</a>)

MIDI In/Out should be connected to the MIDI Out/In of your computer. Now you have two possibilities to control Reaktor:
- Encoders in absolute mode: best choice if you control the virtual instruments not only with MIDIbox64E, but also with MIDIbox64 or any other MIDI controller which sends absolute values. The parameter "SubOsc" is assigned to Controller Bn 10 xx (10 hex = 16 dec), Remote is enabled, panel to remote is also enabled for the feedback, so that the absolute value will be updated when you move the fader with the mouse.\
  <img src="midibox64e_tutor/reaktor_abs.gif" width="394" height="532" alt="Reaktor Absolute Mode">
- Encoders in relative mode (40 +/- speed): best choice if you control the virtual instruments with MIDIbox64E only. Remote, Incremental and Panel to MIDI enabled, Remote to MIDI is also enabled to get back the absolute value of the changed parameter in order to update the LED ring.\
  <img src="midibox64e_tutor/reaktor_rel.gif" width="384" height="522" alt="Reaktor Relative Mode">

## FAQ, Tips & Tricks

Please find the collected knowledge in the [MIDIbox Wiki](https://wiki.midibox.org) and at the [MIDIbox Forum (old copy from archive.org)](https://web.archive.org/web/20260206081045/http://forum.ucapps.de)

<!-- FOOTER -->
