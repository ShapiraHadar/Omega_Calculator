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
    res = 1
    k = 2
    while k <= xi:
        res *= k
        k += 1
    return res

# TILDE OPERATION (~) IN PARSER MODULE(MORE COMPLEX)

def op_digit_sum(x):
    if x<0:
        raise InvalidOperationException("# only works on non negative numbers")
    if x!=round(x,12):
        raise InvalidOperationException("cannot compute digit sum with accuracy higher than 12 decimal digits") # floating digits unreliable in high accuracy
    _sum=0
    x_string=f"{x:.12f}" # avoid scientific notation (0.0...01=E-11 => _sum=12 => wrong)
    for digit in x_string:
        if digit.isdigit():
            _sum += int(digit)
    return _sum

