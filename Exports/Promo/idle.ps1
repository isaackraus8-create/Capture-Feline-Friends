# waits until nobody has touched mouse or keyboard for $need seconds (at most $max seconds), so filming the screen never catches someone's work
param([int]$need = 45, [int]$max = 540)
Add-Type @"
using System; using System.Runtime.InteropServices;
public static class Idle { [StructLayout(LayoutKind.Sequential)] struct L { public uint s, t; } [DllImport("user32.dll")] static extern bool GetLastInputInfo(ref L l);
 public static double Sec() { var l = new L(); l.s = 8; GetLastInputInfo(ref l); return unchecked((uint)Environment.TickCount - l.t) / 1000.0; } }
"@
$t = 0; while ([Idle]::Sec() -lt $need -and $t -lt $max) { Start-Sleep 3; $t += 3 }
"idle $([math]::Round([Idle]::Sec())) s after waiting $t s"
