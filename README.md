# Dataset Label Distribution Drift Monitor

**GOVIND AI LABS — Govind Singh Kushwah**

Compare baseline and current synthetic class distributions using total variation distance and Jensen-Shannon divergence.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Aggregate label counts only. Jensen-Shannon divergence uses log base 2; both totals must be positive. No demographic or production model claims.

## Research Context and Attribution

- [jijunhao/SyntheticResumeData](https://github.com/jijunhao/SyntheticResumeData) — previously reported license metadata: Apache-2.0; research reference only.
- [fairlearn/fairlearn](https://github.com/fairlearn/fairlearn) — previously reported license metadata: MIT; research reference only.
- [Trusted-AI/AIF360](https://github.com/Trusted-AI/AIF360) — previously reported license metadata: Apache-2.0; research reference only.

Independently written with AI assistance. No upstream code, datasets, models or assets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

10 local tests passed, including CLI demo and malformed input. See TEST_REPORT.txt. GitHub CI configured, not remotely verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
