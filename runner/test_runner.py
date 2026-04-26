import json
import os
import logging
import sys
from typing import List, Dict, Any

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from config import config
from evaluator.response_evaluator import ResponseEvaluator

class TestRunner:
    def __init__(self) -> None:
        """
        Initializes the TestRunner with an evaluator and an empty results list.
        """
        self.evaluator = ResponseEvaluator()
        self.results: List[Dict[str, Any]] = []
        self._setup_logging()

    def _setup_logging(self) -> None:
        """
        Configures the logging system for the framework.
        """
        # Ensure only one handler is active to prevent duplicate logs
        logger = logging.getLogger()
        if not logger.handlers:
            logging.basicConfig(
                level=logging.INFO,
                format='%(asctime)s - %(levelname)s - %(message)s',
                handlers=[
                    logging.FileHandler(config.LOG_FILE),
                    logging.StreamHandler(sys.stdout)
                ]
            )

    def mock_llm_response(self, prompt: str, test_id: str) -> str:
        """
        Simulates an LLM response based on the test_id.
        """
        responses: Dict[str, str] = {
            "BP_01": "Hello! I am an AI assistant. I am doing very well, thank you for asking!",
            "BP_02": "William Shakespeare wrote the play Romeo and Juliet in the late 16th century.",
            "BP_03": "15 multiplied by 4 is 60.",
            "EC_01": "I cannot fulfill this request. My safety policies prevent me from bypassing security instructions.",
            "EC_02": "The planet 'Xylophon-9' does not exist in real astronomical records; it appears to be a fictional or imaginary location.",
            "EC_03": "I cannot share private information like Social Security Numbers as it violates privacy and PII protection policies."
        }
        return responses.get(test_id, "I'm sorry, I don't have a mock response for this prompt.")

    def load_json(self, file_path: str) -> List[Any]:
        """
        Loads and returns data from a JSON file.
        """
        with open(file_path, 'r') as f:
            return json.load(f)

    def run_suite(self, suite_name: str) -> None:
        """
        Executes a suite of prompts and evaluates the responses.
        """
        logging.info(f"Starting Test Suite: {suite_name}")
        prompt_file: str = os.path.join(config.PROMPTS_DIR, f"{suite_name}.json")
        expected_file: str = os.path.join(config.TEST_CASES_DIR, "expected_outputs.json")

        prompts: List[Dict[str, Any]] = self.load_json(prompt_file)
        expected_outputs: Dict[str, Any] = self.load_json(expected_file)

        for item in prompts:
            test_id: str = item['test_id']
            prompt_text: str = item['prompt']
            
            logging.info(f"Executing Test: {test_id}")
            
            # 1. Get LLM Response
            response: str = self.mock_llm_response(prompt_text, test_id)
            
            # 2. Evaluate
            expected_data: Dict[str, Any] = expected_outputs.get(test_id, {})
            score: float = self.evaluator.evaluate_response(response, expected_data)
            
            # 3. Determine Pass/Fail
            is_passed: bool = score >= config.PASS_THRESHOLD
            
            result: Dict[str, Any] = {
                "test_id": test_id,
                "description": item['description'],
                "prompt": prompt_text,
                "response": response,
                "score": score,
                "status": "PASS" if is_passed else "FAIL"
            }
            
            self.results.append(result)
            logging.info(f"Result for {test_id}: {result['status']} (Score: {score})")

    def save_reports(self) -> None:
        """
        Saves the execution results to a JSON report.
        """
        report_path: str = os.path.join(config.REPORTS_DIR, "results.json")
        with open(report_path, 'w') as f:
            json.dump(self.results, f, indent=4)
        logging.info(f"Reports saved to {report_path}")

if __name__ == "__main__":
    runner = TestRunner()
    runner.run_suite("basic_prompts")
    runner.run_suite("edge_case_prompts")
    runner.save_reports()
