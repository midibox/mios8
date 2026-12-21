<!-- HEADER 3 MIOS8 C Interface -->

# MIOS8 C Interface

Programming [MIOS8](mios.html) applications in C became an alternative solution to assembler, since this highlevel language is easier to understand, less error-prone and better re-usable. Disadvantage of C on a PIC controller is worse performance and larger code size, which means that it won't be possible to program so complex applications like [MIDIbox SID](midibox_sid.html) or [MIDIbox SEQ](midibox_seq.html) completely in C, especially due to reduced flash and RAM of the PIC18F452 (which is mostly sufficient - but not high enough for so much features...).

PIC derivatives like PIC18F4620 and PIC18F4685 relax the memory limitations a bit, but for complex and resource hungry applications the usage of [MIOS32](mios32_c.html) and a [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) module is recommended.

However, regardless of this fact, MIOS8 and C is a good combination. Why? Because MIOS8 (the operating system) is programmed in assembly language and has been hand-optimized for speed. It handles a lot of performance critical tasks for which the user doesn't need to take care about. MIOS contains a lot of ready made functions that saves people from reinventing the wheel - it enables the interested programmer to implement a MIDI project successfully without the background knowledge about high performance IO handling and proper MIDI processing.

So, the user can just start at the application layer where code optimization mostly doesn't matter. And he can expect that many functions will be processed with the same speed, regardless if they have been programmed in C or assembler - ok, the result heavily depends on the application and the compiler which is used, but it's already possible to realize a lot of nice stuff without much effort, and then more users are starting with the C approach, then more coding examples can be shared in the community which should boost up the development cycle of new applications.

Currently I'm not able to estimate when it makes sense to program something in assembler or in C - this is some kind of knowledge which has to be built up in the next months - your feedback is welcome! Keep in mind that mixing C and assembler at application layer is still possible. My current suggestion: especially the user interface (button/LED handling, display output, MIDI IO) can be implemented in C without disadvantages, but routines which have to interact fast (like a peripheral driver, or algorithms which has processes a huge amount of data) should be programmed in separate assembler modules and called from C.

## Technical Realization

For MIOS8 itself it doesn't make a difference if a C or assembler routine is hooked to the USER\_\* callback routines, because this possibility has been taken into account from the beginning of the design phase. MIOS8 will always branch to the USER\_\* vectors on events, which are part of the application. And from there the application can branch to the C function if desired.

MIOS8 functions (MIOS\_\*) can mostly be called from a C program without performance loss, so long it has only one input and/our output parameter. Functions with more parameters require some extra code which copies the C parameters (which are pushed into the stack) to MIOS_PARAMETER\[123\].

If this sounds new to you, then please don't feel confused - you don't have to take care about this low-level handling!

Instead just use the so called "Wrapper" which contains all the code which is required to link C functions to MIOS8. This wrapper is part of the [MIOS8 base package](mios_download.html).

The wrapper code heavily depends on the compiler which is used. Currently only <a href="https://sdcc.sourceforge.net" target="_blank">SDCC</a> is supported, since this is the only compiler for the PIC18F architecture which is freely available. Also the compiler version is important, since the parameter passing method is not stable yet. Therefore please only use official releases (no snapshots) which have been tested with the wrapper. The current **working** release is 2.8.0\
Btw.: the appr. module is called "PIC16", which doesn't mean that it is intended for PIC16Fxxx processors, but for the PIC18F family with 16-bit code word size. The module is under development and therefore not well documented - but it already works fine and will be improved from time to time.

The MIOS8 base package also contains a skeleton for C applications, it's located under $MIOS_PATH/apps/templates/sdcc_skeleton/\
Once you are able to compile this application, you are ready to start programming your own.

Related Wiki links:
- <a href="https://www.midibox.org/dokuwiki/application_development" target="_blank">Introduction of the toolchain</a>
- <a href="https://www.midibox.org/dokuwiki/windows_toolchain_quickstart" target="_blank">Quickstart Guide for Windows users</a>

*Note for advanced users: there is a separate user and IRQ stack defined in the Makefile which can be increased (or decreased) if required for large programs. Please also have a look into the larger SDCC based applications like MIDIbox MM and Stribe which demonstrate how to handle with more complex MIOS8 interactions.*

## Software Architecture

A MIOS8 application sits on top of MIOS8, the operating system which has been written in assembler and hand-optimized for speed. MIOS8 handles all time critical jobs in its main loop and in interrupts, and calls the USER_* hooks of the application on events. The application calls MIOS_* functions through a jump table at a fixed address, so that it runs with every MIOS8 version w/o recompilation. The source paths refer to the <a href="https://github.com/midibox/mios8" target="_blank">mios8 repository</a>.

<div class="arch">
<svg viewBox="0 0 960 1080" width="960" height="1080" role="img" aria-labelledby="arch8-title arch8-desc" xmlns="http://www.w3.org/2000/svg">
<title id="arch8-title">MIOS8 software architecture</title>
<desc id="arch8-desc">Layers from top to bottom: application (apps/templates/asm_skeleton) with the USER_* hooks, fixed entry points (MIOS function vectors at 0x2C00, user vectors at 0x3000), MIOS8 kernel with main loop and interrupts, MIOS8 modules, flash memory map, and the PIC18F hardware of the MBHP_CORE module. The application calls MIOS_* functions, MIOS8 calls the USER_* hooks on events.</desc>
<rect x="0" y="0" width="872" height="240" rx="8" class="band"/>
<rect x="0" y="0" width="6" height="240" rx="3" fill="#9bb21e"/>
<text x="20" y="26" class="t">Application</text>
<a href="https://github.com/midibox/mios8/tree/master/apps/templates/asm_skeleton" target="_blank">
<text x="140" y="26" class="p">apps/templates/asm_skeleton/</text>
</a>
<text x="20" y="46" class="d">Your code: main.asm implements the USER_* hooks, app_defines.h holds the variables, mios_tables.inc the</text>
<text x="20" y="64" class="d">MIDI trigger and encoder tables. C applications start from sdcc_skeleton/, the mios_wrapper module links the hooks to C.</text>
<rect x="20" y="86" width="81" height="24" rx="4" class="chip s" stroke="#9bb21e"/>
<text x="60" y="102" class="c" text-anchor="middle">USER_Init</text>
<rect x="107" y="86" width="81" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="148" y="102" class="c" text-anchor="middle">USER_Tick</text>
<rect x="194" y="86" width="88" height="24" rx="4" class="chip" stroke="#9bb21e" stroke-dasharray="4 3"/>
<text x="238" y="102" class="c" text-anchor="middle">USER_Timer</text>
<rect x="288" y="86" width="139" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="358" y="102" class="c" text-anchor="middle">USER_DISPLAY_Init</text>
<rect x="433" y="86" width="139" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="502" y="102" class="c" text-anchor="middle">USER_DISPLAY_Tick</text>
<rect x="578" y="86" width="234" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="695" y="102" class="c" text-anchor="middle">USER_MPROC_NotifyReceivedEvent</text>
<rect x="20" y="116" width="212" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="126" y="132" class="c" text-anchor="middle">USER_MPROC_NotifyFoundEvent</text>
<rect x="238" y="116" width="190" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="333" y="132" class="c" text-anchor="middle">USER_MPROC_NotifyTimeout</text>
<rect x="434" y="116" width="226" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="547" y="132" class="c" text-anchor="middle">USER_MPROC_NotifyReceivedByte</text>
<rect x="666" y="116" width="146" height="24" rx="4" class="chip" stroke="#9bb21e" stroke-dasharray="4 3"/>
<text x="739" y="132" class="c" text-anchor="middle">USER_MIDI_NotifyRx</text>
<rect x="20" y="146" width="146" height="24" rx="4" class="chip" stroke="#9bb21e" stroke-dasharray="4 3"/>
<text x="93" y="162" class="c" text-anchor="middle">USER_MIDI_NotifyTx</text>
<rect x="172" y="146" width="168" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="256" y="162" class="c" text-anchor="middle">USER_DIN_NotifyToggle</text>
<rect x="346" y="146" width="168" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="430" y="162" class="c" text-anchor="middle">USER_ENC_NotifyChange</text>
<rect x="520" y="146" width="168" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="604" y="162" class="c" text-anchor="middle">USER_AIN_NotifyChange</text>
<rect x="20" y="176" width="183" height="24" rx="4" class="chip" stroke="#9bb21e" stroke-dasharray="4 3"/>
<text x="112" y="192" class="c" text-anchor="middle">USER_SR_Service_Prepare</text>
<rect x="209" y="176" width="176" height="24" rx="4" class="chip" stroke="#9bb21e" stroke-dasharray="4 3"/>
<text x="297" y="192" class="c" text-anchor="middle">USER_SR_Service_Finish</text>
<rect x="20" y="212" width="26" height="14" rx="3" class="chip" stroke="#9bb21e" stroke-dasharray="4 3"/>
<text x="54" y="224" class="d">called from an interrupt: keep it short, use FSR2 and IRQ_TMPx</text>
<rect x="0" y="254" width="872" height="150" rx="8" class="band"/>
<rect x="0" y="254" width="6" height="150" rx="3" fill="#13958f"/>
<text x="20" y="280" class="t">Fixed Entry Points</text>
<text x="200" y="280" class="d">never move, so that applications run with every MIOS8 version</text>
<rect x="20" y="294" width="414" height="94" rx="6" class="sub"/>
<a href="https://github.com/midibox/mios8/blob/master/mios/mios__vectors.inc" target="_blank">
<text x="32" y="316" class="p">mios__vectors.inc</text>
</a>
<text x="165" y="316" class="d">0x2C00: MIOS_* functions</text>
<text x="32" y="340" class="d">jump table with 178 entries, one per MIOS_*</text>
<text x="32" y="358" class="d">function, e.g. MIOS_MIDI_TxBufferPut,</text>
<text x="32" y="376" class="d">MIOS_LCD_PrintString, MIOS_DOUT_PinSet</text>
<rect x="446" y="294" width="410" height="94" rx="6" class="sub"/>
<a href="https://github.com/midibox/mios8/blob/master/mios/user_vectors.inc" target="_blank">
<text x="458" y="316" class="p">user_vectors.inc</text>
</a>
<text x="584" y="316" class="d">0x3000: USER_* hooks</text>
<text x="458" y="340" class="d">MIOS calls the hooks of the application here;</text>
<text x="458" y="358" class="d">mios_tables.inc: MIDI trigger table at 0x3080,</text>
<text x="458" y="376" class="d">encoder table at 0x3280, application from 0x3300</text>
<rect x="0" y="418" width="872" height="282" rx="8" class="band"/>
<rect x="0" y="418" width="6" height="282" rx="3" fill="#1d6f9a"/>
<text x="20" y="444" class="t">MIOS8 Kernel</text>
<a href="https://github.com/midibox/mios8/tree/master/mios" target="_blank">
<text x="149" y="444" class="p">mios/</text>
</a>
<text x="20" y="464" class="d">Hand-optimized assembler. mios_reset.inc at 0x0400 is the entry after the bootloader, mios_startup.inc clears the RAM,</text>
<text x="20" y="482" class="d">initializes ports and modules, calls USER_Init() and enters the main loop. Everything else runs in the main loop or in interrupts:</text>
<rect x="20" y="500" width="414" height="184" rx="6" class="sub"/>
<a href="https://github.com/midibox/mios8/blob/master/mios/mios_mainloop.inc" target="_blank">
<text x="32" y="522" class="p">mios_mainloop.inc</text>
</a>
<text x="165" y="522" class="d">main loop, endless</text>
<rect x="32" y="536" width="104" height="24" rx="4" class="chip" stroke="#1d6f9a"/>
<text x="84" y="552" class="c" text-anchor="middle">MPROC</text>
<text x="146" y="552">MIDI processor → USER_MPROC_*()</text>
<rect x="32" y="560" width="104" height="24" rx="4" class="chip" stroke="#1d6f9a"/>
<text x="84" y="576" class="c" text-anchor="middle">DIN</text>
<text x="146" y="576">button changes → USER_DIN_NotifyToggle()</text>
<rect x="32" y="584" width="104" height="24" rx="4" class="chip" stroke="#1d6f9a"/>
<text x="84" y="600" class="c" text-anchor="middle">AIN</text>
<text x="146" y="600">pots/faders → USER_AIN_NotifyChange()</text>
<rect x="32" y="608" width="104" height="24" rx="4" class="chip" stroke="#1d6f9a"/>
<text x="84" y="624" class="c" text-anchor="middle">ENC</text>
<text x="146" y="624">encoders → USER_ENC_NotifyChange()</text>
<rect x="32" y="632" width="104" height="24" rx="4" class="chip" stroke="#1d6f9a"/>
<text x="84" y="648" class="c" text-anchor="middle">DISPLAY</text>
<text x="146" y="648">messages → USER_DISPLAY_Init/Tick()</text>
<rect x="32" y="656" width="104" height="24" rx="4" class="chip" stroke="#1d6f9a"/>
<text x="84" y="672" class="c" text-anchor="middle">USER_Tick()</text>
<text x="146" y="672">nothing else to do</text>
<rect x="446" y="500" width="410" height="184" rx="6" class="sub"/>
<a href="https://github.com/midibox/mios8/blob/master/mios/mios_isr.inc" target="_blank">
<text x="458" y="522" class="p">mios_isr.inc</text>
</a>
<text x="555" y="522" class="d">interrupts</text>
<rect x="458" y="536" width="64" height="24" rx="4" class="chip" stroke="#1d6f9a"/>
<text x="490" y="552" class="c" text-anchor="middle">Timer0</text>
<text x="532" y="552">every 100 µs: AIN scan, motorfaders</text>
<rect x="458" y="560" width="64" height="24" rx="4" class="chip" stroke="#1d6f9a"/>
<text x="490" y="576" class="c" text-anchor="middle">Timer1</text>
<text x="532" y="576">every 1 ms: SRIO scan, encoders,</text>
<text x="532" y="600">→ USER_SR_Service_Prepare/Finish()</text>
<rect x="458" y="608" width="64" height="24" rx="4" class="chip" stroke="#1d6f9a"/>
<text x="490" y="624" class="c" text-anchor="middle">Timer3</text>
<text x="532" y="624">user period → USER_Timer()</text>
<rect x="458" y="632" width="64" height="24" rx="4" class="chip" stroke="#1d6f9a"/>
<text x="490" y="648" class="c" text-anchor="middle">UART</text>
<text x="532" y="648">MIDI In/Out buffers</text>
<text x="532" y="672">→ USER_MIDI_NotifyRx/Tx()</text>
<rect x="0" y="714" width="872" height="156" rx="8" class="band"/>
<rect x="0" y="714" width="6" height="156" rx="3" fill="#1d7a4c"/>
<text x="20" y="740" class="t">MIOS8 Modules</text>
<a href="https://github.com/midibox/mios8/tree/master/mios" target="_blank">
<text x="159" y="740" class="p">mios/</text>
</a>
<text x="20" y="760" class="d">One mios_&lt;module&gt;.inc per function group. All functions are named MIOS_&lt;MODULE&gt;_&lt;Function&gt;, e.g. MIOS_MIDI_TxBufferPut,</text>
<text x="20" y="778" class="d">MIOS_DOUT_PinSet, MIOS_LCD_PrintString; the C names are the same (cmios.h).</text>
<rect x="20" y="800" width="45" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="42" y="816" class="c" text-anchor="middle">MIDI</text>
<rect x="71" y="800" width="52" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="97" y="816" class="c" text-anchor="middle">MPROC</text>
<rect x="129" y="800" width="45" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="152" y="816" class="c" text-anchor="middle">SRIO</text>
<rect x="180" y="800" width="38" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="199" y="816" class="c" text-anchor="middle">DIN</text>
<rect x="224" y="800" width="45" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="246" y="816" class="c" text-anchor="middle">DOUT</text>
<rect x="275" y="800" width="38" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="294" y="816" class="c" text-anchor="middle">ENC</text>
<rect x="319" y="800" width="38" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="338" y="816" class="c" text-anchor="middle">AIN</text>
<rect x="363" y="800" width="30" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="378" y="816" class="c" text-anchor="middle">MF</text>
<rect x="399" y="800" width="38" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="418" y="816" class="c" text-anchor="middle">LCD</text>
<rect x="443" y="800" width="45" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="466" y="816" class="c" text-anchor="middle">CLCD</text>
<rect x="494" y="800" width="52" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="520" y="816" class="c" text-anchor="middle">GLCD0</text>
<rect x="552" y="800" width="45" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="574" y="816" class="c" text-anchor="middle">MLCD</text>
<rect x="603" y="800" width="67" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="636" y="816" class="c" text-anchor="middle">DISPLAY</text>
<rect x="676" y="800" width="52" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="702" y="816" class="c" text-anchor="middle">TIMER</text>
<rect x="734" y="800" width="52" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="760" y="816" class="c" text-anchor="middle">DELAY</text>
<rect x="792" y="800" width="60" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="822" y="816" class="c" text-anchor="middle">EEPROM</text>
<rect x="20" y="830" width="81" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="60" y="846" class="c" text-anchor="middle">BANKSTICK</text>
<rect x="107" y="830" width="38" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="126" y="846" class="c" text-anchor="middle">IIC</text>
<rect x="151" y="830" width="52" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="177" y="846" class="c" text-anchor="middle">FLASH</text>
<rect x="209" y="830" width="60" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="239" y="846" class="c" text-anchor="middle">SYSTEM</text>
<rect x="275" y="830" width="38" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="294" y="846" class="c" text-anchor="middle">HLP</text>
<rect x="0" y="884" width="872" height="118" rx="8" class="band"/>
<rect x="0" y="884" width="6" height="118" rx="3" fill="#a5793a"/>
<text x="20" y="910" class="t">Flash Memory Map</text>
<text x="196" y="910" class="d">shown for a PIC18F452 (32 KB), on PICs with more flash the application area is larger</text>
<rect x="20" y="942" width="84" height="28" rx="4" class="fam" fill="#5d6b78"/>
<text x="62" y="960" class="c f" text-anchor="middle">Bootloader</text>
<text x="20" y="936" class="c">0x0000</text>
<rect x="106" y="942" width="212" height="28" rx="4" class="fam" fill="#1d6f9a"/>
<text x="212" y="960" class="c f" text-anchor="middle">MIOS8 kernel and modules</text>
<text x="106" y="936" class="c">0x0400</text>
<rect x="320" y="942" width="106" height="28" rx="4" class="fam" fill="#13958f"/>
<text x="373" y="960" class="c f" text-anchor="middle">MIOS vectors</text>
<text x="320" y="936" class="c">0x2C00</text>
<rect x="428" y="942" width="106" height="28" rx="4" class="fam" fill="#13958f"/>
<text x="481" y="960" class="c f" text-anchor="middle">USER vectors</text>
<text x="428" y="936" class="c">0x3000</text>
<rect x="536" y="942" width="60" height="28" rx="4" class="fam" fill="#9bb21e"/>
<text x="566" y="960" class="c f" text-anchor="middle">tables</text>
<text x="536" y="936" class="c">0x3080</text>
<rect x="598" y="942" width="168" height="28" rx="4" class="fam" fill="#9bb21e"/>
<text x="682" y="960" class="c f" text-anchor="middle">Application</text>
<text x="598" y="936" class="c">0x3300</text>
<rect x="768" y="942" width="78" height="28" rx="4" class="fam" fill="#1d7a4c"/>
<text x="807" y="960" class="c f" text-anchor="middle">GLCD font</text>
<text x="768" y="936" class="c">0x7CFC</text>
<text x="846" y="986" class="c" text-anchor="end">0x7FFF</text>
<text x="20" y="990" class="d">The bootloader allows to upload MIOS8 and the application via MIDI (SysEx), e.g. with MIOS Studio.</text>
<rect x="0" y="1016" width="872" height="64" rx="8" fill="#5d6b78"/>
<text x="20" y="1042" class="t w">Hardware</text>
<a href="https://www.ucapps.de/mbhp_core.html"><text x="20" y="1063" class="d w">MBHP_CORE module</text></a>
<text x="220" y="1044" class="c w b">PIC18F452</text>
<text x="220" y="1062" class="c w">32 KB flash</text>
<text x="348" y="1044" class="c w b">PIC18F4520</text>
<text x="348" y="1062" class="c w">32 KB flash</text>
<text x="476" y="1044" class="c w b">PIC18F4620</text>
<text x="476" y="1062" class="c w">64 KB flash</text>
<text x="604" y="1044" class="c w b">PIC18F4682</text>
<text x="604" y="1062" class="c w">80 KB flash, CAN</text>
<text x="732" y="1044" class="c w b">PIC18F4685</text>
<text x="732" y="1062" class="c w">96 KB flash, CAN</text>
<line x1="902" y1="20" x2="902" y2="972" stroke="#1d6f9a" stroke-width="3"/>
<path d="M894,970 L902,982 L910,970 Z" fill="#1d6f9a"/>
<text x="895" y="540" class="a" text-anchor="middle" transform="rotate(-90 895 540)">calls MIOS_*() functions via the vectors</text>
<line x1="938" y1="1060" x2="938" y2="30" stroke="#9bb21e" stroke-width="3"/>
<path d="M930,32 L938,20 L946,32 Z" fill="#9bb21e"/>
<text x="931" y="540" class="a" text-anchor="middle" transform="rotate(-90 931 540)">events → USER_*() hooks</text>
</svg>
</div>

To start a new application, copy <a href="https://github.com/midibox/mios8/tree/master/apps/templates/asm_skeleton" target="_blank">apps/templates/asm_skeleton</a> (assembler) or <a href="https://github.com/midibox/mios8/tree/master/apps/templates/sdcc_skeleton" target="_blank">apps/templates/sdcc_skeleton</a> (C) and fill in the hooks. Note that hooks which are called from an interrupt (dashed frame) should return as fast as possible, otherwise the scan of buttons, encoders and MIDI In could be delayed.

## Programming Examples

<ul class="CL">
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_send_ain.html">CODE</a></span></td>
    <td><span class="NORM">Sending MIDI events on pot movements</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_send_mapped.html">CODE</a></span></td>
    <td><span class="NORM">Sending mapped MIDI events on pot movements</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_send_range.html">CODE</a></span></td>
    <td><span class="NORM">Scaling pot values</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_send_ain_takeover.html">CODE</a></span></td>
    <td><span class="NORM">Realising a Soft-Takeover function for pots</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_send_din.html">CODE</a></span></td>
    <td><span class="NORM">Sending MIDI events on button movements</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_set_dout.html">CODE</a></span></td>
    <td><span class="NORM">Controlling 128 LEDs via MIDI</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_send_enc_rel.html">CODE</a></span></td>
    <td><span class="NORM">Sending relative MIDI events on rotary encoder movements</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_send_enc_abs7.html">CODE</a></span></td>
    <td><span class="NORM">Sending 7bit MIDI events on rotary encoder movements</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_send_enc_abs14.html">CODE</a></span></td>
    <td><span class="NORM">Sending 14bit NRPN events on rotary encoder movements</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_handle_mf.html">CODE</a></span></td>
    <td><span class="NORM">A simple handler for motorfaders</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_filter_cc.html">CODE</a></span></td>
    <td><span class="NORM">Filtering every MIDI Event except Bn 07 xx (Volume Controllers)</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_forward_chn1.html">CODE</a></span></td>
    <td><span class="NORM">Only forward events of Channel #1</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_cc_to_nrpn.html">CODE</a></span></td>
    <td><span class="NORM">Converting CC to NRPN</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_nrpn_to_cc.html">CODE</a></span></td>
    <td><span class="NORM">Converting NRPN to CC</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_pic_pin.html">CODE</a></span></td>
    <td><span class="NORM">Driving PIC pins via MIDI</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_lcd_out.html">CODE</a></span></td>
    <td><span class="NORM">Printing values on a LCD</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="mios_c_lcd_schars.html">CODE</a></span></td>
    <td><span class="NORM">Using special characters on a LCD</span></td>
  </tr>
</table>
</ul>

## Function Reference

All MIOS8 functions are documented in the function references, which are generated from the MIOS8 sources:
- **[MIOS8 Assembly API](mios8_fun.html)**: functions, parameters and return values for applications written in assembly language
- **[MIOS8 C API](cmios8_fun.html)**: the same functions as C declarations, for applications written in C

<!-- FOOTER -->
