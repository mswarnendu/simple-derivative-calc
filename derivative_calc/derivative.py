import math


def square_f(x):
    return x ** 2


def rational_f(x):
    return 1/x


def root_f(x):
    return math.sqrt(x)


def log_f(x):
    return math.log(x)


def poly_f(x):
    return (x ** 2) + (2 * x) + 1


def derivative_calc(f, x, h=0.000001):
    point_slope = f(x + h) - f(x)
    point_slope /= h

    print(f"Slope at point x={x}:", round(point_slope, 2))


def main():
    func_type = input(
        "Enter what parent function you want to use (squared, polynomial, rational, root, log): ").lower()
    val = int(
        input("Enter the x value on x^2 you want to find the point derivative of: "))

    if func_type == 'squared':
        func = square_f
    elif func_type == 'polynomial':
        func = poly_f
    elif func_type == 'rational':
        func = rational_f
    elif func_type == 'root':
        func = root_f
    elif func_type == 'log':
        func = log_f
    else:
        raise KeyError("That function is not in our limited options.")

    derivative_calc(func, val)


if __name__ == "__main__":
    main()
