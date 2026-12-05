# SpendSmart: Student Budget & Expense Tracker
## Project Roadmap

**Developer:** Adriana Reyes  
**Course:** IS 3020 – Application Development  
**Project Type:** Individual Python Project

### 1. Project Overview
SpendSmart is a Python-based budget and expense tracker designed to help college students manage their finances. The program will allow users to enter their monthly income, record expenses by category, monitor their remaining budget, and track progress toward a savings goal.

### 2. Sprint 1: Research and Evaluation
During Sprint 1, I created my SpendSmart GitHub repository, updated the README.md file, and reviewed an existing Python expense tracker to understand how similar programs work.

**Python Project Reviewed:**  
https://github.com/Pratyushsharma28/Student-Expense-Tracker

The existing program uses Python fundamentals such as variables, lists, loops, conditional statements, and user input to track expenses and calculate a remaining monthly budget.

### 3. Python Program Testing
I downloaded the existing project from GitHub, opened it in Visual Studio Code, and ran the `EXPENSE1.PY` file using Python 3.

I completed the following tests:

- Entered a monthly budget of 1,000.
- Added an expense of 150 under the Food category.
- Used the Budget Summary feature to verify that the remaining balance was correctly calculated as 850.
- Used the View Expenses feature to check the recorded expense.
- Exited the program using the main menu.

The program ran successfully, and the tested features worked as expected.

### 4. Evaluation of the Existing Program
The existing Python project provides a useful starting point because it demonstrates how to build a menu-driven expense tracker.

**Strengths:**
- Simple and easy-to-understand menu
- Allows users to add and view expenses
- Calculates total expenses and remaining budget
- Warns users when their budget is exceeded

**Limitations:**
- Does not separately track monthly income
- Does not include a savings goal feature
- Does not save expenses for future sessions
- Uses rupees instead of U.S. dollars
- Does not provide a category-based spending summary

### 5. Planned SpendSmart Features
- Enter and track monthly income
- Record expenses by category
- Calculate total spending and remaining budget
- Display spending summaries by category
- Set and monitor a savings goal
- Save financial records to a file for future use

### 6. Future Sprint Goals
- **Sprint 2:** Develop the basic SpendSmart menu, income tracking, and expense entry features.
- **Sprint 3:** Add budget calculations, category summaries, and savings goal tracking.
- **Sprint 4:** Implement file saving and loading, test the program, fix errors, and finalize the project.

### 7. Current Progress
- [x] Submit initial project proposal
- [x] Register SpendSmart in the class project spreadsheet
- [x] Join the KSU-IS GitHub organization
- [x] Create the SpendSmart GitHub repository
- [x] Update and commit README.md
- [x] Review an existing Python expense tracker
- [x] Run and test the existing Python code
- [ ] Develop the SpendSmart application
- [ ] Complete testing and final project documentation

### 8. Next Steps
My next step is to begin writing the SpendSmart Python program using the concepts I reviewed during Sprint 1. I will focus first on building a functional menu and implementing the basic income and expense tracking features before adding more advanced functionality.

### 9. Sprint 2: Development and Progress Tracking
- [x] Create the SpendSmart Python application and interactive main menu
- [x] Implement monthly income tracking
- [x] Create expense categories and category selection
- [x] Implement expense entry and recording
- [x] Display recorded expenses
- [x] Implement the ability to delete incorrectly entered expenses in a future sprint. This need was identified during manual testing when an unintended expense was recorded. (Completed during Sprint 3.)
- [x] Perform manual testing of implemented features
- [x] Verify that all Sprint 2 commits are pushed to GitHub

During Sprint 2, I will develop SpendSmart incrementally, test each new feature, and use GitHub Desktop to commit and push meaningful code changes. I will update this checklist as tasks are completed and add new tasks as needed.

**Development and Testing Log:**

- Created spendsmart.py with an interactive main menu, menu navigation, and an exit option.
- Tested all four menu options and an invalid selection. All tests passed, and the program exited successfully.
- Implemented monthly income tracking with dollar formatting and validation for negative amounts and non-numeric inputs.
- Tested invalid inputs, negative income, valid income, and updating monthly income. All planned tests passed successfully.
- Created six expense categories, including Food, Transportation, Entertainment, Shopping, School Supplies, and Other.
- Implemented a numbered category selection menu and tested all six categories and invalid selections. All planned tests passed successfully.
- Implemented expense entry using dictionaries and a list to store expense categories, descriptions, and dollar amounts.
- Tested multiple expense entries, decimal amounts, negative amounts, zero, and non-numeric inputs. All planned tests passed successfully.
- Implemented an expense history feature that displays numbered expenses with their categories, descriptions, and dollar amounts.
- Tested empty expense history, multiple expense entries, and dollar formatting. Verified that updating monthly income does not remove previously recorded expenses.
- Performed regression testing to ensure previously implemented features continue to work.

**Emerging Tasks:**
- [ ] Implement the ability to delete incorrectly entered expenses in a future sprint. This need was identified during manual testing when an unintended expense was recorded.
- Improved input validation by preventing empty expense descriptions, rejecting non-finite financial amounts, and removing unnecessary spaces from user inputs.
- Performed final manual and regression testing to verify that income tracking, expense entry, category selection, and expense history continue to work correctly.
- Confirmed that expenses are retained during an active session but reset when the application is restarted. Permanent file storage will be implemented during Sprint 4.

### 10. Sprint 2 Development Summary

During Sprint 2, I developed the basic functionality of SpendSmart, including an interactive main menu, monthly income tracking, expense categories, expense entry, expense history, and input validation.

I developed and tested each feature incrementally using Visual Studio Code and GitHub Desktop. I also identified the need for an expense deletion feature during manual testing and added it to my emerging tasks.

During Sprint 3, I plan to implement budget calculations, category-based spending summaries, and savings goal tracking.

### 11. Sprint 3: Development and Progress Tracking

**Sprint 3 Objectives:**

During Sprint 3, I will expand SpendSmart's functionality by implementing budget calculations, category-based spending summaries, savings goal tracking, and expense management features. I will continue developing and testing each feature incrementally using Visual Studio Code and GitHub Desktop.

**Planned Tasks:**

- [x] Implement total expense and remaining budget calculations.
- [x] Add budget warnings and financial status messages.
- [x] Implement category-based spending summaries.
- [x] Implement savings goal tracking.
- [x] Add the ability to delete incorrectly entered expenses.
- [x] Refine application functionality and input validation.
- [x] Perform manual and regression testing.
- [x] Create a PowerPoint splash screen introducing SpendSmart.
- [x] Upload the PowerPoint to GitHub and submit it in D2L.

**Completed Tasks:**
- Implemented a budget summary feature that calculates total recorded expenses and the remaining monthly budget.
- Updated the main menu to include a View Budget Summary option.
- Applied financial formatting to display income, expenses, and remaining budget with two decimal places.
- Implemented spending percentage calculations to show how much of the user's monthly income has been spent.
- Added financial status messages to notify users when they are within budget, approaching the budget limit, reaching the budget limit, or exceeding their budget.
- Added a positive income check to prevent division-by-zero errors.
- Implemented a category-based spending summary using dictionaries and loops to organize and calculate expenses.
- Added percentage calculations to display the proportion of total spending within each expense category.
- Updated the main menu to include a View Category Summary option.
- Implemented a monthly savings goal feature that allows users to set and update their savings goals.
- Developed a savings progress function that calculates available savings, potential progress, additional funds, and savings shortfalls.
- Added input validation to prevent invalid, negative, zero, and non-finite savings goal amounts.
- Updated the main menu to include Set Savings Goal and View Savings Progress options.
- Implemented expense deletion functionality to allow users to remove incorrectly recorded expenses.
- Added expense number validation and a confirmation prompt to prevent accidental deletions.
- Updated the main menu to include a Delete Expense option.
- Resolved the emerging task identified during Sprint 2 regarding incorrectly entered expenses.
- Implemented input cancellation functionality for monthly income, expense entry, and savings goal entry.
- Added cancellation options at multiple stages of expense entry to improve application usability.
- Updated the main function to preserve existing financial information when users cancel an input.
- Resolved the emerging task identified during Sprint 3 manual testing.
- Completed all planned Sprint 3 coding objectives.
- Created a professional, single-slide PowerPoint splash screen introducing SpendSmart to technical and nontechnical stakeholders.
- Included the project title, tagline, developer name, key features, and two actual application screenshots.
- Verified that all six Sprint 3 code commits appear in the GitHub repository.
- Successfully uploaded the PowerPoint splash screen to the GitHub repository and submitted it in D2L.
- Removed the temporary PowerPoint file and updated .gitignore to prevent future temporary Microsoft Office files from being tracked.
- Completed all Sprint 3 development, testing, documentation, and presentation requirements.

**Testing and Validation:**
- Successfully tested the budget summary with no recorded income or expenses, a single expense, and multiple expenses.
- Verified that total expenses and remaining budget calculations update correctly when monthly income changes.
- Performed regression testing to confirm that previously recorded expenses remain accessible and existing functionality continues to work.
- Successfully tested budget status messages at 20%, 80%, 100%, and 105% of monthly income spent.
- Verified that the application handles zero monthly income without calculation errors.
- Performed regression testing to confirm that updating monthly income recalculates the spending percentage and remaining budget without removing previously recorded expenses.
- Successfully tested category summaries with no expenses, a single expense, multiple expenses within the same category, and expenses across different categories.
- Verified that category totals and spending percentages are calculated correctly.
- Resolved an indentation error and successfully reran the application.
- Performed regression testing to confirm that expense history, budget calculations, and financial status messages continue to work correctly.
- Successfully tested savings goal functionality with invalid inputs, missing income, and missing savings goals.
- Verified savings progress calculations when the savings goal was exceeded, exactly met, and not met.
- Confirmed that available savings cannot become negative when expenses exceed monthly income.
- Performed regression testing to ensure that updating income and savings goals does not remove recorded expenses or affect existing budget and category summaries.
- Successfully tested expense deletion with empty expense lists, invalid expense numbers, invalid confirmation responses, and cancelled deletions.
- Verified that selected expenses are successfully removed and remaining expenses are correctly renumbered.
- Performed regression testing to confirm that budget calculations, category summaries, and savings progress automatically update after expenses are deleted.
- Verified that the application continues to function correctly after all recorded expenses are removed.
- Successfully tested cancellation functionality for monthly income, expense categories, expense descriptions, expense amounts, and savings goals.
- Verified that cancelled inputs do not modify existing income, expenses, or savings goals.
- Performed regression testing to confirm that budget summaries, category summaries, savings progress, and expense deletion continue to work correctly.
- Verified that invalid inputs are handled correctly and that the application exits successfully.
- Successfully completed all ten final manual and regression tests.

**Emerging Tasks:**
- [x] Implement an input cancellation feature that allows users to return to the main menu when they accidentally select an incorrect option. This need was identified during manual testing of the expense deletion feature. (Completed during Sprint 3.)

**Sprint 3 Development Summary:**

During Sprint 3, SpendSmart was expanded from a basic income and expense tracker into a more comprehensive student budgeting application. New features include budget calculations, spending warnings, category-based spending summaries, savings goal tracking, expense deletion, and input cancellation.

All six planned code changes were implemented and manually tested. Regression testing was performed throughout development to ensure that existing functionality remained operational.

The application currently stores financial information during the active session. Permanent data storage remains a planned objective for Sprint 4.

**Sprint 3 Completion Status:**

All Sprint 3 objectives have been successfully completed. Six significant code changes were implemented, tested, documented, and pushed to GitHub. The PowerPoint splash screen was created and submitted to both GitHub and D2L.

During Sprint 4, development will focus on permanent data storage and further application refinements.