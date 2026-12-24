// Films one rectangle of the Roblox Studio window at the game's own frame rate: every new picture becomes one JPEG.
// Rec.exe list                       -> Studio window and its child rectangles
// Rec.exe <outDir> <seconds> x y w h -> screen rectangle; writes 00001.jpg ... and times.txt (ms)
using System; using System.Collections.Generic; using System.Collections.Concurrent; using System.Diagnostics; using System.Drawing; using System.Drawing.Imaging; using System.IO; using System.Runtime.InteropServices; using System.Text; using System.Threading;
class Rec {
  [DllImport("user32.dll")] static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] static extern IntPtr GetDC(IntPtr h);
  [DllImport("gdi32.dll")] static extern IntPtr CreateCompatibleDC(IntPtr h);
  [DllImport("gdi32.dll")] static extern IntPtr SelectObject(IntPtr h, IntPtr o);
  [DllImport("gdi32.dll")] static extern bool BitBlt(IntPtr d, int x, int y, int w, int h, IntPtr s, int sx, int sy, int op);
  [StructLayout(LayoutKind.Sequential)] struct BI { public int size, w, h; public short planes, bits; public int comp, img, xp, yp, used, imp; }
  [DllImport("gdi32.dll")] static extern IntPtr CreateDIBSection(IntPtr dc, ref BI bi, int use, out IntPtr bits, IntPtr sec, int off);
  [DllImport("dwmapi.dll")] static extern int DwmFlush();
  [DllImport("user32.dll")] static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] static extern IntPtr GetForegroundWindow();
  delegate bool EP(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] static extern bool EnumChildWindows(IntPtr p, EP cb, IntPtr l);
  [StructLayout(LayoutKind.Sequential)] struct RC { public int l, t, r, b; }
  [DllImport("user32.dll")] static extern bool GetWindowRect(IntPtr h, out RC r);
  [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern int GetClassName(IntPtr h, StringBuilder s, int n);
  [DllImport("kernel32.dll")] static extern void RtlMoveMemory(IntPtr d, IntPtr s, IntPtr n);
  [DllImport("d3d11.dll")] static extern int D3D11CreateDevice(IntPtr ad, int type, IntPtr sw, int flags, IntPtr fl, int n, int sdk, out IntPtr dev, out int lv, out IntPtr ctx);
  [DllImport("kernel32.dll")] static extern uint SetThreadExecutionState(uint f);
  [UnmanagedFunctionPointer(CallingConvention.StdCall)] delegate int DQI(IntPtr t, ref Guid g, out IntPtr o);
  [UnmanagedFunctionPointer(CallingConvention.StdCall)] delegate int DOut(IntPtr t, out IntPtr o);
  [UnmanagedFunctionPointer(CallingConvention.StdCall)] delegate int DEnum(IntPtr t, int i, out IntPtr o);
  [UnmanagedFunctionPointer(CallingConvention.StdCall)] delegate int DDup(IntPtr t, IntPtr dev, out IntPtr o);
  [UnmanagedFunctionPointer(CallingConvention.StdCall)] unsafe delegate int DAcq(IntPtr t, int ms, long* info, out IntPtr res);
  [UnmanagedFunctionPointer(CallingConvention.StdCall)] delegate int DVoid(IntPtr t);
  [UnmanagedFunctionPointer(CallingConvention.StdCall)] unsafe delegate int DTex(IntPtr t, int* desc, IntPtr init, out IntPtr o);
  [UnmanagedFunctionPointer(CallingConvention.StdCall)] unsafe delegate void DCopy(IntPtr t, IntPtr dst, int ds, int x, int y, int z, IntPtr src, int ss, int* box);
  [UnmanagedFunctionPointer(CallingConvention.StdCall)] unsafe delegate int DMap(IntPtr t, IntPtr r, int s, int type, int fl, long* m);
  [UnmanagedFunctionPointer(CallingConvention.StdCall)] delegate void DUnmap(IntPtr t, IntPtr r, int s);
  static T V<T>(IntPtr o, int i) { return (T)(object)Marshal.GetDelegateForFunctionPointer(Marshal.ReadIntPtr(Marshal.ReadIntPtr(o), i * IntPtr.Size), typeof(T)); }
  static void Ok(int hr, string w) { if (hr < 0) throw new Exception(w + " 0x" + hr.ToString("x")); }
  static IntPtr QI(IntPtr o, string g) { var id = new Guid(g); IntPtr r; Ok(V<DQI>(o, 0)(o, ref id, out r), "QI"); return r; }
  static IntPtr Studio() { foreach (var p in Process.GetProcessesByName("RobloxStudioBeta")) if (p.MainWindowHandle != IntPtr.Zero) return p.MainWindowHandle; return IntPtr.Zero; }
  static void Main(string[] a) {
    SetProcessDPIAware(); IntPtr st = Studio(); RC r;
    if (a[0] == "list") { GetWindowRect(st, out r); Console.WriteLine("window {0} {1} {2} {3} front {4}", r.l, r.t, r.r - r.l, r.b - r.t, GetForegroundWindow() == st);
      EnumChildWindows(st, delegate(IntPtr h, IntPtr l) { RC q; GetWindowRect(h, out q); var s = new StringBuilder(200); GetClassName(h, s, 200); if (IsWindowVisible(h)) Console.WriteLine("  {0} {1} {2} {3} {4}", s, q.l, q.t, q.r - q.l, q.b - q.t); return true; }, IntPtr.Zero); return; }
    string dir = a[0]; double sec = double.Parse(a[1]); int X = int.Parse(a[2]), Y = int.Parse(a[3]), W = int.Parse(a[4]), H = int.Parse(a[5]);
    Directory.CreateDirectory(dir); IntPtr dev, ctx, ad, ou, dup, stg; int lv; Ok(D3D11CreateDevice(IntPtr.Zero, 1, IntPtr.Zero, 0, IntPtr.Zero, 0, 7, out dev, out lv, out ctx), "device");
    IntPtr dx = QI(dev, "54ec77fa-1377-44e6-8c32-88fd5f44c84c"); Ok(V<DOut>(dx, 7)(dx, out ad), "adapter"); Ok(V<DEnum>(ad, 7)(ad, 0, out ou), "output"); IntPtr o1 = QI(ou, "00cddea8-939b-4b83-a340-a685226666cc"); Ok(V<DDup>(o1, 22)(o1, dev, out dup), "duplicate");
    unsafe { int* d = stackalloc int[11]; d[0] = W; d[1] = H; d[2] = 1; d[3] = 1; d[4] = 87; d[5] = 1; d[6] = 0; d[7] = 3; d[8] = 0; d[9] = 0x20000; d[10] = 0; Ok(V<DTex>(dev, 5)(dev, d, IntPtr.Zero, out stg), "texture"); }
    var acq = V<DAcq>(dup, 8); var rel = V<DVoid>(dup, 14); var copy = V<DCopy>(ctx, 46); var map = V<DMap>(ctx, 14); var unmap = V<DUnmap>(ctx, 15);
    int len = W * H * 4; var pool = new ConcurrentBag<IntPtr>(); var q2 = new BlockingCollection<KeyValuePair<int, IntPtr>>(260); var ts = new List<double>(); int made = 0;
    ImageCodecInfo jp = null; foreach (var c in ImageCodecInfo.GetImageEncoders()) if (c.MimeType == "image/jpeg") jp = c;
    var th = new List<Thread>(); for (int i = 0; i < 6; i++) { var t = new Thread(delegate() { var ep = new EncoderParameters(1); ep.Param[0] = new EncoderParameter(System.Drawing.Imaging.Encoder.Quality, 95L);
      foreach (var k in q2.GetConsumingEnumerable()) { using (var b = new Bitmap(W, H, W * 4, PixelFormat.Format32bppRgb, k.Value)) b.Save(Path.Combine(dir, k.Key.ToString("00000") + ".jpg"), jp, ep); pool.Add(k.Value); } }); t.Priority = ThreadPriority.BelowNormal; t.Start(); th.Add(t); }
    SetForegroundWindow(st); Thread.CurrentThread.Priority = ThreadPriority.Highest; var sw = Stopwatch.StartNew(); long last = 0; int n = 0, grabs = 0;
    SetThreadExecutionState(0x80000003); double f0 = Stopwatch.Frequency / 1000.0; long start = Stopwatch.GetTimestamp();
    unsafe { long* info = stackalloc long[8]; long* mp = stackalloc long[3]; int* box = stackalloc int[6]; box[0] = X; box[1] = Y; box[2] = 0; box[3] = X + W; box[4] = Y + H; box[5] = 1;
    while (sw.Elapsed.TotalSeconds < sec) { IntPtr res; int hr = acq(dup, 100, info, out res); if (hr == unchecked((int)0x887A0027)) continue; Ok(hr, "frame"); long at = info[0];
      if (at == 0) { Marshal.Release(res); rel(dup); continue; }
      IntPtr tex = QI(res, "6f15aaf2-d208-4e89-9ab4-489535d34f9c"); copy(ctx, stg, 0, 0, 0, 0, tex, 0, box); Marshal.Release(tex); Marshal.Release(res); rel(dup); grabs++;
      Ok(map(ctx, stg, 0, 1, 0, mp), "map"); byte* src = (byte*)mp[0]; int pitch = (int)(mp[1] & 0xffffffff);
      long hs = 17; for (int y = 3; y < H; y += 7) { int* row = (int*)(src + (long)y * pitch); for (int x = y % 13; x < W; x += 13) hs = hs * 31 + row[x]; }
      if (hs != last) { last = hs; IntPtr m; if (!pool.TryTake(out m)) { m = Marshal.AllocHGlobal(len); made++; } for (int y = 0; y < H; y++) RtlMoveMemory(m + y * W * 4, (IntPtr)(src + (long)y * pitch), (IntPtr)(W * 4)); n++; ts.Add((at - start) / f0); q2.Add(new KeyValuePair<int, IntPtr>(n, m)); }
      unmap(ctx, stg, 0); } }
    q2.CompleteAdding(); foreach (var t in th) t.Join();
    using (var f = new StreamWriter(Path.Combine(dir, "times.txt"))) foreach (var t in ts) f.WriteLine(t.ToString("0.00", System.Globalization.CultureInfo.InvariantCulture));
    var g = new List<double>(); for (int i = 1; i < ts.Count; i++) g.Add(ts[i] - ts[i - 1]); g.Sort(); if (g.Count == 0) { Console.WriteLine("nothing moved on the screen"); return; }
    Console.WriteLine("frames {0} of {1} grabs, gap median {2:0.0} p90 {3:0.0} p99 {4:0.0} max {5:0.0} ms, buffers {6}", n, grabs, g[g.Count / 2], g[(int)(g.Count * .9)], g[(int)(g.Count * .99)], g[g.Count - 1], made);
  }
}
