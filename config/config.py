import os

# Configuration Settings for LLM Prompt Testing Framework

# Threshold for pass/fail (0.0 to 1.0)
PASS_THRESHOLD = 0.7

# Model configuration
MODEL_NAME = "gpt-4-mock"  # Placeholder for future integration
TEMPERATURE = 0.7

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROMPTS_DIR = os.path.join(BASE_DIR, "prompts")
TEST_CASES_DIR = os.path.join(BASE_DIR, "test_cases")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

# Ensure directories exist
os.makedirs(REPORTS_DIR, exist_ok=True)

# Logging Configuration
LOG_FILE = os.path.join(REPORTS_DIR, "framework.log")
