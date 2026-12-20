<!-- HEADER 3 MIOS8 C Interface -->

# MIOS8 C Interface

Programming [MIOS8](mios.html) applications in C became an alternative solution to assembler, since this highlevel language is easier to understand, less error-prone and better re-usable. Disadvantage of C on a PIC controller is worse performance and larger code size, which means that it won't be possible to program so complex applications like [MIDIbox SID](midibox_sid.html) or [MIDIbox SEQ](midibox_seq.html) completely in C, especially due to reduced flash and RAM of the PIC18F452 (which is mostly sufficient - but not high enough for so much features...).

PIC derivatives like PIC18F4620 and PIC18F4685 relax the memory limitations a bit, but for complex and resource hungry applications the usage of [MIOS32](mios32_c.html) and a [MBHP_CORE_STM32](mbhp_core_stm32.html) module is recommended.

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

<!-- FOOTER -->
