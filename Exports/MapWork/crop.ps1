# crop.ps1 <file> <row height> <rows per part> : cuts a long sheet into parts (renders/_part1.png ...)
param($f, [int]$row, [int]$n)
Add-Type -AssemblyName System.Drawing
$i = [System.Drawing.Bitmap]::FromFile((Resolve-Path $f)); $h = $row * $n; $k = 0
for ($y = 0; $y -lt $i.Height; $y += $h) { $k++; $e = [Math]::Min($h, $i.Height - $y); $c = $i.Clone((New-Object System.Drawing.Rectangle 0, $y, $i.Width, $e), $i.PixelFormat); $c.Save((Join-Path (Split-Path (Resolve-Path $f)) "_part$k.png")); $c.Dispose() }
"$k parts"; $i.Dispose()
