"""Simple unigram and bigram language model utilities."""

from collections import Counter, defaultdict
from typing import Dict, Iterable, List, Tuple


class LanguageModel:
    """Builds unigram and bigram counts with add-one smoothing."""

    def __init__(self, tokens: Iterable[str]) -> None:
        token_list = list(tokens)
        self.unigram_counts = Counter(token_list)
        self.vocab = sorted(self.unigram_counts)
        self.vocab_size = len(self.vocab)
        self.total_tokens = sum(self.unigram_counts.values())

        bigram_counts = defaultdict(Counter)
        for left, right in zip(token_list, token_list[1:]):
            bigram_counts[left][right] += 1
        self.bigram_counts: Dict[str, Counter] = bigram_counts

    def unigram_prob(self, token: str) -> float:
        """Add-one smoothed unigram probability."""
        return (self.unigram_counts.get(token, 0) + 1) / (self.total_tokens + self.vocab_size)

    def bigram_prob(self, left: str, right: str) -> float:
        """Add-one smoothed conditional probability P(right|left)."""
        left_count = self.unigram_counts.get(left, 0)
        right_given_left = self.bigram_counts.get(left, Counter()).get(right, 0)
        return (right_given_left + 1) / (left_count + self.vocab_size)


def make_language_model(tokens: List[str]) -> LanguageModel:
    return LanguageModel(tokens)
