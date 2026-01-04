from custom_exceptions import CalculatorError
from tokenizer import Tokenizer
from _parser import Parser


def evaluate(expression: str):
    """
    takes in a mathematical expression and returns its result or a calculatorException
    evaluate using the tokenizer & parser modules.
    """
    tokens = Tokenizer(expression).tokenize()
    value = Parser(tokens).parse()
    if int(value) == value:
        return int(value) # for aesthetics, remove .0 in whole answers
    return value


def calculate(expression: str):
    """
    evaluates the given expression and returns the result or a detailed error string
    """
    try:
        return evaluate(expression)
    except CalculatorError as e:
        return "error: " + str(e)
    except OverflowError as e:
        return "error: Operation too big"
    except Exception: # should never happen, just in case
        return "error: Unexpected error"