"""Does this match what you're seeing?  —  sf-smartstandard symptom reproduction.

    python -m pytest tests/test_symptoms.py -q
    python tests/test_symptoms.py

Uses the real public API on small example inputs you can edit to match your own case.
"""
import sf_smartstandard.core as st, tempfile

def check_symptom_baseline_exists_and_is_checkable():
    """SYMPTOM: conventions live in a wiki and nothing enforces them."""
    s = st.standard()
    assert s.rules and all(hasattr(r, "id") for r in s.rules)
    return s

def check_symptom_a_repo_can_be_scored():
    """SYMPTOM: no way to measure a project against the baseline."""
    d = tempfile.mkdtemp()
    c = st.conformance(d)
    assert c is not None
    return c


# --- pytest entry points (assertions live in the check_* functions above) ---
def test_symptom_baseline_exists_and_is_checkable():
    check_symptom_baseline_exists_and_is_checkable()
def test_symptom_a_repo_can_be_scored():
    check_symptom_a_repo_can_be_scored()


if __name__ == "__main__":
    print("=" * 72)
    print("sf-smartstandard — do these symptoms match yours?")
    print("=" * 72)
    s = check_symptom_baseline_exists_and_is_checkable()
    print("\n[1] 'Conventions live in a wiki and nothing enforces them.'")
    print(f"    standard() -> '{s.id}' with {len(s.rules)} machine-checkable rules")
    c = check_symptom_a_repo_can_be_scored()
    print("\n[2] 'No way to measure a project against the baseline.'")
    print(f"    conformance(repo) -> {str(c)[:90]}")
    print("\nEdit the inputs above to match your own case and re-run.")
    print("ALL CHECKS PASSED - demonstrated on these example inputs.")
    print("(The control fired on these cases; engineering validity, not a field-efficacy claim.)")
