# Industrial Scientific Discovery Framework (ISDF v1.0)

This is an Astra-first companion adaptation of the supplied AI Scientist-v2 ideation design, not a replacement LLM backend. The original repository remains unchanged. No API key, paid LLM call, GPU or Python dependency is needed to use the prompt-based workflow. ChatGPT Work usage and source access remain subject to the user's account and tools. The framework does not autonomously execute research from your local computer.

## Start with Astra (recommended)
1. Create a ChatGPT project/workspace for Industrial Scientific Discovery. Put `ASTRA_PROJECT_INSTRUCTIONS.md` into its instructions (or attach the file and explicitly direct Astra to follow it). Add `research_scope.md` and your prior topic archive, if available.
2. Open Work mode, if available to you, and paste `START_PROMPT.txt`.
3. Ask for the Stage 6 output files using the included blank templates. Verify evidence and select a topic only if it passes all hard gates. Keep run-specific files separate; archive rejected candidates too.
4. Use `CHALLENGE TOPIC C01`, `REFINE TOPIC C01` or `APPROVE TOPIC C01` only when appropriate. The framework stops at Gate 1. A second approval is required for experimental execution.

## Optional use with the original AI Scientist-v2 repository
`research_scope.md` is a compatible workshop-description input following the Title/Keywords/TL;DR/Abstract structure in the original README. Copy it into `ai_scientist/ideas/` if you choose to run the upstream script. The original API-based script still requires a supported model API account and may incur charges. It does not enforce the new hard gates or industrial search by itself; do not treat its output as a completed ISDF assessment. No original code was modified or run. Its supplied December 2025 licence requires prominent AI Scientist disclosure in applicable generated/disseminated research manuscripts or reports. A copy is included for reference. Cite Yamada et al., *The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search*, arXiv:2504.08066 (2025), when using it in research.

## Offline validation helper
Requires Python 3.9+ standard library only. From this directory:

    python validate_register.py candidate_register.json evidence.csv
    python validate_register.py --self-test

The helper checks references to registered evidence IDs, explicit gate states, ratings and weighted scores; it does not authenticate evidence or determine novelty. Blank templates contain no research findings. Replace them with outputs from the actual investigation before assessing candidates.

## Key changes from upstream
- Original: workshop description, previous ideas, iterative reflection, Semantic Scholar search and a structured FinalizeIdea output. Adaptation: dual-stream evidence before ideation, industrial significance, adversarial nearest-work review, weighted triage, validation and human gate.
- Original API execution remains separate; Astra receives project instructions directly. No attempt is made to turn a ChatGPT subscription into a local API key.
- The current pack covers research discovery and handoff only. Mathematical modelling, implementation and manuscript generation are subsequent stages.
