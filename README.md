# Answering Machine Conditional Unit Challenge

A Python 3 If Structure challenge with unit tests. 
**Your job**: program Python to automatically answer calls or not based on [the rules below](#rules).

## Instructions:
1. Clone your project.
2. Open the VS Code Workspace `answering-machine.code-workspace`.
3. Make sure you install the Python extension.
4. Start a new terminal.
5. In the terminal, run the following commands:
    * `poetry shell`
    * `poetry update`
6. Click `View` > `Command Palette`
7. In Command Palette, type: `Python: Select Interpreter`
8. Select the option that says `poetry` on the far right (it's in blue).
9. In the terminal run pytest by entering: `pytest`
    * if it has 15 `FAILED` messages and a `15 failed in...` then your environment is set up correctly.
    * if not, review the previous steps (something was wrong)
        - *Did you install [poetry for python](https://python-poetry.org/)?*
        - *You might have to try command palette and select Python interpreter again.*
10. Open the file `answering_machine/answer_call.py`. This is the file you need to edit.
11. Edit the `answer_call()` function to pass the tests.
    * For exact details, please read the [rules below](#rules) carefully.
    * Be sure to add the necessary parameters.
    * Write some conditional structures to check the inputs.
    * Be sure to return a boolean value if the inputs were good.
    * Be sure to return the exact error message you see in the rules below if either the hour or minute input is invalid.
12. Try testing out the code in the `if __name__ == __main__:` section.
    * One example is ready for you.
13. As you work on the function, be sure to run the tests every now and then with the `pytest` command.
14. Be sure to commit and push your work as you go using commands similar to below:
    * `git add *`
    * `git commit -m "brief description of what you did"`
    * `git push origin main`
    * ***NOTE**: if you are in my class, this will run tests on GitHub classroom.*
15. Keep adjusting the code and running the pytest command until you pass all tests.
16. Once you pass all tests, do one last commit and push.
17. *WARNING: DO NOT EDIT ANY FILE EXCEPT `answer_call.py` OR YOU'LL LOSE CREDIT.*

## Rules:
* if you don't know the caller and it's a different area code, don't answer
* if you don't know the caller and it's the same area code, answer
* if it's a relative or friend, answer
* if it's a telemarketer, don't answer
* if it's after 10pm or before 7am, don't answer (no matter who it is)

### Inputs:
* **answer_call()** receives four inputs (a string, a boolean, an int, and an int): `caller_code`, `same_area_code`, `hour`, and `minute`
  * **`caller_codes`**: are as follows:
    * `"U"` = unknown
    * `"F"` = friend
    * `"R"` = relative
    * `"T"` = telemarketer
  * **`same_area_code`** is a Boolean
    * `True` = same area code as yours
    * `False` = different area code as yours
  * **`hour`** is an integer and stands for current hour and is in the 24-hour (military time) format
    * `0` = represents 12am (midnight)
    * `9` = represents 9am
    * `12` = represents 12 noon (pm)
    * `14` = represents 2pm
    * `22` = represents 10pm
  * **`minute`** is an integer and stands for current minute
    * the minute must be between 0 and 59
    * no negative numbers are allowed
    * 59 is the maximum number it can be
    
### Outputs:

* **`answer_call()`** returns 1 output (a boolean or a string): 
    * `True` = answer the call
    * `False` = don't answer the call
    * `Error: hours must be between 0 and 24.` if the hour is a negative number or is more than 24
    * `Error: minute must be between 0 and 59.` if the minute is negative or greater than 59
    
**Examples:** 
inputs => output/s
--------------------------------
* `"U"`, `True`, `9`, `0` => `True`
* `"U"`, `False`, `14`, `0` => `False`
* `"U"`, `True`, `23`, `50` => `False`
* `"T"`, `True`, `10`, `40` => `False`
* `"T"`, `False`, `23`, `10` => `False`
* `"F"`, `False`, `10`, `0` => `True`
* `"F"`, `False`, `23`, `0` => `False`
* `"R"`, `True`, `9`, `0` => `True`
* `"R"`, `False`, `4`, `45` => `False`
* `"U"`, `True`, `-1`, `50` => `Error: hours must be between 0 and 24.`
* `"T"`, `True`, `10`, `70` => `Error: minute must be between 0 and 59.`