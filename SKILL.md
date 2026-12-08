---
name: stickman-video-production
description: Produce and revise vertical stick-figure shorts driven by English narration. Use for storyboarding, character animation, Blender scenes, word-synced captions, final export, or fixing long stretches of static footage.
---

# Produce a stick-figure short

Confirm the desired deliverable, language, aspect ratio, and target duration from the user's request. In an existing project, compare the approved reference video and its scene script for character scale, shot length, acting, and set depth. Deliver a materials preview or a finished video as requested.

Read [README.md](README.md) for setup and commands. For Chinese instructions, see the [Simplified Chinese production guide](references/workflow.zh-CN.md).

## Storyboard to the recording

1. Open with a question or event. Write the narration in short lines, synthesize it, and read the actual line and word timings before setting cuts. For historical or religious accounts, attribute the telling consistently across narration and visuals.
2. Assign each shot an in and out time, a narration cue, a subject, a framing, and an action. A 1.5–3 second shot is a starting point for fast educational shorts. Give reading and emotional beats room. Recalculate cuts after recording a new take.
3. Establish place in a wide shot, show action in a medium shot, and emphasize a reaction or object with a close-up. When the narration changes subject, check what the viewer sees at that moment.
4. Use maps briefly to explain a location or direction, then return to the people acting out the story. In one 33-second episode, the first cut spent about 25 seconds on maps. A 15-shot revision reduced map time to about three seconds and brought the characters into the opening and ending.

## Build readable shots

- Keep simple faces, round heads, and thin limbs. Use clothes, headwear, color, and size to distinguish characters. Turn reference designs into separate transparent sprite parts for the rig.
- Give each shot a readable action. A traveler can point before walking, while a companion turns to follow the gesture. Use pauses, shifts in gaze, reaching, turning, and expression changes to carry the scene during voice-over.
- Build depth with foreground elements, a clear area for the actors, and a recognizable distant silhouette. Keep faces and important props lit, and reserve space for captions and location labels in the vertical frame.
- Render representative stills and a short segment before the full render. Look for clipped gestures, feet intersecting the ground, character overlap, dim faces, and transitions that miss the narration.

## Run and review

Use the included example as a starting point. Configure the narrator in script.json and the cast in cast.json. Generate voice.wav, timing.json, and the character PNGs. In scene.py, use T.line(i) or T.at("word") to connect cuts to the voice. Disambiguate repeated words with n or after. Keep walking paths within a set and place a separate character instance in each distant set.

Use the documented Blender Desktop entry point if background rendering crashes during GPU initialization. Archive old frames before re-rendering and confirm the new sequence is complete before composing the MP4.

Watch the whole export. Check the opening, transitions, and closing against the narration. Confirm that captions are readable, frame numbering is continuous, and audio and video decode at the expected duration. Provide the MP4 and editable scene when requested. Before public release, review asset permissions and attribution and preserve the upstream license for redistributed code.
