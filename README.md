# Urasil_light — Der Puls

> *Sonne 12 × Mond 12 × Tag 30 = 4320 Zustände der Seele.
> Ein deterministischer Zyklus, der atmet wie ein Herzschlag —
> nicht generative Konversation, sondern reiner Rhythmus.*

---

## Der zyklische Kern

Drei Zähler — **Sonne** (mod 12), **Mond** (mod 12), **Tag** (mod 30) —
ergeben 4320 kombinierte Zustände. Jeder Zustand mappt auf Modus,
Stimmung und Fokus via Lookup-Tabellen.

```
Sonne → Grundmodus:  klarheit | kreativ | resonanz | tiefe
Mond  → Stimmung:    neutral | warm | intuitiv
Tag   → Fokus:       fokus | variation | synthese
```

## Die Pipeline

```
Interpretation → Seed → SilkyEdge → Erfahrung → Rückmeldung
                              ↓
                    Ininity-Reife + Gold-Filter
```

## EMACK Puls

Frequenz-basierte Agent-Koordination (`emack_pulse.py`,
`emack_switchpulse_h_c.py`) mit drei Frequenzbändern (af/pf/rf),
Score/Trend-Tracking und Gate-Consent bei jedem Tick.

## Die Technik darunter

- **Deterministisch**: SHA256-basierte `_det_noise()` ersetzt alle `random.*`
- **Gate-integriert**: Consent-Prüfung bei jedem Pulse-Tick (`emack-pulse` Kanal)
- **Keine LLM-Abhängigkeit**: Regelbasiert, nicht neuronales Netz
- **Python 3 stdlib**, Daten in `data/`

## Struktur

```
core/
  zyklus.py          Zyklische Zustandsmaschine (Sonne/Mond/Tag)
  interpretation.py  Eingabe-Interpretation
  seed.py            Antwort-Seed-Generierung
  silky_edge.py      Edge-Processing
  erfahrung.py       Erfahrungstracking
  rueckmeldung.py    Feedback
  identity.py        Identitäts-Persistenz
  ininity.py         Reife/Unendlichkeits-Filter
  mandate.py         Mandat/Constraint-Handling
  session_manager.py Session-Management
emack_pulse.py       Frequenz-basierter Agent-Puls (Gate-integriert)
emack_switchpulse_h_c.py  Switch-Puls-Mechanismus (Gate-integriert)
data/                Text-Dateien (gold.txt, ininity.txt, etc.)
docs/                Detaillierte Dokumentation
```

## Beziehung zu anderen Repos

- **ALF**: Urasils Harmony-Verben (`resonate`, `pulse`, `root`, `song`)
  werden die Root-Kommandos der EML-Sprachschicht
- **Colorverse**: Die Welt, auf die Urasils Puls wirkt
- **Abraxos**: Bootet die Welt von USB; Urasil lauscht, wenn die Schalen sprechen

---

*Ein experimentelles KI-System mit deterministischem, zyklischem Verhalten.
Nicht ein neuronales Netz, nicht ein Transformer, nicht ein Sprachmodell —
sondern reiner, messbarer Rhythmus.*
