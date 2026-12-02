# Python-api-task-analyzer

JSONPlaceholder Task Analyzer

A Python console application that fetches task data from the JSONPlaceholder REST API, analyzes task completion statistics, and allows users to explore tasks through an interactive menu.
The project focuses on working with REST APIs, JSON data, error handling, and basic data analysis using Python.

Features
API Integration – Fetches task data using the requests library.
Error Handling – Handles connection errors, timeouts, HTTP errors, and other request exceptions.
Task Statistics – Calculates:
Total number of tasks
Completed tasks
Uncompleted tasks
Task completion rate

Interactive Console Menu – Allows users to:
View all completed tasks
View all uncompleted tasks
Search tasks by user ID
Exit the application

Input Validation – Checks user input and handles invalid entries.
JSON Export – Saves the generated statistics into a report.json file.

Technologies Used
Python 3
Requests
JSON
REST API
Exception Handling

Example Output

{
    'Total tasks': 200,
    'Total completed tasks': 90,
    'Total uncompleted tasks': 110,
    'Completion rate': 45.0
}

The application then displays an interactive menu where users can explore the retrieved tasks.
