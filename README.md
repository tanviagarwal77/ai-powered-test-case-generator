# AI-Powered Test Case Generator

**A Generative AI-powered QA engineering project that converts natural-language software requirements into structured test cases using a locally hosted Large Language Model (LLM).**

![Python](https://img.shields.io/badge/Python-3.x-blue)
![LLM](https://img.shields.io/badge/LLM-Qwen%202.5-orange)
![Ollama](https://img.shields.io/badge/Runtime-Ollama-black)
![Testing](https://img.shields.io/badge/Testing-Pytest-green)
![Status](https://img.shields.io/badge/Status-Version%201-brightgreen)

## 1. Project Overview

Traditional test case design requires QA engineers to manually analyze requirements and create positive, negative, and boundary test scenarios.

This project explores how Generative AI can assist QA engineers by automatically generating structured test cases from plain-English software requirements.

The application uses **Python, Ollama, and Qwen 2.5 3B** to generate test cases locally, parse the LLM response, validate the generated data, and save valid results in JSON format.

The objective is to demonstrate how LLMs can be integrated into practical software testing workflows.

## 2. Key Features

- **Dynamic Requirement Input:** Accepts software requirements directly from the user.
- **AI-Based Test Generation:** Generates test scenarios using a locally hosted LLM.
- **Role-Based Prompt Engineering:** Uses a QA Automation Architect system prompt to guide the model.
- **Structured JSON Output:** Converts the LLM response into structured test case data.
- **Test Case Validation:** Checks required fields, unique IDs, preconditions, and test steps.
- **Error Handling:** Handles invalid JSON and unexpected response structures.
- **Automated Unit Testing:** Uses Pytest to test validation functions.
- **Local LLM Execution:** Runs without requiring a paid external LLM API.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Ollama | Local LLM runtime |
| Qwen 2.5 3B | Test case generation |
| JSON | Structured test case output |
| Pytest | Unit testing |
| Git & GitHub | Version control and project sharing |

## 4. Application Workflow

1. User enters a software requirement.
2. Python sends the requirement to the locally running Qwen model through Ollama.
3. A system prompt guides the LLM to generate structured test cases.
4. The LLM returns its response in JSON format.
5. Python parses and validates the response.
6. Validation checks are performed on the generated test cases.
7. Valid test cases are saved in `generated_test_cases.json`.

## 5. Generated Test Case Structure

Each generated test case contains:

| Field | Description |
|---|---|
| testcase_id | Unique test case identifier |
| test_scenario | Scenario being tested |
| test_type | Positive, negative, or other test type |
| preconditions | Conditions required before execution |
| test_steps | Steps required to execute the test |
| expected_result | Expected application behaviour |

## 6. Project Structure

```text
day01-llm-fundamentals/
│
├── first_llm_app.py
├── test_validation.py
├── generated_test_cases.json
├── python_fundamentals.py
├── employee_ai_profile.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 7. Setup and Installation

### Prerequisites

- Python 3
- Ollama installed
- Qwen 2.5 3B model
- Git

### Step 1: Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd day01-llm-fundamentals
```

### Step 2: Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Python dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download the LLM

```bash
ollama pull qwen2.5:3b
```

### Step 5: Run the application

Ensure Ollama is running, then execute:

```bash
python first_llm_app.py
```

Enter your software requirement when prompted.

### Step 6: Run unit tests

```bash
pytest -v
```

## 8. Sample Use Case

**Input Requirement:**

A user should be able to log in using a registered email address and a valid password.

**Expected AI-generated scenarios may include:**

- Login with valid credentials.
- Login with an incorrect password.
- Login with an unregistered email address.
- Login with empty credentials.
- Login with invalid email format.

The generated output is stored in JSON format for further review and use.

## 9. Testing and Validation

The project includes unit tests for validation logic.

Current test coverage includes:

- Unique test case ID validation.
- Duplicate ID detection.
- Missing ID detection.
- Required field validation.
- Empty required field validation.

**Current test execution result:**

`7 passed`

Note: Passing unit tests confirms the tested validation logic works for those cases. It does not establish the functional correctness of every AI-generated test case.

## 10. Current Limitations

- Generated scenarios require human review.
- Output quality depends on the clarity of the input requirement.
- JSON validation confirms structure, not business correctness.
- The current version generates test cases but does not execute them against an application.

## 11. Future Enhancements

| Version | Planned Enhancement |
|---|---|
| V2 | Generate Playwright automation scripts |
| V3 | Execute generated automation scripts |
| V4 | Add LLM-based test case quality evaluation |
| V5 | Explore RAG-based QA assistance |
| V6 | Build an agentic QA automation