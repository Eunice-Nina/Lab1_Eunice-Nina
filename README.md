Lab 1: Grade Evaluator & Archiver

Overview
A Python application that calculates a student's final academic standing from a CSV file of course grades, paired with a Bash shell script that automates archiving and logging of grade data.


Files Description

grade-evaluator.py: Calculates GPA, pass/fail status, and resubmission eligibility.

organizer.sh: Archives grades.csv with a timestamp and resets it for the next cycle.


Running the Python Application

python3 grade-evaluator.py

I built this script to read grades.csv and process a student's grades. It validates that every score is between 0 and 100 and that the weights add up correctly (60 for Formative, 40 for Summative). It then calculates the weighted GPA using GPA = (Total Grade / 100) * 5.0 and prints whether the student PASSED or FAILED — passing requires at least 50% in both categories. If the student failed any Formative assignments, it flags the one(s) with the highest weight as eligible for resubmission.


Running the Shell Script (organizer.sh)

./organizer.sh

I wrote this script to automate the archiving of grade data after each run. It checks for an archive/ folder and creates one if it doesn't exist, then renames grades.csv with a timestamp (e.g. grades_20251105-170000.csv) and moves it there. It immediately creates a fresh empty grades.csv so the workspace is ready for the next batch, and logs every archiving action to organizer.log.


Learning Objectives

Apply file handling techniques to read, parse, and process structured data from CSV files.

Use conditional logic to validate input, ensure data integrity, and determine pass/fail status.

Automate system tasks using shell scripts to organise files and generate persistent logs.  
