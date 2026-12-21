#!/usr/bin/env python3
# Generates the MIOS8 software architecture infographic (inline SVG) for ucapps/mios8_c.md,
# in the same style as the MIOS32 diagram in ucapps/mios32_c.md (CSS classes ".arch ..." of ucapps.css).
#
#   python3 mios8_arch.py            print the <div class="arch"> block
#   python3 mios8_arch.py --update   replace the block in ucapps/mios8_c.md of this repository
import html, sys, pathlib
GH = "https://github.com/midibox/mios8/tree/master/"
W = 872           # width of the bands
CW = 7.25         # width of a monospace character (12px)
out = []
def e(s): return html.escape(s, quote=False)
def o(s): out.append(s)

def chip_w(label): return round(len(label) * CW + 16)

def chip(x, y, label, col, cls="chip", dashed=False):
    w = chip_w(label)
    extra = ' stroke-dasharray="4 3"' if dashed else ''
    o(f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="4" class="{cls}" stroke="{col}"{extra}/>')
    o(f'<text x="{x + w/2:.0f}" y="{y+16}" class="c" text-anchor="middle">{e(label)}</text>')
    return w

def chips(x0, y, labels, col, xmax, dashed=(), strong=()):
    x = x0
    for l in labels:
        w = chip_w(l)
        if x + w > xmax:
            x = x0; y += 30
        chip(x, y, l, col, "chip s" if l in strong else "chip", l in dashed)
        x += w + 6
    return y + 24

def band(y, h, col, title, path=None, x=0, w=W):
    o(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" class="band"/>')
    o(f'<rect x="{x}" y="{y}" width="6" height="{h}" rx="3" fill="{col}"/>')
    o(f'<text x="{x+20}" y="{y+26}" class="t">{e(title)}</text>')
    if path:
        tx = x + 20 + round(len(title) * 9.6) + 14
        o(f'<a href="{GH}{path.rstrip("/")}" target="_blank">')
        o(f'<text x="{tx}" y="{y+26}" class="p">{e(path)}</text>')
        o('</a>')

def desc(x, y, lines):
    for i, l in enumerate(lines):
        o(f'<text x="{x}" y="{y + i*18}" class="d">{e(l)}</text>')

def sub(x, y, w, h, path, note):
    o(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" class="sub"/>')
    o(f'<a href="{GH.replace("/tree/", "/blob/")}{path}" target="_blank">')
    o(f'<text x="{x+12}" y="{y+22}" class="p">{e(path.split("/")[-1])}</text>')
    o('</a>')
    o(f'<text x="{x+12 + round(len(path.split("/")[-1])*CW) + 10}" y="{y+22}" class="d">{e(note)}</text>')

def row(x, y, label, text, col, lw):
    o(f'<rect x="{x}" y="{y}" width="{lw}" height="24" rx="4" class="chip" stroke="{col}"/>')
    o(f'<text x="{x + lw/2:.0f}" y="{y+16}" class="c" text-anchor="middle">{e(label)}</text>')
    o(f'<text x="{x + lw + 10}" y="{y+16}">{e(text)}</text>')

# ---------------------------------------------------------------- application
APP = "#9bb21e"
y = 0
hooks = ["USER_Init", "USER_Tick", "USER_Timer", "USER_DISPLAY_Init", "USER_DISPLAY_Tick",
         "USER_MPROC_NotifyReceivedEvent", "USER_MPROC_NotifyFoundEvent", "USER_MPROC_NotifyTimeout",
         "USER_MPROC_NotifyReceivedByte", "USER_MIDI_NotifyRx", "USER_MIDI_NotifyTx",
         "USER_DIN_NotifyToggle", "USER_ENC_NotifyChange", "USER_AIN_NotifyChange",
         "USER_SR_Service_Prepare", "USER_SR_Service_Finish"]
isr = {"USER_Timer", "USER_MIDI_NotifyRx", "USER_MIDI_NotifyTx", "USER_SR_Service_Prepare", "USER_SR_Service_Finish"}
body = []
h_app = 0
mark = len(out)
band(y, 0, APP, "Application", "apps/templates/asm_skeleton/")
desc(20, y+46, ["Your code: main.asm implements the USER_* hooks, app_defines.h holds the variables, mios_tables.inc the",
                "MIDI trigger and encoder tables. C applications start from sdcc_skeleton/, the mios_wrapper module links the hooks to C."])
yb = chips(20, y+86, hooks, APP, W-20, dashed=isr, strong={"USER_Init"})
o(f'<rect x="20" y="{yb+12}" width="26" height="14" rx="3" class="chip" stroke="{APP}" stroke-dasharray="4 3"/>')
o(f'<text x="54" y="{yb+24}" class="d">called from an interrupt: keep it short, use FSR2 and IRQ_TMPx</text>')
h_app = yb + 40 - y
out[mark] = out[mark].replace('height="0"', f'height="{h_app}"')
out[mark+1] = out[mark+1].replace('height="0"', f'height="{h_app}"')
y += h_app + 14

# ---------------------------------------------------------------- fixed entry points
FIX = "#13958f"
h = 150
band(y, h, FIX, "Fixed Entry Points")
o(f'<text x="200" y="{y+26}" class="d">never move, so that applications run with every MIOS8 version</text>')
sub(20, y+40, 414, h-56, "mios/mios__vectors.inc", "0x2C00: MIOS_* functions")
desc(32, y+86, ["jump table with 178 entries, one per MIOS_*",
                "function, e.g. MIOS_MIDI_TxBufferPut,",
                "MIOS_LCD_PrintString, MIOS_DOUT_PinSet"])
sub(446, y+40, 410, h-56, "mios/user_vectors.inc", "0x3000: USER_* hooks")
desc(458, y+86, ["MIOS calls the hooks of the application here;",
                 "mios_tables.inc: MIDI trigger table at 0x3080,",
                 "encoder table at 0x3280, application from 0x3300"])
y += h + 14

# ---------------------------------------------------------------- kernel
KER = "#1d6f9a"
h = 282
band(y, h, KER, "MIOS8 Kernel", "mios/")
desc(20, y+46, ["Hand-optimized assembler. mios_reset.inc at 0x0400 is the entry after the bootloader, mios_startup.inc clears the RAM,",
                "initializes ports and modules, calls USER_Init() and enters the main loop. Everything else runs in the main loop or in interrupts:"])
ys = y + 82
sub(20, ys, 414, h-98, "mios/mios_mainloop.inc", "main loop, endless")
lw = 128
r = ys + 36
for lab, txt in [("MPROC", "MIDI processor → USER_MPROC_*()"),
                 ("DIN", "button changes → USER_DIN_NotifyToggle()"),
                 ("AIN", "pots/faders → USER_AIN_NotifyChange()"),
                 ("ENC", "encoders → USER_ENC_NotifyChange()"),
                 ("DISPLAY", "messages → USER_DISPLAY_Init/Tick()"),
                 ("USER_Tick()", "nothing else to do")]:
    row(32, r, lab, txt, KER, 104); r += 24
sub(446, ys, 410, h-98, "mios/mios_isr.inc", "interrupts")
r = ys + 36
for lab, txt in [("Timer0", "every 100 µs: AIN scan, motorfaders"),
                 ("Timer1", "every 1 ms: SRIO scan, encoders,"),
                 ("", "→ USER_SR_Service_Prepare/Finish()"),
                 ("Timer3", "user period → USER_Timer()"),
                 ("UART", "MIDI In/Out buffers"),
                 ("", "→ USER_MIDI_NotifyRx/Tx()")]:
    if lab:
        row(458, r, lab, txt, KER, 64)
    else:
        o(f'<text x="{458+64+10}" y="{r+16}">{e(txt)}</text>')
    r += 24
y += h + 14

# ---------------------------------------------------------------- modules
MOD = "#1d7a4c"
mods = ["MIDI", "MPROC", "SRIO", "DIN", "DOUT", "ENC", "AIN", "MF", "LCD", "CLCD", "GLCD0", "MLCD",
        "DISPLAY", "TIMER", "DELAY", "EEPROM", "BANKSTICK", "IIC", "FLASH", "SYSTEM", "HLP"]
mark = len(out)
band(y, 0, MOD, "MIOS8 Modules", "mios/")
desc(20, y+46, ["One mios_<module>.inc per function group. All functions are named MIOS_<MODULE>_<Function>, e.g. MIOS_MIDI_TxBufferPut,",
                "MIOS_DOUT_PinSet, MIOS_LCD_PrintString; the C names are the same (cmios.h)."])
yb = chips(20, y+86, mods, MOD, W-20)
h = yb + 16 - y
out[mark] = out[mark].replace('height="0"', f'height="{h}"')
out[mark+1] = out[mark+1].replace('height="0"', f'height="{h}"')
y += h + 14

# ---------------------------------------------------------------- memory map
MEM = "#a5793a"
h = 118
band(y, h, MEM, "Flash Memory Map")
o(f'<text x="196" y="{y+26}" class="d">shown for a PIC18F452 (32 KB), on PICs with more flash the application area is larger</text>')
segs = [("0x0000", "Bootloader", 86), ("0x0400", "MIOS8 kernel and modules", 214), ("0x2C00", "MIOS vectors", 108),
        ("0x3000", "USER vectors", 108), ("0x3080", "tables", 62), ("0x3300", "Application", 170), ("0x7CFC", "GLCD font", 80)]
x = 20; yy = y + 58
for addr, lab, w in segs:
    col = {"Application": APP, "USER vectors": FIX, "MIOS vectors": FIX, "tables": APP, "Bootloader": "#5d6b78",
           "GLCD font": MOD}.get(lab, KER)
    o(f'<rect x="{x}" y="{yy}" width="{w-2}" height="28" rx="4" class="fam" fill="{col}"/>')
    o(f'<text x="{x + (w-2)/2:.0f}" y="{yy+18}" class="c f" text-anchor="middle">{e(lab)}</text>')
    o(f'<text x="{x}" y="{yy-6}" class="c">{addr}</text>')
    x += w
o(f'<text x="{x-2}" y="{yy+44}" class="c" text-anchor="end">0x7FFF</text>')
o(f'<text x="20" y="{yy+48}" class="d">The bootloader allows to upload MIOS8 and the application via MIDI (SysEx), e.g. with MIOS Studio.</text>')
y += h + 14

# ---------------------------------------------------------------- hardware
h = 64
o(f'<rect x="0" y="{y}" width="{W}" height="{h}" rx="8" fill="#5d6b78"/>')
o(f'<text x="20" y="{y+26}" class="t w">Hardware</text>')
o(f'<a href="https://www.ucapps.de/mbhp_core.html"><text x="20" y="{y+47}" class="d w">MBHP_CORE module</text></a>')
for i, (a, b) in enumerate([("PIC18F452", "32 KB flash"), ("PIC18F4520", "32 KB flash"),
                            ("PIC18F4620", "64 KB flash"), ("PIC18F4682", "80 KB flash, CAN"), ("PIC18F4685", "96 KB flash, CAN")]):
    x = 220 + i * 128
    o(f'<text x="{x}" y="{y+28}" class="c w b">{a}</text>')
    o(f'<text x="{x}" y="{y+46}" class="c w">{b}</text>')
y += h
H = y

# ---------------------------------------------------------------- arrows
o(f'<line x1="902" y1="20" x2="902" y2="{H-108}" stroke="{KER}" stroke-width="3"/>')
o(f'<path d="M894,{H-110} L902,{H-98} L910,{H-110} Z" fill="{KER}"/>')
o(f'<text x="895" y="{H/2:.0f}" class="a" text-anchor="middle" transform="rotate(-90 895 {H/2:.0f})">calls MIOS_*() functions via the vectors</text>')
o(f'<line x1="938" y1="{H-20}" x2="938" y2="30" stroke="{APP}" stroke-width="3"/>')
o(f'<path d="M930,32 L938,20 L946,32 Z" fill="{APP}"/>')
o(f'<text x="931" y="{H/2:.0f}" class="a" text-anchor="middle" transform="rotate(-90 931 {H/2:.0f})">events → USER_*() hooks</text>')

svg = [f'<svg viewBox="0 0 960 {H}" width="960" height="{H}" role="img" aria-labelledby="arch8-title arch8-desc" xmlns="http://www.w3.org/2000/svg">',
       '<title id="arch8-title">MIOS8 software architecture</title>',
       '<desc id="arch8-desc">Layers from top to bottom: application (apps/templates/asm_skeleton) with the USER_* hooks, '
       'fixed entry points (MIOS function vectors at 0x2C00, user vectors at 0x3000), MIOS8 kernel with main loop and interrupts, '
       'MIOS8 modules, flash memory map, and the PIC18F hardware of the MBHP_CORE module. The application calls MIOS_* functions, '
       'MIOS8 calls the USER_* hooks on events.</desc>'] + out + ['</svg>']
block = '<div class="arch">\n' + '\n'.join(svg) + '\n</div>'
if "--update" in sys.argv:
    md = pathlib.Path(__file__).resolve().parents[3] / "ucapps" / "mios8_c.md"
    s = md.read_text()
    i = s.index('<div class="arch">')
    j = s.index('</div>', s.index('</svg>', i)) + len('</div>')
    md.write_text(s[:i] + block + s[j:])
    print(f"updated {md}")
else:
    print(block)
