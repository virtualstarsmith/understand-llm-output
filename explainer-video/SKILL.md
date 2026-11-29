---
name: explainer-video
description: Create a custom narrated explainer video for a topic or process. Use when the user asks for a video or when motion, time, or a multi-stage transformation is substantially easier to understand as a video.
---

# Explainer Video

Create a bespoke visual explanation with time-based narration. Karpathy is most bullish on custom explainer videos and suggests a 3Blue1Brown-like explanatory approach. Treat that as an invitation to make the visuals serve the reasoning, not to copy a creator's branding, assets, or exact scenes.

## Make the Video

1. Define the audience, learning goal, core claim, and target duration. Use the shortest duration that can explain the idea accurately.
2. Break the explanation into a sequence of scenes. For each scene, specify its purpose, narration, visual state, and timing. Let visuals reveal, build, compare, or transform the idea instead of placing static slides behind narration.
3. Write narration in clear language. Preserve conditions and uncertainty. Keep on-screen text short and synchronized with what the narration explains.
4. Render a video when local tools are available and the user has not requested a production package only. Prefer local/free tools. On Windows, `scripts/render_explainer.py` can capture a deterministic HTML animation, synthesize scene narration with Windows System.Speech, and encode MP4 with FFmpeg. The HTML must expose `window.renderAt(sceneIndex, sceneTime, globalTime)`; use [assets/renderer-template.html](assets/renderer-template.html) as a starting point and [assets/video-project.example.json](assets/video-project.example.json) for the project schema. Run `python scripts/render_explainer.py --help` or `--list-voices` for local setup details.
5. If local rendering is unavailable, create a production-ready package with narration, timed scene descriptions, visual directions, and a render plan. State clearly that it is not a rendered video.

## Audio and Cost

Use a local voice by default when it is suitable. Karpathy mentions ElevenLabs as an example and also suggests free local alternatives. Use a paid service, external API, or billable render only when the user explicitly authorizes that choice. Keep API keys out of source files, logs, and generated artifacts; use the provider's secure credential mechanism.

## Verify Before Delivery

Play the rendered file and check that it opens, narration is audible and synchronized, scene changes occur as planned, and the final frame is not cut off. Check the output duration and resolution. Link the actual video file and describe any limitation. Never describe a storyboard, script, or silent render as a finished narrated video.
