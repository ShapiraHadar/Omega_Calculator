class CalculatorError(Exception):
    def __init__(self, message="Calculator error"):
        super().__init__(message)

class EmptyExpressionException(CalculatorError):
    def __init__(self):
        super().__init__("Expression is empty")

class IllegalCharacterException(CalculatorError):
    def __init__(self, ch):
        msg = "Illegal character: " + str(ch)
        super().__init__(msg)

class WrongNumberFormatException(CalculatorError):
    def __init__(self, text):
        msg = "Wrong number format: " + str(text)
        super().__init__(msg)

class InvalidSyntaxException(CalculatorError):
    def __init__(self, message="Invalid syntax"):
        super().__init__(message)

class MismatchedParenthesesException(CalculatorError):
    def __init__(self):
        super().__init__("Mismatched parentheses")


class DivisionByZeroException(CalculatorError):
    def __init__(self):
        super().__init__("Division by zero")


class InvalidOperationException(CalculatorError):
    def __init__(self, message="Invalid operation"):
        super().__init__(message)
