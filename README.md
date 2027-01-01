# sf-smartstandard — standardize before you scale — one auditable convention for AI-assisted work

**Define and check a shared convention for how AI-assisted work is structured, before it sprawls.**

```
pip install sf-smartstandard        # one command · imports out of the box
```

Keywords: engineering standards · conventions as code · repo conformance · AI-assisted workflow standard · consistency at scale · governance baseline · linting conventions.

🏛 **Maps to:** NIST AI RMF GOVERN · ISO 42001 · EU AI Act Art.9 — supporting technical controls + audit evidence, **not** a compliance product (see COMPLIANCE-CROSSWALK.md; not legal advice).

---

<!-- smarttasks-stackmap -->
## ðŸ§± Where this fits in the stack

Position of **sf-smartstandard** in the SmartTasks / IAIso dependency graph, derived from the repos' own manifests. Full map: [dependency & link matrix](https://github.com/SmartTasksOrg/IAISO/blob/main/IAIso/DEPENDENCY_MATRIX.md).

**Supporting repos it depends on (upstream):** none declared â€” this repo stands alone at the base of its chain.

**Dependent repos that build on it (downstream):** none declared yet.

```mermaid
flowchart TD
  sf_smartstandard([sf-smartstandard]):::self
  fam([SmartTasks / IAIso family]) -.composes with.- sf_smartstandard
  classDef self fill:#0b6,stroke:#073,color:#fff;
```
<!-- /smarttasks-stackmap -->

## 🔎 Symptoms you may be seeing

- Every team/repo does AI-assisted work **differently**, and it's sprawling.
- You have **conventions in a wiki** that nothing enforces.
- **Onboarding and audits are slow** because nothing is consistent.
- You want a **machine-checkable baseline** every project is measured against.

## 👥 Who this is for

Platform/eng leadership standardizing how AI-assisted work is done across many teams and repos.

## ⚠️  The problem

A convention that lives in a doc is a suggestion. At scale, suggestions diverge — and the divergence is what makes everything slow to review, onboard, and trust.

## 🔥  The risk

| if this happens … | area | unchecked |
|---|---|:--:|
| convention not enforced | consistency | ✕ drifts |
| no shared baseline | governance | ✕ sprawls |
| inconsistent repos | audit / onboarding | ✕ slow |

## ✅  The solution

```python
from sf_smartstandard.core import standard, conformance
std = standard("iaiso-baseline")          # the ruleset
conformance("/path/to/repo", std)         # Conformance(... which rules pass/fail)
```

## 🔌  Snaps into your stack

| you have | the one line |
|---|---|
| a baseline | `standard(name)` → Standard |
| a repo to check | `conformance(root, std)` → report |
| CI | fail the build on non-conformance |

## ▶  Reproduce *your* symptom in 60 seconds

```
python -m pytest tests/test_symptoms.py -q
python tests/test_symptoms.py
```

## 🔬  Proof

```
 ✓ imports out of the box
 ✓ standard()/conformance() check a repo against a ruleset
 ✓ symptom tests pass — real standard() ruleset + a conformance run
```

## 🧩 The rest of the stack — this is one control; the family is the moat

| the gap this package doesn't close alone | the sibling that does |
|---|---|
| check conformance output | **sf-smartcheck** |
| seal conformant artifacts | **sf-smartseal** |
| translate the standards | **sf-smartpolicytranslator** |

Closure is a property of the **stack** (24 installable packages + `iaiso-layer0-governor`, the out-of-process Layer-0 enforcer) plus the infra you run (egress proxy, the hypervisor/KVM host) — not of any single package.

Part of the IAIso / Smart family. Apache-2.0.

<!-- smarttasks-funding -->
## Supporting this work

Open-source work from **[SmartTasks.Cloud](https://smarttasks.cloud)**. We give back about 80% of
what we learn building SmartTasks - the vetted registry, [IAIso](https://github.com/SmartTasksOrg/IAISO)
and SmartFabric - as free, open tools, and we're for keeping a **human in the loop (HITL)**. Two ways
to keep it going:

- **[Fund the work](https://smarttasks.cloud/open-source)** - one-time or monthly, any amount helps
  keep these tools free. Already a monthly supporter? [Manage it here](https://smarttasks.cloud/open-source/manage).
- **[Rep the crew that keeps a human in the loop](https://smarttasks.cloud/shop)** - HITL merch
  (print-on-demand, U.S. shipping). The badge; the mission is the point.

Prefer not to spend anything? Sign up for updates on the same page - and share the work.
