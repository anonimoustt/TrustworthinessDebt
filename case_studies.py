"""Section 4: the four documented cases traced through the debt rule (Table 3 of the paper).

The degraded metrics are the evidence reported in the cited studies; none reports a severe
level except the few shot segmentation case, whose domain gap the AAAI analysis rated severe."""
import json
import sys

from tdebt.rule import debt_rule

CASES = [
    {"case": "ImageNet to medical imaging", "history": ["domain_transfer"],
     "degraded": ["MMD", "explanation_stability"], "severe": []},
    {"case": "ALINA, taxiway to runway", "history": ["domain_transfer"],
     "degraded": ["accuracy", "unsafe_output_rate", "MMD"], "severe": []},
    {"case": "Few shot segmentation, ego centric", "history": ["domain_transfer"],
     "degraded": ["MMD", "accuracy_variance", "explanation_stability"], "severe": ["MMD"]},
    {"case": "AssistTaxi, road to taxiway", "history": ["domain_transfer", "fine_tuning"],
     "degraded": ["f1_score", "MMD", "explanation_stability"], "severe": []},
]

if __name__ == "__main__":
    out = []
    for c in CASES:
        attrs, det, wh = debt_rule(c["degraded"], c["severe"], c["history"])
        row = dict(c, attributes=sorted(attrs), detected=det, withheld=wh)
        out.append(row)
        print("%-38s attrs %-28s detected %-12s withheld %s" % (c["case"], ",".join(sorted(attrs)),
                                                               ",".join(det) or "none", wh))
    if len(sys.argv) > 1:
        json.dump(out, open(sys.argv[1], "w"), indent=1)
