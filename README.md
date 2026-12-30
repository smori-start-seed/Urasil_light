# Urasil_light

A lightweight experimental AI core with a cyclic internal state and a modular
response pipeline. A personal project exploring deterministic, non-LLM agent
architectures.

## What it is

- **Cyclic state machine**: Three counters — Sonne (sun, mod 12), Mond (moon,
  mod 12), Tag (day, mod 30) — giving 4320 combined states (12 × 12 × 30).
  Each state maps to a mode, mood, and focus via lookup tables.
- **Modular pipeline**: Interpretation → Seed → SilkyEdge → Erfahrung
  (experience) → Rückmeldung (feedback), with Ininity maturity and gold
  filters.
- **EMACK pulse**: Frequency-based agent coordination (`emack_pulse.py`,
  `emack_switchpulse_h_c.py`) with three frequency bands (af/pf/rf) and
  score/trend tracking.
- **No LLM dependency**: Deterministic, rule-based responses. Not a neural
  network, not a transformer, not a language model.

## What it is not

- Not a large language model or neural network
- Not compiled C (currently Python)
- Not connected to Neuralink, brain-computer interfaces, or prosthetics
- Not an AGI or artificial general intelligence system

## Structure

```
core/
  zyklus.py          Cyclic state machine (Sonne/Mond/Tag counters)
  interpretation.py  Input interpretation
  seed.py            Response seed generation
  silky_edge.py      Edge processing
  erfahrung.py       Experience tracking
  rueckmeldung.py    Feedback
  identity.py        Identity persistence
  ininity.py         Maturity/infinity filter
  mandate.py         Mandate/constraint handling
  session_manager.py Session management
emack_pulse.py       Frequency-based agent pulse
emack_switchpulse_h_c.py  Switch pulse mechanism
data/                Text data files (gold.txt, ininity.txt, etc.)
docs/                Detailed documentation
```

## Relation to other repos

- **ALF**: Urasil's harmony verbs (`resonate`, `pulse`, `root`, `song`) become
  the root commands of the EML language layer
- **Colorverse**: The world that Urasil's pulse acts upon
- **Abraxos**: Boots the world from USB; Urasil listens when shells speak

## Status

Experimental and running. The cyclic core is implemented and measured. The
EMACK pulse system is under active development. This is a hobbyist research
project, not a production AI system.
