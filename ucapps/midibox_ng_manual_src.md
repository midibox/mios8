<!-- HEADER 3 MIDIbox NG User Manual --- Source Code and "Complete Documentation" -->

**[Back to main page...](midibox_ng_manual.html)**

# MIDIbox NG

# User Manual --- Source Code and "Complete Documentation"

The source code of MIDIbox NG is available in the <a href="https://github.com/midibox/mios32/tree/master/apps/controllers/midibox_ng_v1" target="_blank">GIT Repository</a> and can be downloaded with:
<div><pre style="margin-left:50px">
git clone ssh://git@github.com/midibox/mios32
</pre></div>

Informations about the precompiled gcc toolchain and installation instructions can be found on following Wiki pages:
- <a href="https://www.midibox.org/dokuwiki/doku.php?id=windows_mios32_toolchain_core" target="_blank">Windows</a>
- <a href="https://www.midibox.org/dokuwiki/doku.php?id=macos_mios32_toolchain_core" target="_blank">MacOS</a>
- <a href="https://www.midibox.org/dokuwiki/doku.php?id=linux_mios32_toolchain_core" target="_blank">Linux</a>

Further background informations about the programming model of [MIOS32](mios.html) can be found [in this tutorial](mios32_c.html).

## Source Code

The source code of the whole application is available <a href="https://github.com/midibox/mios32/tree/master/apps/controllers/midibox_ng_v1/src" target="_blank">on GitHub</a>. The functions are documented with <a href="https://www.doxygen.org" target="_blank">Doxygen</a> comments.

Interesting entry points:
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/src/app.c#L455" target="_blank">What happens if a MIDI event is received</a>
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/src/mbng_event.c#L4776" target="_blank">What happens if SysEx data is received</a>
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/src/app.c#L618" target="_blank">What happens if a Button is toggled</a>
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/src/app.c#L631" target="_blank">What happens if an Encoder is moved</a>
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/src/app.c#L646" target="_blank">What happens if a Pot connected to J5 is moved </a>
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/src/mbng_ainser.c#L48" target="_blank">What happens if a Pot connected to an AINSER module is moved</a>
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/src/mbng_mf.c#L196" target="_blank">What happens if a Motorfader is moved</a>
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/src/mbng_dout.c#L78" target="_blank">What happens if a value is sent to a DOUT output</a>
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/src/mbng_cv.c#L192" target="_blank">What happens if a value is sent to a CV output</a>
- <a href="https://github.com/midibox/mios32/blob/master/apps/controllers/midibox_ng_v1/src/mbng_event.h#L379" target="_blank">Structure Members of an EVENT item</a>

Feel free to explore the remaining <a href="https://github.com/midibox/mios32/tree/master/apps/controllers/midibox_ng_v1/src" target="_blank">source files</a>!

<!-- FOOTER -->
