# Candlestick

An adjustable brass candlestick for Blender with a tallow candle, in the style of the late 1700s.

![A part-burnt candle in its stick](images/preview.jpg)

- **Two pieces:** the stick and the candle
- **The candle burns down:** change its length, and how melted it is
- **Real brass:** tarnished in the grooves, and rubbed bright on the edges
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds, built when you need them
- **CC0:** free for anything, with no credit needed

## Quick start

The parts and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/candlestick
python3 asset-format/asset_tool.py fetch candlestick
```

Then link or append the **Candlestick** collection from `Candlestick.blend`. It has no scripts inside.

Move or turn it with the empty called **Candlestick**. Made and tested in Blender 5.3. Older versions haven't been tested.

## Changing it

Open `Candlestick.blend`, select the empty called **Candlestick**, and find these under **Custom Properties** in the Object tab. Everything follows as you change them.

| Control | What it does |
|---|---|
| Stick height | The candle moves with it |
| Candle length | All of it, with the part inside the socket |
| Burnt | 0 is a new candle |

It isn't lit. For a flame, see [Flame](https://github.com/StoryUniverseStudio/flame).

The design is original. It isn't a copy of a real one.

## What it's made from

| Part | Repository |
|---|---|
| Stick | [Turned part](https://github.com/StoryUniverseStudio/turned-part), [Aged brass](https://github.com/StoryUniverseStudio/brass) |
| Candle | [Candle](https://github.com/StoryUniverseStudio/candle), [Tallow](https://github.com/StoryUniverseStudio/tallow) |

## Rebuilding it

You only need this if you change the design. It's described in one file, `Candlestick.json`, which lists the settings, the parts and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch candlestick --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "candlestick/Candlestick.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Candlestick:Standard"`, or leave out `--make` to build everything.

| Level | For | Faces |
|---|---|---|
| Hero | Close-ups | 226,636 |
| Standard | Normal shots | 5,000 |
| Background | Filling a scene | 249 |

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.5.1/RECIPES.md).

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The linked materials come from other repositories, and use the textures below. The table is [Work table](https://github.com/StoryUniverseStudio/work-table).

They were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Brass | Metal 048 C | [ambientCG](https://ambientcg.com/a/Metal048C) | Not found there | [8K JPG](https://ambientcg.com/get?file=Metal048C_8K-JPG.zip) |
| Pine boards | Wood 098 | [ambientCG](https://ambientcg.com/a/Wood098) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-098) | [8K JPG](https://ambientcg.com/get?file=Wood098_8K-JPG.zip) |
| Board ends | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the recipe, the parts and the program that builds it, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.1.1:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.1.0:** the recipe says where each part comes from. It looks and works the same as before
- **2.0.0:** now built from a recipe, `Candlestick.json`, instead of its own scripts. The ready-made files are no longer stored here, because the recipe can build them. The old files and scripts are in version 1.0.0. It looks and works the same
- **1.0.0:** first version
