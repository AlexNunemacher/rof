# REAL OR FAKE - the big words, numbers, arrows and marks on the thumbnails, as two pictures without background: NAME.back.png (behind the heroes) and NAME.front.png
#   powershell -NoProfile -ExecutionPolicy Bypass -File thumb_text.ps1 -Name caught -Out ..\Export\thumbs
# All places are in dots of the finished picture: 1920 x 1080, the icon 1024 x 1024. Every price is the real one of the Guidebook (Config.LEVELS)
param([string]$Name, [string]$Out)
Add-Type -AssemblyName System.Drawing
$W, $H = 1920, 1080; if ($Name -eq "icon") { $W, $H = 1024, 1024 }
$fonts = New-Object System.Drawing.Text.PrivateFontCollection
$file = Get-ChildItem "$env:LOCALAPPDATA\Roblox\Versions\*\content\fonts\LuckiestGuy-Regular.ttf" | Sort-Object LastWriteTime -Descending | Select-Object -First 1
if (-not $file) { throw "the font LuckiestGuy-Regular.ttf is not on this PC. It comes with Roblox Studio" }
$fonts.AddFontFile($file.FullName)
function Hex($s, $a = 255) { [System.Drawing.Color]::FromArgb($a, [System.Drawing.ColorTranslator]::FromHtml("#$s")) }
function P($x, $y) { New-Object System.Drawing.PointF([single]$x, [single]$y) }
function Layer {
	$script:pic = New-Object System.Drawing.Bitmap($W, $H, [System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
	$script:g = [System.Drawing.Graphics]::FromImage($script:pic); $g.SmoothingMode = "AntiAlias"; $g.PixelOffsetMode = "HighQuality"; $g.Clear([System.Drawing.Color]::FromArgb(0, 0, 0, 0))
}
function Done($kind) { $script:pic.Save((Join-Path $Out "$Name.$kind.png"), [System.Drawing.Imaging.ImageFormat]::Png); $script:g.Dispose(); $script:pic.Dispose() }
function Pen($color, $wide) { $p = New-Object System.Drawing.Pen($color, [single]$wide); $p.LineJoin = "Round"; $p.StartCap = "Round"; $p.EndCap = "Round"; $p }
# a shape with everything around it: shadow, white rim, black ink, colors from the top to the bottom, a shine on the upper part
function Paint($path, $colors, $ink = 22, $rim = 0, [switch]$across, $shine = 60) {
	$b = $path.GetBounds()
	$s = $path.Clone(); $m = New-Object System.Drawing.Drawing2D.Matrix; $m.Translate(0, [single]($ink * 0.6)); $s.Transform($m); $g.DrawPath((Pen (Hex "000000" 110) ($ink + 2 * $rim + 6)), $s)
	if ($rim) { $g.DrawPath((Pen (Hex "FFFFFF") ($ink + 2 * $rim)), $path) }
	if ($ink) { $g.DrawPath((Pen (Hex "0B0B12") $ink), $path) }
	$r = New-Object System.Drawing.RectangleF([single]($b.X - 1), [single]($b.Y - 1), [single]($b.Width + 2), [single]($b.Height + 2))
	$turn = 90; if ($across) { $turn = 0 }
	$br = New-Object System.Drawing.Drawing2D.LinearGradientBrush($r, (Hex $colors[0]), (Hex $colors[-1]), [single]$turn)
	$n = $colors.Count; $cb = New-Object System.Drawing.Drawing2D.ColorBlend($n); $cs = @(); $ps = @()
	for ($i = 0; $i -lt $n; $i++) { $cs += (Hex $colors[$i]); $ps += [single]($i / [Math]::Max($n - 1, 1)) }
	$cb.Colors = [System.Drawing.Color[]]$cs; $cb.Positions = [single[]]$ps; if ($n -gt 1) { $br.InterpolationColors = $cb }
	$g.FillPath($br, $path)
	if ($shine) { $g.SetClip($path); $g.FillRectangle((New-Object System.Drawing.SolidBrush((Hex "FFFFFF" $shine))), $r.X, $r.Y, $r.Width, [single]($r.Height * 0.42)); $g.ResetClip() }
}
# x, y = the middle. high = how high the letters are. turn in degrees, slant = how much they lean to the right
function Word($text, $x, $y, $high, $colors, $turn = 0, $ink = 26, $rim = 0, $slant = 0, [switch]$across, $wide = 0, $shine = 60) {
	$path = New-Object System.Drawing.Drawing2D.GraphicsPath([System.Drawing.Drawing2D.FillMode]::Winding)
	$path.AddString($text, $fonts.Families[0], 0, 400, (P 0 0), [System.Drawing.StringFormat]::GenericTypographic)
	$b = $path.GetBounds(); $k = $high / $b.Height; $kx = $k; if ($wide) { $kx = $wide / $b.Width }
	$m = New-Object System.Drawing.Drawing2D.Matrix; $m.Translate([single]$x, [single]$y); $m.Rotate([single]$turn); $m.Shear([single](-$slant), 0); $m.Scale([single]$kx, [single]$k); $m.Translate([single](-($b.X + $b.Width / 2)), [single](-($b.Y + $b.Height / 2)))
	$path.Transform($m); Paint $path $colors $ink $rim -across:$across -shine $shine
}
# a bent arrow from a over b to c
function Arrow($a, $b, $c, $wide = 46, $colors = @("FF5A4E", "E0101C"), $ink = 16, $rim = 9) {
	$l = @(); $r = @(); $n = 30; $head = $wide * 1.75
	$d = [Math]::Sqrt([Math]::Pow($c[0] - $b[0], 2) + [Math]::Pow($c[1] - $b[1], 2)); $ux = ($c[0] - $b[0]) / $d; $uy = ($c[1] - $b[1]) / $d
	$e = @(($c[0] - $ux * $head), ($c[1] - $uy * $head))
	for ($i = 0; $i -le $n; $i++) {
		$t = $i / $n; $q = 1 - $t
		$x = $q * $q * $a[0] + 2 * $q * $t * $b[0] + $t * $t * $e[0]; $y = $q * $q * $a[1] + 2 * $q * $t * $b[1] + $t * $t * $e[1]
		$dx = 2 * $q * ($b[0] - $a[0]) + 2 * $t * ($e[0] - $b[0]); $dy = 2 * $q * ($b[1] - $a[1]) + 2 * $t * ($e[1] - $b[1]); $s = [Math]::Sqrt($dx * $dx + $dy * $dy); $h = $wide * (0.24 + 0.3 * $t)
		$l += (P ($x - $dy / $s * $h) ($y + $dx / $s * $h)); $r = @((P ($x + $dy / $s * $h) ($y - $dx / $s * $h))) + $r
	}
	$l += (P ($e[0] - $uy * $head * 0.88) ($e[1] + $ux * $head * 0.88)); $l += (P $c[0] $c[1]); $l += (P ($e[0] + $uy * $head * 0.88) ($e[1] - $ux * $head * 0.88))
	$path = New-Object System.Drawing.Drawing2D.GraphicsPath; $path.AddPolygon([System.Drawing.PointF[]]($l + $r)); Paint $path $colors $ink $rim -shine 0
}
function Shape($points, $x, $y, $k, $turn, $colors, $ink = 18, $rim = 10) {
	$path = New-Object System.Drawing.Drawing2D.GraphicsPath; $path.AddPolygon([System.Drawing.PointF[]]($points | ForEach-Object { P $_[0] $_[1] }))
	$m = New-Object System.Drawing.Drawing2D.Matrix; $m.Translate([single]$x, [single]$y); $m.Rotate([single]$turn); $m.Scale([single]$k, [single]$k); $path.Transform($m); Paint $path $colors $ink $rim
}
function Check($x, $y, $k) { Shape @(@(-1, 0.05), @(-0.62, -0.36), @(-0.22, 0.05), @(0.66, -0.85), @(1.04, -0.46), @(-0.22, 0.84)) $x $y $k 0 @("8CFF5E", "18B830") }
function Cross($x, $y, $k) { Shape @(@(-0.28, 0), @(-0.86, -0.58), @(-0.58, -0.86), @(0, -0.28), @(0.58, -0.86), @(0.86, -0.58), @(0.28, 0), @(0.86, 0.58), @(0.58, 0.86), @(0, 0.28), @(-0.58, 0.86), @(-0.86, 0.58)) $x $y $k 6 @("FF6A5C", "D80C1A") }
# a star with four points, as on polished metal
function Spark($x, $y, $k, $color = "FFFFFF") {
	$q = @(); for ($i = 0; $i -lt 8; $i++) { $a = $i * [Math]::PI / 4; $r = $k; if ($i % 2) { $r = $k * 0.2 }; $q += (P ($x + $r * [Math]::Sin($a)) ($y - $r * [Math]::Cos($a))) }
	$path = New-Object System.Drawing.Drawing2D.GraphicsPath; $path.AddPolygon([System.Drawing.PointF[]]$q)
	$g.DrawPath((Pen (Hex $color 60) ($k * 0.35)), $path); $g.FillPath((New-Object System.Drawing.SolidBrush((Hex $color))), $path)
}
function Ring($x, $y, $rx, $ry, $wide = 20) {
	foreach ($p in @(@("FFFFFF", ($wide + 18)), @("0B0B12", ($wide + 8)), @("F0141E", $wide))) { $g.DrawEllipse((Pen (Hex $p[0]) $p[1]), [single]($x - $rx), [single]($y - $ry), [single](2 * $rx), [single](2 * $ry)) }
}

$GREEN = @("D8FF6A", "58F03C", "12A82A"); $YELLOW = @("FFF9A0", "FFD61E", "FF9A0A"); $RED = @("FF8A78", "F82430", "B40614"); $WHITE = @("FFFFFF", "FFFFFF", "C8DCF4")
$RAINBOW = @("FF4A4A", "FF9A1E", "FFE22E", "52E848", "38C4FF", "7A6CFF", "F055E8")

Layer
switch ($Name) {
	"giant" { foreach ($s in @(@(120, 560, 26), @(700, 90, 30), @(880, 470, 22), @(1830, 120, 34), @(1790, 620, 24), @(330, 520, 18), @(960, 210, 16), @(60, 120, 22))) { Spark $s[0] $s[1] $s[2] } }
	"caught" { Word "CAUGHT!" 1262 122 178 $YELLOW -turn -2 -ink 30 -rim 10 }
	"spot" { Word "FAKE?" 960 118 176 $RED -turn -2 -ink 30 -rim 11 }
}
Done "back"
Layer
switch ($Name) {
	"stamp_first" { Word "KAIJURO" 950 84 112 $WHITE -turn -2 -ink 26; Word '$12,000' 950 218 146 $RAINBOW -turn -2 -ink 30 -across }
	"giant" {
		Word "STANLEY REX" 480 130 118 $WHITE -turn -3 -ink 28; Word '$40,000' 470 300 190 $GREEN -turn -3 -ink 36
		Arrow @(560, 440) @(760, 560) @(960, 420) 62
		Word "!!" 1770 330 170 $RED -turn 12 -ink 22 -rim 11
	}
	"split" { Word "REAL" 420 130 190 $GREEN -turn -4 -ink 34 -rim 10; Word "FAKE" 1500 130 190 $RED -turn 4 -ink 34 -rim 10; Check 118 850 88; Cross 1806 850 88; Word '$40,000' 400 985 118 $GREEN -turn -2 -ink 28; Word '$2,000' 1540 985 118 $RED -turn 2 -ink 28 }
	"caught" { Word "!!" 1822 190 170 $RED -turn 12 -ink 22 -rim 11 }
	"trick" { Word '$12,000!' 960 120 170 $GREEN -turn -2 -ink 34; Arrow @(1806, 1046) @(1830, 846) @(1566, 846) 58 }
	"spot" { Arrow @(520, 96) @(330, 40) @(272, 262) 54 @("FFF27A", "FFB60A"); Arrow @(1420, 96) @(1590, 40) @(1650, 262) 54 @("FFF27A", "FFB60A") }
}
Done "front"
