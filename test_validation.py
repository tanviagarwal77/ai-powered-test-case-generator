
def validate_unique_ids(test_cases):
    """
    Check whether every test case has a unique testcase_id.

    Returns:
        True  - If all IDs exist and are unique.
        False - If an ID is missing or duplicated.
    """

    ids = [
        test_case["testcase_id"]
        for test_case in test_cases
        if "testcase_id" in test_case
    ]

    return (
        len(ids) == len(test_cases)
        and len(ids) == len(set(ids))
    )


# Test 1: All test case IDs are unique
def test_unique_ids():

    test_cases = [
        {"testcase_id": "TC01"},
        {"testcase_id": "TC02"},
        {"testcase_id": "TC03"}
    ]

    assert validate_unique_ids(test_cases) is True


# Test 2: Duplicate test case IDs
def test_duplicate_ids():

    test_cases = [
        {"testcase_id": "TC01"},
        {"testcase_id": "TC02"},
        {"testcase_id": "TC02"}
    ]

    assert validate_unique_ids(test_cases) is False


# Test 3: Missing test case ID
def test_missing_ids():

    test_cases = [
        {"testcase_id": "TC01"},
        {"testcase_id": "TC02"},
        {"test_scenario": "Login with invalid password"}
    ]

    assert validate_unique_ids(test_cases) is False


def validate_required_fields(test_cases):

    required_fields = [
        "testcase_id",
        "test_scenario",
        "test_type",
        "preconditions",
        "test_steps",
        "expected_result"
    ]

    for test_case in test_cases:

        for field in required_fields:

            if field not in test_case:
                return False

            value = test_case[field]

            if value is None:
                return False

            if isinstance(value, str) and not value.strip():
                return False

    return True


# Test 4: All required fields are present
def test_valid_required_fields():

    test_cases = [
        {
            "testcase_id": "TC01",
            "test_scenario": "Valid login",
            "test_type": "positive",
            "preconditions": ["User has an active account"],
            "test_steps": ["Open login page", "Enter credentials"],
            "expected_result": "User logs in successfully"
        }
    ]

    assert validate_required_fields(test_cases) is True


# Test 5: Missing required field
def test_missing_required_field():

    test_cases = [
        {
            "testcase_id": "TC01",
            "test_scenario": "Valid login",
            "test_type": "positive",
            "preconditions": ["User has an active account"],
            "test_steps": ["Open login page"],
        }
    ]

    assert validate_required_fields(test_cases) is False


# Test 6: Empty required field
def test_empty_required_field():

    test_cases = [
        {
            "testcase_id": "TC01",
            "test_scenario": "",
            "test_type": "positive",
            "preconditions": ["User has an active account"],
            "test_steps": ["Open login page"],
            "expected_result": "User logs in successfully"
        }
    ]

    assert validate_required_fields(test_cases) is False

def test_empty_test_cases():

    test_cases = []

    assert len(test_cases) == 0   

