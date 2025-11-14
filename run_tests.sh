#!/usr/bin/env bash
# Run README example scripts and capture outputs/errors to defects.txt
PYTHON="D:/mins_project/model_test/Documentation & knowledge/test2/S390/.venv/Scripts/python.exe"

mkdir -p test_results

# Run unmodified examples (should show defects)
$PYTHON test_files/test_readme_examples_unmodified.py > test_results/unmodified_output.txt 2>&1 || true
$PYTHON test_files/test_readme_examples_unmodified_advanced.py > test_results/unmodified_advanced_output.txt 2>&1 || true

# Run examples with init to capture further defects
$PYTHON test_files/test_readme_examples_with_init.py > test_results/with_init_output.txt 2>&1 || true

# Run corrected examples (should pass)
$PYTHON test_files/test_readme_examples_corrected.py > test_results/corrected_output.txt 2>&1 || true

# Consolidate outputs into defects.txt
cat test_results/unmodified_output.txt test_results/unmodified_advanced_output.txt test_results/with_init_output.txt test_results/corrected_output.txt > defects.txt

echo "Test run complete. See defects.txt for errors and test_results for full logs."