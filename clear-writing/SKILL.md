---
name: clear-writing
description: Rewrite or explain dense text in direct, human-readable language. Use when the user asks for plain language, a clearer explanation, or an ASD-STE100-inspired version; preserve technical meaning and uncertainty.
---

# Clear Writing

Make the supplied idea easier to understand without changing what it says. Apply this skill directly when the user asks for clear wording, or when `understand-llm-output` selects writing as the best format.

## Writing Method

- Start with the main point or answer.
- Use concrete subjects and actions. Prefer "the worker reads the queue" to abstract phrasing such as "queue consumption is performed."
- Put one main idea in each sentence. Keep the order of explanation aligned with the order a reader needs.
- Use short, familiar words when they are accurate. Keep necessary technical terms, define them on first use, and use each term consistently.
- Explain how a mechanism works with a specific example when the example resolves a real gap. Label invented examples as hypothetical.
- Remove repetition and empty setup, not conditions, exceptions, evidence, or nuance.

## ASD-STE100

Karpathy recommends asking for ASD-STE100 writing and notes that "80% of the way" can be a useful softer request. Treat "80%" as an informal style target, not a measurable or certified compliance level. By default, use a light approximation: direct sentences, concrete verbs, consistent terms, and one main idea at a time. Use stricter controlled-English constraints only when requested and when the applicable ASD-STE100 rules are available. Do not claim formal compliance without checking against those rules.

For Chinese or another language, write clear natural prose in that language. Do not label it ASD-STE100 compliance.

## Check Before Delivery

Compare the rewrite with its source. Confirm that each claim, condition, negation, degree of certainty, and scope remains intact. If the source is ambiguous or lacks a needed fact, identify the gap instead of silently resolving it. Deliver the clear version first; briefly note material ambiguity only when it affects understanding.
