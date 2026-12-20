<!-- HEADER 3 Short MPASM Guide -->

# A short MPASM Guide

---

**Note:** The usage of MPASM is expired, all MIOS applications have to be compiled with [GPASM](howto_tools_gpasm.html) now!

---

MPASM is part of MPLAB IDE, a free available toolchain provided by <a href="https://www.microchip.com" target="_blank">Microchip</a>, the manufacturer of the PIC microcontroller. Every time when you change the source code of a MIOS application, it has to be reassembled and converted to a .hex file - here a step by step guide:
<table align="CENTER" cellspacing="20" cellpadding="0">
  <tr>
    <td><a href="https://www.microchip.com/stellent/idcplg?IdcService=SS_GET_PAGE&nodeId=1406&dDocName=en019469&part=SW007002" target="_blank"><img src="images/microchip.gif" width="160" height="60" alt="Link to the microchip.com"></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Download the MPLAB IDE development environment if it isn't installed on your computer.<br>
        <a href="https://ww1.microchip.com/downloads/en/DeviceDoc/mp760a.zip">Here a direct link to version 7.60a</a></span></td>
  </tr>
  <tr>
    <td><a href="howto_tools/mpasm2.gif"><img src="howto_tools/mpasm2.gif" width="160" alt="Open your favourite text editor in order to edit the source files."></a></td>
    <td class="gap"></td>
    <td><span class="NORM">Open your favourite text editor in order to edit the source files. This is a snapshot of Emacs, my preferred editor under Windows and Unix. However, not everybody finds it userfriendly - it's one of the most powerful editors (with integrated programming language and endless extensions like HTML browser, mail, newsreader, games ;-), but requires a lot of practice before it can be used efficiently. The windows version can be downloaded from here: <a href="https://www.gnu.org/software/emacs/windows/ntemacs.html" target="_blank">emacs@Win</a>.<br>A good alternative editor for Windows (only) is <a href="https://www.ultraedit.com/" target="_blank">Ultraedit</a> or the integrated editor of <a href="howto_tools_mplab.html">MPLAB</a>.</span></td>
  </tr>
  <tr>
    <td><a href="howto_tools/mpasm4.gif"><img src="howto_tools/mpasm4.gif" width="160" alt="After changes have been made in the source code, you have to open the MPASM assembler."></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> After changes have been made in the source code, you have to open the MPASM assembler. It's located in the MCHIP_Tools directory of MPLAB<br>
        Select the .asm file which should be built and click on the "Assemble" button. The output file will get the same name with .hex extension.</span></td>
  </tr>
  <tr>
    <td><a href="mios/mios_studio8.gif"><img src="mios/mios_studio8_small.gif" width="160" height="128" alt="If the assembler notified no errors (), the new .hex file can now be uploaded by using MIOS Studio (see also this page)."></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> If the assembler notified no errors (*), the new .hex file can now be uploaded by using MIOS Studio (see also <a href="mios_bootstrap_newbies.html">this page</a>).</span></td>
  </tr>
</table>

(\*) If MPASM notifies errors or warnings, the .hex file will NOT be updated! In such a case have a look into the .err file (e.g. main.err) which contains all messages and references to the incorrect parts of the code. You could also check the .lst file (e.g. main.lst) which contains the whole listing - plus errors and warnings.
If you assembled "main.asm", the name of the error file is "main.err". Or if you assembled "setup_8580.asm", the filename is "setup_8580.err", etc...\
A typical, and very annoying error is the one which happens, when the path to the source file is longer than 64 characters. It isn't clear to me why MPLAB still works with limitations of the Win3.1 world... the only workaround is to move the source directory to an upper path, e.g. into a separate C:\\mios directory.

---

**Note:** The usage of MPASM is expired, all MIOS applications have to be compiled with [GPASM](howto_tools_gpasm.html) now!

---

<!-- FOOTER -->
