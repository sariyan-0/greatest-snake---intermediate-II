######################## Type Fraction ########################
import math

# 1/3     2/5


class Fraction:
    # Magic Methods / dunder Methods (Double UNDERscore)
    def __init__(self, numerator, denominator):
        self.numerator = numerator
        self.denominator = denominator
        self.color = 'green'

    # String Representation of the instance
    def __str__(self):
        # This method must return an String Data
        return f'{self.numerator}/{self.denominator}'

    def __add__(self, k_x):
        if isinstance(k_x, int):
            k_x = Fraction(k_x, 1)
        n = self.numerator * k_x.denominator + self.denominator * k_x.numerator
        d = self.denominator * k_x.denominator
        return Fraction(n, d).simplify()

    def __sub__(self, k_x):
        n = self.numerator * k_x.denominator - self.denominator * k_x.numerator
        d = self.denominator * k_x.denominator
        return Fraction(n, d).simplify()

    def __mul__(self, k_x):
        n = self.numerator * k_x.numerator
        d = self.denominator * k_x.denominator
        return Fraction(n, d).simplify()

    def __truediv__(self, k_x):
        n = self.numerator * k_x.denominator
        d = self.denominator * k_x.numerator
        return Fraction(n, d).simplify()

    def __pow__(self, m):
        n = self.numerator ** m
        d = self.denominator ** m
        return Fraction(n, d).simplify()

    def __floordiv__(self, k_x):
        pass

    def __mod__(self, k_x):
        pass

    def __gt__(self, k_x):
        s = self.numerator * k_x.denominator
        k = self.denominator * k_x.numerator
        return s > k

    def __lt__(self, k_x):
        s = self.numerator * k_x.denominator
        k = self.denominator * k_x.numerator
        return s < k

    def __ge__(self, k_x):
        s = self.numerator * k_x.denominator
        k = self.denominator * k_x.numerator
        return s >= k

    def __le__(self, k_x):
        s = self.numerator * k_x.denominator
        k = self.denominator * k_x.numerator
        return s <= k

    def __eq__(self, k_x):
        s = self.numerator * k_x.denominator
        k = self.denominator * k_x.numerator
        return s == k

    def __ne__(self, k_x):
        s = self.numerator * k_x.denominator
        k = self.denominator * k_x.numerator
        return s != k

    def inverse(self):
        return Fraction(self.denominator, self.numerator).simplify()

    def to_float(self):
        result = self.numerator / self.denominator
        return round(result, 5)

    def simplify(self):
        divisor = math.gcd(self.numerator, self.denominator)
        return Fraction(self.numerator // divisor, self.denominator // divisor)


k_1 = Fraction(1, 3)
k_2 = Fraction(2, 5)
k_3 = Fraction(4, 10)
k_4 = Fraction(3, 7)

z = k_2 + 2  # Type Coercion
# z = 2 + k_2  # ERROR
print(z)

# 2.5 / 0.333333  ?? >>>  5/2 / 1/3

# print(k_1, k_2, k_3, k_4)
# lst = [k_1, k_2, k_3, k_4]
# total = Fraction(0, 1)
# for k in lst:
#     total = total + k
# print(total)
# --------------------------------
# if k_1 < k_2:
#     print('Hhhuuraaaaa')
# else:
#     print('Ooops!')
# --------------------------------
# a = k_1 + k_3
# b = k_1 - k_3
# c = k_1 * k_3
# d = k_1 / k_3
# e = k_1 ** 2
# print(a, b, c, d, e)
# --------------------------------
# b = k_1.subtract(k_3)
# c = k_1.multiply(k_3)
# d = k_1.divide(k_3)
# e = k_1.power(2)
# print(a, b, c, d, e)
# --------------------------------
# x = 12
# y = 'reza'
# lst = [5, 80, 35]
# d = {'a': 18, 'b': 30, 'c': 6}
# print(type(x))
# print(type(y))
# print(type(lst))
# print(type(d))

# a = [10, 20, 30] + [1, 2, 3]
# print(a)
