# Intellien Pet Toolkit

An experimental character and animation toolkit for compatible ChatGPT Pets. This is not an official release from OpenAI or IntelliArts and is not a production-ready character rig.

## Download Intellien

Open [the Intellien v0.2.0 release](https://github.com/denysBiriukov13/intellien-pet/releases/tag/v0.2.0) and download **Intellien-v0.2.0.zip** under **Assets**. GitHub's automatic **Source code** downloads contain this repository, not the branded asset kit.

- **Install:** unzip, then use the bundled README to install the manifest and WebP on supported macOS clients. The included installer backs up an existing Intellien and does not change other Pets. A separate v2 PNG is included for supported upload flows. Local and account-side Pets do not sync automatically; merging a PR does not change anyone's installed Pet.
- **Edit:** open the included Blender scene with automatic script execution disabled. The ZIP contains the editable rig and stored actions, authoring scripts for the four newest prop scenes, and exact editable atlas cells. The four prop scenes are script-authored, not four actions baked into the scene.
- **Review:** the ZIP includes nine state GIFs, a four-scene MP4 and verified checksums. Timing in the previews does not prove runtime transitions in the app.

## Build a sprite sheet

Use transparent 192 × 208 PNG cells named `00-00.png`, `00-01.png`, and so on. See [the motion guide](MOTION.md) for the standard rows.

```bash
python -m pip install Pillow
python build_atlas.py frames rebuilt-v2.png --layout v2
python -m unittest -v
```

The default `v1` layout produces a 1536 × 1872 atlas for the original local format. The `v2` layout requires rows 9–10 for the sixteen clockwise look poses, produces a 1536 × 2288 atlas, and includes `00-06.png` as the optional neutral cell when present. Build into a new file. See the release README for rebuilding the bundled atlas, editing the scene, and installing into supported Pets.

## Licensing and contributions

[MIT](LICENSE) covers the original toolkit code and documentation. The separately distributed model, textures, sprite sheets, animations and branded assets are covered by the [Artwork Terms](ARTWORK-TERMS.md): public noncommercial installation and editing only; no third-party commercial use or trademark license. IntelliArts' commercial use is subject to its separate authorization. Do not commit third-party assets or redistribute the release package; link to the official download.

Animation ideas, installation fixes and pull requests are welcome. For motion changes, describe the state and include a small before/after preview you have permission to share.
