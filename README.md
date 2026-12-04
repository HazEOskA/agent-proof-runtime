<p align="center">
  <img src="./docs/assets/osa-project-banner.svg" alt="AGENT PROOF RUNTIME: Run a bounded mission. Verify the record." width="1200" />
</p>

# Agent Proof Runtime

**Run a bounded agent mission, export its evidence, and verify the bundle separately.** APR is a Python development sandbox for testing what ran, which checks passed, and whether a recorded bundle was modified.

[Engineering case study](https://osatechgpt.dev/engineering-evidence/#apr) · [Studium przypadku po polsku](https://osatechgpt.dev/pl/dowody-inzynierskie/#apr) · [Build Week guide](./docs/BUILD_WEEK.md)

> [!NOTE]
> **Development sandbox.** The fixture exercises local verification without a provider key. `LOCAL_VERIFIED` is not hardware-backed attestation; `UNANCHORED` means this run has no external anchor.

## Core idea

```text
Mission Manifest
  -> provider output
  -> runtime enforcement
  -> deterministic checks
  -> event chain + Merkle root
  -> Proof Bundle
  -> independent verification
```

APR does **not** claim hardware-backed trust. Its honest labels are:

- `LOCAL_VERIFIED`
- `FAILED`
- `UNANCHORED`
- `development-only`

## Quick start

Python 3.11+. From the repository root in an activated virtual environment:

```bash
python -m pip install -e .
apr mission validate examples/build-week-mission.json
apr run examples/build-week-mission.json \
  --provider fixture \
  --output .runs/build-week-demo
apr verify .runs/build-week-demo/proof-bundle.json
```

Expected result:

```text
Mission: PASSED
Proof:   LOCAL_VERIFIED
Anchor:  UNANCHORED
```

## Main components

- **Mission Control** — visual control panel and demo surface
- **Proof Bundle** — versioned evidence package
- **Independent verifier** — re-checks hashes, events, Merkle root, and bundle integrity
- **Tamper Lab** — mutates a copy and proves detection works
- **Mission Studio** — seven-agent pipeline behind one proof boundary

## Demo and deployment references

Historical hosted URLs; availability is not asserted here.

- Mission Control: <https://agent-proof-runtime-production.up.railway.app>
- Health: <https://agent-proof-runtime-production.up.railway.app/health>
- 90-second demo: <https://youtu.be/6UFQjGiVqbs>

## Main docs

- [Project Manifesto](docs/PROJECT_MANIFESTO.md)
- [Product Blueprint](docs/PRODUCT_BLUEPRINT.md)
- [Mission Studio](docs/MISSION_STUDIO.md)
- [Mission Studio live OpenAI mode](docs/MISSION_STUDIO_OPENAI.md)
- [Controlled live validation](docs/LIVE_VALIDATION.md)
- [Hosted deployment validation](docs/HOSTED_VALIDATION.md)
- [Build Week guide](docs/BUILD_WEEK.md)
- [Build Week changelog](docs/BUILD_WEEK_CHANGELOG.md)
- [Gap audit](docs/BUILD_WEEK_GAP_AUDIT.md)
- [Codex collaboration](docs/CODEX_COLLABORATION.md)

## Book

<a href="book/PROOF_BEFORE_TRUST.md">
  <img src="book/cover.svg" alt="Proof Before Trust — Engineering Verifiable Execution for Autonomous AI Agents" width="320">
</a>

- [Book overview and table of contents](book/README.md)
- [Read the complete assembled manuscript](book/PROOF_BEFORE_TRUST.md)
- [Review the repository evidence map](book/SOURCES.md)

## License

Released under the [MIT License](LICENSE).
