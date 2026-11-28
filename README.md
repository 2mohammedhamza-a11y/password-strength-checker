Password Strength Checker

Overview
A Python-based cybersecurity tool that evaluates password
strength using five security criteria.

Features
- Checks password length (minimum 12 characters)
- Detects uppercase and lowercase letters
- Detects numbers and special characters
- Classifies passwords as Weak, Medium or Strong
- Provides a password strength score out of 5
- Hides password input using the getpass module

Technologies Used
- Python 3
- Getpass Module
- Conditional Statements
- String Manipulation

How to Run

```bash
python main.py
```

Expected Results

| Password | Strength | Score |
|---|---|---|
| hello | Weak | 1/5 |
| Hello123 | Medium | 3/5 |
| CyberTest@123 | Strong | 5/5 |

Project Objective
Demonstrate fundamental Python programming and cybersecurity
concepts related to password security and authentication.

Limitations
The program uses basic scoring rules and does not guarantee
actual password security.

Future Improvements
- Common password detection
- Secure password generator
- Password improvement recommendations
- Graphical user interface

## License
MIT License
