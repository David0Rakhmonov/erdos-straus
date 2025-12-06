from fractions import Fraction
import math

def solve(n):
    solutions = []

    for x in range(1, math.ceil(3/4*n)):
        if Fraction(1, x) == Fraction(4, n):
            solutions.append((x,))
 
    for x in range(1, math.ceil(3/4*n)):
        for y in range(x, n**2 + 1):
            if Fraction(1, x) + Fraction(1, y) == Fraction(4, n):
                solutions.append((x, y))

    for x in range(1, math.ceil(3/4*n)):
        for y in range(x, n**2 + 1):
            if (4*x*y-n*y-n*x) == 0 or (4*x*y-n*y-n*x) < 0:
                continue
            else:
                z = (x*y*n)//(4*x*y-n*y-n*x)
                if Fraction(1, x) + Fraction(1, y) + Fraction(1, z) == Fraction(4, n):
                    solutions.append((x, y, z))

    return solutions

if __name__ == "__main__":
    n = int(input().strip())
    for i, sol in enumerate(solve(n), 1):
        terms = " + ".join(f"1/{i}" for i in sol)
        print(f"{i:3}: {terms}")
