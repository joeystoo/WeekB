h = 0.0000000001


print('Function:')
expr = input()


print('x = ?')
var = int(input())


def funct(x, expr):
    return eval(expr)

term1 = funct((var+h), expr)
term2 = funct((var), expr)
result = term1 - term2
slope = result/h
print(slope)