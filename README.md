# Candlestick

An adjustable brass candlestick for Blender with a tallow candle, in the style of the late 1700s.

![A part-burnt candle in its stick](images/preview.jpg)

- **Two pieces:** the stick and the candle
- **The candle burns down:** change its length, and how melted it is
- **Real brass:** tarnished in the grooves, and rubbed bright on the edges
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

Some parts come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/candlestick
python3 asset-format/asset_tool.py fetch candlestick
```

Then append the collection **Candlestick** from the file you need:

| File | For | Faces |
|---|---|---|
| `Candlestick - Hero.blend` | Close-ups | 226,636 |
| `Candlestick - Standard.blend` | Normal shots | 5,000 |
| `Candlestick - Background.blend` | Filling a scene | 249 |
| `Candlestick.blend` | Changing its size and shape | |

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

`python3 asset-format/asset_tool.py fetch candlestick --build` gets everything needed, using [Asset format](https://github.com/StoryUniverseStudio/asset-format). Then, from this folder, run:

```
blender -b --factory-startup --python-exit-code 1 -P source/build.py
```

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

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.0.0:** first version
