<!-- HEADER 3 MIOS Studio 2 -->

# MIOS Studio 2

<div><img src="mios_studio/mios_studio.png" width="803" height="676"></div>

MIOS Studio 2 is a <a href="https://juce.com/" target="_blank">Juce</a> based, platform-independent MIDI processing environment which allows to upload an application binary to a [MIOS8](mbhp_core.html), [STM32F1](mbhp_core_stm32.html), [STM32F4](mbhp_core_stm32f4.html) and [LPC17](mbhp_core_lpc17.html) core. It also provides MIDI monitors, a virtual MIDI keyboard, a terminal to communicate with MIOS32 applications (partly also used by MIOS8 applications), a SysEx transfer tool and configuration tools for [MIDIO128](midio128.html) and [MIDIbox CV V1](midibox_cv_v1.html), a SysEx Librarian and a Filebrowser.

<!-- TOC -->

## Four simple steps to upload a MIOS application

Start MIOS Studio and select the IN (1) and OUT (2) port of the MIDI interface to which you core module is connected:
<div><img src="mios_studio/mios_studio_4steps.png" width="802" height="386" alt="Start MIOS Studio and select the IN (1) and OUT (2) port of the MIDI interface to which you core module is connected"></div>

MIOS Studio will automatically try to contact the core whenever a new MIDI port has been selected, and determine the run state. The detected application will be displayed in the query window.

You can repeat this check by pressing the Query button.

Select the .hex file you want to upload by pressing the browser button (3).

Thereafter press the start button to upload the binary (4).

**DONE!** - if the upload should fail, please continue at the [MIDI troubleshooting guide](howto_debug_midi.html).

## MIOS Terminal

The MIOS Terminal is a very helpful debugging tool for MIOS32 applications. It displays strings which are sent with the <a href="https://midibox.org/mios32/manual/group___m_i_o_s32___m_i_d_i.html#gf5287553167123159564141481c02146" target="_blank">MIOS32_MIDI_SendDebugMessage</a> or <a href="https://midibox.org/mios32/manual/group___m_i_o_s32___m_i_d_i.html#g29d708043a134724a68a9dad3c8e897b" target="_blank">MIOS32_MIDI_SendDebugHexDump</a> function.

Some MIOS32 applications even provide an interactive command interface:
<div><img src="mios_studio/mios_studio_terminal32.png" width="802" height="218" alt="Some MIOS32 applications even provide an interactive command interface"></div>

A small number of MIOS8 applications are sending messages to the terminal as well, e.g. to give you instructions for testing pin connections:
<div><img src="mios_studio/mios_studio_terminal8.png" width="801" height="331"></div>

Note: MIOS8 won't respond to a command string sent to the PIC microcontroller. This feature is provided by MIOS32 only!

## SysEx Tool

A simple SysEx upload/download/load/save/edit tool which should be self-explaining:
<div><img src="mios_studio/mios_studio_sysex.png" width="863" height="529" alt="A simple SysEx upload/download/load/save/edit tool which should be self-explaining"></div>

## SysEx Librarian

The SysEx Librarian allows to upload/download/load/save/organize banks of various MIDIboxes (and other MIDI devices):
<div><img src="mios_studio/mios_studio_sysex_lib2.png" width="727" height="550" alt="The SysEx Librarian allows to upload/download/load/save/organize banks of various MIDIboxes (and other MIDI devices)"></div>

Beside of the classic send/receive/load/save functions for banks/patches/buffers (current patch), it provides a "Transaction" and "Assembly" bank. The Assembly bank is a temporal storage which allows to compose a new bank from different .syx files or received dumps. Once it's ready, the Transaction bank can be completely cleared, the Assembly bank can be moved into the Transaction bank, and then stored into a new .syx file, and/or transfered to the MIDIbox

**IMPORTANT:**
- for handling MIDIbox SID patches correctly, you need firmware version v2.041 or higher!
- for handling MIDIbox 808/Dr patches correctly, you need firmware version v1.3 or higher!

## OSC Tool

This tool allows you to send and receive OSC datagrams:
<div><img src="mios_studio/mios_studio_osc.png" width="853" height="553" alt="This tool allows you to send and receive OSC datagrams"></div>

Similar to the SysEx window, there is one frame to enter data that should be sent, and another frame which displays received messages.

Enter the remote host and port over which datagrams should be sent. You can either enter the IP address or the host name of the host that should receive outgoing data (such as "localhost" to send data internally on your PC/Mac).

The local port is the one which receives OSC datagrams from any IP. It's allowed to set the local port to the same number as the remote port if your application requires this.

E.g., by setting remote host to "localhost", and both ports (remote and local) to "10000", outgoing datagrams will be received like on a loopback.

The send window supports multiple OSC messages sent in a bundle. The syntax for entering datagrams is the same as displayed by the receive window.

Here some examples. To improve the readability, we always take /foo/bar as the free definable path, and we leave out the timestamp (which can optionally be specified by writing @&lt;seconds&gt;.&lt;fraction&gt; before the path.
- **/foo/bar i1234** sends the integer value 1234 (int32)
- **/foo/bar f0.42** sends the floating value 0.42 (float32)
- **/foo/bar sHello!** sends the string "Hello!"
- **/foo/bar SHello!** sends the alternate string "Hello!"
- **/foo/bar b4:12345678** sends a "blob" with length of 4 bytes, values 0x12, 0x34, 0x56, 0x78
- **/foo/bar h123456789012345678** sends an integer value with double resolution (int64)
- **/foo/bar d3.1415927** sends the floaing value with double resolution (float64)
- **/foo/bar t100.2** sends the timetag 100 (seconds) 2 (fraction)
- **/foo/bar cX** sends the ASCII character X
- **/foo/bar r8899AAFF** sends the RGB value (numbers in hexadecimal format)
- **/foo/bar m903C7F00** sends a MIDI events (numbers in hexadecimal format, 8 digits required!)
- **/foo/bar T** sends "TRUE"
- **/foo/bar F** sends "FALSE"
- **/foo/bar N** sends "NIL"
- **/foo/bar I** sends "Infinitum"
- **/foo/bar \[** sends "Beginning of Array"
- **/foo/bar \]** sends "End of Array"

## MIDIO128 Tool

Allows you to configure the (old, PIC based) [MIDIO128 V2](midio128_v2.html) application:
<div><img src="mios_studio/mios_studio_midio128.png" width="862" height="528" alt="Allows you to configure the (old, PIC based) MIDIO128 V2 application"></div>

## MIDIbox CV Tool

Allows you to configure the [MIDIbox CV V1](midibox_cv_v1.html) application:
<div><img src="mios_studio/mios_studio_mbcv.png" width="862" height="293" alt="Allows you to configure the MIDIbox CV V1 application"></div>

## MIOS Filebrowser

The Filebrowser allows to access a SD Card, which is connected to a MIOS32 based core, via USB MIDI:
<div><img src="mios_studio/mios_studio_filebrowser.png" width="952" height="550" alt="The Filebrowser allows to access a SD Card, which is connected to a MIOS32 based core, via USB MIDI"></div>

It's for example supported by [MIDIbox SEQ](midibox_seq.html), [MIDIO128](midio128.html), [MIDIbox NG](midibox_ng.html), and by all future applications which get use of a SD Card to store informations.

The "Update" button retrieves the directory structure. Once it has been read, files and directories can be selected in the directory tree.\
Existing files can be downloaded to your computer at a speed of ca. 40..50 kb/s.\
New files can be uploaded from your computer at a speed of ca. 10..20 kb/s.\
The edit functions allow to modify files in text or binary (hex) format, which is really helpful for quick changes on application specific configuration files without disconnecting the SD Card from the core, or enabling the MSD driver (which would deactivate USB MIDI).

## Command Line Parameters and Batch Mode

MIOS Studio supports following command line parameters:
<div><pre style="margin-left:10px; font-size:8pt">
--help                  this page
--version               shows version number
--batch                 don't open GUI (headless mode), exit code 1 on errors
--headless              same as --batch
--in=&lt;port&gt;             optional search string for MIDI IN port
--out=&lt;port&gt;            optional search string for MIDI OUT port
--device_id=&lt;id&gt;        sets the device id, should be done before upload if necessary
--query                 queries the selected core
--upload_hex=&lt;file&gt;     upload specified .hex file to core. Multiple --upload_hex allowed!
--upload_file=&lt;file&gt;    upload specified file to SD Card. Multiple --upload_file allowed!
--send_syx=&lt;file&gt;       send specified .syx file to core. Multiple --send_syx allowed!
--terminal=&lt;command&gt;    send a MIOS terminal command. Multiple --terminal allowed!
--wait=&lt;seconds&gt;        Waits for the given seconds.
--gui_x=&lt;x&gt;             specifies the initial window X position
--gui_y=&lt;y&gt;             specifies the initial window Y position
--gui_width=&lt;width&gt;     specifies the initial window width
--gui_height=&lt;height&gt;   specifies the initial window height
--gui_title=&lt;name&gt;      changes the name of the application in the title bar
--gui_hide_monitors     disables the MIDI IN/OUT monitor when the GUI is started
--gui_hide_upload       disables the upload panel when the GUI is started
--gui_hide_terminal     disables the terminal panel when the GUI is started
--gui_hide_keyboard     disables the virtual keyboard panel when the GUI is started
</pre></div>

Usage examples:
- *MIOS_Studio --in=MIOS32 --out=MIOS32*\
  starts MIOS Studio with MIDI IN/OUT port matching with 'MIOS32'
- *MIOS_Studio --upload_hex=project.hex*\
  starts MIOS Studio and uploads the project.hex file immediately
- *MIOS_Studio --batch --upload_hex=project.hex*\
  starts MIOS Studio without GUI and uploads the project.hex file
- *MIOS_Studio --batch --upload_file=default.ngc --upload_file=default.ngl*\
  starts MIOS Studio without GUI and uploads two files to SD Card (MIOS32 only)
- *MIOS_Studio --batch --terminal="help" --wait=1*\
  starts MIOS Studio, executes the "help" command in MIOS Terminal and waits 1 second for response

Most parameters can be combined to a sequence of operations. E.g. upload a .hex file, upload files to SD Card, execute a terminal command and wait some seconds before exit.

Use quotes if strings have to be specified which include spaces (e.g. terminal commands or MIDI IN/OUT ports).\
Example: *--terminal="load default"*

Special note to MacOS users: the binary, which has to be called to pass parameters, is located under MIOS_Studio.app/Contents/MacOS/MIOS_Studio\
In order to simplify the access to the binary, just create following aliases (it's assumed, that MIOS Studio has been copied to the /Applications folder):
<div><pre style="margin-left:10px; font-size:8pt">
  alias ms='/Applications/MIOS_Studio.app/Contents/MacOS/MIOS_Studio'
  alias ms_batch='/Applications/MIOS_Studio.app/Contents/MacOS/MIOS_Studio --batch'
</pre></div>

By entering these aliases into your ~/.bash_profile, they will be available whenever a new terminal is opened.

## Using MIOS Studio with AI Assistants

AI coding assistants like [Claude Code](https://www.anthropic.com/claude-code) or [GitHub Copilot](https://github.com/features/copilot) are very good in calling command line tools and reading the output, but operating a GUI is cumbersome for them. Therefore the batch mode has been overworked in V2.4.10, so that an assistant can access your MIDIbox on a reliable way:
- **Headless mode:** with *--batch* (or the new alias *--headless*) no window and no dialog will be opened anymore. E.g. an unknown MIDI port is now reported as an error message, previously a dialog blocked the run until somebody clicked on it.
- **Exit code:** 0 if all jobs succeeded, 1 on errors (e.g. MIDI port or file not found, no response from the core, failed upload). After an error the remaining jobs are skipped.
- **No endless waiting:** a file upload to SD Card is aborted if the core doesn't respond or reports an error.
- **Console output under Windows:** the messages are now printed in the console from which MIOS Studio has been called.

This is also useful for your own scripts, of course!

In following example the assistant checks which application is running on which core module, and thereafter reads the network settings in the MIOS Terminal:
<div><pre style="margin-left:10px; font-size:8pt">
MIOS_Studio --batch --in="MIDIbox" --out="MIDIbox" --query
MIOS_Studio --batch --in="MIDIbox" --out="MIDIbox" --terminal="network" --wait=2
</pre></div>

You don't need to know these commands, just describe in your own words what you want to achieve, e.g. "my MIDIbox doesn't get an IP address, please find out why". The <a href="https://github.com/midibox/mios32" target="_blank">MIOS32 repository</a> contains so called skills, which explain the usage of MIOS Studio to the assistant:
- <a href="https://github.com/midibox/mios32/tree/master/.claude/skills/osc-setup" target="_blank">/osc-setup</a>: configures and debugs the Ethernet and OSC connection of a MIDIbox. Only MIOS Studio and the folder of this skill are required, not the complete repository.
- <a href="https://github.com/midibox/mios32/tree/master/.claude/skills/device-upload" target="_blank">/device-upload</a>: uploads a firmware after it has been tested in a virtual prototype, and after the board type of the connected core has been checked.
- <a href="https://github.com/midibox/mios32/tree/master/.claude/skills/mios-studio" target="_blank">/mios-studio</a>: for developers who want to build, test or enhance MIOS Studio itself.

**IMPORTANT:** an assistant which has access to MIOS Studio can also change files on the SD Card or upload a firmware. Check the commands before you allow them, and never let it upload a .hex file which has been built for a different core module!

Note that the skills have been created and tested with Claude Code under MacOS. They should also work with GitHub Copilot, but this is untested so far; feedback is welcome. More informations about the development with AI assistants can be found in the chapter "AI Assistants" of the [MIOS32 C page](mios32_c.html).

## Download

- [MIOS_Studio_2_4_10 for 64bit Windows](mios_studio/MIOS_Studio_2_4_10.zip)
- [MIOS_Studio_2_4_10 for MacOS 13 (Ventura) and higher, compatible with Intel and Apple Silicon](mios_studio/MIOS_Studio_2_4_10.app.zip)
- [MIOS_Studio_2_4_10 for 64bit Linux (compiled under Ubuntu 24.04)](mios_studio/MIOS_Studio_2_4_10.tar.gz)

**Note for Windows users:** MIOS_Studio_2_4_10 requires the <a href="https://aka.ms/vs/17/release/vc_redist.x64.exe" target="_blank">Microsoft Visual C++ Redistributable 2015-2022 (x64)</a>. If it isn't installed on your computer yet, Windows will report a missing DLL (e.g. VCRUNTIME140.dll) when you start the application.

**Note for MacOS users:** the application isn't signed with an Apple developer certificate, therefore MacOS will probably block it when you start it the first time. In this case open *System Settings -> Privacy & Security*, scroll down to the message about MIOS_Studio and click on *Open Anyway*. This has to be done only once for each downloaded version.

**Note for Linux users:** unpack the package into a folder of your choice, open a terminal in this folder and enter `./install_desktop.sh` to add MIOS Studio to the application menu. Thereafter you can also pin it to the Ubuntu Dock: start MIOS Studio, right-click on the icon in the dock and select *Pin to Dash*. Please enter the command again if you've moved the folder. `./install_desktop.sh --uninstall` removes the menu entry.

Older versions:
- [MIOS_Studio_2_4_9 for 64bit Win7/Win10/Win11](mios_studio/MIOS_Studio_2_4_9.zip)
- [MIOS_Studio_2_4_9_r3 for MacOS 10.9 (Mavericks) and higher, compatible with Intel and Apple Silicon](mios_studio/MIOS_Studio_2_4_9_r3.app.zip)
- [MIOS_Studio_2_4_9 for 64bit Linux (compiled under Ubuntu 18.04)](mios_studio/MIOS_Studio_2_4_9.tar.gz)
- [MIOS_Studio_2_4_8 for Win7/Win10](mios_studio/MIOS_Studio_2_4_8.zip)
- [MIOS_Studio_2_4_8 for 64bit MacOS 10.8 (Mountain Lion)](mios_studio/MIOS_Studio_2_4_8.app.zip)
- [MIOS_Studio_2_4_8 for Linux (compiled under Ubuntu)](mios_studio/MIOS_Studio_2_4_8.tar.gz)

## Source Code

The source code is available in the <a href="https://github.com/midibox/mios32/tree/master/tools/mios_studio" target="_blank">GIT Repository</a>. It requires JUCE 7.0.8 to compile, which can be downloaded from the <a href="https://github.com/juce-framework/JUCE/releases" target="_blank">JUCE release page</a>. The build steps for MacOS, Linux and Windows are described in the <a href="https://github.com/midibox/mios32/blob/master/tools/mios_studio/README.md" target="_blank">README.md</a> file.

## Known Issues

Firstly it should be highlighted, that the Juce based MIOS Studio 2 solved all MIDI uploading issues of V1 which were mainly related to the MIDI API of Java implemented by Sun and Apple (or third party vendors)!

Currently there are following known issues:
- **MacOS:** MIOS Studio is blocked when it's started the first time, because the application isn't signed with an Apple developer certificate.\
  **Workaround:** open *System Settings -> Privacy & Security*, scroll down to the message about MIOS_Studio and click on *Open Anyway* (see also the note in the [Download](#download) section).
- **Windows7 64bit:** the SysEx communication gets stucked if a MIOS32 core opens more than one USB port (like MIDIbox SEQ V4).\
  **Workarounds** ensure that your are using MIOS32 Bootloader V1.010 or higher, and install the [GM5 device driver](mios32_download.html). Alternatively you could install the Korg USB driver as reported <a href="https://forum.midibox.org/t/alternative-usb-midi-driver-for-windows-7-64bit/15812" target="_blank">here</a>, but the GM5 driver seems to be better.

<!-- FOOTER -->
