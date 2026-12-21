#!/usr/bin/env perl
# Generates the MIDIbox SID V2 application overview (inline SVG, user point of view) for the page
# https://www.ucapps.de/midibox_sid.html, whose source is ucapps/midibox_sid.md in this mios8 repository.
# Style: the architecture diagrams of ucapps/mios8_c.md and ucapps/midibox_seq.md (CSS classes ".arch ...").
#
#   perl sid_overview.pl                     print the <div class="arch"> block
#   perl sid_overview.pl --update [<file>]   replace the block in <file>; default: ucapps/midibox_sid.md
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
my ($IN, $SID, $MOD, $OUT, $STO) = ('#1d6f9a', '#9bb21e', '#8a5cb8', '#a5793a', '#13958f');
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
my ($MX, $MW) = (252, 456);    # MIDIbox SID V2
my ($RX, $RW) = (738, 222);    # what you hear
my $TOP = 0;

# ---------------------------------------------------------------- inputs (left)
my $lband = scalar @out;
band($LX, $TOP, $LW, 0, $IN, 'What you play');
my @cards_in = (
  ['MIDI keyboard', 'notes, velocity, aftertouch,', 'modwheel, pitch bender;', 'channels and split zones', 'per instrument'],
  ['Control surface', 'LCD, encoders, buttons and', 'a modulation matrix with', 'LEDs, on the master core'],
  ['Knobs and CV inputs', '5 knob functions, each', 'controls 2 of up to 256', 'sound parameters'],
  ['MIDI clock', 'master or slave, 96 ppqn:', 'syncs sequences, arps,', 'LFOs and envelopes'],
  ['Computer', 'editor panels (Ctrlr), all', 'parameters via NRPN, CC', 'and SysEx; C64 tunes', 'via the ASID protocol'],
);
my $y = $TOP + 44;
for my $c (@cards_in) {
  my ($t, @lines) = @$c;
  $y = box($LX + 14, $y, $LW - 28, $IN, $t, \@lines) + 10;
}
my $lh = $y - $TOP + 4;

# ---------------------------------------------------------------- MIDIbox SID V2 (middle)
my $mband = scalar @out;
band($MX, $TOP, $MW, 0, $SID, 'MIDIbox SID V2', 'up to 4 cores with 2 SIDs each');
my ($x0, $mw) = ($MX + 14, $MW - 28);
$y = $TOP + 44;

# the four engines as a 2x2 grid
o(sprintf('<text x="%s" y="%s" class="b">Every patch selects one of four sound engines</text>', $x0, $y + 14));
$y += 24;
my @eng = (
  ['Lead', 'stereo leads with 6 OSCs,', 'superpoly over several cores'],
  ['Bassline', '303ish basslines with internal', 'sequencer, 2 per core (L/R)'],
  ['Drum', '16 instruments, 20 models,', 'sequencer with 8 tracks'],
  ['Multi', 'polyphonic, 6 instruments on', 'different channels or zones'],
);
my $ew = ($mw - 10) / 2;
my $yr = $y;
for my $i (0 .. 3) {
  my $ex = $x0 + ($i % 2) * ($ew + 10);
  my $ey = $y + int($i / 2) * 82;
  my ($t, @l) = @{$eng[$i]};
  box(r0($ex), $ey, r0($ew), $SID, "$t Engine", \@l);
}
$y += 2 * 82 + 2;

$y = box($x0, $y, $mw, $SID, 'The SID sound',
         ['3 oscillators per SID with triangle, saw, pulse, noise and', 'mixed waveforms, sync and ring modulation, 12 dB multimode',
          'filter, calibrated for 6581 and 8580/6582']) + 10;
$y = box($x0, $y, $mw, $MOD, 'Modulation (Lead Engine)',
         ['updated every 2 mS with 24 bit resolution'],
         ['6 LFOs', '2 envelopes', '8 mod paths', 'trigger matrix', '4 wavetables', '6 arpeggiators', 'portamento']) + 10;
$y = box($x0, $y, $mw, $SID, 'Patches, ensembles and tools',
         ['ensembles store the MIDI, clock and instrument setup', 'of all cores; random patch generator, non-destructive',
          'parameter changes from all control sources']) + 10;
my $mh = $y - $TOP + 4;

# ---------------------------------------------------------------- outputs (right)
my $rband = scalar @out;
band($RX, $TOP, $RW, 0, $OUT, 'What you hear');
my @cards_out = (
  ['SID audio', 'up to 8 SID chips: 6581,', '8580/6582 or SwinSID,', 'stereo with 2 SIDs per', 'core'],
  ['External filters and FX', 'analog filters like Moog,', 'SSM, CEM or TB303 circuits,', 'controlled by envelopes', 'and LFOs'],
  ['Analog synths', 'up to 8 CV outputs with', '12 bit and 8 digital', 'switches per core'],
  ['Your DAW', 'patch and bank dumps', 'via SysEx'],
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
o(sprintf('<text x="20" y="%s" class="d">Up to 7 BankSticks (64k EEPROMs) store 896 patches for any engine, one more BankStick stores 128 ensembles.</text>', $y + 50));
o(sprintf('<text x="20" y="%s" class="d">Preset sound banks (e.g. vintage, basslines, arpeggios) are included as SysEx files.</text>', $y + 68));
$y += 110;

# ---------------------------------------------------------------- hardware
o(qq{<rect x="0" y="$y" width="$W" height="64" rx="8" fill="#5d6b78"/>});
o(sprintf('<text x="20" y="%s" class="t w">Hardware</text>', $y + 26));
o(sprintf('<text x="20" y="%s" class="d w">MIOS8, PIC18F4685</text>', $y + 47));
my @hw = (['Master core', 'control surface, 2 SIDs'], ['Up to 3 slave cores', 'linked via MBNet (CAN)'],
          ['Complete solutions', 'MB-6582, sammichSID']);
for my $i (0 .. $#hw) {
  my $hx = 230 + $i * 245;
  o(sprintf('<text x="%s" y="%s" class="c w b">%s</text>', $hx, $y + 28, e($hw[$i][0])));
  o(sprintf('<text x="%s" y="%s" class="c w">%s</text>', $hx, $y + 46, e($hw[$i][1])));
}
my $H = $y + 64;

my @svg = (
  qq{<svg viewBox="0 0 $W $H" width="$W" height="$H" role="img" aria-labelledby="sid-title sid-desc" xmlns="http://www.w3.org/2000/svg">},
  '<title id="sid-title">MIDIbox SID V2 from the user point of view</title>',
  '<desc id="sid-desc">Left: what you play it with (MIDI keyboard, control surface, knobs and CV inputs, MIDI clock, computer). '
  . 'Middle: MIDIbox SID V2 with the Lead, Bassline, Drum and Multi engines, the SID sound, the modulation system and ensembles. '
  . 'Right: what you hear (SID audio, external analog filters, CV outputs for analog synths, SysEx dumps). '
  . 'Bottom: patches and ensembles on BankSticks, and the PIC18F4685 based core modules.</desc>',
  @out, '</svg>');
my $block = "<div class=\"arch\">\n" . join("\n", @svg) . "\n</div>";

if (@ARGV && $ARGV[0] eq '--update') {
  my $md = $ARGV[1];
  if (!defined $md) {
    # this file: <mios8>/apps/synthesizers/midibox_sid_v2/.claude/skills/sid-overview/
    my $root = abs_path(File::Spec->catdir(dirname(abs_path($0)), ('..') x 6));
    $md = File::Spec->catfile($root, 'ucapps', 'midibox_sid.md');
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
