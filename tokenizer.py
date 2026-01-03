from custom_exceptions import (
    EmptyExpressionException,
    IllegalCharacterException,
    WrongNumberFormatException,
)


class Token:
    def __init__(self, text, kind, pos):
        self.text = text
        self.kind = kind  # "NUM" or "SYM"
        self.pos = pos

    def __str__(self):
        return self.text


class Tokenizer:
    _SYMS = "+-*/^%$&@~!#()"

    def __init__(self, text: str):
        self.text = "" if text is None else text

    def tokenize(self):
        """
        used to convert the expression in self.text into a list of tokens (numbers/symbols)
        """
        s = self._remove_whitespace(self.text)
        if s == "":
            raise EmptyExpressionException()

        tokens = []
        i = 0
        n = len(s)

        while i < n:
            ch = s[i]

            if ch.isdigit() or ch == ".":
                start = i
                num_text, i = self._read_number(s, i)
                num_text = self._normalize_number(num_text)
                tokens.append(Token(num_text, "NUM", start)) # number token
                continue

            if ch in self._SYMS:
                tokens.append(Token(ch, "SYM", i)) # operation symbol token
                i += 1
                continue
            raise IllegalCharacterException(ch)
        return tokens

    @staticmethod
    def _remove_whitespace(s: str):
        out = []
        for c in s:
            if not c.isspace():
                out.append(c)
        return "".join(out)

    @staticmethod
    def _read_number(s: str, i:int):
        n = len(s)
        buf = []
        while i < n and (s[i].isdigit() or s[i] == "."):
            buf.append(s[i])
            i += 1
        return "".join(buf), i # i for skipping read number

    @staticmethod
    def _normalize_number(num_text: str):
        if num_text.count(".") > 1:
            raise WrongNumberFormatException(num_text)
        if num_text == ".":
            raise WrongNumberFormatException(num_text)
        if num_text.endswith("."):
            raise WrongNumberFormatException(num_text)
        if num_text.startswith("."):
            num_text = "0" + num_text
        return num_text
