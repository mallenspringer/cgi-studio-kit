# CGI Studio Kit

Shared **Blender addons, Godot cinematic plugins, filmmaking reference docs, and Antigravity skills** used across all **CGIStudio** projects—and directly usable manually inside Blender and Godot.

## Why Separate From `CGIStudio` & `game-studio-kit`?
- **Film projects stay local** (heavy `.blend`, `.glb`, proxies, WAV stems, 4K renders live in `~/CGIProjects/<ProjectName>/`).
- **The app lives in `CGIStudio/`** (NLE, 3D viewer, annotation queue, `agy` CLI runner, render worker).
- **Reusable creative plugins & filmmaking grammar live here (`cgi-studio-kit/`):** versioned in Git, available across every film project, and linkable straight into Blender so every homebrew plugin the agent writes or revises works both headlessly in CGIStudio and manually in Blender's UI.

## Linking `blender_addons/` for Manual Use in Blender 5.2+
1. Open Blender → **Edit → Preferences → File Paths → Script Directories**.
2. Add a new directory pointing to:
   `C:\Users\Michael\Documents\00 - apps\cgi-studio-kit\blender_addons`
   *(Or register individual addon folders / symlink into your Blender user addons path.)*
3. Restart Blender (or click Refresh) and enable any addon from **Edit → Preferences → Add-ons**.

## Directory Layout
```text
cgi-studio-kit/
├── CATALOG.md                     # Master index of plugins, cinematography refs, and skills
├── schemas/
│   └── plugin-manifest.schema.json # Contract read by CGIStudio's annotation plugin picker
├── blender_addons/                # Native Blender 5.2+ addons (each has manifest.json + AGENT_API.md)
├── godot_plugins/                 # Phase 4 Godot 4.7 cinematic/Movie Maker plugins
├── reference/
│   ├── cinematography/            # Filmmaking vernacular -> 3D camera, lighting, grading math
│   ├── engines/                   # Version-tagged Blender 5.2 & Godot 4.7 rendering gotchas
│   └── patterns/                  # Reusable rigging, lookdev, and beat-sync patterns
├── inbox/                         # Staging queue for newly discovered rendering/pipeline learnings
└── plugins/
    └── cgi-studio-kit/            # Global Antigravity plugin (rules + skills)
```
