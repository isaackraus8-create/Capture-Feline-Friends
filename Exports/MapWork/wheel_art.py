# The colour wheel of the pet naming card (hue round the circle, saturation outward): out/color_wheel.png. Run with Blender's python.
import numpy as np, zlib, struct, os
N = 512; S = 2; y, x = (np.mgrid[0:N * S, 0:N * S] + .5) / (N * S) * 2 - 1; r = np.hypot(x, y); h = (np.arctan2(-y, x) / (2 * np.pi)) % 1; s = np.clip(r / .985, 0, 1)
rgb = np.stack([1 - s * (1 - np.clip(np.abs((h * 6 - o) % 6 - 3) - 1, 0, 1)) for o in (0, 2, 4)], 2); a = (r < .995).astype(float)
im = np.concatenate([rgb, a[..., None]], 2).reshape(N, S, N, S, 4).mean((1, 3)); im[..., :3] = np.where(im[..., 3:] > 0, im[..., :3], 1); d = (im * 255 + .5).astype(np.uint8)
raw = b"".join(b"\0" + d[i].tobytes() for i in range(N)); ch = lambda t, b: struct.pack(">I", len(b)) + t + b + struct.pack(">I", zlib.crc32(t + b))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "color_wheel.png"), "wb").write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", N, N, 8, 6, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw, 9)) + ch(b"IEND", b""))
print("red at right:", d[256, 500], "green up-left:", d[256 - 200, 256 - 115], "blue down-left:", d[256 + 200, 256 - 115])
