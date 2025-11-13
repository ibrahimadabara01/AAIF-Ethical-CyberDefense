# src/agentic.py
import numpy as np

class AgenticWrapper:
    def __init__(self, classes, policy_engine, meta_extractor=None):
        self.classes = classes
        self.policy = policy_engine
        self.meta_extractor = meta_extractor or (lambda x: {"asset": "EHR_DB"})  # demo

    def infer(self, probs, X_features):
        """
        probs: (N, C) calibrated probabilities from model
        X_features: original (or reduced) feature rows aligned with probs
        """
        y_idx = probs.argmax(axis=1)
        conf  = probs.max(axis=1)
        decisions = []
        for i in range(len(y_idx)):
            label = self.classes[int(y_idx[i])]
            req = {"threat_label": label, "confidence": float(conf[i])}
            req.update(self.meta_extractor(X_features[i]))
            decisions.append(self.policy.evaluate(req))
        return y_idx, conf, decisions
