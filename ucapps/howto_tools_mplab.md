<!-- HEADER 3 Short MPLAB Guide -->

# A short MPLAB Guide

---

**Note:** The usage of MPASM is expired, all MIOS applications have to be compiled with [GPASM](howto_tools_gpasm.html) now!

---

MPLAB IDE is a free available toolchain provided by <a href="https://www.microchip.com" target="_blank">Microchip</a>, the manufacturer of the PIC microcontroller. Every time when you change the source code of a MIOS application, it has to be reassembled and converted to a .syx file. You can either use the minimal MPASM assembler like described [here](howto_tools_mpasm.html), or you can edit and assemble the project within the integrated development environment.
<table align="CENTER" cellspacing="20" cellpadding="0">
  <tr>
    <td><a href="https://www.microchip.com/stellent/idcplg?IdcService=SS_GET_PAGE&nodeId=1406&dDocName=en019469&part=SW007002" target="_blank"><img src="images/microchip.gif" width="160" height="60" alt="Link to the microchip.com"></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Download the MPLAB IDE development environment if it isn't installed on your computer.</span></td>
  </tr>
  <tr>
    <td><a href="https://www.perl.com" target="_blank"><img src="images/lcamel.gif" width="72" height="81" alt="Link to the perl.com"></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Download perl if it isn't installed on your computer.<br>Unix users: it comes mostly with your distribution.<br>Windows users: take <a href="https://www.activestate.com/products/perl/" target="_blank">Active Perl</a>.<br>Mac users: take <a href="http://www.macperl.com/" target="_blank">MacPerl</a></span></td>
  </tr>
  <tr>
    <td><a href="howto_tools/mplab1.gif"><img src="howto_tools/mplab1.gif" width="160" alt="Start MPLAB and open a project."></a></td>
    <td class="gap"></td>
    <td><span class="NORM">Start MPLAB and open a project.</span></td>
  </tr>
  <tr>
    <td><a href="howto_tools/mplab2.gif"><img src="howto_tools/mplab2.gif" width="160" alt="Change to the directory where the application is located and click on the .mcp file."></a></td>
    <td class="gap"></td>
    <td><span class="NORM">Change to the directory where the application is located and click on the .mcp file.</span></td>
  </tr>
  <tr>
    <td><a href="howto_tools/mplab3.gif"><img src="howto_tools/mplab3.gif" width="160" alt="The source code will appear in the project view (Note: the main parts of the code is located in various .inc files, which..."></a></td>
    <td class="gap"></td>
    <td><span class="NORM">The source code will appear in the project view (Note: the main parts of the code is located in various .inc files, which have to be added to this window manually.</span></td>
  </tr>
  <tr>
    <td><a href="howto_tools/mplab4.gif"><img src="howto_tools/mplab4.gif" width="160" alt="You can use the integrated editor to make changes in the code."></a></td>
    <td class="gap"></td>
    <td><span class="NORM">You can use the integrated editor to make changes in the code.<br>Press the F10 key (or click on the the build icon at the toolbar) to build the project.</span></td>
  </tr>
  <tr>
    <td><a href="mios/mios_studio8.gif"><img src="mios/mios_studio8_small.gif" width="160" height="128" alt="If the assembler notified no errors, the new .hex file can now be uploaded by using MIOS Studio (see also this page)."></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> If the assembler notified no errors, the new .hex file can now be uploaded by using MIOS Studio (see also <a href="mios_bootstrap_newbies.html">this page</a>).</span></td>
  </tr>
</table>

---

**Note:** The usage of MPASM is expired, all MIOS applications have to be compiled with [GPASM](howto_tools_gpasm.html) now!

---

<!-- FOOTER -->
