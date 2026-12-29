# Candlestick: notes for AI agents

An adjustable brass candlestick for Blender with a tallow candle, in the style of the late 1700s. It's put together from other repositories. `README.md` explains it to people. This file covers what you need to use or change it.

## Files

| File | What it is |
|---|---|
| `Candlestick - *.blend` | Plain meshes, at each detail level. Materials are linked |
| `Candlestick.blend` | The adjustable one, with every modifier and driver kept |
| `source/candlestick.py` | Where every piece goes, and how it follows the controls. **This is the master** |
| `source/live.py` | Turns the sizes in that script into drivers |
| `source/build.py` | Rebuilds every `.blend` here |
| `asset.json` | The version, and which other repositories this needs, at the exact versions used. [Format](https://github.com/StoryUniverseStudio/asset-format) |

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Candlestick.blend", link=False) as (src, dst):
    dst.collections = ["Candlestick"]
bpy.context.scene.collection.children.link(dst.collections[0])
control = bpy.data.objects["Candlestick"]
for name, value in {"Candle length": 0.15, "Burnt": 0.0}.items():
    control[name] = value
control.update_tag()
bpy.context.view_layer.update()
```

- **For a fixed size,** load the same collection from the Standard file instead. It has no controls.
- **Keep the folders** listed under `open` in `asset.json` beside this one, or parts of it will be missing.
- Units are metres, and angles are radians.

## What to rely on

- **Collection:** `Candlestick`. Its empty has the same name, and every piece is its child.
- **Origin:** the middle of the base, on the table. Z is up.
- **Objects:** `Candlestick, <piece>`. There are two: `Candlestick, stick` and `Candlestick, candle`.
- **Identical pieces share a mesh** in the ready-made files. Make one single-user before editing it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.
- **Drivers are simple expressions,** so they work without allowing scripts to run.

## Known traps

- **The curves are hidden on purpose.** The turned pieces in the adjustable file are made from them, so don't delete them. The ready-made files don't have them.
- **The socket is part of the outline,** so it gets deeper as the stick gets taller. It stays 21.6 mm wide.

## Change it

1. Edit `source/candlestick.py`. Sizes are at the top. `control(...)` makes a size adjustable in Blender.
2. Get every repository it needs with `asset_tool.py fetch candlestick --build`.
3. Run `blender -b --factory-startup --python-exit-code 1 -P source/build.py`. It stops if any surface has gaps or a driver is broken. Set `LEVELS="Master Standard"` to build only some files.
4. Try the controls at both ends of their ranges, look for gaps and collisions, and look at renders.
5. Keep collection, object and control names, and origins, the same, because other scenes depend on them. If one has to change, make it a new major version.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.
