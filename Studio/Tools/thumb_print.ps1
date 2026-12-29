# REAL OR FAKE - the print of the big stamp as a picture without background, for thumbs.py
#   powershell -NoProfile -ExecutionPolicy Bypass -File thumb_print.ps1 -Out print.png -Text FAKE [-Look solid|frame] [-Color E01B22] [-Paper FFF6E4]
param([string]$Out, [string]$Text = "FAKE", [string]$Look = "solid", [string]$Color = "E01B22", [string]$Paper = "FFF6E4")
Add-Type -AssemblyName System.Drawing
$font = Get-ChildItem "$env:LOCALAPPDATA\Roblox\Versions\*\content\fonts\Montserrat-Black.ttf" | Sort-Object LastWriteTime -Descending | Select-Object -First 1
if (-not $font) { throw "the font Montserrat-Black.ttf is not on this PC. It comes with Roblox Studio" }
$fonts = New-Object System.Drawing.Text.PrivateFontCollection
$fonts.AddFontFile($font.FullName)
$w, $h = 1500, 640
$pic = New-Object System.Drawing.Bitmap($w, $h, [System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
$g = [System.Drawing.Graphics]::FromImage($pic); $g.SmoothingMode = "AntiAlias"
function Hex($s) { [System.Drawing.ColorTranslator]::FromHtml("#$s") }
$g.Clear([System.Drawing.Color]::FromArgb(0, (Hex $Color)))
function Plate($in, $r) {
	$p = New-Object System.Drawing.Drawing2D.GraphicsPath; $a, $b, $c, $d = $in, $in, ($w - $in), ($h - $in)
	$p.AddArc($a, $b, 2 * $r, 2 * $r, 180, 90); $p.AddArc($c - 2 * $r, $b, 2 * $r, 2 * $r, 270, 90); $p.AddArc($c - 2 * $r, $d - 2 * $r, 2 * $r, 2 * $r, 0, 90); $p.AddArc($a, $d - 2 * $r, 2 * $r, 2 * $r, 90, 90); $p.CloseFigure(); $p
}
$ink = New-Object System.Drawing.SolidBrush((Hex $Color)); $white = New-Object System.Drawing.SolidBrush((Hex $Paper))
$path = New-Object System.Drawing.Drawing2D.GraphicsPath([System.Drawing.Drawing2D.FillMode]::Winding)
$path.AddString($Text, $fonts.Families[0], 0, 400, (New-Object System.Drawing.PointF(0, 0)), [System.Drawing.StringFormat]::GenericTypographic)
$b = $path.GetBounds(); $kx, $ky = (1180 / $b.Width), (356 / $b.Height)
$m = New-Object System.Drawing.Drawing2D.Matrix; $m.Translate($w / 2, $h / 2); $m.Scale($kx, $ky); $m.Translate(-($b.X + $b.Width / 2), -($b.Y + $b.Height / 2)); $path.Transform($m)
if ($Look -eq "solid") {
	$g.FillPath($white, (Plate 8 92)); $g.FillPath($ink, (Plate 34 72)); $g.FillPath($white, (Plate 62 50)); $g.FillPath($ink, (Plate 80 36)); $g.FillPath($white, $path)
} else {
	$pen = New-Object System.Drawing.Pen((Hex $Color), 46); $g.DrawPath($pen, (Plate 40 70)); $g.FillPath($ink, $path)
}
$pic.Save($Out, [System.Drawing.Imaging.ImageFormat]::Png)
