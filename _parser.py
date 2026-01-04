from custom_exceptions import InvalidSyntaxException, MismatchedParenthesesException, EmptyExpressionException
from operations import (
    op_add,
    op_sub,
    op_mul,
    op_div,
    op_pow,
    op_mod,
    op_max,
    op_min,
    op_avg,
    op_factorial,
    op_digit_sum,
)

CTX_START = 0
CTX_AFTER_BINARY = 1

PRECEDENCE = {
    "+": 1,
    "-": 1,
    "*": 2,
    "/": 2,
    "%": 3,
    "U+": 3, #unary +
    "U-": 3, #unary -
    "^": 4,
    "$": 5,
    "&": 5,
    "@": 5,
    "~": 6,
    "!": 6,
    "#": 6,
}

INFIX = "+-*/^%$&@"
POSTFIX = "!#"

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.i = 0

    def parse(self):
        if len(self.tokens) == 0:
            raise EmptyExpressionException()
        val = self._parse_expression(0, CTX_START)
        if self._has():
            raise InvalidSyntaxException("Extra tokens")
        return val

    def _parse_expression(self, min_prec, ctx):
        """
        min_prec used as the current iteration precedence
        ctx used as context to current iteration.
        works by building a call tree recursively starting with lower precedence and collapsing it to get an answer
        """
        left = self._parse_prefix(ctx)
        while self._has():
            t = self._cur()
            if t.kind == "SYM" and t.text in POSTFIX:
                prec = PRECEDENCE[t.text]
                if prec < min_prec:
                    break
                self._eat()
                left = self._apply_postfix(t.text, left)
                continue

            if t.kind == "SYM" and t.text in INFIX:
                op = t.text
                prec = PRECEDENCE[op]
                if prec < min_prec:
                    break
                self._eat()
                right = self._parse_expression(prec + 1, CTX_AFTER_BINARY)
                left = self._apply_infix(op, left, right)
                continue

            break

        return left

    def _parse_prefix(self, ctx):
        if not self._has():
            raise InvalidSyntaxException("Unexpected end")

        t = self._cur()

        if t.kind == "NUM":
            self._eat()
            return float(t.text)

        if t.kind == "SYM" and t.text == "(": # always give precedence to parentheses
            self._eat()
            val = self._parse_expression(0, CTX_AFTER_BINARY)
            if not self._has() or self._cur().text != ")": # empty parentheses are invalid
                raise MismatchedParenthesesException()
            self._eat()
            return val

        if t.kind == "SYM" and t.text == "~": # then give precedence to tilde
            self._eat()
            num = self._parse_tilde_number()
            return -num

        if t.kind == "SYM" and (t.text == "+" or t.text == "-"):
            if ctx == CTX_AFTER_BINARY and self._can_parse_signed_literal(): # handle signs when already inside a binary operator parsing
                return self._parse_signs()

            sign = self._initial_sign() # handle normal unary +/- and continue
            if not self._has():
                raise InvalidSyntaxException("Unexpected end")
            if self._cur().text != "(" and self._cur().kind != "NUM" and self._cur().text != "-":
                raise InvalidSyntaxException("unary minus must come before a number, parentheses or another unary minus")
            rhs = self._parse_expression(PRECEDENCE["U-"], CTX_START)
            return sign * rhs

        raise InvalidSyntaxException("Bad token: " + str(t.text))

    def _parse_tilde_number(self):
        """
            used to parse tilde operations(more complex thus implemented here and not in operations.py module)
        """
        if not self._has():
            raise InvalidSyntaxException("~ must be before a number")
        sign = 1
        while self._has() and self._cur().kind == "SYM" and (self._cur().text == "+" or self._cur().text == "-"):
            if self._cur().text == "-":
                sign *= -1
            self._eat()
        if not self._has() or self._cur().kind != "NUM":
            raise InvalidSyntaxException("~ must be before a number")
        num = float(self._cur().text)
        self._eat()
        return sign * num

    def _initial_sign(self):
        """
        used to parse sign seqences before a number
        """
        sign = 1
        while self._has() and self._cur().kind == "SYM" and (self._cur().text == "+" or self._cur().text == "-"):
            if self._cur().text == "-":
                sign *= -1
            self._eat()
        return sign

    def _can_parse_signed_literal(self):
        """
        returns whether or nott there is a number at the end of the +-+-... sequence
        """
        j = self.i
        if j >= len(self.tokens):
            return False
        if self.tokens[j].kind != "SYM" or (self.tokens[j].text != "+" and self.tokens[j].text != "-"):
            return False

        while j < len(self.tokens) and self.tokens[j].kind == "SYM" and (self.tokens[j].text == "+" or self.tokens[j].text == "-"):
            j += 1
        return j < len(self.tokens) and self.tokens[j].kind == "NUM"

    def _parse_signs(self):
        """
        used to parse expressions like -++-+--4
        """
        sign = 1
        while self._has() and self._cur().kind == "SYM" and (self._cur().text == "+" or self._cur().text == "-"):
            if self._cur().text == "-":
                sign *= -1
            self._eat()

        if not self._has() or self._cur().kind != "NUM":
            raise InvalidSyntaxException("Expected number after sign")

        val = float(self._cur().text)
        self._eat()
        return sign * val

    def _apply_infix(self, op, a, b):
        if op == "+":
            return op_add(a, b)
        if op == "-":
            return op_sub(a, b)
        if op == "*":
            return op_mul(a, b)
        if op == "/":
            return op_div(a, b)
        if op == "^":
            return op_pow(a, b)
        if op == "%":
            return op_mod(a, b)
        if op == "$":
            return op_max(a, b)
        if op == "&":
            return op_min(a, b)
        if op == "@":
            return op_avg(a, b)
        raise InvalidSyntaxException("Unknown operator: " + op) # should only happen if not tokenized correctly

    def _apply_postfix(self, op, x):
        if op == "!":
            return op_factorial(x)
        if op == "#":
            return op_digit_sum(x)
        raise InvalidSyntaxException("Unknown postfix operation: " + op) # should only happen if not tokenized correctly

    def _has(self):
        """
        used to check if no more tokens
        """
        return self.i < len(self.tokens)

    def _cur(self):
        """
        used to get the current token
        """
        return self.tokens[self.i]

    def _eat(self):
        """
        used to increment current position
        """
        self.i += 1
