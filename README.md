# Stickman Video Production

English · [简体中文](README.zh-CN.md)

Make vertical stick-figure shorts with English narration and synchronized captions. This repository includes the production skill, the Python toolkit, and the script, cast definitions, and revised Blender scene for the example episode *Why Was Jesus Called Jesus of Nazareth?*

## Build the example

Install Python 3.10+ and Blender 4.2+. From the repository root, run:

    python3 kit/setup.py

On Windows, use py -3 in place of python3. Setup resolves local tools, prepares the Python and voice dependencies, and writes kit/env.json. The first model download requires internet access.

Replace PY and BLENDER below with the executable paths in kit/env.json. Quote paths containing spaces.

    PY kit/voice.py examples/jesus-origins
    PY kit/chars.py examples/jesus-origins
    BLENDER -b --factory-startup --python kit/render.py -- examples/jesus-origins --stills auto
    BLENDER -b --factory-startup --python kit/render.py -- examples/jesus-origins --preview --save
    PY kit/finish.py examples/jesus-origins --out episode.mp4

The output is examples/jesus-origins/episode.mp4. The original edit ran about 34 seconds. Regenerating the narration can change its duration. For a full-resolution render, drop --preview and move previous renders out of the frames directory before starting.

## How the toolkit works

| Stage | Inputs and code | Outputs |
|---|---|---|
| Narration | Edit the lines, voice, speed, and pauses in script.json. voice.py synthesizes narration with Kokoro and uses faster-whisper for word timing. | voice.wav and timing.json |
| Character art | Define clothes, headwear, hair, colors, and height in cast.json. chars.py draws transparent heads, expressions, bodies, and limbs. | Sprite parts and a lineup image in cast/ |
| Animation | render.py loads scene.py. studio.py uses Blender's Python interface to build sets and keyframe the camera and characters. Edit walk, gesture, expr, or shot calls to change the performance and framing. | Rendered frames, stills, and optional scene.blend |
| Finishing | finish.py uses timing.json to draw synchronized captions and FFmpeg to encode the frames with narration and optional music. | MP4 |
| Review | check.py analyzes the rendered video. Its default duration checks reflect the upstream short format, so review intentional shorter episodes against their own target. | Review report and frame sheet |

## Render from Blender Desktop

If Blender crashes during GPU initialization in background mode, open a fresh Blender Desktop session. Save any open work first, since scene setup resets the current session. In Blender's Python Console, replace the placeholder paths with your absolute repository paths:

    import runpy; runpy.run_path("/absolute/path/stickman-video-production/kit/render_desktop.py")["render"]("/absolute/path/stickman-video-production/examples/jesus-origins", "--preview", "--save")

Run finish.py from your terminal after rendering completes.

For shot design and review, see [SKILL.md](SKILL.md). The toolkit is based on [stickman-whatif-studio](https://github.com/erickinorganico/what-if-stick-animation) and retains its [MIT license](LICENSE). Blender, model weights, caches, and rendered outputs are obtained or generated locally.
