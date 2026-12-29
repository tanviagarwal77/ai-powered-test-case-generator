from ollama import chat
import json

#Get Question
question=input("Enter your question?")

#Send Question to local LLM

response=chat(
    model="qwen2.5:3b",
    messages= [
              
         { "role": "system",
           "content": """
            You are senior QA Automation Architect with 15 years of experience.

            Generate practical software testing scenarios valid Json format only.
             Each testcase must contain:
             -testcase_id :Unique String
             -test_scenario : Non empty String
             -test_type: positive, negative or Edge
             -preconditions :List of meaningful non empty strings
             -test steps :List of actionable step descriptions
             -expected result : Non empty string

            Never leave preconditions empty.
            Do not assume application behaviour that is not specified.
            Generate unique test case IDs.
            Return a JSON object with a "test_cases" key.
            Return valid JSON only.

            Include positive, negative and edge testcases
            Keep the answers structured and easy to understand 
            Do not include markdown or explanations outside JSON"""



         },
         {"role":"user",
        "content":question}
        ])
def validate_unique_ids(test_cases):
    ids = [
        test_case["testcase_id"]
        for test_case in test_cases
        if "testcase_id" in test_case
    ]

    return (
        len(ids) == len(test_cases)
        and len(ids)== len(set(ids)))
def validate_test_steps(test_cases):

    for test_case in test_cases:

        if not isinstance(test_case["test_steps"], list):
            return False

        for step in test_case["test_steps"]:

            if isinstance(step, dict):

                if "step_number" not in step:
                    return False

                if "description" not in step:
                    return False

            elif not isinstance(step, str):
                return False

    return True
def validate_preconditions(test_cases):

    for test_case in test_cases:

        preconditions = test_case["preconditions"]

        if not isinstance(preconditions, list):
            return False

        if len(preconditions) == 0:
            return False

        for condition in preconditions:

            if not isinstance(condition, str):
                return False

            if not condition.strip():
                return False

    return True
#Display response 
print("\n=======AI Generated Response")
print(response.message.content)
ai_output= response.message.content
try:
     # Remove Markdown code fences if the model adds them
     cleaned_output=ai_output.strip()
     if cleaned_output.startswith("```json"):
         cleaned_output=cleaned_output[7:]
     elif  cleaned_output.startswith("```"):
         cleaned_output=cleaned_output[3:]
     if cleaned_output.endswith("```"):
         cleaned_output=cleaned_output[:-3]  


     test_data=json.loads(cleaned_output.strip())
     #validated test case structure
     required_fields=[
         "testcase_id",
         "test_scenario",
         "test_type",
         "preconditions",
         "test_steps",
         "expected_result"
     ]
     test_cases=(
         test_data["test_cases"]
         if isinstance(test_data,dict)
         else test_data
     )
     valid_preconditions = validate_preconditions(test_cases)

     print("Valid preconditions:", valid_preconditions)
     
     isunique=validate_unique_ids(test_cases)
     # Validate test steps
     valid_steps = validate_test_steps(test_cases)
     print("testcases are unique",isunique)
     print("Valid test steps:", valid_steps)

     print("\n====VALIDATION=====")
     for index, test_case in enumerate(test_cases,start=1):
         missing_field=[
             field for field in required_fields
             if field not in test_case
         ]
         if not missing_field:
             if not isinstance(test_case["testcase_id"],str):
               print(f"Test case {index}: Invalid testcase_id")
             elif not  isinstance(test_case["test_steps"],list): 
                print(f"Test case {index}: Invalid test_steps")
             elif not isinstance(test_case["expected_result"],str):   
                print(f"Test case {index}: Invalid expected_result")  
             else:
                 print(f"Test case {index}: PASS")

         if missing_field:
             print(f"Testcase{index}: Missing {missing_field}")
         else:
             print(f"TestCase {index}: pass")  

               
     print("\n===== VALID JSON RESPONSE =====")
     if isunique and valid_steps and valid_preconditions:
       with open("generated_test_cases.json", "w") as file:
        json.dump(test_cases, file, indent=4)

       print("Test cases saved successfully!")
     else:
        print("Validation failed. Test cases were not saved.")
except json.JSONDecodeError as error:
    print("Invalid JSON:", error)

except KeyError as error:
    print("Missing required key:", error)

except TypeError as error:
    print("Unexpected data type:", error)  


