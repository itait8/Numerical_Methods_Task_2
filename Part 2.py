import random

from scipy.differentiate import derivative

def Raphson_Newton(pol_func,X_start,X_end,error):
    iterations = 0
    x_current = random.uniform(X_start,X_end)
    x_next = x_current - pol_func(x_current) / derivative(pol_func, x_current).get("df")
    iterations += 1
    print(f"{iterations}) current x is: {x_current} ,f(x) = {pol_func(x_current)}")
    while abs(pol_func(x_current)-pol_func(x_next)) > error:
        x_current = x_next
        x_next = x_current - pol_func(x_current) / derivative(pol_func, x_current).get("df")
        iterations += 1
        print(f"{iterations}) current x is: {x_current} ,f(x) = {pol_func(x_current)}")

    print(f"{error} error margin reached")
if __name__ == '__main__':
    #print(derivative(lambda x: x**3 + x - 4.875, 2).get("df"))
    function = lambda x: x**3 + x - 4.875
    print("polynomial function order : 3, with coefficients a0 = 1, a1 = 0, a2 = 1, a3 = -4.875")
    Raphson_Newton(function,1,3,0.0000001)
