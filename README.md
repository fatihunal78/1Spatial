# 1spatial takehome uitests

BDD test automation using behave and Selenium.
Task 1 tests Dynamically Loaded Page Elements.
Task 2 tests Large & Deep DOM where there are nested table elements.
Task 3 tests Challenging DOM where tests traverse around table elements and buttons.

## Setup

```bash
pip install -r requirements.txt
```
Run the command above to install the required packages.
Chrome browser required (WebDriver auto-managed).

## Run Tests

To run all tests:
```bash
behave
```

Run specific feature:
```bash
behave features/task_1.feature
```

## Structure

```
features/
├── environment.py
├── task_1.feature
├── task_2.feature
├── task_3.feature
└── steps/
    ├── task_one_steps.py
    ├── task_two_steps.py
    └── task_three_steps.py
```

## Considerations

* I preferred using behave instead of pytest. Behave enabled me to use less number of files and settings.
* In all tasks I put some hard coded time.sleep() waits to make all steps visible during testing.
* I also disabled logging as much as possible in environment.py to make the behave output more readable.
* In Task 2 I was able to count all the nested siblings by means of refining classes in terms of their naming structure.
* In Task 3 I was able to check the value in Amet column by using Scenario Outline style instead of Scenario.
