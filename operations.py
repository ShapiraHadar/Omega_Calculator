from custom_exceptions import DivisionByZeroException, InvalidOperationException

def op_add(a, b):
    return a + b

def op_sub(a, b):
    return a - b

def op_mul(a, b):
    return a * b

def op_div(a, b):
    if b == 0:
        raise DivisionByZeroException()
    return a / b

def op_pow(a, b):
    if a==0 and b<=0:
        raise InvalidOperationException("0 to a non positive number is undefined")
    return a ** b

def op_mod(a, b):
    if b == 0:
        raise DivisionByZeroException()
    return a % b

def op_max(a, b):
    return a if a >= b else b

def op_min(a, b):
    return a if a <= b else b

def op_avg(a, b):
    return (a + b) / 2

def op_factorial(x):
    if x < 0:
        raise InvalidOperationException("Factorial on negative number")
    xi = int(x)
    if x != xi:
        raise InvalidOperationException("Factorial on non-integer")
    if xi>1000:
        raise OverflowError("Operation too big")
    res = 1
    k = 2
    while k <= xi:
        res *= k
        k += 1
    return res

# TILDE OPERATION (~) IN PARSER MODULE(MORE COMPLEX)

def op_digit_sum(x: float):
    """
    returns the digit sum of x.
    limitations:
    -inaccurate for very large numbers (>4.5E15) - raises exception
    -inaccurate for very accurate floats (trims after 12 decimal digits) - does not raise exception - users' responsibility
    """
    if x < 0:
        raise InvalidOperationException("# only works on non negative numbers")
    if x>2**52:
        raise InvalidOperationException(f"cannot compute digit sum of {x} because it is too large")
    s = format(x, f".12f") # might not be accurate
    s=s.replace(".", "")
    _sum=0
    for dig in s:
        _sum += int(dig)
    return _sum
