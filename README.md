# Intellien Pet Toolkit

An experimental workflow for making an animated ChatGPT Pet: storyboard the behavior, render the poses in Blender, assemble the sprite sheet, and review the loop at its actual size. This is a community experiment, not an official OpenAI or IntelliArts release or a production-ready character rig.

## What you can use today

This repository contains the sprite-sheet builder for **your own artwork** and a nine-state acting guide. The branded Intellien model, textures, render previews, and install kit are not in the public distribution while their redistribution rights are being confirmed. The MIT license covers the original toolkit code and documentation, not any third-party artwork or brands.

## Build and install a pet

1. Prepare transparent 192 × 208 PNG frames named `00-00.png`, `00-01.png`, etc. See [the acting guide](MOTION.md) for the required rows and frame counts.
2. Install Pillow (`python -m pip install Pillow`), then run `python build_atlas.py frames intellien/spritesheet.webp` against an existing output folder.
3. On macOS desktop, put `pet.json` and `spritesheet.webp` in `~/.codex/pets/intellien/`. Use this manifest shape with your own pet name and ID: `{"id":"intellien","displayName":"Intellien","description":"Experimental desk companion","spritesheetPath":"spritesheet.webp"}`. Back up an existing folder before replacing it. In ChatGPT desktop, go to Settings > Pets, select Refresh, then select the pet. Use `/pet` to show the overlay.
4. On supported ChatGPT web accounts, upload the 1536 × 1872 PNG or WebP in Settings > Personalization > Pet. Local pets do not automatically sync to the web. See [ChatGPT Learn](https://learn.chatgpt.com/docs/pets).

A local AI assistant can copy the same two files for you. Ask it to install the pet locally, back up any previous version, and leave every other pet unchanged. It does not need credentials or an installer with elevated privileges.

## Contribute

Animation ideas, installation fixes, and pull requests are welcome. For a motion proposal, name the state, say what the user should read in the pose, and show a short before/after GIF at pet size. Only contribute assets you have permission to redistribute.
