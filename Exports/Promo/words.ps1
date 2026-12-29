# words.ps1 <font.ttf> <out.png> : OUT NOW, white on black, 1080x320 (for outnow.py)
param($font,$out) Add-Type -AssemblyName System.Drawing
$c=New-Object System.Drawing.Text.PrivateFontCollection; $c.AddFontFile($font); $b=New-Object System.Drawing.Bitmap 1080,320; $g=[System.Drawing.Graphics]::FromImage($b); $g.Clear([System.Drawing.Color]::Black); $g.SmoothingMode='AntiAlias'
$p=New-Object System.Drawing.Drawing2D.GraphicsPath; $p.FillMode='Winding' <# N and W are overlapping shapes #>; $fam=$c.Families[0]; $st=[System.Drawing.FontStyle]::Regular; if(-not $fam.IsStyleAvailable($st)){$st=[System.Drawing.FontStyle]::Bold}
$p.AddString('OUT NOW',$fam,[int]$st,200,(New-Object System.Drawing.PointF 0,0),[System.Drawing.StringFormat]::GenericTypographic)
$r=$p.GetBounds(); $s=880/$r.Width; $m=New-Object System.Drawing.Drawing2D.Matrix; $m.Translate(540,160); $m.Scale($s,$s); $m.Translate(-($r.X+$r.Width/2),-($r.Y+$r.Height/2)); $p.Transform($m); $g.FillPath([System.Drawing.Brushes]::White,$p); $b.Save($out); "$($fam.Name) $s $($r.Height*$s)"
