import sys
import os

# Add the project root to the search path to resolve internal imports
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from runner.test_runner import TestRunner

def main() -> None:
    """
    Main entry point for the LLM Prompt Testing Framework.
    """
    print("\n" + "="*42)
    print("   LLM Prompt Testing Framework v1.0")
    print("="*42 + "\n")
    
    # Initialize the runner
    # Logging is handled internally within TestRunner
    runner = TestRunner()
    
    # Run suites
    runner.run_suite("basic_prompts")
    runner.run_suite("edge_case_prompts")
    
    # Save results
    runner.save_reports()
    
    print("\n" + "="*42)
    print("   Testing Complete. Check reports/ folder.")
    print("="*42 + "\n")

if __name__ == "__main__":
    main()
