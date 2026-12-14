# ArgumentScorer — GenLayer Intelligent Contract

ArgumentScorer grades how well an argument supports a claim. Anyone can
submit a claim and an argument for it; GenLayer validators ask an LLM to
judge the argument's logic, evidence and relevance, and the agreed score
(0–100) plus a one-line reason are stored on-chain.

## How it works

- `score_argument(claim, argument)` — write method. The LLM call runs
  inside `gl.eq_principle.prompt_non_comparative`, so validators agree on
  the result before it is stored.
- `get_last_result()` — view method returning the last claim, argument,
  score, reason and total number scored, as JSON.
- `get_owner()` — view method returning the deployer address.

## Deployment (GenLayer Studio / studionet)

- Contract: `0x31d208d99ADe6af2F8872A18e05e7C55d5076E6f`
- Deploy transaction: `0x4fb66b7e6fb59c6571f0ee9f6407a827120ce1f8c8ef47b41d0b834d55ef5cae`
- Test transaction: `0xb6d4ddc0719e18c7587096b0035e58125ea8e58089d3a6366fec54d116b7e5fd`
- Explorer: https://explorer-studio.genlayer.com/address/0x31d208d99ADe6af2F8872A18e05e7C55d5076E6f

## Test result

Claim: "Remote work improves productivity"
Argument: "Studies of remote workers show fewer interruptions and no
commute, and several controlled trials measured higher output per hour."
Result: score 85 — "The argument directly cites relevant studies and
trials showing measurable productivity gains from remote work."

## Source

`argument_scorer.py` in this repository. The runner is pinned in the
first line (`py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6`).
