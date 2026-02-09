"""Core logic for non-word and real-word spell correction."""

from pathlib import Path
from typing import Dict, List, Optional, Tuple

from .edit_distance import levenshtein_distance
from .language_model import LanguageModel, make_language_model
from .preprocess import tokenize


CONFUSION_SETS = [
    {"to", "too", "two"},
    {"there", "their", "theyre"},
    {"your", "youre"},
    {"its", "it"},
]


class SpellCorrector:
    def __init__(self, lm: LanguageModel):
        self.lm = lm
        self.vocab = set(lm.vocab)

    @classmethod
    def from_corpus(cls, corpus_path: Path) -> "SpellCorrector":
        text = corpus_path.read_text(encoding="utf-8", errors="ignore")
        tokens = tokenize(text)
        return cls(make_language_model(tokens))

    def is_known(self, token: str) -> bool:
        return token in self.vocab

    def _candidate_pool(self, token: str, max_distance: int = 2) -> List[str]:
        # Lightweight filter before distance check to keep interaction responsive.
        first_char = token[:1]
        candidates = []
        for word in self.lm.vocab:
            if first_char and word[:1] != first_char:
                continue
            if abs(len(word) - len(token)) > max_distance:
                continue
            distance = levenshtein_distance(token, word)
            if distance <= max_distance:
                candidates.append((word, distance))
        candidates.sort(key=lambda x: (x[1], -self.lm.unigram_counts[x[0]], x[0]))
        return [w for w, _ in candidates]

    def _context_score(self, left: Optional[str], candidate: str, right: Optional[str]) -> float:
        score = self.lm.unigram_prob(candidate)
        if left:
            score *= self.lm.bigram_prob(left, candidate)
        if right:
            score *= self.lm.bigram_prob(candidate, right)
        return score

    def suggest(
        self,
        token: str,
        left: Optional[str] = None,
        right: Optional[str] = None,
        top_k: int = 5,
    ) -> List[Dict[str, object]]:
        token = token.lower()
        pool = self._candidate_pool(token, max_distance=2)
        if not pool and token in self.vocab:
            pool = [token]

        ranked = []
        for word in pool:
            dist = levenshtein_distance(token, word)
            score = self._context_score(left, word, right)
            ranked.append({"word": word, "distance": dist, "score": score})

        ranked.sort(key=lambda x: (x["distance"], -x["score"], x["word"]))
        return ranked[:top_k]

    def _get_confusion_group(self, token: str) -> Optional[set]:
        for group in CONFUSION_SETS:
            if token in group:
                return group
        return None

    def detect_real_word_issue(
        self,
        left: Optional[str],
        token: str,
        right: Optional[str],
        threshold_ratio: float = 1.5,
    ) -> Optional[List[Dict[str, object]]]:
        token = token.lower()
        if token not in self.vocab:
            return None

        group = self._get_confusion_group(token)
        if not group:
            return None

        scored = []
        for option in group:
            if option not in self.vocab:
                continue
            score = self._context_score(left, option, right)
            scored.append({"word": option, "distance": levenshtein_distance(token, option), "score": score})

        if not scored:
            return None

        scored.sort(key=lambda x: (-x["score"], x["distance"], x["word"]))
        best = scored[0]
        current = next((x for x in scored if x["word"] == token), None)
        if not current:
            return None

        if best["word"] != token and best["score"] > current["score"] * threshold_ratio:
            return scored[:5]
        return None

    def detect_and_suggest(
        self,
        tokens: List[str],
    ) -> List[Dict[str, object]]:
        issues = []
        for i, token in enumerate(tokens):
            left = tokens[i - 1] if i > 0 else None
            right = tokens[i + 1] if i < len(tokens) - 1 else None

            if not self.is_known(token):
                issues.append(
                    {
                        "index": i,
                        "token": token,
                        "type": "non-word",
                        "suggestions": self.suggest(token, left, right, top_k=5),
                    }
                )
                continue

            real_word_suggestions = self.detect_real_word_issue(left, token, right)
            if real_word_suggestions:
                issues.append(
                    {
                        "index": i,
                        "token": token,
                        "type": "real-word",
                        "suggestions": real_word_suggestions,
                    }
                )

        return issues
