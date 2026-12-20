<!-- HEADER 3 MIDIbox NG User Manual --- Source Code and "Complete Documentation" -->

**[Back to main page...](midibox_ng_manual.html)**

# MIDIbox NG

# User Manual --- Source Code and "Complete Documentation"

The source code of MIDIbox NG is available in the <a href="https://github.com/midibox/mios32/tree/master/apps/controllers/midibox_ng_v1" target="_blank">GIT Repository</a> and can be downloaded with:
<div><pre style="margin-left:50px">
git clone ssh://git@github.com/midibox/mios32
</pre></div>

Informations about the precompiled gcc toolchain and installation instructions can be found on following Wiki pages:
- <a href="http://www.midibox.org/dokuwiki/doku.php?id=windows_mios32_toolchain_core" target="_blank">Windows</a>
- <a href="http://www.midibox.org/dokuwiki/doku.php?id=macos_mios32_toolchain_core" target="_blank">MacOS</a>
- <a href="http://www.midibox.org/dokuwiki/doku.php?id=linux_mios32_toolchain_core" target="_blank">Linux</a>

Further background informations about the programming model of [MIOS32](mios.html) can be found [in this tutorial](mios32_c.html).

## Doxygen Documentation

A <a href="http://www.doxygen.org" target="_blank">Doxygen</a> based documentation of the whole application is available <a href="midibox_ng/doxygen/group___m_i_o_s32___a_p_p.html" target="_blank">here</a>

Interesting entry points:
- <a href="midibox_ng/doxygen/group___m_i_o_s32___a_p_p.html#gae7458e672bb1ab33fc4642f9e6071754" target="_blank">What happens if a MIDI event is received</a>
- <a href="midibox_ng/doxygen/group___m_b_n_g___e_v_e_n_t.html#ga8a31dd9e1dc58602f773215e1081861f" target="_blank">What happens if SysEx data is received</a>
- <a href="midibox_ng/doxygen/group___m_i_o_s32___a_p_p.html#gac778e159a2dcf257895d21aed25ef8b0" target="_blank">What happens if a Button is toggled</a>
- <a href="midibox_ng/doxygen/group___m_i_o_s32___a_p_p.html#gafeb46f3b9435e5e2db40eb9606706e29" target="_blank">What happens if an Encoder is moved</a>
- <a href="midibox_ng/doxygen/group___m_i_o_s32___a_p_p.html#ga8c1bd70b06e0eb0f325bc86cdb6ce3b0" target="_blank">What happens if a Pot connected to J5 is moved </a>
- <a href="midibox_ng/doxygen/group___m_b_n_g___a_i_n_s_e_r.html#gaa1a1b04d8b75bbd03024ce7ee23a7ce1" target="_blank">What happens if a Pot connected to an AINSER module is moved</a>
- <a href="midibox_ng/doxygen/group___m_b_n_g___m_f.html#gac2c7cd2fac1a594d881d0af5d74268b2" target="_blank">What happens if a Motorfader is moved</a>
- <a href="midibox_ng/doxygen/group___m_b_n_g___d_o_u_t.html#ga295bd99d89d38d73a222bb6380ad2567" target="_blank">What happens if a value is sent to a DOUT output</a>
- <a href="midibox_ng/doxygen/group___m_b_n_g___c_v.html#ga7859260ab0a538b465a6630c812860e1" target="_blank">What happens if a value is sent to a CV output</a>
- <a href="midibox_ng/doxygen/structmbng__event__item__t.html" target="_blank">Structure Members of an EVENT item</a>

Feel free to explore the remaining <a href="midibox_ng/doxygen/modules.html" target="_blank">Code Modules</a>!

<!-- FOOTER -->
