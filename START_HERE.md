# Lecture 6 software testing lab for Windows

You will add tests to the Lecture 5 loan policy, then find a defect in the small service that calls it. All data and the college scenario are fictional. Work in pairs on one laptop. Switch operator and observer roles for the repair.

## The requirement

New equipment loans get five elapsed calendar days. Existing loans keep their saved due date. Inputs to the service use date text such as `2026-11-09`. The service converts it to Python date values, calls the policy and returns a record containing date text. A record is a dictionary here, not a database row. There is no web application, database or live deployment in this kit.

## Before class or while the lecturer explains setup

1. Save the ZIP in Downloads. Right-click it, choose **Extract All**, and open the extracted folder. Work in the folder that directly contains `loan_policy.py` and `loan_service.py`.
2. In Windows 11 File Explorer use **View > Show > File name extensions**. In Windows 10 use **View > File name extensions**. This helps you spot a file accidentally named `.py.txt`. Files beginning with a dot may require **Hidden items** too.
3. Choose the GitHub browser route below if Python is unavailable on your laptop. Choose the PowerShell route if a Python 3 interpreter is already installed. No third-party Python packages are needed. Use one route for the whole exercise and label your evidence accordingly.

## Route A GitHub in Edge or Chrome

Start in a **new repository** named `csc323-lecture6-testing` under your own account. Sign in at github.com, go to https://github.com/new, choose your account as owner, select the visibility your lecturer recommends, turn on **Add README**, then click **Create repository**. Stay on its default branch, usually `main`.

1. Under **Code > Add file > Upload files**, upload `loan_policy.py` and `loan_service.py` from the extracted kit directly beside `README.md`. Commit with **Add Lecture 6 source**. Upload the actual files, not the ZIP or its outer folder.
2. Create each starter test with **Add file > Create new file**. For each filename below, open the matching extracted file in Notepad, press Ctrl+A then Ctrl+C, paste into the GitHub editor and commit. Start from the repository root each time:
   - `tests/test_unit.py`
   - `tests/test_integration.py`
   - `tests/test_acceptance.py`
3. Add the workflow last. Open the kit's `.github/workflows/test.yml` in Notepad and copy its entire contents. At the repository root choose **Add file > Create new file**, enter `.github/workflows/test.yml`, paste the YAML preserving indentation and commit with **Add testing workflow**. This creates the baseline run. Only one workflow is needed in this new repository.
4. Open **Actions > Lecture 6 loan tests**, select the run for your latest commit, then open **test > Run all tests**. A correct baseline shows **Ran 6 tests** and **OK**. Record the run number, commit ID or run link. This workflow runs tests only; there is no downloadable build artifact.
5. For every later edit use **Code**, open the named file and click the pencil icon. Make the edit, choose **Commit changes**, enter a meaningful message, commit to the same default branch, then find that commit's new run in Actions. Committing through GitHub updates the remote repository directly; no separate local push is needed.

If a run does not start within two minutes in class, ask the lecturer and use Route B or the captured examples. Check the workflow's exact path and confirm Actions is available in the new repository. Do not spend the exercise installing tools.

## Route B Windows PowerShell

1. In File Explorer open the extracted folder containing `loan_policy.py`. Click the address bar, type `powershell` and press Enter. Run `Get-Location` and `Test-Path .\loan_service.py`. The second command should print `True`.
2. Run `py -3 --version`. If it is unavailable, try `python --version`. Use Python 3.8 or later; the GitHub workflow selects Python 3.12. If neither works, use Route A or ask your lecturer for a prepared laptop.
3. Run `py -3 -m unittest discover -s tests -v`. If your working command is `python`, substitute `python` for `py -3`. Expect **Ran 6 tests** and **OK**.
4. Use Notepad to edit the files in the steps below. Press Ctrl+S after each edit and rerun the same test command. Saving locally does not change the files on GitHub. Record your evidence with local labels rather than a hosted run ID.

## Core exercise 30 minutes after setup

### 1 Baseline 5 minutes

Find the two unit tests, two integration tests and two acceptance-oriented business examples in the output. The smaller service shares a boundary for integration and business examples; the different labels describe their focus. The examples do not represent formal approval by college staff. Record **6 tests pass**.

### 2 Add two boundary tests 10 minutes

1. Read `tasks/boundary_template.txt` with Notepad. Calculate the correct due dates: a new loan on **30 November 2026**, and another on **29 December 2026**.
2. Create `tests/test_boundaries.py`. On GitHub use **Add file > Create new file**. Locally, open Notepad, paste the template and use **Save As > Save as type: All files** to save `test_boundaries.py` inside the `tests` folder. Check that Windows did not add `.txt`.
3. Paste the complete template and replace **both** `DAY` placeholders with the day number required by that case. Keep the dates of the inputs unchanged. Your expected result should come from the rule, not from copying whatever the function returns.
4. Commit online with **Add month and year boundary tests**, or save locally. Rerun the tests. A completed, correct pair of new tests gives **Ran 8 tests** and **OK**. If you get zero new tests, check the path, `.py` extension and `test_` method names.

### 3 Break the connection 5 minutes

1. Predict whether the direct unit tests will catch a service bug.
2. In `loan_service.py`, change **only** `due = due_date(start, saved_due)` to `due = due_date(start)`. This drops the saved date before the policy sees it. Keep the policy and tests unchanged.
3. Commit with **Introduce saved date mapping bug**, or save locally, and run the tests again. Expect **8 tests run with 2 failures**. The direct unit and boundary tests still pass. The integration check and business example concerning saved dates fail. Read actual versus expected results in the log and record the failing names.

### 4 Repair and explain 10 minutes

1. Switch pair roles. Restore `due = due_date(start, saved_due)` in the service.
2. Commit with **Restore saved date mapping**, or save locally, and run the complete suite. Expect **8 passing tests**.
3. On GitHub use the new repair commit's run. Rerunning the old failed run checks its old commit again.
4. Explain why the policy-only tests did not catch the bug, then draft a short defect report using the headings below. If you finish early, add a local or hosted test for a leap-year boundary: 27 February 2028 should give 3 March 2028.

## Evidence to keep

| Run | Run or commit ID or local label | Test count and outcome | What did it show? |
| --- | --- | --- | --- |
| Baseline | | | |
| Added boundary tests | | | |
| Broken service | | | |
| Repaired service | | | |

For your defect report record: **title**, **version or run**, **inputs and steps**, **expected result**, **actual result**, and **evidence**. Use the saved due date example. You do not need to create a real issue or send a report anywhere unless your lecturer asks.

## Common problems

- **NameError mentioning DAY:** one of the template placeholders is still present. Replace it with the correct integer.
- **SyntaxError or IndentationError:** compare the edited lines and spaces with the template. A test-file error is a setup problem, not proof the loan rule is wrong.
- **Only six tests after adding the file:** check `tests/test_boundaries.py`, the `.py` extension and `test_` names. Zero discovered tests is not a successful check of those requirements.
- **No hosted run:** check `.github/workflows/test.yml`, whether your commit reached the branch and whether Actions is available.
- **Policy-only tests are green on the broken service:** expected. Open the integration and acceptance-oriented results in the same run.
- **No artifact:** expected. This lecture's workflow has no build or upload steps.
- **No route can run:** open `RUN_EXAMPLES.txt`, predict the outcomes before reading, and label the evidence **example runs**.
