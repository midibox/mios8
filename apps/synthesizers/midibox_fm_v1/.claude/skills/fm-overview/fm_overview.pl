#!/usr/bin/env perl
# Generates the MIDIbox FM application overview (inline SVG, user point of view) for the page
# https://www.ucapps.de/midibox_fm.html, whose source is ucapps/midibox_fm.md in this mios8 repository.
# Style: the architecture diagrams of ucapps/mios8_c.md and ucapps/midibox_sid.md (CSS classes ".arch ...").
#
#   perl fm_overview.pl                     print the <div class="arch"> block
#   perl fm_overview.pl --update [<file>]   replace the block in <file>; default: ucapps/midibox_fm.md
#                                            of this repository
use strict;
use warnings;
use utf8;
use File::Basename qw(dirname);
use File::Spec;
use Cwd qw(abs_path);
binmode(STDOUT, ':encoding(UTF-8)');

my $W  = 960;
my $CW = 7.25;    # width of a monospace character (12px)
my ($IN, $FM, $MOD, $OUT, $STO) = ('#1d6f9a', '#9bb21e', '#8a5cb8', '#a5793a', '#13958f');
my @out;

sub e { my $s = shift; $s =~ s/&/&amp;/g; $s =~ s/</&lt;/g; $s =~ s/>/&gt;/g; return $s; }
sub o { push @out, shift; }
sub r0 { return sprintf('%.0f', shift); }

sub band {
  my ($x, $y, $w, $h, $col, $title, $note) = @_;
  o(qq{<rect x="$x" y="$y" width="$w" height="$h" rx="8" class="band"/>});
  o(qq{<rect x="$x" y="$y" width="6" height="$h" rx="3" fill="$col"/>});
  o(sprintf('<text x="%s" y="%s" class="t">%s</text>', $x + 20, $y + 26, e($title)));
  if (defined $note) {
    o(sprintf('<text x="%s" y="%s" class="d">%s</text>', $x + 20 + r0(length($title) * 9.6) + 12, $y + 26, e($note)));
  }
}

sub chip_w { return r0(length(shift) * $CW + 14); }

sub chip {
  my ($x, $y, $label, $col) = @_;
  my $w = chip_w($label);
  o(qq{<rect x="$x" y="$y" width="$w" height="24" rx="4" class="chip" stroke="$col"/>});
  o(sprintf('<text x="%s" y="%s" class="c" text-anchor="middle">%s</text>', r0($x + $w / 2), $y + 16, e($label)));
  return $w;
}

sub chips {
  my ($x0, $y, $labels, $col, $xmax) = @_;
  my $x = $x0;
  for my $l (@$labels) {
    my $w = chip_w($l);
    if ($x + $w > $xmax) { $x = $x0; $y += 30; }
    chip($x, $y, $l, $col);
    $x += $w + 6;
  }
  return $y + 24;
}

# box with title, text lines and optional chips below; the height follows the content
sub box {
  my ($x, $y, $w, $col, $title, $lines, $chips, $chipcol) = @_;
  my $mark = scalar @out;
  o(''); o('');
  o(sprintf('<text x="%s" y="%s" class="b">%s</text>', $x + 14, $y + 21, e($title)));
  my $yb = $y + 21;
  for my $l (@$lines) {
    $yb += 18;
    o(sprintf('<text x="%s" y="%s" class="d">%s</text>', $x + 14, $yb, e($l)));
  }
  if ($chips && @$chips) {
    $yb = chips($x + 14, $yb + 10, $chips, $chipcol // $col, $x + $w - 14);
    $yb += 2;
  }
  my $h = $yb + 12 - $y;
  $out[$mark]     = sprintf('<rect x="%s" y="%s" width="%s" height="%s" rx="6" class="sub"/>', $x, $y, $w, $h);
  $out[$mark + 1] = sprintf('<rect x="%s" y="%s" width="4" height="%s" rx="2" fill="%s"/>', $x, $y, $h, $col);
  return $y + $h;
}

sub arrow {
  my ($x1, $x2, $y, $col) = @_;
  o(sprintf('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="3"/>', $x1, $y, $x2 - 8, $y, $col));
  o(sprintf('<path d="M%s,%s L%s,%s L%s,%s Z" fill="%s"/>', $x2 - 10, $y - 7, $x2, $y, $x2 - 10, $y + 7, $col));
}

sub set_height {    # replace height="0" of a placeholder band (rect and accent bar)
  my ($idx, $h) = @_;
  $out[$_] =~ s/height="0"/height="$h"/ for ($idx, $idx + 1);
}

# ---------------------------------------------------------------- columns
my ($LX, $LW) = (0, 222);      # what you play
my ($MX, $MW) = (252, 456);    # MIDIbox FM
my ($RX, $RW) = (738, 222);    # what you hear
my $TOP = 0;

# ---------------------------------------------------------------- inputs (left)
my $lband = scalar @out;
band($LX, $TOP, $LW, 0, $IN, 'What you play');
my @cards_in = (
  ['MIDI keyboard', '4 instruments on separate', 'channels and split zones;', 'velocity, modwheel and', 'aftertouch are assignable'],
  ['Drums', 'percussion channel with its', 'own key zone for each drum'],
  ['Control surface', '2x40 LCD, data dial, 4', 'V-Pots, 24 buttons, 34 LEDs'],
  ['MIDI clock', 'syncs the LFOs, EG5 and', 'the wavetable sequencer'],
  ['Computer', 'Ctrlr editor (standalone,', 'AU, VST), patch manager,', 'all parameters via CC', 'and SysEx'],
);
my $y = $TOP + 44;
for my $c (@cards_in) {
  my ($t, @lines) = @$c;
  $y = box($LX + 14, $y, $LW - 28, $IN, $t, \@lines) + 10;
}
my $lh = $y - $TOP + 4;

# ---------------------------------------------------------------- MIDIbox FM (middle)
my $mband = scalar @out;
band($MX, $TOP, $MW, 0, $FM, 'MIDIbox FM', 'one OPL3 chip (Yamaha YMF262)');
my ($x0, $mw) = ($MX + 14, $MW - 28);
$y = $TOP + 44;

# the building blocks of the sound as a 2x2 grid
o(sprintf('<text x="%s" y="%s" class="b">The FM sound, from operator to instrument</text>', $x0, $y + 14));
$y += 24;
my @blk = (
  ['Operator', '8 waveforms, ADSR, level,', 'multiplier, key scaling'],
  ['Voice', '4 operators, 4 algorithms;', '6 four-operator voices'],
  ['Instrument', 'mono/legato/poly, up to 6', 'voices, unisono, portamento'],
  ['Drums', 'bass drum, snare, tom, hihat', 'and cymbal; 16 drumsets'],
);
my $ew = ($mw - 10) / 2;
for my $i (0 .. 3) {
  my $ex = $x0 + ($i % 2) * ($ew + 10);
  my $ey = $y + int($i / 2) * 82;
  my ($t, @l) = @{$blk[$i]};
  box(r0($ex), $ey, r0($ew), $FM, $t, \@l);
}
$y += 2 * 82 + 2;

$y = box($x0, $y, $mw, $FM, 'Ensemble',
         ['4 instruments, each with its own MIDI channel, keyboard', 'split zone, velocity curve and transpose; OP1/2 and',
          'OP3/4 of each instrument are routed to the 4 outputs']) + 10;
$y = box($x0, $y, $mw, $MOD, 'Modulation (per instrument)',
         ['software modulation on top of the OPL3 sound'],
         ['2 LFOs', 'EG5 envelope', 'wavetable sequencer (32 steps)', 'velocity', 'modwheel', 'aftertouch']) + 10;
$y = box($x0, $y, $mw, $FM, 'Sound editing',
         ['all parameters in realtime via CC, SysEx or the control', 'surface; SysEx dumps of patches, drumsets and ensembles']) + 10;
my $mh = $y - $TOP + 4;

# ---------------------------------------------------------------- outputs (right)
my $rband = scalar @out;
band($RX, $TOP, $RW, 0, $OUT, 'What you hear');
my @cards_out = (
  ['OPL3 audio', '4 audio channels, stereo', 'or quad, routed for each', 'instrument'],
  ['External effects', 'chorus, delay and echo', 'enrich the raw FM sound'],
  ['Analog filters', '8 CV outputs (AOUT', 'modules) follow LFOs and', 'EG5, e.g. for Moog or', 'CEM3378 filters'],
  ['Your DAW', 'patch, drumset and', 'ensemble dumps via SysEx'],
);
$y = $TOP + 44;
for my $c (@cards_out) {
  my ($t, @lines) = @$c;
  $y = box($RX + 14, $y, $RW - 28, $OUT, $t, \@lines) + 10;
}
my $rh = $y - $TOP + 4;

my $COLH = $lh;
$COLH = $mh if $mh > $COLH;
$COLH = $rh if $rh > $COLH;
set_height($lband, $COLH);
set_height($mband, $COLH);
set_height($rband, $COLH);

arrow($LX + $LW + 2, $MX - 2, $TOP + int($COLH / 2), $IN);
arrow($MX + $MW + 2, $RX - 2, $TOP + int($COLH / 2), $OUT);

# ---------------------------------------------------------------- storage
$y = $TOP + $COLH + 14;
band(0, $y, $W, 96, $STO, 'BankSticks');
o(sprintf('<text x="20" y="%s" class="d">Up to 8 BankSticks, each stores 128 patches, 16 drumsets and 32 ensembles.</text>', $y + 50));
o(sprintf('<text x="20" y="%s" class="d">Preset banks: 128 GM compatible patches, the Funky Bank by mburch, and 4096 random patches.</text>', $y + 68));
$y += 110;

# ---------------------------------------------------------------- hardware
o(qq{<rect x="0" y="$y" width="$W" height="64" rx="8" fill="#5d6b78"/>});
o(sprintf('<text x="20" y="%s" class="t w">Hardware</text>', $y + 26));
o(sprintf('<text x="20" y="%s" class="d w">MIOS8</text>', $y + 47));
my @hw = (['MBHP_CORE', 'PIC18F452 or PIC18F4685'], ['MBHP_OPL3', 'YMF262 and YAC512 DACs'],
          ['Complete solution', 'sammichFM']);
for my $i (0 .. $#hw) {
  my $hx = 230 + $i * 245;
  o(sprintf('<text x="%s" y="%s" class="c w b">%s</text>', $hx, $y + 28, e($hw[$i][0])));
  o(sprintf('<text x="%s" y="%s" class="c w">%s</text>', $hx, $y + 46, e($hw[$i][1])));
}
my $H = $y + 64;

my @svg = (
  qq{<svg viewBox="0 0 $W $H" width="$W" height="$H" role="img" aria-labelledby="fm-title fm-desc" xmlns="http://www.w3.org/2000/svg">},
  '<title id="fm-title">MIDIbox FM from the user point of view</title>',
  '<desc id="fm-desc">Left: what you play it with (MIDI keyboard, drums, control surface, MIDI clock, computer). '
  . 'Middle: MIDIbox FM with operators, voices, instruments and drums of the OPL3 chip, the ensemble, the software modulation and sound editing. '
  . 'Right: what you hear (OPL3 audio, external effects, CV outputs for analog filters, SysEx dumps). '
  . 'Bottom: patches, drumsets and ensembles on BankSticks, and the hardware.</desc>',
  @out, '</svg>');
my $block = "<div class=\"arch\">\n" . join("\n", @svg) . "\n</div>";

if (@ARGV && $ARGV[0] eq '--update') {
  my $md = $ARGV[1];
  if (!defined $md) {
    # this file: <mios8>/apps/synthesizers/midibox_fm_v1/.claude/skills/fm-overview/
    my $root = abs_path(File::Spec->catdir(dirname(abs_path($0)), ('..') x 6));
    $md = File::Spec->catfile($root, 'ucapps', 'midibox_fm.md');
  }
  open(my $fh, '<:encoding(UTF-8)', $md) or die "can't read $md: $!\n";
  my $s = do { local $/; <$fh> };
  close($fh);
  my $i = index($s, '<div class="arch">');
  die "no <div class=\"arch\"> block in $md\n" if $i < 0;
  my $j = index($s, '</div>', index($s, '</svg>', $i)) + length('</div>');
  $s = substr($s, 0, $i) . $block . substr($s, $j);
  open($fh, '>:encoding(UTF-8)', $md) or die "can't write $md: $!\n";
  print $fh $s;
  close($fh);
  print "updated $md\n";
} else {
  print "$block\n";
}
