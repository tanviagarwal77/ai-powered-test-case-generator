
import json
import ollama
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_DIR / "test-data" / "login_test_cases.json"
OUTPUT_FILE = PROJECT_DIR / "tests" / "ai_generated_login.spec.ts"

MODEL = "qwen2.5:3b"


def load_test_cases():
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def analyze_test_case(test_case):
    prompt = f"""
You are a QA test case analyzer.

Extract the following information from this test case:
- test_name
- email
- password
- expected_result

Return only a JSON object with these four fields.
Do not generate TypeScript or explanations.

TEST CASE:
{json.dumps(test_case, indent=2)}
"""

    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        format="json",
        options={"temperature": 0}
    )

    result = json.loads(response["message"]["content"])

    required_fields = [
        "test_name",
        "email",
        "password",
        "expected_result"
    ]

    for field in required_fields:
        if field not in result or not isinstance(result[field], str):
            raise ValueError(f"Invalid or missing field: {field}")

    return result


def generate_typescript(test_cases):
    generated_tests = []

    for case in test_cases:
        test_name = json.dumps(case["test_name"])
        email = json.dumps(case["email"])
        password = json.dumps(case["password"])
        expected_result = json.dumps(case["expected_result"])

        test_code = f"""
    test({test_name}, async ({{ page }}) => {{
        const loginPage = new LoginPage(page);

        await loginPage.navigateToLoginPage();
        await loginPage.login({email}, {password});

        await expect(loginPage.message).toHaveText({expected_result});
    }});
"""
        generated_tests.append(test_code)

    return f"""import {{ test, expect }} from '@playwright/test';
import {{ LoginPage }} from '../pages/LoginPage';

test.describe('AI Generated Login Tests', () => {{
{''.join(generated_tests)}
}});
"""


def main():
    test_cases = load_test_cases()
    analyzed_cases = []

    for test_case in test_cases:
        print(f"Analyzing: {test_case['test_scenario']}")

        ai_result = analyze_test_case(test_case)
        analyzed_cases.append(ai_result)

        print("AI extracted:", json.dumps(ai_result, indent=2))

    final_code = generate_typescript(analyzed_cases)

    OUTPUT_FILE.write_text(final_code, encoding="utf-8")

    print("\nPlaywright test file generated successfully!")
    print(f"Output: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
