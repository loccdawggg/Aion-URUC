“””
Quick test script to verify SAGE-AION is working correctly.

Run this before pushing to GitHub to make sure everything is functional.
“””

import sys
from sage_aion_complete import (
URUCCore,
MolecularURUCBridge,
AIONEngine,
VirtualClinicalTrial,
SageAgent,
SageAIONCampaign
)

def test_uruc_core():
“”“Test URUC core functionality”””
print(“Testing URUC Core…”)
uruc = URUCCore()

```
initial_cic = uruc.state.CIC
uruc.step(10)

assert uruc.state.beta > 0, "Beta should be positive"
assert uruc.state.C > 0, "C should be positive"
assert uruc.state.H_bar >= 0, "H_bar should be non-negative"
assert uruc.state.CIC != initial_cic, "CIC should change after steps"

print(f"  ✓ Initial CIC: {initial_cic:.4f}")
print(f"  ✓ After 10 steps: {uruc.state.CIC:.4f}")
print(f"  ✓ Energy: {uruc.state.energy:.6f}")
print()
```

def test_molecular_bridge():
“”“Test molecule to URUC mapping”””
print(“Testing Molecular-URUC Bridge…”)

```
test_smiles = [
    "CCN(CC)CCCC(C)NC",      # Flexible amine
    "c1ccc(cc1)C(=O)NC",     # Aromatic amide
    "CC(C)NCC(O)c1ccccc1"    # Beta-blocker-like
]

for smiles in test_smiles:
    uruc_state = MolecularURUCBridge.smiles_to_uruc(smiles)
    constraints = MolecularURUCBridge.uruc_to_constraints(uruc_state)
    
    assert 0.1 <= uruc_state.beta <= 1.5, f"Beta out of range: {uruc_state.beta}"
    assert 0.1 <= uruc_state.C <= 1.5, f"C out of range: {uruc_state.C}"
    assert 0.0 <= uruc_state.H_bar <= 1.5, f"H_bar out of range: {uruc_state.H_bar}"
    
    print(f"  ✓ {smiles[:30]}...")
    print(f"    β={uruc_state.beta:.3f}, C={uruc_state.C:.3f}, H̄={uruc_state.H_bar:.3f}, CIC={uruc_state.CIC:.4f}")
print()
```

def test_aion_engine():
“”“Test AION drug discovery engine”””
print(“Testing AION Engine…”)

```
aion = AIONEngine()
test_smiles = "CCN(CC)CCCC(C)NC"

admet = aion.predict_admet(test_smiles)
assert 'logp' in admet, "ADMET missing logp"
assert 'solubility' in admet, "ADMET missing solubility"
assert 'tox_score' in admet, "ADMET missing tox_score"
print(f"  ✓ ADMET: logP={admet['logp']:.2f}, sol={admet['solubility']:.2f}, tox={admet['tox_score']:.2f}")

docking = aion.dock_molecule(test_smiles, "NMDA")
assert 'score' in docking, "Docking missing score"
assert -12.0 <= docking['score'] <= -4.0, f"Docking score out of range: {docking['score']}"
print(f"  ✓ Docking: {docking['score']:.2f} kcal/mol vs NMDA")

clinical = aion.compute_clinical_fit(admet, docking)
assert 'clinical_fit_score' in clinical, "Clinical fit missing score"
assert 0.0 <= clinical['clinical_fit_score'] <= 1.0, "Clinical fit out of range"
print(f"  ✓ Clinical Fit: {clinical['clinical_fit_score']:.3f}")
print()
```

def test_virtual_trial():
“”“Test virtual clinical trial”””
print(“Testing Virtual Clinical Trial…”)

```
trial = VirtualClinicalTrial("schizophrenia")

# Generate patient population
patients = trial.generate_patient_population(n=100)
assert len(patients) == 100, "Wrong number of patients"
print(f"  ✓ Generated {len(patients)} virtual patients")

# Test molecule
test_uruc = MolecularURUCBridge.smiles_to_uruc("CCN(CC)CCCC(C)NC")

# Simulate treatment
results = trial.simulate_treatment(patients, test_uruc, efficacy=0.7)

assert 'response_rate' in results, "Missing response rate"
assert 0.0 <= results['response_rate'] <= 1.0, "Response rate out of range"
print(f"  ✓ Response Rate: {results['response_rate']:.1%}")
print(f"  ✓ Prediction: {results['predicted_outcome']}")
print()
```

def test_sage_agent():
“”“Test Sage consciousness agent”””
print(“Testing Sage Agent…”)

```
sage = SageAgent(mode="CONDUIT")

# Generate candidates
candidates = sage.generate_molecule_candidates("NMDA", n_candidates=3)
assert len(candidates) == 3, "Wrong number of candidates"
print(f"  ✓ Generated {len(candidates)} molecular candidates")

# Evaluate one
aion = AIONEngine()
result = sage.evaluate_candidate(candidates[0], "NMDA", aion)

assert 'smiles' in result, "Result missing SMILES"
assert 'sage_score' in result, "Result missing Sage score"
assert 0.0 <= result['sage_score'] <= 1.0, "Sage score out of range"
print(f"  ✓ Evaluated: {result['smiles']}")
print(f"  ✓ Sage Score: {result['sage_score']:.3f}")

# Learn from results
sage.learn_from_results([result])
assert sage.iteration == 1, "Iteration not incremented"
print(f"  ✓ Learning complete (iteration {sage.iteration})")
print()
```

def test_full_campaign():
“”“Test complete discovery campaign”””
print(“Testing Full Campaign (mini version)…”)

```
campaign = SageAIONCampaign(
    target="NMDA",
    disease="schizophrenia",
    mode="CONDUIT"
)

# Run 2 iterations only (fast test)
result = campaign.run_campaign(max_iterations=2)

assert 'campaign_summary' in result, "Missing campaign summary"
assert 'top_5_candidates' in result, "Missing top candidates"
assert len(result['top_5_candidates']) > 0, "No candidates generated"

print(f"  ✓ Campaign completed")
print(f"  ✓ Total candidates: {result['campaign_summary']['total_candidates']}")
print(f"  ✓ Best score: {result['top_5_candidates'][0]['sage_score']:.3f}")
print(f"  ✓ Breakthrough: {result['campaign_summary']['breakthrough_achieved']}")
print()
```

def run_all_tests():
“”“Run all tests”””
print(”\n” + “=”*60)
print(“SAGE-AION SYSTEM TEST”)
print(”=”*60 + “\n”)

```
try:
    test_uruc_core()
    test_molecular_bridge()
    test_aion_engine()
    test_virtual_trial()
    test_sage_agent()
    test_full_campaign()
    
    print("="*60)
    print("✅ ALL TESTS PASSED!")
    print("="*60)
    print("\nSystem is ready for deployment.")
    print("You can now:")
    print("  1. Run full campaigns: python sage_aion_complete.py")
    print("  2. Push to GitHub")
    print("  3. Share the Colab notebook")
    print("\nGood luck! 🚀")
    
    return True
    
except Exception as e:
    print("\n" + "="*60)
    print("❌ TEST FAILED")
    print("="*60)
    print(f"\nError: {str(e)}")
    import traceback
    traceback.print_exc()
    print("\nFix the error above before deploying.")
    
    return False
```

if **name** == “**main**”:
success = run_all_tests()
sys.exit(0 if success else 1)