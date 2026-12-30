# Candlestick: notes for AI agents

An adjustable brass candlestick for Blender with a tallow candle, in the style of the late 1700s. It's put together from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Candlestick.json` | The recipe: every setting, part and position. **This is the master** |
| `Candlestick.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Collection:** `Candlestick`. Its empty has the same name, and every piece is its child.
- **Origin:** the middle of the base, on the table. Z is up.
- **Objects:** `Candlestick, <piece>`. There are two: `Candlestick, stick` and `Candlestick, candle`.
- **Identical pieces share a mesh** in ready-made versions. Make one single-user before editing it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.

## Known traps

- **The curves are hidden on purpose.** The turned pieces in the adjustable file are made from them, so don't delete them. Ready-made versions don't have them.
- **The socket is part of the outline,** so it gets deeper as the stick gets taller. It stays 21.6 mm wide.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.

## Change it

Edit `Candlestick.json`, then follow the shared guide. Try the settings at both ends of their ranges, and look for gaps and collisions.
