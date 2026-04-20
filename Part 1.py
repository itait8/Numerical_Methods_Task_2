

def poly_func(x):
    return x**3 + x - 4.875

if __name__ == '__main__':
    X_start = 1
    X_end = 3
    error = 0.0001

    for i in range(6):
        X_middle = (X_start + X_end) / 2
        if poly_func(X_start)*poly_func(X_middle) > 0:
            X_start = X_middle
        else:
            X_end = X_middle

        print(f"current x is: {X_middle} ,f(x) = {poly_func(X_middle)}")

    while X_end - X_start  > error:
        X_middle = (X_start + X_end) / 2
        if poly_func(X_start) * poly_func(X_middle) > 0:
            X_start = X_middle
        else:
            X_end = X_middle
        print(f"current x is: {X_middle} ,f(x) = {poly_func(X_middle)}")