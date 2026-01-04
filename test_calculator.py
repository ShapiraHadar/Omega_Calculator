from calculator import calculate

def test_simple_syntax():
    assert calculate("3^*2").startswith("error")
    assert calculate("-4+").startswith("error")
    assert calculate("++-#").startswith("error")
    assert calculate("4-").startswith("error")
    assert calculate("!7").startswith("error")

def test_gibberish():
    assert calculate("gibberish").startswith("error")

def test_whitespace():
    assert calculate("\n\t\0\f\r\v ").startswith("error")

def test_simple_expressions():
    assert calculate("3+3") == 6
    assert calculate("3-3") == 0
    assert calculate("3*3") == 9
    assert calculate("3/3") == 1
    assert calculate("3^3") == 27
    assert calculate("33%5") == 3
    assert calculate("3$5") == 5
    assert calculate("3&5") == 3
    assert calculate("8@9") == 8.5
    assert calculate("~3") == -3
    assert calculate("3!") == 6
    assert calculate("33#") == 6


def test_multiple_expressions():
    tests = [
        ("  ( 2 +   3 * 4 ) ^ 2 / ( 7 - 5 )  ", 98),
        ("( 5!  @   13 ) + ( 9 & 4 )", 70.5),
        ("( 2 $ ( 3 + ~ 8 ) ) * 2", 4),
        ("( ( 100 % 9 ) ^ 2 ) + 1 + .0", 2),
        ("2 --- 3! + ( 4 * 5 )", 16),
        ("( - ( 12345# + 6 ) * 2 )", -42),
        ("( 2.300# * 3 ) + ( 18# - 1 )", 23),
        ("( ( 2 @ 4 ) $ ( 10 & 3 ) ) * 7", 21),
        ("( ( 3 + 2 )! / 10 ) + 0.5", 12.5),
        ("( -2 ^ 4 ) + ( 3 * 2 )", 22),
        ("( ~ -3! ) + ( 2 * 7 )", 20),
        ("( ( 99## + 1 ) * 2 )", 20),
        ("( ( 1.5 * 2 ) ^ 3 ) - 5", 22),
        ("( 7 ^ 3 % 10 ) + ( 8 / 4 )", 5),
        ("( ( 5 $ 2 ) & ( 9 $ 4 ) ) + 1", 6),
        ("( ( --3! + 2 ) * 4 )", 32),
        ("( 12# @ ( 3! + 4 ) ) * 2", 13),
        ("- ( ( 1 $ 2 ) + ( 123# & 10 ) )", -8),
        ("( 2 ^ ( 3 + 1 ) ) + 4!", 40),
        ("( ( ( 50 % 7 ) * ( 2 + 3 ) ) @ ( 10 $ 8 ) ) - 1", 6.5)]

    for test in tests:
        assert calculate(test[0]) == test[1]


def test_minus():
    assert calculate("-1+7") == 6
    assert calculate("-2^4") == -16
    assert calculate("3+~-3") == 6
    assert calculate("~-3!") == 6
    assert calculate("-3!") == -6
    assert calculate("2---3!") == -4
    assert calculate("2+--3!") == 8

    assert calculate("~--3!").startswith("error")
    assert calculate("--~--3").startswith("error")
    assert calculate("~--~-3").startswith("error")
    assert calculate("~~3").startswith("error")
    assert calculate("2--3!").startswith("error")

def test_digit_sum():
    for i in range(1,17): # limit of accuracy
        assert calculate("1"*i+"#") == i
    for i in range(1,13): # limit of accuracy
        assert calculate("0."+"1"*i+"#") == i