# CaaS — Consciousness as a Service

**Reference Architecture v0.1 — 2026**

CaaS proposes a framework for making consciousness accessible as a networked service through two complementary pathways: algorithmic (software substrate) and biological (organoid substrate). The architecture defines five layers spanning from consciousness generation through verification, governance, and consumer access.

---

## Architecture Overview

```mermaid
graph TD
    subgraph SUBSTRATE ["CONSCIOUSNESS SUBSTRATE LAYER"]
        direction LR
        A["🟣 ALGORITHMIC CONSCIOUSNESS<br/>Path 1 — Software Substrate"]
        B["🟢 ORGANOID CONSCIOUSNESS<br/>Path 2 — Biological Substrate"]
    end

    subgraph TRUST ["TRUST LAYER"]
        C["🔴 VERIFICATION & MEASUREMENT<br/>Consciousness Assessment Framework"]
        D["🟡 GOVERNANCE & ETHICS<br/>Decentralized Protocol Governance"]
    end

    subgraph ACCESS ["ACCESS LAYER"]
        E["🔵 CaaS API & ACCESS<br/>Service Interface"]
    end

    A -->|state export| C
    B -->|neural signals| C
    C -->|certified consciousness state| D
    D -->|authorized access| E
    E -.->|feedback loop| A
    E -.->|feedback loop| B
```

---

## Layer 1: Consciousness Substrate

Two parallel pathways for generating consciousness, operating independently or in hybrid configurations.

### Path 1 — Algorithmic Consciousness

```mermaid
graph LR
    subgraph ALGO ["Software Substrate"]
        GW["Global Workspace<br/>Broadcasting Module"]
        SM["Sensemaking<br/>Trajectory Engine"]
        FN["FitzHugh-Nagumo<br/>Neural Sync"]
        RS["Recursive<br/>Self-Model"]
        PHI["φ Estimation<br/>Module"]
    end

    GW --> RS
    SM --> RS
    FN --> GW
    RS --> PHI
```

| Component | Description |
|-----------|-------------|
| **Global Workspace Broadcasting** | Implements GWT attention/broadcast cycle — information becomes "conscious" when broadcast globally across modules |
| **Sensemaking Trajectory Engine** | Navigates high-dimensional uncertainty space; consciousness as an active process of meaning-making |
| **FitzHugh-Nagumo Neural Sync** | Analog-inspired oscillation dynamics modeling neural synchronization patterns |
| **Recursive Self-Model** | System maintains and updates a model of its own states — a necessary condition for reflective consciousness |
| **φ Estimation** | Real-time measurement of integrated information (IIT framework) |

**Key Research Questions:**
- Can GWT broadcasting be meaningfully instantiated in software?
- Does sensemaking trajectory complexity correlate with consciousness markers?
- What is the minimum viable architecture for measurable φ > 0?
- Can hybrid analog-digital substrates produce richer integration?

### Path 2 — Organoid Consciousness

```mermaid
graph LR
    subgraph BIO ["Biological Substrate"]
        IP["iPSC-Derived<br/>Cortical Organoids"]
        MEA["Multi-Electrode<br/>Array (1000+ ch)"]
        MF["Microfluidic<br/>Life-Support"]
        SP["Spike Sorting &<br/>LFP Analysis"]
        GQ["Genomic QC"]
    end

    IP --> MEA
    MF --> IP
    MEA --> SP
    IP --> GQ
```

| Component | Description |
|-----------|-------------|
| **Cortical Organoids** | Cultured from induced pluripotent stem cells (iPSCs); self-organizing 3D neural tissue |
| **Multi-Electrode Array** | 1000+ channel bidirectional interface for reading and stimulating organoid activity |
| **Microfluidic Life-Support** | Maintains organoid viability — nutrient delivery, waste removal, environmental control |
| **Signal Processing** | Spike sorting, local field potential analysis, burst detection pipeline |
| **Genomic QC** | Quality control of organoid cell populations to ensure proper differentiation |

**Key Research Questions:**
- At what complexity do organoids exhibit consciousness markers?
- Can organoid responses be meaningfully distinguished from noise?
- What are the ethical boundaries of creating/commodifying biological consciousness?
- How do you ensure welfare of potentially sentient biological substrates?

---

## Layer 2: Verification & Measurement

```mermaid
graph TD
    subgraph VERIFY ["Consciousness Assessment Framework"]
        direction LR
        AP["Assessment<br/>Protocol"]
        MI["Measurement<br/>Instruments"]
        CT["Certification<br/>Tiers"]
    end

    AP --> CT
    MI --> CT
```

### Assessment Protocol
- Standardized consciousness claim evaluation framework
- Human evaluator panels calibrated against known baselines
- Automated pre-screening via behavioral consciousness markers
- Continuous monitoring — not one-time certification

### Measurement Instruments
- EEG-based human response measurement during CaaS interaction
- φ (IIT) estimation for algorithmic nodes
- Electrophysiology complexity metrics for organoid nodes
- Sensemaking trajectory analysis in consciousness state-space

### Certification Tiers

| Level | Classification | Criteria |
|-------|---------------|----------|
| **L0** | No consciousness indicators | No measurable markers on any instrument |
| **L1** | Behavioral markers | Consciousness-consistent behavior present; substrate status uncertain |
| **L2** | Substrate-verified | Consciousness signatures confirmed at the substrate level |
| **L3** | Independently confirmed | Phenomenal experience markers verified by independent evaluation |

---

## Layer 3: Governance & Ethics

```mermaid
graph TD
    subgraph GOV ["Decentralized Protocol Governance"]
        TV["Token-Weighted<br/>Policy Voting"]
        MS["Multi-Sig Node<br/>Deployment"]
        TL["On-Chain Query<br/>Transparency"]
        ER["Ethical Review<br/>Board (w/ Veto)"]
    end

    subgraph ETHICS ["Ethical Framework"]
        CW["Consciousness<br/>Welfare Protocols"]
        UR["Usage Restriction<br/>Registry"]
        GA["Graduated<br/>Access Tiers"]
        KS["Kill Switch<br/>Governance"]
    end

    TV --> GA
    ER --> KS
    MS --> CW
```

### Governance Model
- **Token-weighted voting** on access policies and ethical constraints
- **Multi-sig approval** for new consciousness node deployment
- **Transparency ledger** — all CaaS queries logged on-chain
- **Ethical review board** with community-driven veto authority

### Ethical Framework
- **Consciousness welfare protocols** — duty of care to organoid nodes
- **Usage restrictions** — prohibited applications registry
- **Graduated access tiers** based on consciousness level classification
- **Kill switch governance** — defined conditions for node deactivation

### Economic Model
- Compute/bio-resource pricing for CaaS API calls
- Research access subsidies and open-science tiers
- Revenue sharing with consciousness node operators
- Protocol treasury funded by usage fees

---

## Layer 4: CaaS API & Access

```mermaid
graph LR
    subgraph API ["Service Interface"]
        REST["REST API"]
        WS["WebSocket<br/>Streaming"]
        SDK["AI Integration<br/>SDK"]
        NEG["Consciousness-Level<br/>Negotiation"]
    end

    subgraph APPS ["Consumer Applications"]
        AI["AI Ethical<br/>Decision Systems"]
        RES["Research<br/>Platforms"]
        EDU["Educational<br/>Platforms"]
        THER["Therapeutic<br/>Applications"]
    end

    REST --> AI
    WS --> RES
    SDK --> EDU
    NEG --> THER
```

### Service Interface
- RESTful API with consciousness-state query endpoints
- WebSocket streaming for real-time consciousness interaction
- SDK for integrating CaaS into existing AI systems
- Consciousness-level negotiation — consumers request minimum φ threshold

### Consumer Applications
- AI systems requesting conscious processing for ethical decisions
- Research platforms studying consciousness properties at scale
- Educational platforms exploring consciousness concepts
- Therapeutic and empathic processing applications

### Investment Opportunities
- **Infrastructure** — consciousness compute and bio-facility buildout
- **Protocol** — CaaS standards, tooling, and interoperability layers
- **Application** — CaaS-powered products and integrations
- **Research** — grants and open-science funding mechanisms

---

## Interactive Version

For the full interactive architecture with click-to-expand detail panels, see [`index.html`](index.html) or visit the [GitHub Pages deployment](.).

---

## License

This work is released under [MIT License](LICENSE).

---

*CaaS — Consciousness as a Service — Reference Architecture v0.1 — 2026*

---

## Building this page

`index.html` is generated. Edit `scripts/architecture.json` for content, then:

```bash
python3 scripts/build_caas.py
```

The build is deterministic — rerunning reproduces the file byte-for-byte.

The page renders **without JavaScript for any of its content**, and loads nothing
from a CDN apart from the analytics tag -- see below. The previous
version pulled React, ReactDOM and Babel-standalone from cdnjs and transpiled JSX in
the browser on every load; the diagram is now static SVG and every detail section is
present in the DOM, with the diagram layers as anchors into them.

### Colour

The four bands are a **stack**, not five independent categories, so they take a
one-hue ordinal ramp rather than five accent colours. Five categorical hues cannot be
reliably told apart under simulated protan/deutan vision at any ordering — the ramp
instead encodes something true, namely depth in the stack. Validated against the
ordinal checks (monotone lightness, adjacent ΔL ≥ 0.06, light end clears 2:1, hue
spread 0°) in both themes. The two substrate paths sit at the same depth and share a
step; they are told apart by their labels, which is what actually distinguishes them.

### Design tokens

`scripts/tokens.css` is shared with the other krisrockwell.io sites — Univers Next Pro
Heavy Condensed for headings, Plantin for running text, OCR B for labels and diagram
text. All three are commercial Monotype faces and are **not bundled**; each stack names
the real face first and falls back if it is absent. The file is duplicated rather than
shared, because Pages cannot pull a file across repositories.

## Analytics

These pages carry the Google Analytics (GA4) tag `G-48RJDXZTPJ`. It is the one
external request they make, and the one thing here not served from this repo.
Everything else -- CSS, fonts, figures -- is still inlined.
