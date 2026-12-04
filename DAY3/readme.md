# Day 3 - Python Advanced Programming Tasks

## Overview

Day 3 focuses on advanced Python programming concepts through
a class-based chatbot and a student marks analysis application.

## Applications Developed

### 1. GREETZY AI - Class-Based Chatbot

Developed an interactive chatbot using Object-Oriented Programming.

Features:
- Uses a Chatbot class.
- Stores chatbot details using a constructor.
- Uses methods to manage conversations.
- Provides keyword-based responses.
- Implements inheritance using FriendlyChatBot.
- Overrides the get_reply() method.
- Stores conversation history using a list of dictionaries.
- Saves and loads conversation history using JSON.
- Handles missing and invalid JSON files.
- Uses __str__() to display chatbot information.

### 2. Student Marks Analyzer

Developed a program to read and analyze student information
from a CSV file.

Features:
- Reads student records using csv.DictReader().
- Extracts student names and marks.
- Calculates average marks.
- Identifies highest and lowest marks.
- Handles missing files and invalid data.
- Displays a student performance summary.

## Python Concepts Covered

- Classes and Objects
- __init__() and self
- Instance methods
- __str__()
- Inheritance and super()
- Method overriding
- Exception handling
- try, except and finally
- File handling using open() and with
- JSON using json.load() and json.dump()
- CSV using the csv module
- Module importing
- Creating custom Python modules
- if __name__ == "__main__"
- pip packages
- requirements.txt
- Environment variables
- python-dotenv
- Basic type hints

## Technologies Used

- Python
- Visual Studio Code
- Git and GitHub
- python-dotenv

## Project Structure

DAY3/
    chatbot.py
    main.py
    student_analysis.py
    students.csv
    chat_history.json
    .env
    requirements.txt
    readme.md

## Learning Outcomes

- Gained practical experience with Object-Oriented Programming.
- Learned inheritance and method overriding.
- Practiced JSON and CSV file handling.
- Improved exception handling skills.
- Learned to organize applications using multiple modules.
- Understood environment variable management.
- Practiced Python type hints.

## Conclusion

Successfully developed a class-based chatbot with persistent
conversation history and a student marks analyzer.

Status: Completed