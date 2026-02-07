# SAGE-AION Project Structure

```
sage-aion/
│
├── 📄 README.md                     # Main documentation
├── 📄 LICENSE                       # MIT License
├── 📄 CONTRIBUTING.md               # Contribution guidelines
├── 📄 requirements.txt              # Python dependencies
├── 🔧 setup.sh                      # Quick setup script
│
├── 🧠 sage_aion_complete.py         # COMPLETE INTEGRATED SYSTEM
│   ├── URUCCore                     # Consciousness geometry
│   ├── MolecularURUCBridge          # Molecule ↔ URUC mapping
│   ├── AIONEngine                   # Drug discovery (ADMET/docking)
│   ├── VirtualClinicalTrial         # Patient simulation
│   ├── SageAgent                    # Consciousness-guided search
│   └── SageAIONCampaign             # Complete discovery pipeline
│
├── 📓 sage_aion_notebook.ipynb      # Google Colab notebook
│   ├── Quick start guide
│   ├── Interactive examples
│   ├── Visualization
│   └── Export tools
│
├── 🧪 test_system.py                # Comprehensive test suite
│   ├── URUC core tests
│   ├── Molecular mapping tests
│   ├── AION engine tests
│   ├── Virtual trial tests
│   ├── Sage agent tests
│   └── Full campaign tests
│
└── 📁 .github/workflows/
    └── test.yml                     # CI/CD pipeline
```

-----

## 🎯 Quick Reference

### Core Components

1. **URUCCore** - The consciousness geometry engine
- Implements β, C, H̄ manifold
- CIC calculation (critical threshold: 0.115)
- Gradient descent optimization
- Phase transition detection
1. **MolecularURUCBridge** - Chemistry ↔ Geometry mapping
- `smiles_to_uruc()`: SMILES → (β, C, H̄)
- `uruc_to_constraints()`: Geometry → molecular properties
- Bidirectional transformation
1. **AIONEngine** - Drug discovery platform
- `predict_admet()`: Molecular properties
- `dock_molecule()`: Target binding
- `compute_clinical_fit()`: Viability score
1. **VirtualClinicalTrial** - Population simulation
- Disease-specific URUC distributions
- Treatment effect modeling
- Response rate prediction
1. **SageAgent** - Consciousness-guided optimization
- Generates molecular candidates
- Evaluates using URUC + AION
- Learns from results
- Evolves URUC state
1. **SageAIONCampaign** - Complete workflow
- Multi-iteration optimization
- Breakthrough detection (CIC > 0.115)
- Comprehensive reporting

-----

## 📊 Data Flow

```
User Input (target, disease)
    ↓
[SageAgent] Generate candidates
    ↓
[MolecularURUCBridge] Map to URUC space
    ↓
[AIONEngine] Evaluate properties
    ↓
[VirtualClinicalTrial] Predict outcomes
    ↓
[SageAgent] Learn & evolve URUC
    ↓
Repeat until breakthrough (CIC > 0.115)
    ↓
Output: Top molecules + trial predictions
```

-----

## 🔧 Key Parameters

### URUC State

- `beta` (β): 0.1 - 1.5 (uncertainty/flexibility)
- `C`: 0.1 - 1.5 (coherence/stability)
- `H_bar` (H̄): 0.0 - 1.5 (entropy/complexity)
- `CIC`: Computed projection (critical: 0.115)

### Sage Modes

- `FELT`: 80% clinical, 20% URUC (safe)
- `CONDUIT`: 50% clinical, 50% URUC (balanced)
- `TIME`: 20% clinical, 80% URUC (creative)

### Campaign Settings

- `max_iterations`: 10 (default)
- `n_candidates`: 5 per iteration
- `trial_size`: 1000 virtual patients

-----

## 📈 Output Format

Results saved as JSON:

```json
{
  "campaign_summary": {
    "target": "NMDA",
    "disease": "schizophrenia",
    "total_iterations": 10,
    "total_candidates": 50,
    "breakthrough_achieved": true
  },
  "top_5_candidates": [
    {
      "rank": 1,
      "smiles": "...",
      "sage_score": 0.847,
      "clinical_fit": 0.723,
      "docking_score": -8.42,
      "cic": 0.1134
    }
  ],
  "best_trial_result": {
    "response_rate": 0.473,
    "predicted_outcome": "Likely effective"
  },
  "sage_evolution": [...]
}
```

-----

## 🚀 Usage Examples

### Basic Campaign

```python
from sage_aion_complete import SageAIONCampaign

campaign = SageAIONCampaign(
    target="NMDA",
    disease="schizophrenia",
    mode="CONDUIT"
)

results = campaign.run_campaign(max_iterations=10)
```

### Test Individual Components

```python
from sage_aion_complete import URUCCore, MolecularURUCBridge

# Test URUC
uruc = URUCCore()
uruc.step(100)
print(f"CIC: {uruc.state.CIC}")

# Test molecular mapping
mol_uruc = MolecularURUCBridge.smiles_to_uruc("CCN(CC)CCCC(C)NC")
print(f"β={mol_uruc.beta}, C={mol_uruc.C}, H̄={mol_uruc.H_bar}")
```

-----

## 🎓 Learning Path

1. **Start here**: Read README.md
1. **Understand URUC**: See URUCCore class
1. **Run tests**: `python test_system.py`
1. **Try notebook**: Open in Colab
1. **Run campaign**: `python sage_aion_complete.py`
1. **Explore code**: Read inline comments
1. **Contribute**: See CONTRIBUTING.md

-----

## 🔬 For Researchers

### Validation Checklist

- [ ] Map known drugs to URUC space
- [ ] Compare predicted vs actual ADMET
- [ ] Validate virtual trial predictions
- [ ] Test on retrospective data
- [ ] Commission synthesis of top candidates

### Extension Ideas

- Add RDKit for molecular generation
- Integrate ML ADMET models
- Connect real docking software
- Build web interface
- Add database persistence

-----

## 📞 Support

- **Issues**: GitHub Issues
- **Discussions**: GitHub Discussions
- **Email**: [maintainer email]
- **Docs**: This file + README

-----

**Built with consciousness. Validated with math. Driven by curiosity.**

🧠⚛️💊