# Quick fixes

| Problem | Fix |
|---|---|
| Render tab hangs on a font | Embed fonts as base64 `@font-face`; do not wait on a font-loading promise |
| Frames differ between renders | Remove clock-based tweens; drive all motion from `useCurrentFrame()` with a fixed seed |
| Model download blocked in cloud timing step | Use ffmpeg `silencedetect` (~ -32 dB, 0.18 s) and map script lines to speech gaps |
| Character sliced by a wall | Keep 1 body width clearance from walls/props; check by calculation before render |
| Two characters overlap | At least 1.2 body widths centre to centre |
| Camera inside furniture or wall | Check every key and every midpoint, not just endpoints |
| Stop-and-go camera | One smooth spline through waypoints; ease only at true start and true end |
| Bare-looking frame | Add pattern to wall/floor, 3-6 story props, a vignette, and an in-world label |
| Flat cheap character | Add 3 clothing layers, shade crescent, rim light and an outline |
| Caption repeats the narration | Delete it. Keep only place, date, name or number, max 3 words |
| 3D render too slow in cloud | Flat sets render ~19 s video in <2 min; 3D ~1 hour per minute. Use your own GPU |
| Chunk timeout | Halve the chunk and retry, then join with ffmpeg |
| Black or single-colour frame | Camera is likely behind a wall or inside an object. Check the contact sheet |
