#!/bin/bash

# SAGE-AION Quick Setup Script

echo “========================================”
echo “SAGE-AION Setup”
echo “========================================”
echo “”

# Check Python version

python_version=$(python –version 2>&1 | awk ‘{print $2}’)
echo “✓ Python version: $python_version”

# Install dependencies

echo “”
echo “Installing dependencies…”
pip install -r requirements.txt -q

# Run tests

echo “”
echo “Running system tests…”
python test_system.py

if [ $? -eq 0 ]; then
echo “”
echo “========================================”
echo “✅ Setup complete!”
echo “========================================”
echo “”
echo “You can now:”
echo “  1. Run full campaign: python sage_aion_complete.py”
echo “  2. Run tests: python test_system.py”
echo “  3. Open notebook: jupyter notebook sage_aion_notebook.ipynb”
echo “”
echo “Good luck! 🚀”
else
echo “”
echo “❌ Setup failed - check errors above”
exit 1
fi