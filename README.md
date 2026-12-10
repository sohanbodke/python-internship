# python-internship
internship tasks
# Python CLI Calculator

A simple command-line calculator built with Python. It supports the four basic arithmetic operations and allows users to perform multiple calculations until they choose to exit.

## Features

- Addition (`+`)
- Subtraction (`-`)
- Multiplication (`*`)
- Division (`/`)
- Repeated calculations in one session
- Input validation for non-numeric values
- Error handling for division by zero
- Exit option (`q`)

## Requirements

- Python 3.x
- A terminal or command prompt

No external Python packages are required.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/sohanbodke/python-cli-calculator.git
```

### 2. Open the project folder

```bash
cd python-cli-calculator
```

### 3. Run the calculator

```bash
python3 calculator.py
```

## Example

```text
===================================
        PYTHON CLI CALCULATOR
===================================

Available operations: +  -  *  /
Enter 'q' to quit.

Choose an operation: +
Enter the first number: 25
Enter the second number: 15
Result: 25 + 15 = 40

Choose an operation: /
Enter the first number: 50
Enter the second number: 5
Result: 50 / 5 = 10

Choose an operation: q
Thank you for using the calculator. Goodbye!
```

## Project Structure

```text
python-cli-calculator/
├── calculator.py
└── README.md
```

## Concepts Used

- Python functions
- `while` loops
- Conditional statements
- User input with `input()`
- Dictionaries
- Exception handling with `try-except`

## Future Improvements

- Add exponentiation and modulo operations
- Add calculation history
- Add a graphical user interface

## Author

**Sohan Bodke**

GitHub: [@sohanbodke](https://github.com/sohanbodke)

## License

This project is available under the MIT License. If you choose to use that license, include a `LICENSE` file in the repository.

