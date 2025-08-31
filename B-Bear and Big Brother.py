def limak(a, b, y=0):
    if 3*a > 2*b:
        return y+1
    else:
        return limak(3*a, 2*b, y+1)

a, b = map(int, input().split())
print(limak(a, b))