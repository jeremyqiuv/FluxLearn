# AuroraStudyCompanion

AuroraStudyCompanion is a solo-built mission generator that keeps my study sprints lively. It stitches together focus areas, accountability checkpoints, and creative micro-challenges that span both traditional web2 disciplines and a pinch of web3 flavor. The idea is to author a believable personal project log where each iteration is a small, meaningful tweak.

## Current prototype goals

- Generate multi-part missions (focus, checkpoint, micro-challenge) that can be serialized for a lightweight frontend later.
- Keep the mission data flexible enough to swap in new subject clusters (bots, trade ideas, AI alignment prompts, etc.).
- Track the tiny evolution of ideas through a simple data module so I can talk about what changed in each mini-iteration without pretending to run a full service.

## Development seeds

1. `focus_topic`: explores a skill area (ex: "shrink designs for a zk-aware login" or "document an unfamiliar Rust macro").
2. `checkpoint`: records a ritual reminder ("fill a two-sentence post about what worked" or "arch photo notes for the next sprint").
3. `micro_challenge`: asks for a bite-sized spin on creativity ("sketch a dependency story" or "draft a lesson tweet about the experiment").

- ## TODO

- Flesh out a modular mission generator with reusable data files and helpers.
- Add CLI tooling so I can quickly regenerate missions while pretending this is a real dev workflow.
- Maintain a changelog-style log of decisions per mini-commit, then write about it in README per iteration.
 - Document how each module ties together for anyone pretending to follow along.

## Usage

- `python -m src.mission_generator -n 2` regenerates two missions and prints a human-friendly summary.
- `aurora-study --count 3 --note "afternoon filler"` is the CLI entrypoint if I ever make a wrapper script.
- `aurora-study --export missions.json` appends the output to a plaintext JSON backlog for later review.

## Modules

- `src.mission_data` keeps the seeded study ideas so I can tweak clusters separately.
- `src.mission_generator` builds missions and hands off to the CLI glue.
- `src/cli` parses arguments, seeds randomness, and keeps the `MissionLog` in sync.
- `src/logbook` is my lightweight record that later informs the changelog updates in docs.
- `src/serialization` formats missions for JSON exports, which I pretend will feed a future endpoint.
