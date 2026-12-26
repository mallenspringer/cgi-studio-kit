# CGI Studio Kit — Global Studio Rules

Apply these rules when working inside **CGIStudio** or a **3D film/animation project** (ignore them for unrelated projects).

The shared CGI plugin and reference repository lives at:
`C:\Users\Michael\Documents\00 - apps\cgi-studio-kit`

## 1. Use Filmmaking Vernacular & Existing Plugins First
- Before hand-coding camera rigs, lighting setups, physics helpers, or color grading in a shot script, check `C:\Users\Michael\Documents\00 - apps\cgi-studio-kit\CATALOG.md` and `reference/cinematography/filmmaking-vernacular.md`.
- Prefer calling reusable plugins from `cgi-studio-kit/blender_addons/` (or `godot_plugins/`) via their `AGENT_API.md` over duplicating boilerplate inside individual shot scripts.

## 2. Respect Hardware Constraints (GTX 1660 Ti — 6 GB VRAM)
- Keep iterative previews in `blocking` (`540p` EEVEE) or `lookdev` (`720p`) tier; reserve `1080p`/`4K` Cycles for explicit final renders.
- Always invoke Blender headlessly via `J:\Blender\blender.exe --background --python-exit-code 1` and avoid relying on `VIEW_3D` UI context in headless scripts.

## 3. Keep Film Content Local, Plugins Shared
- Film assets, `.blend` files, proxy MP4s, and renders stay strictly inside the local film project folder.
- Any reusable tool or plugin authored/revised from chat or an annotation belongs in `cgi-studio-kit/` with a valid `manifest.json` and `AGENT_API.md` (use the `cgi-author-plugin` skill).
