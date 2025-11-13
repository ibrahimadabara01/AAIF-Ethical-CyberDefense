# src/policy_engine.py
import yaml

class PolicyEngine:
    def __init__(self, policy_path):
        with open(policy_path, "r") as f:
            self.policy = yaml.safe_load(f)
        self.defaults = self.policy.get("defaults", {})

    def _get(self, d, key, default=None):
        return d.get(key, default)

    def _eval_cond(self, cond, req):
        if "and" in cond:
            return all(self._eval_cond(c, req) for c in cond["and"])
        if "any" in cond:
            return any(self._eval_cond(c, req) for c in cond["any"])
        if "eq" in cond:
            spec = cond["eq"]; return req.get(spec["field"]) == spec["value"]
        if "in" in cond:
            spec = cond["in"]
            vals = spec["values"]
            if isinstance(vals, str) and vals.startswith("@"):
                vals = self.defaults.get(vals[1:], [])
            return req.get(spec["field"]) in vals
        if "gte" in cond:
            spec = cond["gte"]; return float(req.get(spec["field"], -1)) >= float(spec["value"])
        if "lte" in cond:
            spec = cond["lte"]; return float(req.get(spec["field"], 1e9)) <= float(spec["value"])
        if "between" in cond:
            spec = cond["between"]
            v = float(req.get(spec["field"], -1))
            return float(spec["low"]) <= v <= float(spec["high"])
        return False

    def evaluate(self, req):
        for rule in self.policy.get("rules", []):
            if self._eval_cond(rule["if"], req):
                return {
                    "action": rule["then"]["action"],
                    "rationale": rule["then"]["rationale"],
                    "policyRef": rule["id"],
                    "policy_ok": True,
                    "constrained": True
                }
        return {"action":"alert","rationale":"default","policyRef":None,"policy_ok":False,"constrained":False}
