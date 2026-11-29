---
name: explain-diagram
description: Create a diagram or image that makes a topic easier to understand. Use when the user asks for a visual explanation or when structure, sequence, hierarchy, comparison, or relationships are the main obstacle.
---

# Explain with a Diagram

Use a visual to make the content easier to parse than prose alone. Apply this skill directly when the user requests a diagram or image, or when `understand-llm-output` selects a visual explanation.

## Choose the Visual

- Use a flowchart for ordered steps or decisions.
- Use a sequence diagram for interactions between participants over time.
- Use a hierarchy or tree for containment and classification.
- Use a graph or labeled system diagram for relationships and data flow.
- Use a comparison layout when differences matter more than sequence.
- Use an image when the reader needs to recognize a real object, spatial arrangement, or visual concept that a diagram cannot show well.

Choose an editable representation such as Mermaid when the renderer supports it and it fits the content. For a standalone visual artifact, use an available native drawing or image tool. Do not make image generation responsible for exact technical labels; keep labels and relationships in editable text or diagram source.

## Build the Explanation

Identify the one idea the visual must clarify. Include only nodes, labels, arrows, and groupings that support that idea. Name the meaning of important arrows, distinguish direction from association, and add a legend when color or shape carries meaning. Keep the reading order obvious and avoid crossing or ambiguous connections where possible.

If the source does not specify a relationship, do not draw it as fact. Preserve uncertainty and state any visual simplification that could affect interpretation. A short caption may orient the reader, but the visual should carry the explanation.

## Check Before Delivery

Trace every path and relationship back to the supplied material. Verify labels, direction, grouping, and legend. Ensure that the diagram remains legible at its delivered size and that its source or format can be edited when practical. Say plainly if the result is only diagram source and has not been rendered as an image.
