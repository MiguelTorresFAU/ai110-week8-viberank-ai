# VibeRank AI Model Card

## Purpose and users

A classroom music discovery simulation for listeners who want to express a mood in everyday language. It extends the Module 3 Music Recommender and uses 18 fictional tracks. No audio or real listening history is analyzed.

## AI capability and architecture

Gemini translates a short listening goal into genre, mood, and energy. Only vocabulary present in the catalog is allowed. A schema and numeric-range check runs before the listener reviews the result. A deterministic weighted score then ranks the catalog and explains each feature contribution. Manual selection is available when the model fails or the listener rejects its interpretation.

## Evidence

Five automated boundary tests passed. Live requests for quiet reading and intense rock returned plausible distinct profiles and top songs. The adversarial request also produced a valid generic music profile. That test demonstrates a limitation: structural validation does not identify whether a request has useful musical meaning. The review step is therefore required before results are generated. Live outputs can vary across runs and model versions.

## Limitations, fairness, and safety

Single genre and mood labels simplify real taste. Minority genres and moods have fewer catalog examples. The AI may map vague language or unfamiliar cultural descriptions to stereotypes. Numeric energy is subjective. There are no listener ratings validating recommendation quality. Requests are sent to Google's Gemini service. The app advises using non-sensitive input and keeps credentials in an ignored local environment file. It exposes only exception types to avoid printing credentials from provider errors.

## AI collaboration and engineering reflection

Codex assisted with the profile parser, schema checks, CLI integration, tests, and documentation. Accepted suggestions included catalog-constrained JSON and a mandatory review step. We rejected allowing the model to invent tracks or supply unverifiable score explanations. The deterministic ranker and exact score contributions were retained from the prior exercise. The test that returned a generic profile for an unrelated adversarial request showed that valid JSON alone is insufficient evidence of a useful answer. A future iteration should explicitly refuse irrelevant listening requests and evaluate those refusals with diverse users.
