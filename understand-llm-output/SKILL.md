---
name: understand-llm-output
description: Choose and create a human-friendly format for understanding a topic or language-model output. Use when the user asks to understand, learn, or re-present complex content without choosing a format; follow an explicitly requested format instead.
---

# Understand LLM Output

Turn difficult content into an explanation people can understand. The explanation is the deliverable; do not add a persistent handoff, wiki, or memory system unless the user asks for one.

Karpathy's post proposes four increasingly promising ways to present model output: writing, diagrams or images, interactive web pages, and bespoke explainer videos. The post is a source of options, not a rule that every task must escalate to video. The routing rules below are this skill's practical adaptation, not a claim that Karpathy prescribed automatic routing.

## Choose One Format

Follow the user's explicit format request. Otherwise choose one primary format by the main comprehension obstacle:

| Obstacle | Format |
|---|---|
| A linear idea or explanation needs clearer wording | Clear writing |
| Structure, sequence, hierarchy, or relationships are hard to see | Diagram or image |
| Understanding benefits from exploring states, inputs, or alternatives | Interactive web page |
| Time, motion, or a multi-stage transformation is central | Explainer video |

Use the least elaborate format that makes the idea clear. Add a second format only when it contributes distinct understanding. For a routine short question, answer directly instead of creating an artifact.

## Use the Matching Specialist

Read only the matching sibling skill before producing its format:

- Clear writing: `../clear-writing/SKILL.md`
- Diagram or image: `../explain-diagram/SKILL.md`
- Interactive web page: `../explain-webpage/SKILL.md`
- Explainer video: `../explainer-video/SKILL.md`

The specialist can also be used directly when the user explicitly requests that format.

## Explain Faithfully

1. Establish what the user needs to understand, the intended audience, and any stated language, length, or style.
2. Inspect the supplied content and relevant sources. Identify the actual point of difficulty: missing context, unfamiliar terms, compressed steps, relationships, or change over time.
3. Preserve meaning, conditions, uncertainty, and important technical distinctions. Mark an inference as an inference. State when the available material does not support a conclusion.
4. Produce the chosen explanation, then check it against the source. Do not invent an example as if it were a fact or claim an artifact was rendered when it was not.
5. Present the result with a brief orientation and any important limitation.

## Source

Andrej Karpathy, ["We'll be spending a lot more time trying to understand the outputs of language models"](https://x.com/karpathy/status/2105819303471976479), October 1, 2026. His examples are: explain in ASD-STE100 (sometimes softened to "80%"), create a diagram or image, ask for HTML to make an interactive page, and create a custom explainer video with narrated audio. He notes ElevenLabs as one option and local free alternatives as another. Paid services are never implied by this skill.
