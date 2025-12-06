import math
import csv


def solve(a, b):
    if a <= 0 or b <= 0:
        return []
    res = []
    while a != 0:
        d = math.ceil(b / a)
        res.append(d)
        new_a = a * d - b
        new_b = b * d
        if new_a == 0:
            break
        g = math.gcd(new_a, new_b)
        a, b = new_a // g, new_b // g
    return res

def main():
    k = [i for i in range(1, 1000) if i % 2 == 1]

    output_file = "data.csv"

    with open(output_file, mode='w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        
        count = 0

        for k in range(2, 30000):
            try:
                znam = solve(3, k)
                if len(znam) == 3:
                    count += 1
                if len(znam) > 3:
                    print(znam)
                kol_vo = len(znam)
                visual = " + ".join(f"1/{i}" for i in znam)
                max_4 = kol_vo <= 4
                writer.writerow([k, kol_vo, visual, max_4])
            except Exception as e:
                None
        print(count)

if __name__ == "__main__":
    main()