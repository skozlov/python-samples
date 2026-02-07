from src.samples.quadratic_equations import solve_quadratic_equation


def main():
    print(solve_quadratic_equation(0, 0, 0))
    print(solve_quadratic_equation(0, 0, 1))
    print(solve_quadratic_equation(0, 2, 0))
    print(solve_quadratic_equation(0, 2, 5))
    print(solve_quadratic_equation(2, 0, 0))
    print(solve_quadratic_equation(1, 0, 0))
    print(solve_quadratic_equation(1, 0, -4))
    print(solve_quadratic_equation(1, 0, 4))
    print(solve_quadratic_equation(1, 2, 1))
    print(solve_quadratic_equation(1, 2, 2))
    print(solve_quadratic_equation(1, 2, 0))
    print(solve_quadratic_equation(2, 4, 2))

if __name__ == "__main__":
    main()
