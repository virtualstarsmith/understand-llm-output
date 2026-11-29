---
name: explain-webpage
description: Build an interactive HTML explanation that helps people inspect a topic, process, or changing scenario. Use when the user asks for a web page or HTML explainer, or when exploration and interaction materially improve understanding.
---

# Explain with a Web Page

Create a usable web experience, not a description of one. Apply this skill when the user requests HTML or when interacting with the material is materially clearer than reading a static explanation.

## Design the Interaction

Choose an interaction that teaches the subject: reveal stages, change a meaningful parameter, compare alternatives, inspect layers, or show cause and effect. Tie each control to the concept it explains. If interaction adds no understanding, deliver a simple page rather than decorative controls.

For a one-off explainer, prefer a self-contained HTML file that opens locally. In an existing app, follow its framework and visual conventions. Keep the explanation itself prominent; use a restrained, readable layout with clear labels, working controls, and responsive behavior.

## Preserve Meaning

Represent source facts, assumptions, and uncertainty accurately. Give units and valid ranges for parameters. Make state changes visible and reversible where useful. Do not imply that a simulation is a verified prediction; label illustrative models and assumptions.

## Verify Before Delivery

Open or run the page and test each interaction, boundary value, navigation path, and small-screen layout that matters. Check that the page renders without console errors and that text and controls remain legible. Link the created artifact and state any material limitation; do not call it interactive if controls do not work.
