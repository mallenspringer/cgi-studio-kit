---
title: "Filmmaking Vernacular to 3D Cinematography Parameters"
scope: "blender-5.2+ / godot-4.7+"
status: "verified"
last_verified: "2026-12-26"
tags: ["cinematography", "camera", "lighting", "color-grading", "directing"]
---

# Filmmaking Vernacular → 3D Parameters

Reference mapping directorial language directly to deterministic Blender 5.2 (and future Godot 4.7) camera, lighting, staging, and color-grading values.

---

## 1. Lenses & Framing (36mm Full-Frame Sensor Default)

| Director Term | Focal Length | Typical Use | Notes |
| :--- | :--- | :--- | :--- |
| **Ultra-Wide / Dramatic Wide** | `18–24mm` | Grand set establishing, claustrophobic distortion up close | Exaggerates foreground/background separation and dolly speed. |
| **Wide Establishing** | `28–35mm` | Room geography, saloon entrance silhouette, low-angle boot step | Natural cinematic wide; standard workhorse for blocking. |
| **Standard / Observational** | `45–50mm` | Over-the-shoulder, walk-and-talk, neutral perspective | Matches human eye compression; great for tracking shots. |
| **Portrait / Medium Close-Up** | `75–85mm` | Hat tilt, facial reaction, character hero framing | Flattering compression; pair with `f/1.8–f/2.8` for creamy bokeh. |
| **Telephoto / Compression** | `105–135mm` | Standoff close-ups, isolating subject against background bokeh | Flattens depth; amplifies handheld micro-shake. |

### Depth of Field (DOF)
- **Deep focus (everything sharp):** `f/8.0 – f/11.0`
- **Cinematic separation:** `f/2.8 – f/4.0`
- **Shallow hero isolation:** `f/1.4 – f/2.0` (always bind `camera.data.dof.focus_object` to an explicit focus empty or target bone so focus racks stay sharp during camera moves).

---

## 2. Camera Movement Grammar

| Term | 3D Implementation |
| :--- | :--- |
| **Locked-Off / Tripod** | Static camera; zero noise modifiers. Lets blocking and performance carry the shot. |
| **Slow Push-In / Dolly-In** | Translate camera along local `-Z` (or follow a straight NURBS path) with `SINE`/`BEZIER` ease-in/out; typical speed `0.15–0.4 m/s`. |
| **Track / Truck** | Lateral move parallel to subject motion; parent camera rig empty to subject path with gentle damping. |
| **Crane / Jib** | Vertical + arc path keeping `Track To` constraint locked on subject anchor. |
| **Handheld / Steadicam** | Add subtle Blender F-Curve `NOISE` modifiers on camera rotation X/Y/Z (`scale: 18–35` frames, `strength: 0.004–0.015 rad` for steadicam, `0.02–0.04 rad` for tense handheld). Never apply raw high-frequency jitter. |
| **Whip Pan** | Rapid 4–8 frame Z-rotation curve with sharp ease + motion blur enabled (`shutter: 0.5`). |
| **Dutch Angle** | Roll camera local Z by `5°–15°` for unease or tension. |

---

## 3. Lighting Vocabulary

- **Motivated Lighting:** Every strong light should correspond to a visible or implied source (e.g., dusty daylight streaming through saloon batwing doors = cool/neutral `5600K–6500K` high-intensity `AREA`/`SPOT`; oil lanterns = warm `2400K–2900K` `POINT`/`AREA` practicals).
- **3-Point Baseline:**
  - **Key:** `30°–45°` off camera axis, elevated `20°–40°`, soft large `AREA` light (`size: 1.0–2.5m`).
  - **Fill:** Opposite side at `1/4` to `1/8` key intensity (low-key/noir/Western = `1/8` or negative fill!).
  - **Rim / Hair / Backlight:** Behind subject aiming toward camera to carve silhouette out of dark backgrounds (crucial for dark feathers on an anthropomorphic crow!).
- **Rembrandt Lighting:** Key at `~45°` horizontal, `~40°` elevation casting a small lit triangle on the shadow-side cheek.
- **Silhouette / Backlit Entrance:** Place strong exterior `SPOT`/`AREA` behind doorway with subtle Principled Volume haze (`density: 0.015–0.04`, `anisotropy: 0.65`) for dusty god-rays; keep interior fill very low.
- **Gobos / Cucoloris:** Project slatted blinds, window muntins, or swinging door shadows using a `SPOT` light with a node shader texture or physical blocker mesh.

---

## 4. Color Management & Grading (Blender 5.2 AgX)

- **Always set:** `scene.view_settings.view_transform = 'AgX'`.
- **Contrast Looks:** `'AgX - Base Contrast'`, `'AgX - Medium High Contrast'`, `'AgX - High Contrast'`, `'AgX - Punchy'`.
- **Western / Golden Saloon Grade:**
  - Warm amber practical highlights (`RGB ~ (1.0, 0.72, 0.42)`), cool desaturated dusty blue-teal exterior shaft (`RGB ~ (0.72, 0.85, 1.0)`), slight lift warmth in shadows or subtle cool shadow / warm highlight split via Compositor `Color Balance` (ASC-CDL Lift/Gamma/Gain).
  - Add subtle Compositor `Glare` (`FOG_GLOW`, low mix `0.08–0.15`) around lanterns and subtle film grain only at Lookdev/Final tiers (skip heavy compositor nodes in `blocking` proxy tier).

---

## 5. Blocking & Pacing Rules of Thumb
- **180-Degree Rule:** Keep camera on one side of the character's line of travel across consecutive shots unless intentionally crossing via a neutral cut or camera move.
- **Shot Duration:** Establishing (`3–5s`), detail/insert (`1.5–2.5s`), hero reaction (`2–4s`), tracking action (`3–5s`). Always render 6–12 handle frames when testing cuts.
- **Silhouette Readability:** For a dark-feathered character (like a crow), separate the character from dark wood interiors with rim light, dusty backlight, or lighter costume accents (tan duster, dusty bandana, hat brim highlight).
