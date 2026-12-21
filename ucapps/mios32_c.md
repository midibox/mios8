<!-- HEADER 3 MIOS32 C Interface -->

# MIOS32 C Interface

## Software Architecture

A MIOS32 application is a C (or C++) program which sits on top of several layers: the programming model starts the system and calls the hooks of the application, FreeRTOS runs the tasks, and MIOS32 hides the differences between the supported microcontrollers behind one API. The source paths refer to the <a href="https://github.com/midibox/mios32" target="_blank">mios32 repository</a>.

<div class="arch">
<svg viewBox="0 0 960 998" width="960" height="998" role="img" aria-labelledby="arch-title arch-desc" xmlns="http://www.w3.org/2000/svg">
<title id="arch-title">MIOS32 software architecture</title>
<desc id="arch-desc">Layers from top to bottom: application (apps/templates/app_skeleton), programming model (programming_models/traditional) next to FreeRTOS, MIOS32 API (include/mios32), MIOS32 hardware abstraction (mios32/common and mios32/FAMILY), vendor drivers (drivers/FAMILY) and the core module hardware.</desc>
<rect x="0" y="0" width="872" height="186" rx="8" class="band"/>
<rect x="0" y="0" width="6" height="186" rx="3" fill="#9bb21e"/>
<text x="20" y="26" class="t">Application</text>
<a href="https://github.com/midibox/mios32/tree/master/apps/templates/app_skeleton" target="_blank">
<text x="124" y="26" class="p">apps/templates/app_skeleton/</text>
</a>
<text x="20" y="46" class="d">Your code: implements the APP_* hooks in app.c, mios32_config.h enables or disables MIOS32 features,</text>
<text x="20" y="64" class="d">the Makefile selects the programming model, optional modules and the LCD driver.</text>
<rect x="20" y="86" width="91" height="24" rx="4" class="chip s" stroke="#9bb21e"/>
<text x="66" y="102" class="c" text-anchor="middle">APP_Init()</text>
<rect x="117" y="86" width="135" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="185" y="102" class="c" text-anchor="middle">APP_Background()</text>
<rect x="258" y="86" width="91" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="304" y="102" class="c" text-anchor="middle">APP_Tick()</text>
<rect x="356" y="86" width="128" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="419" y="102" class="c" text-anchor="middle">APP_MIDI_Tick()</text>
<rect x="489" y="86" width="194" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="586" y="102" class="c" text-anchor="middle">APP_MIDI_NotifyPackage()</text>
<rect x="20" y="116" width="179" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="110" y="132" class="c" text-anchor="middle">APP_DIN_NotifyToggle()</text>
<rect x="205" y="116" width="179" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="295" y="132" class="c" text-anchor="middle">APP_ENC_NotifyChange()</text>
<rect x="390" y="116" width="179" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="480" y="132" class="c" text-anchor="middle">APP_AIN_NotifyChange()</text>
<rect x="575" y="116" width="201" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="676" y="132" class="c" text-anchor="middle">APP_SRIO_ServicePrepare()</text>
<rect x="20" y="146" width="194" height="24" rx="4" class="chip" stroke="#9bb21e"/>
<text x="117" y="162" class="c" text-anchor="middle">APP_SRIO_ServiceFinish()</text>
<rect x="0" y="200" width="560" height="232" rx="8" class="band"/>
<rect x="0" y="200" width="6" height="232" rx="3" fill="#1d6f9a"/>
<text x="20" y="226" class="t">Programming Model</text>
<a href="https://github.com/midibox/mios32/tree/master/programming_models/traditional" target="_blank">
<text x="197" y="226" class="p">programming_models/traditional/</text>
</a>
<text x="20" y="246" class="d">main.c initialises the hardware and all MIOS32 modules, calls APP_Init()</text>
<text x="20" y="264" class="d">and starts FreeRTOS. Then everything runs in tasks and hooks:</text>
<rect x="20" y="286" width="132" height="24" rx="4" class="chip" stroke="#1d6f9a"/>
<text x="86" y="302" class="c" text-anchor="middle">TASK_Hooks</text>
<text x="162" y="302">every 1 ms: DIN, ENC, AIN, COM → APP_*()</text>
<rect x="20" y="315" width="132" height="24" rx="4" class="chip" stroke="#1d6f9a"/>
<text x="86" y="332" class="c" text-anchor="middle">TASK_MIDI_Hooks</text>
<text x="162" y="332">every 1 ms: MIDI receive → APP_MIDI_NotifyPackage()</text>
<rect x="20" y="344" width="132" height="24" rx="4" class="chip" stroke="#1d6f9a"/>
<text x="86" y="360" class="c" text-anchor="middle">Tick hook</text>
<text x="162" y="360">1 ms: timestamp, starts the SRIO scan</text>
<rect x="20" y="373" width="132" height="24" rx="4" class="chip" stroke="#1d6f9a"/>
<text x="86" y="390" class="c" text-anchor="middle">Idle hook</text>
<text x="162" y="390">nothing else to do → APP_Background()</text>
<text x="20" y="416" class="d">+ startup code per MCU family, FreeRTOSConfig.h, mini C++ runtime</text>
<rect x="574" y="200" width="298" height="232" rx="8" class="band"/>
<rect x="574" y="200" width="6" height="232" rx="3" fill="#8a5cb8"/>
<text x="594" y="226" class="t">FreeRTOS</text>
<a href="https://github.com/midibox/mios32/tree/master/FreeRTOS/Source" target="_blank">
<text x="685" y="226" class="p">FreeRTOS/Source/</text>
</a>
<text x="594" y="246" class="d">Real-time kernel: tasks of the programming</text>
<text x="594" y="264" class="d">model and of the application, 1 kHz tick.</text>
<rect x="594" y="286" width="55" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="621" y="302" class="c" text-anchor="middle">tasks</text>
<rect x="655" y="286" width="62" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="686" y="302" class="c" text-anchor="middle">queues</text>
<rect x="723" y="286" width="69" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="757" y="302" class="c" text-anchor="middle">mutexes</text>
<rect x="594" y="316" width="62" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="625" y="332" class="c" text-anchor="middle">timers</text>
<rect x="662" y="316" width="62" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="693" y="332" class="c" text-anchor="middle">heap_4</text>
<rect x="730" y="316" width="106" height="24" rx="4" class="chip" stroke="#8a5cb8"/>
<text x="783" y="332" class="c" text-anchor="middle">port ARM_CM3</text>
<rect x="0" y="446" width="872" height="92" rx="8" class="band"/>
<rect x="0" y="446" width="6" height="92" rx="3" fill="#13958f"/>
<text x="20" y="472" class="t">MIOS32 API</text>
<a href="https://github.com/midibox/mios32/tree/master/include/mios32" target="_blank">
<text x="130" y="472" class="p">include/mios32/</text>
</a>
<text x="20" y="492" class="d">mios32.h includes the local mios32_config.h and one header per module: the only interface an application needs.</text>
<text x="20" y="510" class="d">All functions are named MIOS32_&lt;MODULE&gt;_&lt;Function&gt;(), e.g. MIOS32_MIDI_SendNoteOn(), MIOS32_LCD_PrintString().</text>
<rect x="0" y="552" width="872" height="216" rx="8" class="band"/>
<rect x="0" y="552" width="6" height="216" rx="3" fill="#1d7a4c"/>
<text x="20" y="578" class="t">MIOS32 Hardware Abstraction</text>
<a href="https://github.com/midibox/mios32/tree/master/mios32" target="_blank">
<text x="281" y="578" class="p">mios32/</text>
</a>
<rect x="20" y="588" width="414" height="164" rx="6" class="sub"/>
<a href="https://github.com/midibox/mios32/tree/master/mios32/common" target="_blank">
<text x="32" y="610" class="p">common/</text>
</a>
<text x="93" y="610" class="d">hardware independent</text>
<rect x="32" y="622" width="47" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="56" y="638" class="c" text-anchor="middle">MIDI</text>
<rect x="85" y="622" width="142" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="156" y="638" class="c" text-anchor="middle">UART/SPI/IIC MIDI</text>
<rect x="234" y="622" width="40" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="254" y="638" class="c" text-anchor="middle">COM</text>
<rect x="280" y="622" width="40" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="300" y="638" class="c" text-anchor="middle">OSC</text>
<rect x="326" y="622" width="47" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="349" y="638" class="c" text-anchor="middle">SRIO</text>
<rect x="379" y="622" width="40" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="399" y="638" class="c" text-anchor="middle">DIN</text>
<rect x="32" y="652" width="47" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="56" y="668" class="c" text-anchor="middle">DOUT</text>
<rect x="85" y="652" width="40" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="105" y="668" class="c" text-anchor="middle">ENC</text>
<rect x="131" y="652" width="33" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="148" y="668" class="c" text-anchor="middle">MF</text>
<rect x="170" y="652" width="40" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="190" y="668" class="c" text-anchor="middle">LCD</text>
<rect x="216" y="652" width="113" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="272" y="668" class="c" text-anchor="middle">IIC BankStick</text>
<rect x="335" y="652" width="69" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="370" y="668" class="c" text-anchor="middle">SD card</text>
<rect x="32" y="682" width="77" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="70" y="698" class="c" text-anchor="middle">ENC28J60</text>
<rect x="115" y="682" width="84" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="156" y="698" class="c" text-anchor="middle">timestamp</text>
<rect x="446" y="588" width="410" height="164" rx="6" class="sub"/>
<text x="458" y="610" class="p">&lt;FAMILY&gt;/</text>
<text x="534" y="610" class="d">one implementation per MCU family</text>
<rect x="458" y="622" width="40" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="478" y="638" class="c" text-anchor="middle">SYS</text>
<rect x="504" y="622" width="55" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="531" y="638" class="c" text-anchor="middle">BOARD</text>
<rect x="565" y="622" width="40" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="585" y="638" class="c" text-anchor="middle">IRQ</text>
<rect x="611" y="622" width="55" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="638" y="638" class="c" text-anchor="middle">TIMER</text>
<rect x="671" y="622" width="55" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="698" y="638" class="c" text-anchor="middle">DELAY</text>
<rect x="732" y="622" width="40" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="752" y="638" class="c" text-anchor="middle">SPI</text>
<rect x="778" y="622" width="40" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="798" y="638" class="c" text-anchor="middle">IIC</text>
<rect x="458" y="652" width="40" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="478" y="668" class="c" text-anchor="middle">I2S</text>
<rect x="504" y="652" width="47" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="528" y="668" class="c" text-anchor="middle">UART</text>
<rect x="557" y="652" width="40" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="577" y="668" class="c" text-anchor="middle">AIN</text>
<rect x="603" y="652" width="40" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="623" y="668" class="c" text-anchor="middle">USB</text>
<rect x="649" y="652" width="77" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="687" y="668" class="c" text-anchor="middle">USB MIDI</text>
<rect x="732" y="652" width="69" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="766" y="668" class="c" text-anchor="middle">USB COM</text>
<rect x="458" y="682" width="40" height="24" rx="4" class="chip" stroke="#1d7a4c"/>
<text x="478" y="698" class="c" text-anchor="middle">BSL</text>
<a href="https://github.com/midibox/mios32/tree/master/mios32/STM32F10x" target="_blank">
<rect x="458" y="716" width="84" height="24" rx="12" class="fam" fill="#1d7a4c"/>
<text x="500" y="732" class="c f" text-anchor="middle">STM32F10x</text>
</a>
<a href="https://github.com/midibox/mios32/tree/master/mios32/STM32F4xx" target="_blank">
<rect x="548" y="716" width="84" height="24" rx="12" class="fam" fill="#1d7a4c"/>
<text x="590" y="732" class="c f" text-anchor="middle">STM32F4xx</text>
</a>
<a href="https://github.com/midibox/mios32/tree/master/mios32/LPC17xx" target="_blank">
<rect x="638" y="716" width="69" height="24" rx="12" class="fam" fill="#1d7a4c"/>
<text x="672" y="732" class="c f" text-anchor="middle">LPC17xx</text>
</a>
<a href="https://github.com/midibox/mios32/tree/master/mios32/MIOSJUCE" target="_blank">
<rect x="713" y="716" width="77" height="24" rx="12" class="fam" fill="#1d7a4c"/>
<text x="751" y="732" class="c f" text-anchor="middle">MIOSJUCE</text>
</a>
<rect x="0" y="782" width="872" height="138" rx="8" class="band"/>
<rect x="0" y="782" width="6" height="138" rx="3" fill="#a5793a"/>
<text x="20" y="808" class="t">Vendor Drivers</text>
<a href="https://github.com/midibox/mios32/tree/master/drivers" target="_blank">
<text x="160" y="808" class="p">drivers/&lt;FAMILY&gt;/</text>
</a>
<text x="20" y="828" class="d">Libraries of the chip vendors, used by the family specific part of MIOS32 only.</text>
<rect x="20" y="850" width="377" height="24" rx="4" class="chip" stroke="#a5793a"/>
<text x="208" y="866" class="c" text-anchor="middle">STM32F10x: CMSIS, StdPeriph v3.3.0, USB-FS-Device</text>
<rect x="403" y="850" width="421" height="24" rx="4" class="chip" stroke="#a5793a"/>
<text x="613" y="866" class="c" text-anchor="middle">STM32F4xx: CMSIS, StdPeriph v1.1.0, USB OTG/Device/Host</text>
<rect x="20" y="880" width="230" height="24" rx="4" class="chip" stroke="#a5793a"/>
<text x="135" y="896" class="c" text-anchor="middle">LPC17xx: CMSIS, usbstack, IAP</text>
<rect x="256" y="880" width="311" height="24" rx="4" class="chip" stroke="#a5793a"/>
<text x="412" y="896" class="c" text-anchor="middle">MacOS, MIOSJUCE: emulation on a computer</text>
<rect x="0" y="934" width="872" height="64" rx="8" fill="#5d6b78"/>
<text x="20" y="960" class="t w">Hardware</text>
<text x="20" y="981" class="d w">selected with source_me_&lt;BOARD&gt;</text>
<text x="300" y="962" class="c w b">MBHP_CORE_STM32</text>
<text x="300" y="980" class="c w">STM32F103RE</text>
<text x="490" y="962" class="c w b">MBHP_CORE_LPC17</text>
<text x="490" y="980" class="c w">LPC1769</text>
<text x="680" y="962" class="c w b">MBHP_CORE_STM32F4</text>
<text x="680" y="980" class="c w">STM32F407VG</text>
<line x1="902" y1="20" x2="902" y2="890" stroke="#1d6f9a" stroke-width="3"/>
<path d="M894,888 L902,900 L910,888 Z" fill="#1d6f9a"/>
<text x="895" y="460" class="a" text-anchor="middle" transform="rotate(-90 895 460)">calls MIOS32_*() functions</text>
<line x1="938" y1="978" x2="938" y2="30" stroke="#9bb21e" stroke-width="3"/>
<path d="M930,32 L938,20 L946,32 Z" fill="#9bb21e"/>
<text x="931" y="499" class="a" text-anchor="middle" transform="rotate(-90 931 499)">events → APP_*() hooks</text>
</svg>
</div>

To start a new application, copy <a href="https://github.com/midibox/mios32/tree/master/apps/templates/app_skeleton" target="_blank">apps/templates/app_skeleton</a> and fill in the hooks of app.c. Calls go down through the layers; events detected by MIOS32 (MIDI packages, button and encoder changes, analog inputs) come back up as calls of the APP_* hooks. These hooks run in the tasks of the programming model, so they should return quickly.

## Toolchain

Informations about the precompiled gcc toolchain and installation instructions can be found on following Wiki pages:
- <a href="https://www.midibox.org/dokuwiki/doku.php?id=windows_mios32_toolchain_core" target="_blank">Windows</a>
- <a href="https://www.midibox.org/dokuwiki/doku.php?id=macos_mios32_toolchain_core" target="_blank">MacOS</a>
- <a href="https://www.midibox.org/dokuwiki/doku.php?id=linux_mios32_toolchain_core" target="_blank">Linux</a>

<a id="repository"></a>

## The MIOS32 Repository

All sources are located in the <a href="https://github.com/midibox/mios32" target="_blank">mios32 repository</a> on GitHub: MIOS32 itself, FreeRTOS, the drivers and modules, the applications and the tools. Clone it to a folder of your choice:

```
git clone https://github.com/midibox/mios32.git
```

The most important folders:
- `mios32/`: the MIOS32 core (MIDI, SRIO, LCD, USB, ...) for all supported processors
- `modules/`: optional drivers and libraries, e.g. for AINSER, AOUT, BLM, LCDs, file system (FatFs), MIDI files, sequencer
- `programming_models/`: the startup and task structure of an application, usually `traditional`
- `apps/`: the applications, sorted into templates, tutorials, examples, controllers, sequencers, synthesizers, processing, troubleshooting, ...
- `include/makefile/`: the common Makefile rules which every application includes
- `bin/`, `tools/`: helper scripts and tools for the build, e.g. MIOS Studio

Before an application can be built, a `source_me_<board>` file has to be sourced in the terminal. It sets the environment variables for the core module you are using:

<!-- TABLE pins bold=0 -->
! File | Core module | Processor
source_me_MBHP_CORE_STM32F4 | <a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4</a> | STM32F407VG
source_me_MBHP_CORE_LPC17 | <a href="mbhp_core_lpc17.html">MBHP_CORE_LPC17</a> | LPC1769
source_me_MBHP_CORE_STM32 | <a href="mbhp_core_stm32.html">MBHP_CORE_STM32</a> | STM32F103RE
source_me_BLUE_PILL | Blue Pill board | STM32F103CB
<!-- /TABLE -->

Example:

```
cd mios32
source source_me_MBHP_CORE_STM32F4
cd apps/templates/app_skeleton
make
```

The file has to be sourced (with `source` or `.`), not executed: only then the variables stay set in your terminal. To set them automatically in every new terminal, add the `source` command (with the full path of the file) to your shell profile, e.g. `~/.bashrc` or `~/.zshrc`.

An important variable is **MIOS32_PATH**: it's like an anchor which points to the location of your clone in the file system. All Makefiles take the MIOS32 sources relative to it, e.g. `$(MIOS32_PATH)/include/makefile/common.mk`, so an application can be built in any folder, even outside of the repository. The other variables select the target: `MIOS32_FAMILY`, `MIOS32_PROCESSOR`, `MIOS32_BOARD`, `MIOS32_LCD` (the LCD driver, usually `universal`), `MIOS32_GCC_PREFIX` (the gcc toolchain, `arm-none-eabi`) and `MIOS32_BIN_PATH` (the helper scripts in `bin/`).

## Tutorials

<ul class="CL">
<table class="BOX" width="100%" align="CENTER" border cellspacing="2" cellpadding="3">
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/001_forwarding_midi/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/001_forwarding_midi">CODE</a></span></td>
    <td><span class="NORM">#001: Forwarding MIDI Events</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/002_parsing_midi/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/002_parsing_midi">CODE</a></span></td>
    <td><span class="NORM">#002: Parsing MIDI Events</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/003_debug_messages/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/003_debug_messages">CODE</a></span></td>
    <td><span class="NORM">#003: Debug Message</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/004_sending_midi/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/004_sending_midi">CODE</a></span></td>
    <td><span class="NORM">#004: Sending MIDI</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/005_polling_j5_pins/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/005_polling_j5_pins">CODE</a></span></td>
    <td><span class="NORM">#005: Polling J5 Pins</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/006_rtos_tasks/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/006_rtos_tasks">CODE</a></span></td>
    <td><span class="NORM">#006: Usage of RTOS Tasks</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/007_mios32_timer/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/007_mios32_timer">CODE</a></span></td>
    <td><span class="NORM">#007: MIOS32 Timer</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/008_j5_outputs/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/008_j5_outputs">CODE</a></span></td>
    <td><span class="NORM">#008: J5 Outputs</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/009_dout/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/009_dout">CODE</a></span></td>
    <td><span class="NORM">#009: Controlling up to 128 LEDs with DOUTX4 Modules</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/010_din/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/010_din">CODE</a></span></td>
    <td><span class="NORM">#010: Scanning up to 128 buttons connected to DINX4 Modules</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/011_ain/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/011_ain">CODE</a></span></td>
    <td><span class="NORM">#011: Scanning 12 analog pots</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/012b_ainser_muxed/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/012b_ainser_muxed">CODE</a></span></td>
    <td><span class="NORM">#012b: Scanning up to 64 analog pots (or even more)</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/013_mf/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/013_mf">CODE</a></span></td>
    <td><span class="NORM">#013: Controlling Motorfaders</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/014_enc_relative/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/014_enc_relative">CODE</a></span></td>
    <td><span class="NORM">#014: Sending relative MIDI events with rotary encoders</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/014b_enc_j5_relative/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/014b_enc_j5_relative">CODE</a></span></td>
    <td><span class="NORM">#014b: Sending relative MIDI events with rotary encoders connected to J5</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/015_enc_absolute/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/015_enc_absolute">CODE</a></span></td>
    <td><span class="NORM">#015: Sending absolute MIDI events with rotary encoders</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/015b_enc_j5_absolute/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/015b_enc_j5_absolute">CODE</a></span></td>
    <td><span class="NORM">#015b: Sending absolute MIDI events with rotary encoders connected to J5</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/016_aout/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/016_aout">CODE</a></span></td>
    <td><span class="NORM">#016: Using AOUTs and a Notestack</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/017_sequencer/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/017_sequencer">CODE</a></span></td>
    <td><span class="NORM">#017: A simple Sequencer</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/018_arpeggiator/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/018_arpeggiator">CODE</a></span></td>
    <td><span class="NORM">#018: A simple Arpeggiator</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/019_midi_player/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/019_midi_player">CODE</a></span></td>
    <td><span class="NORM">#019: A MIDI Player plays from SD Card</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/020_lcd/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/020_lcd">CODE</a></span></td>
    <td><span class="NORM">#020: LCD Output</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/021_glcd/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/021_glcd">CODE</a></span></td>
    <td><span class="NORM">#021: Graphical LCD Output</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/022_glcd_touchpanel/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/022_glcd_touchpanel">CODE</a></span></td>
    <td><span class="NORM">#022: Graphical LCD with Touchpanel</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/023_mutex/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/023_mutex">CODE</a></span></td>
    <td><span class="NORM">#023: Exclusive access to LCD device (using a Mutex)</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/024_i2s_synth/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/024_i2s_synth">CODE</a></span></td>
    <td><span class="NORM">#024: I2S Synthesizer</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/025_sysex_and_eeprom/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/025_sysex_and_eeprom">CODE</a></span></td>
    <td><span class="NORM">#025: SysEx Parser and EEPROM Emulation</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/026_dpot/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/026_dpot">CODE</a></span></td>
    <td><span class="NORM">#026: Digital potentiometers</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/027_scs/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/027_scs">CODE</a></span></td>
    <td><span class="NORM">#027: Standard Control Surface</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/028_osc/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/028_osc">CODE</a></span></td>
    <td><span class="NORM">#028: Simple OSC Server and Client</span></td>
  </tr>
  <tr>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/blob/master/apps/tutorials/029_keyboard_velocity/README.md">README</a></span></td>
    <td width="30"><span class="BIG"><a href="https://github.com/midibox/mios32/tree/master/apps/tutorials/029_keyboard_velocity">CODE</a></span></td>
    <td><span class="NORM">#029: Fast Scan Matrix for velocity sensitive Keyboard</span></td>
  </tr>
</table>
</ul>

## AI Assistants

MIOS32 applications can be developed together with AI coding assistants like [Claude Code](https://www.anthropic.com/claude-code) or [GitHub Copilot](https://github.com/features/copilot) (background: see [MIOS32 and AI Assistants](mios.html)). The [MIOS32 repository](https://github.com/midibox/mios32) contains the knowledge and procedures for both tools, so that also users without much programming experience can enhance an application by themselves.

Just open the repository (or an application folder) in VS Code or in a terminal, and describe the change you want. The assistant reads:
- **Knowledge files** in `.github/instructions/`: general MIOS32 facts (cores, build, memory, tasks, safety rules for physical devices), and per application, e.g. MIDIbox SEQ V4
- **Rules of the maintainer** in `.github/copilot-instructions.md`, e.g. memory comes first: ask before a change needs more RAM
- **Skills** in `.claude/skills/`: step by step procedures which can be started with a command, e.g. `/app-setup` (prepare an application), `/app-tests` (run and write tests), `/memcheck` (flash and RAM consumption), `/device-upload` (upload to a MIDIbox after a run in the virtual prototype)

Every change is tested with `make test` in the application folder. Some applications can also run in a virtual prototype (`make test-virtual`, the original firmware in the [Renode](https://renode.io) emulator), so that a change can be checked w/o hardware before it is uploaded to the MIDIbox.

The skills will be continuously enhanced with the knowledge of the authors. If your session finds something worth keeping, please add it to the matching file and share it via a pull request!

Note that the AI content has been created and is used with Claude Code. It follows the GitHub Copilot conventions and should work with Copilot as well, but this is untested so far; feedback is welcome. All details can be found in <a href="https://github.com/midibox/mios32/blob/master/README_AI.md" target="_blank">README_AI.md</a>.

<h2>Runtime Flow: from Reset to the APP Hooks</h2>
<div><a href="mios32/mios32_flowchart.png"><img class="full" src="mios32/mios32_flowchart.png" width="550"></a></div>
<h2>Doxygen Doc</h2>
<p class="DESC">An automatically generated documentation about the APIs is available under: <a href="https://midibox.org/mios32/manual" target="_blank">https://midibox.org/mios32/manual</a></p>

<!-- FOOTER -->
