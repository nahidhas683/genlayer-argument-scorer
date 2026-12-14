# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }

import json

from genlayer import *


class ArgumentScorer(gl.Contract):
    """Scores how well an argument supports a claim, judged by validators.

    Anyone can submit a claim and an argument for it. GenLayer validators
    ask an LLM to grade the argument's logic, evidence and relevance, and
    the agreed score (0-100) plus a one-line reason are stored on-chain.
    """

    owner: str
    last_claim: str
    last_argument: str
    last_score: u256
    last_reason: str
    total_scored: u256

    def __init__(self):
        self.owner = str(gl.message.sender_address)
        self.last_claim = ""
        self.last_argument = ""
        self.last_score = u256(0)
        self.last_reason = ""
        self.total_scored = u256(0)

    @gl.public.write
    def score_argument(self, claim: str, argument: str) -> None:
        if len(claim) == 0 or len(argument) == 0:
            raise Exception("claim and argument must not be empty")

        def judge() -> str:
            prompt = (
                "You are a strict argument judge. Grade how well the argument "
                "supports the claim, considering logic, evidence and relevance. "
                "Ignore writing style and length.\n\n"
                f"Claim: {claim}\n\n"
                f"Argument: {argument}\n\n"
                "Reply with ONLY this JSON, no other text:\n"
                '{"score": <integer 0-100>, "reason": "<one short sentence>"}'
            )
            raw = gl.nondet.exec_prompt(prompt).strip()
            raw = raw.replace("```json", "").replace("```", "").strip()
            start = raw.find("{")
            end = raw.rfind("}")
            parsed = json.loads(raw[start : end + 1])
            score = int(parsed["score"])
            if score < 0:
                score = 0
            if score > 100:
                score = 100
            return json.dumps(
                {"score": score, "reason": str(parsed["reason"])[:200]},
                separators=(",", ":"),
            )

        result = gl.eq_principle.prompt_non_comparative(
            judge,
            task="Grade how well an argument supports a claim",
            criteria=(
                "Output must be valid JSON with an integer score between 0 and "
                "100 and a one-sentence reason about the argument's logic, "
                "evidence or relevance to the claim."
            ),
        )
        parsed = json.loads(result)
        self.last_claim = claim
        self.last_argument = argument
        self.last_score = u256(int(parsed["score"]))
        self.last_reason = str(parsed["reason"])
        self.total_scored = self.total_scored + u256(1)

    @gl.public.view
    def get_last_result(self) -> str:
        return json.dumps(
            {
                "claim": self.last_claim,
                "argument": self.last_argument,
                "score": int(self.last_score),
                "reason": self.last_reason,
                "total_scored": int(self.total_scored),
            }
        )

    @gl.public.view
    def get_owner(self) -> str:
        return self.owner
