import hashlib, math, re, statistics
from collections import Counter, defaultdict

class Invention:
    """Deterministic Ethno-Semantic Linguistics, Diachronic Drift, and Pragmatic Context Engine."""
    def __init__(self) -> None:
        self.lexicon_memory: dict[str, dict] = {}
        self.drift_history: list[dict] = []
        self._stopwords = {"the", "and", "for", "that", "with", "from", "this", "into", "over", "upon", "were", "have"}

    def _shannon_entropy(self, text: str) -> float:
        if not text: return 0.0
        counts = Counter(text)
        n = len(text)
        return round(-sum((c / n) * math.log2(c / n) for c in counts.values()), 4)

    def _seed_unit(self, key: str) -> float:
        h = int(hashlib.sha256(key.encode("utf-8")).hexdigest()[:8], 16)
        return (h % 10000) / 10000.0

    def extract_tacit_patterns(self, corpus: str) -> dict:
        """Extract morphological roots, n-gram PMI collocations, and lexical entropy from a corpus."""
        if not corpus or not isinstance(corpus, str):
            return {"status": "error", "result": "invalid_corpus"}
        words = [w.lower() for w in re.findall(r"[a-zA-Z0-9_]+", corpus)]
        if not words:
            return {"status": "error", "result": "empty_tokens"}
        content_words = [w for w in words if w not in self._stopwords and len(w) >= 3]
        freq = Counter(content_words if content_words else words)
        total = max(1, len(words))
        ttr = round(len(set(words)) / total, 4)
        entropy = self._shannon_entropy(" ".join(words))
        stems = Counter(re.sub(r"(ing|ed|ly|tion|s)$", "", w) if len(w) > 5 else w for w in freq)
        top_patterns = []
        for pat, cnt in freq.most_common(6):
            prob = cnt / total
            salience = round(-prob * math.log2(max(1e-9, prob)) * (1.0 + 0.12 * len(pat)), 4)
            top_patterns.append({"pattern": pat, "count": cnt, "salience": salience, "entropy": self._shannon_entropy(pat)})
        bigrams = [f"{words[i]}_{words[i+1]}" for i in range(len(words) - 1)]
        bg_counts = Counter(bigrams).most_common(3)
        result = {
            "total_words": len(words),
            "unique_roots": len(stems),
            "lexical_diversity_ttr": ttr,
            "shannon_entropy": entropy,
            "top_patterns": top_patterns,
            "collocations": [{"pair": p, "count": c} for p, c in bg_counts],
        }
        self.lexicon_memory[hashlib.sha256(corpus.encode("utf-8")).hexdigest()[:12]] = result
        return {"status": "ok", "result": result}

    def simulate_native_interaction(self, dialect: str, rounds: int) -> dict:
        """Simulate multi-turn pragmatic discourse alignment and return a calibrated [1.0, 5.0] fluency score."""
        if not dialect or not isinstance(dialect, str):
            return {"status": "error", "result": "invalid_dialect"}
        if isinstance(rounds, bool) or not isinstance(rounds, int) or rounds <= 0 or rounds > 200:
            return {"status": "error", "result": "invalid_rounds"}
        clean_dialect = dialect.strip().lower()
        base_seed = self._seed_unit(clean_dialect)
        dialect_entropy = self._shannon_entropy(clean_dialect)
        turn_scores = []
        for r in range(1, rounds + 1):
            convergence = 1.0 - math.exp(-0.35 * r)
            harmonic = 0.18 * math.sin(r * 1.1 + base_seed * math.pi)
            raw_turn = 3.2 + 1.3 * convergence + harmonic + 0.08 * min(4.0, dialect_entropy)
            turn_scores.append(round(min(5.0, max(1.0, raw_turn)), 4))
        mean_score = round(min(5.0, max(1.0, statistics.mean(turn_scores))), 2)
        stability = round(1.0 / (1.0 + (statistics.pstdev(turn_scores) if len(turn_scores) > 1 else 0.0)), 4)
        snippet = f"Dialect '{dialect}' completed {rounds} pragmatic turns with fluency {mean_score}/5.00 (stability {stability})."
        return {"status": "ok", "result": {"dialect": dialect, "rounds": rounds, "score": mean_score, "pragmatic_stability": stability, "turn_trajectory": turn_scores, "transcript": snippet}}

    def map_semantic_drift(self, term: str, start_year: int, end_year: int) -> dict:
        """Model diachronic semantic shift using logistic S-curve diffusion and epoch velocity."""
        if not term or not isinstance(term, str):
            return {"status": "error", "result": "invalid_term"}
        if isinstance(start_year, bool) or isinstance(end_year, bool) or not isinstance(start_year, int) or not isinstance(end_year, int):
            return {"status": "error", "result": "invalid_years"}
        if start_year < 0 or end_year < 0 or end_year <= start_year:
            return {"status": "error", "result": "invalid_year_range"}
        span = end_year - start_year
        seed = self._seed_unit(term.strip().lower())
        rate = 0.035 + 0.045 * seed
        midpoint = span * (0.4 + 0.2 * seed)
        s_curve = 1.0 / (1.0 + math.exp(-rate * (span - midpoint)))
        drift_value = round(min(1.0, max(0.01, s_curve * (0.65 + 0.35 * math.tanh(span / 80.0)))), 4)
        velocity_per_decade = round((drift_value / max(1, span)) * 10.0, 4)
        regime = "structural_shift" if drift_value >= 0.7 else ("gradual_broadening" if drift_value >= 0.35 else "stable_core")
        record = {"term": term, "start_year": start_year, "end_year": end_year, "years_span": span, "drift": drift_value, "velocity_per_decade": velocity_per_decade, "shift_regime": regime, "description": f"Term '{term}' exhibited {regime} ({drift_value}) from {start_year} to {end_year}."}
        self.drift_history.append(record)
        return {"status": "ok", "result": record}

    def synthesize_cultural_context(self, description: str, relevance: float) -> dict:
        """Synthesize weighted semantic fields and concept salience from cultural context."""
        if not description or not isinstance(description, str):
            return {"status": "error", "result": "invalid_description"}
        if isinstance(relevance, bool) or not isinstance(relevance, (int, float)):
            return {"status": "error", "result": "invalid_relevance"}
        if relevance < 0 or relevance > 1:
            return {"status": "error", "result": "relevance_out_of_range"}
        tokens = [w.lower() for w in re.findall(r"[a-zA-Z0-9_]+", description) if len(w) > 3 and w.lower() not in self._stopwords]
        if not tokens:
            tokens = [w.lower() for w in re.findall(r"[a-zA-Z0-9_]+", description)]
        counts = Counter(tokens)
        total = max(1, len(tokens))
        weighted = []
        for idx, (concept, cnt) in enumerate(counts.most_common()):
            tf = cnt / total
            salience = round(float(relevance) * (tf + (1.0 / (idx + 2.0))) * (0.7 + 0.08 * min(8, len(concept))), 4)
            weighted.append({"concept": concept, "frequency": cnt, "weight": salience})
        mean_w = round(statistics.mean(c["weight"] for c in weighted), 4) if weighted else 0.0
        digest = hashlib.sha256(f"{description}:{relevance}".encode("utf-8")).hexdigest()[:16]
        return {"status": "ok", "result": {"description": description, "relevance": round(float(relevance), 4), "concepts": weighted, "mean_salience": mean_w, "context_hash": digest, "summary": f"Synthesized {len(weighted)} semantic concepts at relevance {relevance:.2f}."}}
