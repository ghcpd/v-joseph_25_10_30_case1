#!/bin/bash

# run_tests.sh - Run all test cases for user_management tutorial verification
# This script runs all test suites and generates a summary report

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Ensure virtual environment is activated
if [ -z "$VIRTUAL_ENV" ]; then
    echo -e "${YELLOW}Virtual environment not activated. Activating...${NC}"
    source .venv/bin/activate
fi

echo -e "${BLUE}========================================"
echo "User Management Tutorial Test Suite"
echo "========================================${NC}"
echo ""

# Create test results directory
mkdir -p test_results

# Initialize summary report
SUMMARY_FILE="test_results/test_summary.txt"
> "$SUMMARY_FILE"

# Test counters
TOTAL_TESTS=0
PASSED_TESTS=0
FAILED_TESTS=0

# Function to run a test and record result
run_test() {
    local test_name="$1"
    local test_file="$2"
    
    echo ""
    echo -e "${BLUE}Running: $test_name${NC}"
    echo "----------------------------------------"
    
    if python "$test_file" > "test_results/${test_file%.py}_output.txt" 2>&1; then
        echo -e "${GREEN}✓ PASSED${NC}"
        ((PASSED_TESTS++))
        echo "$test_name: PASSED" >> "$SUMMARY_FILE"
    else
        echo -e "${RED}✗ FAILED${NC}"
        ((FAILED_TESTS++))
        echo "$test_name: FAILED" >> "$SUMMARY_FILE"
        echo "See test_results/${test_file%.py}_output.txt for details"
    fi
    ((TOTAL_TESTS++))
}

# Run individual test files
echo -e "${YELLOW}Phase 1: Testing Quick Start Examples${NC}"
run_test "Quick Start Tests" "test_quick_start.py"

echo ""
echo -e "${YELLOW}Phase 2: Testing Advanced Usage Examples${NC}"
run_test "Advanced Usage Tests" "test_advanced_usage.py"

echo ""
echo -e "${YELLOW}Phase 3: Running Comprehensive Test Suite${NC}"
run_test "Comprehensive Tests" "test_comprehensive.py"

# Print summary
echo ""
echo ""
echo -e "${BLUE}========================================"
echo "Test Summary"
echo "========================================${NC}"
echo ""
echo "Total Tests Run:    $TOTAL_TESTS"
echo -e "Passed:             ${GREEN}$PASSED_TESTS${NC}"
echo -e "Failed:             ${RED}$FAILED_TESTS${NC}"
echo ""

# Create detailed summary
cat >> "$SUMMARY_FILE" << EOF

========================================
Test Execution Summary
========================================
Date: $(date)
Total Test Suites: $TOTAL_TESTS
Passed: $PASSED_TESTS
Failed: $FAILED_TESTS

Test Files:
- test_quick_start.py: Validates Quick Start section examples
- test_advanced_usage.py: Validates Advanced Usage section examples
- test_comprehensive.py: 28 unit tests covering all functionality

Defects Documentation:
- See defects.txt for all documented issues

Corrected Examples:
- See corrected_readme.md for fixed tutorial examples

Requirements:
- See requirements.txt for package dependencies
EOF

echo "Summary report saved to: $SUMMARY_FILE"
echo ""

# Determine exit code
if [ $FAILED_TESTS -eq 0 ]; then
    echo -e "${GREEN}All tests passed! ✓${NC}"
    echo ""
    echo "Generated files:"
    echo "  - defects.txt: Documentation of all tutorial defects"
    echo "  - corrected_readme.md: Fixed version of tutorial"
    echo "  - requirements.txt: Package dependencies"
    echo "  - test_files: Comprehensive test suites"
    echo ""
    exit 0
else
    echo -e "${RED}Some tests failed. Check test_results/ directory for details.${NC}"
    echo ""
    exit 1
fi
