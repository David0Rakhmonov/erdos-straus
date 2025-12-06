from fractions import Fraction
import math
import json

def solve(n):
    solutions = []
    max_x, max_y, max_z = 0, 0, 0

    for x in range(1, math.ceil(3/4*n)):
        if Fraction(1, x) == Fraction(4, n):
            solutions.append((x,))
            if x > max_x:
                max_x = x

    for x in range(1, math.ceil(3/4*n)):
        if (4*x-n) < 0 or (4*x-n) == 0:
            continue
        else:
            y = math.ceil((n*x)//(4*x-n))
            if Fraction(1, x) + Fraction(1, y) == Fraction(4, n):
                solutions.append((x, y))
                if x > max_x:
                    max_x = x
                if y > max_y:
                    max_y = y

    for x in range(1, math.ceil(3/4*n)):
        for y in range(x, n**2 + 1):
            if (4*x*y-n*y-n*x) == 0 or (4*x*y-n*y-n*x) < 0:
                continue
            else:
                z = (x*y*n)//(4*x*y-n*y-n*x)
                if Fraction(1, x) + Fraction(1, y) + Fraction(1, z) == Fraction(4, n):
                    solutions.append((x, y, z))
                    if x > max_x:
                        max_x = x
                    if y > max_y:
                        max_y = y
                    if z > max_z:
                        max_z = z
            if y > z:
                break

    return solutions, max_x, max_y, max_z

def data():
    data = []
    for n in range(1, 500):
        if n % 2 == 1:
            solutions, max_x, max_y, max_z = solve(n)
            data.append([n, max_x, max_y, max_z])
    
    return data

def json_data(data, filename="xyz_data.json"):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)

if __name__ == "__main__":
    data = data()
    json_data(data)