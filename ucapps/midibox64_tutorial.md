<!-- HEADER 3 MIDIbox64 V2.x Tutorial -->

# MIDIbox64 V2.x Tutorial

MIDIbox64 is built, the power supply is switched on, the MIDI cable is connected - and now? This lesson shows you, how to operate with the Box.

For a first test you should get a MIDI monitor with MIDI Thru function for the PC to look for the incoming MIDI signals. Most MIDI monitors provide the possibility to forward MIDI data to another MIDI device like your soundcard or software synthesizer. I recommend the <a href="https://www.midiox.com" target="_blank">MIDI-OX</a> tool from Jamie O'Connell and Jerry Jorgenrud which is really great!

<img src="midibox/midibox64_intro_pic.jpg" alt="MIDIbox64" width="723" height="521">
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
<td> <p class="INFO">(5, 8)</p> </td>
<td>
<p class="DESC"><b>SFB and MIDI Trigger Buttons:</b>
to trigger MIDI events like Note On/Off, Controller, Program Change and to exec special functions which are described <a href="midibox/midibox64_sfb_table.txt">here</a>... free assignable via MIDI Learn, on-screen editor or SysEx Dump<br>
<i>In Bank Select and Copy Menu:</i> used to select one of 16 banks quickly (requires BankStick)<br>
<b>Note that MIOS allows to connect up to 128 buttons, but the MIDIbox64 application only handles with 64 buttons maximum to keep the SysEx dump compatible with the old PIC16F implementation.</b>
</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(7)</p> </td>
<td>
<p class="DESC"><b>LEDs:</b>
Used to indicate if a button is pressed or not. Especially usefull when a button is configured for toggle mode. Can also be assigned to other functions (-> DOUT mapping)<br><i>In Bank Select and Copy Menu</i>: the first 16 LEDs are used to indicate the current selected bank<br>
<i>Special Feature:</i> can also be switched on/off via MIDI<br>
<b>Note that MIOS allows to connect up to 128 LEDs, but the MIDIbox64 application only handles with 64 LEDs maximum to keep the SysEx dump compatible with the old PIC16F implementation.</b></p>
</td>
</tr>
<tr>
<td> <p class="INFO">(6)</p> </td>
<td>
<p class="DESC"><b>Pots:</b>
Knobs, Faders, Pots... take your favourite name for these things. ;-)</p>
</td>
</tr>
<tr>
<td> <p class="INFO">(9)</p> </td>
<td>
<p class="DESC"><b>LC Display:</b>
for the visualization of pot values and for the configuration. Any display which is supported by MIOS can be used, some examples are listed at the <a href="mbhp_lcd.html">MBHP_LCD</a> page, but also a self-written driver can be used. The screen layout can be customized in cs_m_display.inc</p>
</td>
</tr>                                                             
</table>

After switching on the box the MIDI monitor should show the controller messages like this: *bC 1P XX* (C=channel, P=pot 0-7, XX=value). If not: check the circuit, the cable, your Wintendo installation. If this doesnt help, curse Wintendo and your soundcard!\
**A Debug HowTo can be found [here](howto_debug_midi.html).**

## Menu Handling

The menu handling is quite simple. The menu page is selected by the Menu-Left/Right Button, and with the Menu-Exec Button the submenu can be invoked and leaved. Below an introduction of the different submenus:
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
<tr>
  <td><p><img src="midibox64_tutor/cs04.gif" width="194" height="38" alt="Displaymenu"></p><p class="INFO">Display Submenu</p></td>
  <td>
  <p class="DESC">In this submenu three different display pages are selectable by the Menu-Left/Right buttons:</p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox64_tutor/cs15.gif" width="194" height="38" alt="Display Page 1/1"></td>
     <td><p class="INFO">The first page shows the current bank (here: INT=Internal) and the pot mode (N=Normal, S=Snap, R=Relative, P=Parallax). It shows also the last sent MIDI event. The format (label and number) of a pot event can be customized for every single pot, button events are only displayed in standard format.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs16.gif" width="194" height="38" alt="Display Page 1/2"></td>
     <td><p class="INFO"></p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs17.gif" width="194" height="38" alt="Display Page 2"></td>
     <td><p class="INFO">The second page shows an overview of the pot and button row from where the last event has been sent.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs18.gif" width="194" height="38" alt="Display Page 3/1"></td>
     <td><p class="INFO">The third page is a mix between the first and the second page: pot and button events are only displayed in short hex format, the pot/button row status is displayed at the second line.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs19.gif" width="194" height="38" alt="Display Page 3/2"></td>
     <td><p class="INFO"></p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64_tutor/cs05.gif" width="194" height="38" alt="Bankmenu"></p><p class="INFO">Bank Submenu</p></td>
  <td>
  <p class="DESC">MIDIbox64 is the worldwide first MIDI controller with an exchangable, hot plug&amp;playable bank storage device: the <b>BankStick</b>. If you find commercial controllers with the same feature in some years, you know from where the idea comes from. <br>Every BankStick is capable of storing 16 different setups. Since a standard 32k IIC EEPROM is used, these sweet little things are really cheap (about 5 EUR). So just take one stick for Reaktor, one for Logic (or Cubase/Cakewalk/Sonar/Ableton of course), some for your Synthesizers, etc... :)<br>The simple circuit diagramm for the BankStick can be found <a href="mbhp_bankstick.html">here</a>.</p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox/midibox64_bankstick.jpg" width="161" height="69" alt="The BankStick"></td>
     <td><p class="INFO">An opened BankStick case. I'm using 9 pol SubD plugs, but you can also decide to use another type of plug with at least 4 pins.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs20.gif" width="194" height="38" alt="No Stick found"></td>
     <td><p class="INFO">An asterisk (*) is added to the bank number if no BankStick is available. The MIDIbox switches automatically to the internal bank.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs22.gif" width="194" height="38" alt="Stick found"></td>
     <td><p class="INFO">The asterisk (*) disappears immediately as soon as you plug the BankStick into the socket. Now you are able to select the bank with the Left/Right Menu buttons.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/mb_bankshort1.jpg" width="161" alt="Bank LED"></td>
     <td><p class="INFO">One of 16 LED lights up, depending on the selected bank.</p></td>
  </tr>
     <td><img src="midibox64_tutor/mb_bankshort2.jpg" width="161" alt="Manual Select"></td>
     <td><p class="INFO">You are also able to select a bank directly with the lower MIDI Trigger Buttons - only in this menu.</p></td>
  <tr>   
     <td><img src="midibox64_tutor/cs25.gif" width="194" height="38" alt="BankStick Format"></td>
     <td><p class="INFO">By pressing the snapshot button <i>for 2 seconds</i> the BankStick will be formated.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs26.gif" width="194" height="38" alt="BankStick Format"></td>
     <td><p class="INFO">The formatting procedure copies the internal bank into the external bank</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs24.gif" width="194" height="38" alt="Multiple BankSticks"></td>
     <td><p class="INFO">Note that with V2.x up to 8 BankSticks can be connected to the MIDIbox, so that up to 128 Banks are available.<br>A bank can also be selected via MIDI (-> Program Change command)</p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64_tutor/cs05_5.gif" width="194" height="38" alt="GlobalChnmenu"></p><p class="INFO">Global Channel Submenu</p></td>
  <td>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox64_tutor/cs61.gif" width="194" height="38" alt="Global Channel --"></td>
     <td><p class="INFO">When <b>--</b> is displayed, all events will be sent over the predefined channels which are stored in the Bank.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs62.gif" width="194" height="38" alt="Global Channel 3"></td>
     <td><p class="INFO">Use the Cursor Left/Right button to select a global MIDI channel which will be used for all pot and button events instead of the predefined channels.</p></td>
  </tr>
  </table>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64_tutor/cs06.gif" width="194" height="38" alt="MIDI Learn"></p><p class="INFO">MIDI Learn Submenu</p></td>
  <td>
  <p class="DESC">The MIDI Learn function allows to customize the pots and buttons for your own needs. How does it work: plug a MIDI cable from the MIDI IN port of the MIDIbox to the MIDI Out port of your keyboard or PC. Enter the MIDI Learn Mode. Now, the box waits for a message from MIDI IN:</p>
  <p><img src="midibox64_tutor/cs27.gif" width="194" height="38" alt="MIDI Learn 0"></p>
  <p class="DESC">Send a controller to the MIDIbox (just use your Synth or MIDI-OX for this). The MIDIbox regogninzes all MIDI events and displays the last received one:</p>
  <p><img src="midibox64_tutor/cs28.gif" width="194" height="38" alt="MIDI Learn 1"></p>
  <p class="DESC">If you want to assign the event to a pot, just turn it "total right" and to "total left". If a button should learn the event, just push the button.</p>
  <p class="DESC">"Learn Single" means, that the controller will be learned from one Pot or Button, only. But sometimes, it is usefull to assign all pots or buttons with the same controller but for different channels. MIDIbox offers a special function for this, just select it with the menu buttons:</p>
  <p><img src="midibox64_tutor/cs29.gif" width="194" height="38" alt="MIDI Learn 2"></p>
  <p class="DESC">It is also possible to increment the controller value automatically. This is favorable, if all pots or buttons should be quickly assigned to unique numbers:</p>
  <p><img src="midibox64_tutor/cs30.gif" width="194" height="38" alt="MIDI Learn 3"></p>
  <p class="DESC">A special feature is implemented for the buttons: the behaviour of every button can be specified with the Snapshot Button before a event will be assigned to it:</p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox64_tutor/cs31.gif" width="194" height="38" alt="MIDI Learn 4"></td>
     <td><p class="INFO">Send learned value when button pressed, send zero when button released.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs32.gif" width="194" height="38" alt="MIDI Learn 5"></td>
     <td><p class="INFO">Send learned value only when button pressed, don't send a zero value when button released.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs33.gif" width="194" height="38" alt="MIDI Learn 6"></td>
     <td><p class="INFO">Send learned value with the first keypress, send zero value with the second keypress.</p></td>
  </tr>
  </table>
  <p class="DESC">Beside of controller events, Note On/Off, Program Change, PitchBender, ... can be learned:</p>
  <p>
    <img src="midibox64_tutor/cs34.gif" width="194" height="38" alt="MIDI Learn 7">
    <img src="midibox64_tutor/cs35.gif" width="194" height="38" alt="MIDI Learn 8">
    <img src="midibox64_tutor/cs36.gif" width="194" height="38" alt="MIDI Learn 9">
    <img src="midibox64_tutor/cs37.gif" width="194" height="38" alt="MIDI Learn 10">
    <img src="midibox64_tutor/cs39.gif" width="194" height="38" alt="MIDI Learn 11">
    <img src="midibox64_tutor/cs40.gif" width="194" height="38" alt="MIDI Learn 12">
  </p>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64_tutor/cs07.gif" width="194" height="38" alt="Morphing Fun"></p><p class="INFO">Morhphing Function</p></td>
  <td>
    <p class="INFO">The morphing function allows you to fade smoothly between two pot scenes - between the current position of the pots and the position which are saved in a bank - with a single pot.
  </p><table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox64_tutor/cs41.gif" width="194" height="38" alt="Morhping"></td>
     <td><p class="DESC">For using this function, you have to declare at least one of the pots as Morphing controller. Up to 5 pots can be assigned: one is used to morph all pots at once (Gl=global), the other four to morph every pot row separately (G1/G2/G3/G4=Group 1/2/3/4).</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs42.gif" width="194" height="38" alt="Morhping"></td>
     <td><p class="DESC">The pot number can be selected by using the left/right button, the cursor position with the snapshot button. In this example the first pot is used to fade all pot values.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs43.gif" width="194" height="38" alt="Morhping"></td>
     <td><p class="DESC">This example shows how to configure the MIDIbox64 to morph every pot row separately. The first pot of every row is used here</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs44.gif" width="194" height="38" alt="Morhping"></td>
     <td><p class="DESC">In this example pot #1 is used to morph the first and the second pot row, and pot #2 to morph the third and fourth pot row.</p></td>
  </tr>
     <td><img src="midibox64_tutor/mb_bankshort2.jpg" width="161" alt="Morph Bank Select"></td>
     <td><p class="INFO">By pressing one of the 16 bank select buttons you can morph between different setups which are saved in the BankStick. By holding the bank select button for 2 seconds, the current pot positions will overtaken to realize jumpless parameter moves.</p></td>
  </table>
  </td>
</tr><tr>
</tr><tr>
  <td><p><img src="midibox64_tutor/cs08.gif" width="194" height="38" alt="PotMode"></p><p class="INFO">Pot Behaviour</p></td>
  <td>
    <p class="INFO">(Ideas to this modes were originated by <a href="mailto:frankgl@cyberway.com.sg">Frank</a> and <a href="mailto:klive@smug.adelaide.edu.au">Kieran</a>. The Descriptions are partly quoted from the Access Virus Synthesizer Manual. Copyright 2001 by <a href="http://www.access-music.de" target="_blank">Access Music GmbH</a>. See the <a href="https://web.archive.org/web/20260206081045/http://forum.ucapps.de">MIDIbox Forum (old copy from archive.org)</a> for further details)</p>
  <table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midibox64_tutor/cs46.gif" width="194" height="38" alt="PotMode 0"></td>
     <td><p class="DESC"><b>Normal Mode:</b> the parameter jumps directly and absolutely to the value determined by the current position of the knob.</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs47.gif" width="194" height="38" alt="PotMode 1"></td>
     <td><p class="DESC"><b>Snap Mode (Soft-Overtake):</b> When you adjust a knob in Snap Mode, the original setting determines the value until the point where the movement of the knob passes beyond this position. In other words, the parameter does not jump to the value as in Normal Mode. However, keep in mind that your adjustments have no effect on the parameter until the knob "snaps" on at the position equivalent to the original parameter. In SNAP mode, an right arrow symbol appears instead of the parameter bar. It indicates in which direction the knob must be turned to exceed the current parameter value. Arrow Left implies the value is lower. The parameter bar appears when the value is "snapped".</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs48.gif" width="194" height="38" alt="PotMode 2"></td>
     <td><p class="DESC"><b>Relative Mode:</b> When you adjust a knob in Relative Mode, the parameter is affected immediately but not absolutely. In other words, the parameter change from the original value to the new value now reflects precisely the amount you adjusted the given knob. ie if the knob value is +30, and when you switch over, the value is now +50, the knob continues on as if it were at the parameter-set +50 position, so when you turn the knob (even though the knob physically is at +30) the next parameter value will be +51 (even though the knob is at +31). Obvoiusly, the downside is that in an unfavorable configuration - the worst case scenario being a maximum parameter value and a knob position at the minimum value - you do not have the full control range of the knob at your disposal. To counteract this situation, you have to turn the knob in the opposite direction to adjust the physical knob position so that it is equivalent to the actual parameter value (ie. turn the knob up to maximum, which will sync it with the maximum parameter value).</p></td>
  </tr>
  <tr>   
     <td><img src="midibox64_tutor/cs49.gif" width="194" height="38" alt="PotMode 3"></td>
     <td><p class="DESC"><b>Parallax Mode:</b> The name is cool, isn't it? ;-) A description regarding this mode can be found <a href="midibox/midibox_plus_parallax.gif">here</a></p></td>
  </tr>
  </table>
  </td>
</tr><tr>
</tr><tr>
  <td><p><img src="midibox64_tutor/cs09.gif" width="194" height="38" alt="Edit Bankname"></p><p class="INFO">Integrated bankname editor</p></td>
  <td>
    <p class="DESC">In this menu page the bankname of the current selected bank can be edited. Use the left/right button to change the character and use the snapshot button to move the cursor.<br>
    <img src="midibox64_tutor/cs50.gif" width="194" height="38" alt="Edit Bankname">
    </p>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64_tutor/cs10.gif" width="194" height="38" alt="Edit Events"></p><p class="INFO">Integrated MIDI event editor</p></td>
  <td>
    <p class="DESC">In this menu page the MIDI events assigned to the pots and buttons can be edited directly. Select the pot or button by moving (touching) it, use the left/right button to change the value and use the snapshot button to move the cursor.<br>
    <img src="midibox64_tutor/cs51.gif" width="194" height="38" alt="Edit Pot Event">
    <img src="midibox64_tutor/cs52.gif" width="194" height="38" alt="Edit Button Event">
    </p>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64_tutor/cs11.gif" width="194" height="38" alt="Edit Lable"></p><p class="INFO">Integrated pot label editor</p></td>
  <td>
    <p class="DESC">In this menu page the labels and number formats can be edited for every single pot. Select the pot by moving it, use the left/right button to change the characters/number format and use the snapshot button to move the cursor.<br>
    <img src="midibox64_tutor/cs53.gif" width="194" height="38" alt="Edit Label">
    </p>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64_tutor/cs12.gif" width="194" height="38" alt="Copy Bank"></p><p class="INFO">Copy submenu</p></td>
  <td>
    <p class="INFO">In this menu the current bank can be copied to another bank.</p>
    <table align="CENTER" cellspacing="2" cellpadding="3">
    <tr>   
      <td><img src="midibox64_tutor/cs54.gif" width="194" height="38" alt="Copy select"></td>
      <td><p class="DESC">The target bank can either be select with the left/right buttons...</p></td>
    </tr>
      <td><img src="midibox64_tutor/mb_bankshort2.jpg" width="161" alt="Copy Buttons"></td>
      <td><p class="INFO">...or with the bank select buttons.</p></td>
    <tr>   
      <td><img src="midibox64_tutor/cs55.gif" width="194" height="38" alt="Copy start"></td>
      <td><p class="DESC">Hold the snapshot button for 2 seconds to start the copy procedure.</p></td>
    </tr>
  </table>
  </td>
</tr><tr>
</tr><tr>
  <td><p><img src="midibox64_tutor/cs13.gif" width="194" height="38" alt="MIDIMenu"></p><p class="INFO">MIDI Config. submenu</p></td>
  <td>
    <table align="CENTER" cellspacing="2" cellpadding="3">
    <tr>   
      <td><img src="midibox64_tutor/cs56.gif" width="194" height="38" alt="Merger0"></td>
      <td><p class="DESC">The MIDI merger allows you to plug the MIDIbox and a keyboard to a computer w/o the need for a second MIDI In interface. Just plug the MIDI Out of your keyboard to the MIDI In of MIDIbox and the MIDI Out of the MIDIbox to the MIDI In of your computer.</p>
    </td></tr>
    <tr>   
      <td><img src="midibox64_tutor/cs57.gif" width="194" height="38" alt="Merger1"></td>
      <td><p class="DESC">If you connect the MIDI In of the MIDIbox with MIDI Out of your computer, you should disable the MIDI merger in order to avoid endless feedback loops.</p>
   </td></tr>
    <tr>   
      <td><img src="midibox64_tutor/cs59.gif" width="194" height="38" alt="Merger2"></td>
      <td><p class="DESC">If multiple MIDIboxes should be cascaded based on the <a href="midibox_link.html">MIDIbox Link</a> concept, all MIDIboxes have to be declared as MIDIbox Link Forwarding Point...</p>
   </td></tr>
    <tr>   
      <td><img src="midibox64_tutor/cs58.gif" width="194" height="38" alt="Merger3"></td>
      <td><p class="DESC">except for the last MIDIbox which has to be declared as MIDIbox Link Endpoint.</p>
   </td></tr>
   </table>
   <p class="DESC"><b>Note:</b> In this menu, you are also able to enable the MIDIbox-to-COM option with the snapshot button (4). Find more informations at the <a href="midibox_to_com.html">MIDIbox-to-COM Interface Page</a>!</p>
  </td>
</tr>
<tr>
  <td><p><img src="midibox64_tutor/cs14.gif" width="194" height="38" alt="SysEx"></p><p class="INFO">SysEx submenu</p></td>
  <td>
    <p class="DESC">In this submenu the device ID can be selected, and a SysEx dump can be triggered manually by using the Snapshot button.<br>
      <img src="midibox64_tutor/cs60.gif" width="194" height="38" alt="SysEx menu"><br>
      See also the <a href="howto_tools_mbsyx.html">SysEx HowTo</a> for further informations.
    </p>
  </td>
</tr>
</table>

## MIDIbox wiring

Find some examples below. MIDI In of a MIDIbox has only be connected if you would like to use the Snap/Relative/Parallax (or Motorfader) Mode, the MIDI Learn function or the configuration via SysEx. If the MIDI Thru function is enabled in your sequencer (default setting in Cubase!) switch off the integrated MIDI merger of the MIDIbox in order to avoid feedback loops!

<img src="midibox64_tutor/merging0.gif" alt="merging example 1" width="742" height="362">

<img src="midibox64_tutor/merging1.gif" alt="merging example 2" width="742" height="362">

<img src="midibox64_tutor/merging2.gif" alt="merging example 3" width="742" height="362">

<img src="midibox64_tutor/merging3.gif" alt="merging example 4" width="742" height="362">

## FAQ, Tips & Tricks

Please find the collected knowledge in the [MIDIbox Wiki](https://wiki.midibox.org) and at the <a href="https://forum.midibox.org" target="_blank">MIDIbox Forum</a>, and don't forget to take a look into Tor Arne's great <a href="https://web.archive.org/web/20250419165024/http://midibox64.mystifistisk.net/" target="_blank">Walkthrough (old copy from archive.org)</a>

<!-- FOOTER -->
