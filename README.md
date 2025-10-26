# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall compute the sum of two numbers.",
      "The system shall compute the difference between two numbers.",
      "The system shall compute the product of two numbers.",
      "The system shall compute the quotient of two numbers.",
      "The user shall be able to input numbers (0-9) and a decimal point (.).",
      "The user shall be able to select an operator (+, -, *, /).",
      "The display shall show the numbers and operators entered in a logical sequence.",
      "The display should have a fixed maximum number of digits (e.g., 10-12 digits) to prevent overflow issues.",
      "The system shall perform the calculation and display the result when the equals button (=) is pressed.",
      "The system shall have a \"Clear\" or \"C\" button to reset the current input and calculation.",
      "Pressing the \"Clear\" or \"C\" button should return the display to 0.",
      "When a user attempts to divide a number by zero, the display shall show a clear error message such as \"Error: Divide by Zero\".",
      "When a division by zero error occurs, the state should be reset, and the user must press the \"C\" button to continue.",
      "If a user tries to enter a non-numeric character (if a keyboard is used), the system shall ignore the input.",
      "If the result of a calculation exceeds the maximum displayable number of digits, the display shall show an error message like \"Overflow\".",
      "The system should prevent or handle malformed expressions (e.g., 5 + + 6) by interpreting this as a single + operator."
    ],
    "non_functional_requirements": [
      "The UI must be easy for a first-time user to understand without documentation.",
      "Button labels and layout must be self-explanatory.",
      "The application should adhere to basic accessibility standards, such as providing high contrast for text and buttons.",
      "The UI must respond to user actions (e.g., button clicks) with no perceptible delay (< 100 ms).",
      "All calculations should be completed and displayed in less than 50 milliseconds.",
      "The application should have a minimal memory footprint and CPU usage, ensuring it doesn't impact other running processes.",
      "The system must gracefully handle all potential errors and provide clear, non-technical feedback to the user.",
      "The application should not crash or freeze under any normal operating condition."
    ],
    "constraints": [
      "The application can be built using common technologies such as Python (with Tkinter/PyQt), JavaScript (with HTML/CSS), or Java (with Swing/JavaFX).",
      "The chosen technology must support a robust GUI.",
      "The application must function on a standard desktop environment (Windows, macOS, Linux) or within modern web browsers (Chrome, Firefox, Safari).",
      "The user interface will be in English.",
      "All libraries and frameworks used must be open-source or have a valid license for commercial use.",
      "The project scope is limited to addition, subtraction, multiplication, and division."
    ],
    "uml_entities": [
      {
        "name": "CalculatorSystem",
        "attributes": [
          "currentInput: String",
          "storedOperand: double",
          "currentOperator: char",
          "displayValue: String",
          "isErrorState: boolean",
          "maxDigits: int"
        ],
        "methods": [
          "processDigit(digit: char)",
          "processOperator(operator: char)",
          "processDecimal()",
          "processEquals()",
          "processClear()",
          "handleDivisionByZero()",
          "handleOverflow()",
          "updateDisplay(value: String)"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [],
        "methods": [
          "createButtons()",
          "registerListeners()",
          "updateDisplay(value: String)"
        ]
      },
      {
        "name": "Display",
        "attributes": [
          "currentText: String"
        ],
        "methods": [
          "setText(newText: String)"
        ]
      },
      {
        "name": "Button",
        "attributes": [
          "label: String",
          "actionCommand: String",
          "type: ButtonType"
        ],
        "methods": [
          "onClick()"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Display",
        "type": "composition",
        "label": ""
      },
      {
        "from": "CalculatorUI",
        "to": "Button",
        "type": "composition",
        "label": "contains"
      },
      {
        "from": "CalculatorUI",
        "to": "CalculatorSystem",
        "type": "association",
        "label": "interacts with"
      },
      {
        "from": "CalculatorSystem",
        "to": "Display",
        "type": "association",
        "label": "updates"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "boundary"
        },
        {
          "name": "CalculatorSystem",
          "type": "control"
        },
        {
          "name": "Display",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "clickButton(\"5\")"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "CalculatorSystem",
          "message": "processDigit(\"5\")"
        },
        {
          "order": 3,
          "from": "CalculatorSystem",
          "to": "Display",
          "message": "updateText(\"5\")"
        },
        {
          "order": 4,
          "from": "User",
          "to": "CalculatorUI",
          "message": "clickButton(\"+\")"
        },
        {
          "order": 5,
          "from": "CalculatorUI",
          "to": "CalculatorSystem",
          "message": "processOperator(\"+\")"
        },
        {
          "order": 6,
          "from": "CalculatorSystem",
          "to": "Display",
          "message": "updateText(\"5+\")"
        },
        {
          "order": 7,
          "from": "User",
          "to": "CalculatorUI",
          "message": "clickButton(\"3\")"
        },
        {
          "order": 8,
          "from": "CalculatorUI",
          "to": "CalculatorSystem",
          "message": "processDigit(\"3\")"
        },
        {
          "order": 9,
          "from": "CalculatorSystem",
          "to": "Display",
          "message": "updateText(\"5+3\")"
        },
        {
          "order": 10,
          "from": "User",
          "to": "CalculatorUI",
          "message": "clickButton(\"=\")"
        },
        {
          "order": 11,
          "from": "CalculatorUI",
          "to": "CalculatorSystem",
          "message": "processEquals()"
        },
        {
          "order": 12,
          "from": "CalculatorSystem",
          "to": "CalculatorSystem",
          "message": "performCalculation(currentExpression)"
        },
        {
          "order": 13,
          "from": "CalculatorSystem",
          "to": "Display",
          "message": "updateText(\"8\")"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "User",
          "alias": "A1"
        }
      ],
      "system_boundary": {
        "name": "Simple Calculator",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC1"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC2"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC3"
          },
          {
            "name": "Perform Division",
            "alias": "UC4"
          },
          {
            "name": "Enter Number",
            "alias": "UC5"
          },
          {
            "name": "Enter Decimal Point",
            "alias": "UC6"
          },
          {
            "name": "Select Operator",
            "alias": "UC7"
          },
          {
            "name": "Initiate Calculation",
            "alias": "UC8"
          },
          {
            "name": "Clear Calculation",
            "alias": "UC9"
          },
          {
            "name": "Display Output",
            "alias": "UC10"
          },
          {
            "name": "Handle Division by Zero Error",
            "alias": "UC11"
          },
          {
            "name": "Handle Non-Numeric Input",
            "alias": "UC12"
          },
          {
            "name": "Handle Result Overflow Error",
            "alias": "UC13"
          },
          {
            "name": "Handle Malformed Expression",
            "alias": "UC14"
          }
        ]
      },
      "associations": [
        {
          "from": "A1",
          "to": "UC1"
        },
        {
          "from": "A1",
          "to": "UC2"
        },
        {
          "from": "A1",
          "to": "UC3"
        },
        {
          "from": "A1",
          "to": "UC4"
        },
        {
          "from": "A1",
          "to": "UC5"
        },
        {
          "from": "A1",
          "to": "UC6"
        },
        {
          "from": "A1",
          "to": "UC7"
        },
        {
          "from": "A1",
          "to": "UC8"
        },
        {
          "from": "A1",
          "to": "UC9"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-612aa7b9/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-612aa7b9/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
