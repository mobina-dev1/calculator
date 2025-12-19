Calculator
This project is a simple yet powerful calculator built with Python and CustomTkinter.
It supports basic arithmetic operations such as addition, subtraction, multiplication, and division, as well as more advanced operations like power, square root, sine, and cosine.
The calculator features a clean and user-friendly interface with button-only input to prevent invalid typing.

Features
Basic operations: + − × ÷
Advanced operations: Power (xʸ), Square root (√), Trigonometric functions (sin, cos), Percentage (%)
Smart parentheses handling
Backspace (Del) button with multi-character support
Read-only input field (input only via buttons)
Error handling with visual feedback
Character input limit for better UX
Simple UI design

Technologies Used
Python
CustomTkinter
math module
winsound

How to Run
Make sure Python 3 is installed on your system
Install CustomTkinter(pip install customtkinter)
Then run the program
Note: winsound works on Windows only.

Usage Notes:
Input is button-based only (the entry field is read-only).
After an Error appears, you must press C (Clear) before continuing.
Make sure all parentheses are properly closed before pressing =.
Trigonometric functions use radians, not degrees.
Some operations (like power, sqrt, sin, cos) insert multiple characters at once.

Feel free to improve it or use this project.