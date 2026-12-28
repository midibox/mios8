# AI generated bassline and drum banks

Two patch banks for MIDIbox SID V2 which are made to be played together:

| File | Bank | Content |
|---|---|---|
| `bank2__tk2_soundbank_filled_with_ai_v2.syx` | B | B002-B041: basslines by Thorsten Klose, unchanged from `bank2__tk2_soundbank.syx`. B042-B128: AI generated basslines |
| `bank6__ai_drums.syx` | F | F002-F128: AI generated drum patches, one for each bassline |

**Bassline Bxxx and drum patch Fxxx with the same number belong together.** Example: B044 "Wet Machine" and F044 "Wet Machine DR".

B001 (Lead Patch) and F001 (Drum Kit) are only init patches.

The style is 1990s to early 2000s dance music, intended for about 125 BPM. For a graphical view of all sequences and parameters, open the `.html` file with the same name as the bank in a web browser.

## Quick start

1. Upload both banks as described in [README.md](README.md). They replace the content of banks B and F. Bank F is the sixth BankStick, and a bank with 128 patches needs a 64k BankStick.
2. Use two MIDIbox SID cores, one for the bassline patch and one for the drum patch, both synchronised to the same MIDI clock. Each patch uses the left and right SID of its core.
3. Select the same patch number in bank B and bank F, and start the clock.
4. Switch the sequences while playing, see below.

## Bassline patches

| Sequences | Used for |
|---|---|
| 1-4 | First bassline (left SID), usually getting busier from 1 to 4 |
| 5-8 | Second bassline (right SID), usually a higher counter melody |

The following applies to B042-B128:

- Both basslines start immediately, with sequence 1 and 5.
- Each patch stays in one scale. Every sequence 1-4 can be combined with every sequence 5-8: notes on the same step are never a semitone or tritone apart.
- Knobs 1-5 control CutOff, Resonance, EnvMod, Decay and Accent, and the stored knob positions match the sound. In B057-B128 they are valid for both basslines, in B042-B056 only for the first one.
- The ADSR bug workaround (CFG menu, `ABW`) is switched on. It is one flag per patch and covers both basslines.

## Drum patches

The ADSR bug workaround (`ABW`) is switched on in all drum patches. All drum patches have the same structure:

| Sequence | Content |
|---|---|
| 1 | Kick and hi-hat, in some styles with snare or clap |
| 2 | Adds snare or clap and a few blips |
| 3 | Full groove with percussion |
| 4 | Like 3, with a fill at the end |
| 5 | Break without kick, or with a single kick on the first step |
| 6 | Second groove |
| 7 | Second groove, full |
| 8 | Peak with crash and fill |

| Track | Sound | Second sound | SID |
|---|---|---|---|
| 1 | Kick | Quiet kick | left |
| 2 | Snare or rim | Clap | right |
| 3 | Closed hi-hat | Open hi-hat | left |
| 4 | Shaker | Ride | right |
| 5 | Percussion | Percussion | left |
| 6 | Blip | Blip | right |
| 7 | Effect | Effect | left |
| 8 | Tom | Crash | right |

- The kick is tuned to the root note of its bassline. Syncopated kicks follow the accents of the bassline, and percussion and blips prefer its gaps.
- Knobs 1-5 control CutOff, Resonance, kick tuning, kick length and open hi-hat length. The filter does not affect kick, snare and clap.
- Kick and snare are on different SIDs. Pan both SIDs to the centre, or use the separate outputs to process them individually.

## Which patches fit together?

The kick column shows the 16 steps of drum sequence 2 (`x` = kick, including quiet ones).

A bassline can also be combined with other drum patches of the same style. For the best result choose one with the same root note, since the kick is tuned to it.

### 002-041: basslines by Thorsten Klose

The style names the drum groove which was chosen for the bassline. The root is the most frequent note of the first bassline.

| No. | Bassline (B) | Root | Drums (F) | Drum style | Kick |
|---|---|---|---|---|---|
| 002 | Bassline 3_1 | D# | Bassline 3_1 DR | Trance | `x--- x--- x--- x---` |
| 003 | Bassline 3_2 | D# | Bassline 3_2 DR | Trance | `x--- x--x x--- x-x-` |
| 004 | Bassline 4_1 | D# | Bassline 4_1 DR | Breaks | `x-x- ---- --x- -x--` |
| 005 | Bassline 4_2 | D# | Bassline 4_2 DR | Detroit | `x--- x--- x--- x---` |
| 006 | Bassline 4_3 | D# | Bassline 4_3 DR | Garage | `x--- ---- --x- ----` |
| 007 | Bassline 5 | C# | Bassline 5 DR | Acid | `x--- x--x x--- x-x-` |
| 008 | Bassline 6 | D# | Bassline 6 DR | Acid | `x--- x-x- x--- x---` |
| 009 | Bassline 7 | D# | Bassline 7 DR | Dark | `x-x- ---x --x- ----` |
| 010 | Bassline 8 | G# | Bassline 8 DR | Techno | `x--- x--x x--- x-x-` |
| 011 | Bassline 9 | A | Bassline 9 DR | Techno | `x--- x--- x--x x---` |
| 012 | Bassline 10 | A | Bassline 10 DR | Trance | `x--- x--- x--- x-x-` |
| 013 | Bassline 11 | C# | Bassline 11 DR | Detroit | `x--- x--- x--- x-x-` |
| 014 | Bassline 12 | F | Bassline 12 DR | Techno | `x--- x--- x--- x---` |
| 015 | Bassline 13 | D# | Bassline 13 DR | House | `x--- x--- x--- x--x` |
| 016 | Bassline 14 | F | Bassline 14 DR | Acid | `x--- x--- x--- x---` |
| 017 | Bassline 15 | D | Bassline 15 DR | Miami electro | `x--x ---- x-x- -x--` |
| 018 | Bassline 16 | D | Bassline 16 DR | Trance | `x--x x--- x--- x---` |
| 019 | Bassline 17 | D# | Bassline 17 DR | Acid | `x--- x--- x--x x---` |
| 020 | Bassline 18 | D# | Bassline 18 DR | Wet acid | `x--- x--x x--- x-x-` |
| 021 | Bassline 19 | C | Bassline 19 DR | Minimal | `x--- x--- x--x x---` |
| 022 | Bassline 20 | G | Bassline 20 DR | Breaks | `x--- ---x -xx- ----` |
| 023 | Bassline 21 | B | Bassline 21 DR | Wet acid | `x--- x--- x--x x---` |
| 024 | Bassline 22 | G | Bassline 22 DR | Electroclash | `x--x --x- --x- ----` |
| 025 | Bassline 23 | A | Bassline 23 DR | Detroit | `x--- x-x- x--- x---` |
| 026 | Bassline 24 | F# | Bassline 24 DR | Dark | `x-x- ---x --x- ----` |
| 027 | Bassline 24_2 | F# | Bassline 24_2 DR | Techno | `x--- x-x- x--- x---` |
| 028 | Bassline 25 | F# | Bassline 25 DR | House | `x--- x-x- x--- x---` |
| 029 | Bassline 26 | F# | Bassline 26 DR | Trance | `x--- x--x x--- x-x-` |
| 030 | Bassline 27 | D | Bassline 27 DR | Techno | `x--x x--- x--- x---` |
| 031 | Bassline 28 | D | Bassline 28 DR | Acid | `x--- x--- x--- x---` |
| 032 | Bassline 29 | D# | Bassline 29 DR | Electroclash | `x--- x--- x--- x---` |
| 033 | Bassline 30 | E | Bassline 30 DR | Minimal | `x--- x--- x--- x---` |
| 034 | Bassline 31 | F | Bassline 31 DR | Acid | `x--- x-x- x--- x---` |
| 035 | Bassline 32 | F | Bassline 32 DR | Detroit | `x--- x-x- x--- x---` |
| 036 | Bassline 33 | E | Bassline 33 DR | Trance | `x--- x--- x--- x-x-` |
| 037 | Bassline 34 | F | Bassline 34 DR | House | `x--- x-x- x--- x---` |
| 038 | Bassline 35 | F | Bassline 35 DR | Electroclash | `x--x ---- x-x- ----` |
| 039 | Bassline 36 | G | Bassline 36 DR | Breaks | `x-x- ---x -xx- --x-` |
| 040 | Bassline 37 | B | Bassline 37 DR | Goa | `x--- x-x- x--- x---` |
| 041 | Bassline 38 | A# | Bassline 38 DR | Techno | `x--- x-x- x--- x---` |

### 042-056: mixed styles

| No. | Bassline (B) | Scale | First bassline | Second bassline | Drums (F) | Drum style | Kick |
|---|---|---|---|---|---|---|---|
| 042 | Silver Box | F# minor | acid saw | high acid saw | Silver Box DR | Acid | `x--- x--- x--- x---` |
| 043 | Acid Rain | D minor | bright acid saw | pulse lead with PWM | Acid Rain DR | Acid | `x--x x--- x--- x---` |
| 044 | Wet Machine | F phrygian | acid saw | sync sweep | Wet Machine DR | Wet acid | `x--- x--x x--- x-x-` |
| 045 | Night Shift | B minor | detuned saws | ring modulated bell | Night Shift DR | Detroit | `x--- x--x x--- x-x-` |
| 046 | Two Step Gent | F minor | warm saw + pulse, long slides | organ | Two Step Gent DR | Garage | `x--x ---x --x- ----` |
| 047 | Siren Dub | F# minor | detuned "reese" saws | sync sweep | Siren Dub DR | Breaks | `x-x- ---x -xx- --x-` |
| 048 | Offbeat Horizon | A minor | short rolling saw | pluck | Offbeat Horiz DR | Trance | `x--- x--- x--- x--x` |
| 049 | Full Moon Bus | F phrygian | very short psy saw | sync sweep | Full Moon Bus DR | Goa | `x--x x--- x--- x---` |
| 050 | Chrome Lipstick | D minor | saws in octaves | soft detuned saws | Chrome Lipsti DR | Electroclash | `x--x --x- --x- ----` |
| 051 | Plastic Runway | F minor | saws in octaves | pulse lead with PWM | Plastic Runwa DR | Electroclash | `x--- --x- x--- --x-` |
| 052 | Miami Circuit | A# minor | triangle sub | chip lead with vibrato | Miami Circuit DR | Miami electro | `x--x --x- --x- -x--` |
| 053 | Tiny Rotor | F minor | triangle sub | zap (pitch envelope) | Tiny Rotor DR | Minimal | `x--- x--- x--- x-x-` |
| 054 | Black Escalade | G# phrygian | detuned "reese" saws | dub stab, filter LFO | Black Escalad DR | Dark | `x-x- ---x --x- ----` |
| 055 | Whistle Posse | A# minor | hoover | chip lead with vibrato | Whistle Posse DR | Rave | `x-x- ---x --x- ----` |
| 056 | Kernal Panic | F harm. minor | chip pulse | zap (pitch envelope) | Kernal Panic DR | SID / chip | `x-x- --x- --x- -x--` |

### 057-066: Wet acid

Acid basslines with an oscillator sync lead, all in phrygian (dark, with the note a semitone above the root). Drums: tight four-to-the-floor kick with claps.

| No. | Bassline (B) | Scale | First bassline | Second bassline | Drums (F) | Kick |
|---|---|---|---|---|---|---|
| 057 | Wetter Machine | F phrygian | acid saw | sync sweep | Wetter Machin DR | `x--- x--- x--- x--x` |
| 058 | Damp Circuit | E phrygian | acid saw | sync sweep with PWM | Damp Circuit DR | `x--- x-x- x--- x---` |
| 059 | Liquid Relay | G phrygian | bright acid saw | sync sweep | Liquid Relay DR | `x--- x--x x--- x-x-` |
| 060 | Drip Feed | D# phrygian | acid square | sync sweep | Drip Feed DR | `x--- x-x- x--- x---` |
| 061 | Rain Forest 303 | A phrygian | acid saw | sync + ring modulation | Rain Forest 3 DR | `x--x x--- x--- x---` |
| 062 | Submarine Acid | F# phrygian | bright acid saw | sync sweep | Submarine Aci DR | `x--- x--- x--x x---` |
| 063 | Moist Logic | C phrygian | acid square | sync sweep, filter LFO | Moist Logic DR | `x--- x--- x--x x---` |
| 064 | Hydro Pump | D phrygian | acid saw | sync sweep with PWM | Hydro Pump DR | `x--- x--- x--- x---` |
| 065 | Melting Point | G# phrygian | acid saw | sync sweep, filter LFO | Melting Point DR | `x--- x--- x--- x--x` |
| 066 | Overflow Error | B phrygian | bright acid saw | sync + ring modulation | Overflow Erro DR | `x--- x--- x--- x-x-` |

### 067-074: Acid

Classic resonant acid lines with many slides and accents. Drums: four-to-the-floor kick and offbeat hi-hats.

| No. | Bassline (B) | Scale | First bassline | Second bassline | Drums (F) | Kick |
|---|---|---|---|---|---|---|
| 067 | Gold Box | G minor | acid saw | high acid saw | Gold Box DR | `x--- x-x- x--- x---` |
| 068 | Copper Box | E minor | bright acid saw | high acid saw | Copper Box DR | `x--- x-x- x--- x---` |
| 069 | Acid Drizzle | D minor | bright acid saw | pulse lead with PWM | Acid Drizzle DR | `x--- x--- x--- x-x-` |
| 070 | Acid Umbrella | A minor | acid saw | pulse lead with PWM | Acid Umbrella DR | `x--- x--- x--- x-x-` |
| 071 | Bay Window Acid | C minor | acid square | high acid saw | Bay Window Ac DR | `x--- x--x x--- x-x-` |
| 072 | Transistor Kiss | F minor | acid saw | soft detuned saws | Transistor Ki DR | `x--x x--- x--- x---` |
| 073 | Bitter Lemon | C# minor | acid saw, filter LFO | high acid saw | Bitter Lemon DR | `x--x x--- x--- x---` |
| 074 | Knob Twister | A# minor | acid saw | ring modulated bell | Knob Twister DR | `x--x x--- x--- x---` |

### 075-080: Detroit

Detuned saws with octave jumps and warm counter melodies. Drums: four-to-the-floor kick with claps.

| No. | Bassline (B) | Scale | First bassline | Second bassline | Drums (F) | Kick |
|---|---|---|---|---|---|---|
| 075 | Late Tram | B minor | detuned saws | ring modulated bell | Late Tram DR | `x--- x--- x--- x---` |
| 076 | Third Shift | A minor | detuned saws | ring modulated bell | Third Shift DR | `x--- x-x- x--- x---` |
| 077 | Assembly Line | F dorian | detuned saws | organ | Assembly Line DR | `x--- x-x- x--- x---` |
| 078 | Cable Street | D minor | detuned saws | pluck | Cable Street DR | `x--- x-x- x--- x---` |
| 079 | River Rouge | G dorian | detuned saws | soft detuned saws | River Rouge DR | `x--- x--x x--- x-x-` |
| 080 | Moon Over Eight | C# minor | detuned saws | ring modulated bell | Moon Over Eig DR | `x--- x--- x--x x---` |

### 081-086: Garage

Sparse, syncopated basslines with long slides. Drums: two-step kick and shuffling hi-hats.

| No. | Bassline (B) | Scale | First bassline | Second bassline | Drums (F) | Kick |
|---|---|---|---|---|---|---|
| 081 | Three Step Gent | G minor | warm saw + pulse, long slides | organ | Three Step Ge DR | `x--- ---- --x- ----` |
| 082 | Velvet Rope | E minor | warm saw + pulse, long slides | organ | Velvet Rope DR | `x--- ---x --x- ----` |
| 083 | Champagne Bus | A# minor | warm saw + pulse, long slides | pluck | Champagne Bus DR | `x--- ---x --x- ----` |
| 084 | Pirate Aerial | F# minor | warm saw + pulse, long slides | organ | Pirate Aerial DR | `x--- ---x -xx- ----` |
| 085 | Bass Bin Romance | C minor | triangle sub | organ | Bass Bin Roma DR | `x--- ---x --x- ----` |
| 086 | Night Bus Skip | D minor | warm saw + pulse, long slides | ring modulated bell | Night Bus Ski DR | `x--- ---x --x- ----` |

### 087-092: Breaks

Heavy basslines with siren-like sync leads. Drums: breakbeat kicks and snares.

| No. | Bassline (B) | Scale | First bassline | Second bassline | Drums (F) | Kick |
|---|---|---|---|---|---|---|
| 087 | Dub Siren Two | F# minor | detuned "reese" saws | sync sweep | Dub Siren Two DR | `x-x- ---x -xx- --x-` |
| 088 | Alarm District | E minor | detuned "reese" saws | sync sweep | Alarm Distric DR | `x--- ---x -xx- ----` |
| 089 | Concrete Echo | A minor | detuned "reese" saws | sync sweep with PWM | Concrete Echo DR | `x-x- ---- --x- -x--` |
| 090 | Panic Button | G minor | fat pulse + saws | sync sweep | Panic Button DR | `x-x- ---x -xx- --x-` |
| 091 | Blue Light Dub | D minor | detuned "reese" saws | sync sweep, filter LFO | Blue Light Du DR | `x--- ---x -xx- ----` |
| 092 | Tower Block | C minor | fat pulse + saws | sync sweep | Tower Block DR | `x--x ---- x-x- ----` |

### 093-098: Trance

Offbeat rolling basslines with plucked arpeggios. Drums: four-to-the-floor kick with open hi-hats on the offbeat.

| No. | Bassline (B) | Scale | First bassline | Second bassline | Drums (F) | Kick |
|---|---|---|---|---|---|---|
| 093 | Offbeat Meridian | G minor | short rolling saw | pluck | Offbeat Merid DR | `x--- x--- x--- x-x-` |
| 094 | Evening Ferry | E minor | short rolling saw | pluck | Evening Ferry DR | `x--x x--- x--- x---` |
| 095 | Aerial View | F# minor | short rolling saw | pluck | Aerial View DR | `x--x x--- x--- x---` |
| 096 | Slipstream | D minor | short rolling saw | soft detuned saws | Slipstream DR | `x--- x--x x--- x-x-` |
| 097 | White Cliffs | B minor | short rolling saw | pulse lead with PWM | White Cliffs DR | `x--- x--- x--- x--x` |
| 098 | Last Sunrise | A# minor | detuned saws | pluck | Last Sunrise DR | `x--- x--- x--- x--x` |

### 099-105: Goa

Short rolling basslines with fast sync melodies, mostly phrygian. Drums: tight four-to-the-floor kick and many blips.

| No. | Bassline (B) | Scale | First bassline | Second bassline | Drums (F) | Kick |
|---|---|---|---|---|---|---|
| 099 | Half Moon Taxi | F phrygian | very short psy saw | sync sweep | Half Moon Tax DR | `x--- x--x x--- x-x-` |
| 100 | Mango Temple | E phrygian | very short psy saw | sync sweep | Mango Temple DR | `x--- x--- x--- x-x-` |
| 101 | Laser Fern | D# phrygian | very short psy saw | sync sweep with PWM | Laser Fern DR | `x--- x-x- x--- x---` |
| 102 | Beach Generator | G phrygian | very short psy saw | sync sweep | Beach Generat DR | `x--- x--- x--- x--x` |
| 103 | Sacred Bicycle | A phrygian dom. | very short psy saw | sync sweep | Sacred Bicycl DR | `x--- x--x x--- x-x-` |
| 104 | Neon Incense | F# harm. minor | very short psy saw | sync + ring modulation | Neon Incense DR | `x--- x-x- x--- x---` |
| 105 | Orbit Yoga | C# phrygian | very short psy saw | sync sweep, filter LFO | Orbit Yoga DR | `x--- x--- x--x x---` |

### 106-113: Electroclash

Octave basslines with simple synth hooks. Drums: broken or straight electro beats.

| No. | Bassline (B) | Scale | First bassline | Second bassline | Drums (F) | Kick |
|---|---|---|---|---|---|---|
| 106 | Chrome Mascara | D minor | saws in octaves | soft detuned saws | Chrome Mascar DR | `x-x- --x- --x- -x--` |
| 107 | Silver Eyeliner | A minor | saws in octaves | soft detuned saws | Silver Eyelin DR | `x--x ---- x-x- ----` |
| 108 | Mirror Shades | G minor | saws in octaves | soft detuned saws | Mirror Shades DR | `x-x- --x- --x- -x--` |
| 109 | Vinyl Raincoat | E minor | saws in octaves | pulse lead with PWM | Vinyl Raincoa DR | `x--- --x- --x- ----` |
| 110 | Acrylic Catwalk | F minor | saws in octaves | pulse lead with PWM | Acrylic Catwa DR | `x--x ---- x-x- ----` |
| 111 | Polymer Love | C minor | saws in octaves | pulse lead with PWM | Polymer Love DR | `x--x --x- --x- ----` |
| 112 | Laminate | A# minor | saws in octaves | pulse lead with PWM | Laminate DR | `x-x- --x- --x- -x--` |
| 113 | Discount Robot | F# minor | saws in octaves | chip lead with vibrato | Discount Robo DR | `x-x- --x- --x- -x--` |

### 114-117: Miami electro

Long sub bass notes with sparse melodies. Drums: long 808 style kicks.

| No. | Bassline (B) | Scale | First bassline | Second bassline | Drums (F) | Kick |
|---|---|---|---|---|---|---|
| 114 | Biscayne Circuit | G# minor | triangle sub | chip lead with vibrato | Biscayne Circ DR | `x--x --x- --x- -x--` |
| 115 | Ocean Drive 808 | B minor | triangle sub | chip lead with vibrato | Ocean Drive 8 DR | `x-x- --x- --x- x---` |
| 116 | Boombox Lagoon | D# minor | triangle sub | chip lead with vibrato | Boombox Lagoo DR | `x--x --x- --x- --x-` |
| 117 | Palm Tree Modem | C# minor | triangle sub | pulse lead with PWM | Palm Tree Mod DR | `x--x --x- --x- -x--` |

### 118-121: Minimal

Few notes and much space. Drums: dry kick, rim shots and soft hi-hats.

| No. | Bassline (B) | Scale | First bassline | Second bassline | Drums (F) | Kick |
|---|---|---|---|---|---|---|
| 118 | Tiny Motor | F minor | triangle sub | zap (pitch envelope) | Tiny Motor DR | `x--- x--- x--- x-x-` |
| 119 | Tiny Lever | G minor | triangle sub | zap (pitch envelope) | Tiny Lever DR | `x--- x--- x--- x---` |
| 120 | Tiny Spring | A minor | triangle sub | zap (pitch envelope) | Tiny Spring DR | `x--- x--- x--x x---` |
| 121 | Tiny Piston | D minor | triangle sub | zap (pitch envelope) | Tiny Piston DR | `x--- x--- x--x x---` |

### 122-124: Dark

Slow detuned basslines in phrygian. Drums: rough kicks.

| No. | Bassline (B) | Scale | First bassline | Second bassline | Drums (F) | Kick |
|---|---|---|---|---|---|---|
| 122 | Night Convoy | G phrygian | detuned "reese" saws | dub stab, filter LFO | Night Convoy DR | `x--- x--- x--- x-x-` |
| 123 | Tinted Windows | A phrygian | detuned "reese" saws | dub stab, filter LFO | Tinted Window DR | `x--- x--x x--- x-x-` |
| 124 | Basalt Avenue | F# phrygian | detuned "reese" saws | sync sweep | Basalt Avenue DR | `x-x- ---x --x- ----` |

### 125-126: Rave

Hoover basses with a chip lead. Drums: breakbeat or straight rave beats.

| No. | Bassline (B) | Scale | First bassline | Second bassline | Drums (F) | Kick |
|---|---|---|---|---|---|---|
| 125 | Whistle Parade | A# minor | hoover | chip lead with vibrato | Whistle Parad DR | `x-x- ---x -xx- --x-` |
| 126 | Hornblower | C minor | hoover | chip lead with vibrato | Hornblower DR | `x-x- ---- --x- ----` |

### 127-128: SID / chip

Fast octave basslines like in C64 games, in harmonic minor. Drums: chip drums.

| No. | Bassline (B) | Scale | First bassline | Second bassline | Drums (F) | Kick |
|---|---|---|---|---|---|---|
| 127 | Kernal Garden | F harm. minor | chip pulse | zap (pitch envelope) | Kernal Garden DR | `x-x- --x- --x- -x--` |
| 128 | Raster Panic | D harm. minor | chip pulse | zap (pitch envelope) | Raster Panic DR | `x-x- --x- --x- -x--` |

## Find a patch by style

The numbers are valid for both banks.

| Style | Patches |
|---|---|
| Techno | 010, 011, 014, 027, 030, 041 |
| House | 015, 028, 037 |
| Acid | 007, 008, 016, 019, 031, 034, 042, 043, 067-074 |
| Wet acid | 020, 023, 044, 057-066 |
| Detroit | 005, 013, 025, 035, 045, 075-080 |
| Garage | 006, 046, 081-086 |
| Breaks | 004, 022, 039, 047, 087-092 |
| Trance | 002, 003, 012, 018, 029, 036, 048, 093-098 |
| Goa | 040, 049, 099-105 |
| Electroclash | 024, 032, 038, 050, 051, 106-113 |
| Miami electro | 017, 052, 114-117 |
| Minimal | 021, 033, 053, 118-121 |
| Dark | 009, 026, 054, 122-124 |
| Rave | 055, 125, 126 |
| SID / chip | 056, 127, 128 |
