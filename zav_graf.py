import json
import matplotlib.pyplot as plt

with open('xyz_data.json', 'r') as f:
    data = json.load(f)

n = [item[0] for item in data]
x = [item[1] for item in data]
y = [item[2] for item in data]

line1 = [(2/3) * ni for ni in n]
line2 = [ni/2 + 1/2 for ni in n]
parab1 = [((ni**2)/2) + ni/2 for ni in n]
parab2 = [((ni**2)/6) + ni/2 for ni in n]

def wrong(points, functions, dist=0):
    wrong = []
    for i, j in enumerate(points):
        is_wrong = True
        for f in functions:
            if abs(j - f[i]) <= dist:
                is_wrong = False
                break
        if is_wrong:
            wrong.append((n[i], j))
    return wrong
wrong_1 = wrong(x, [line1, line2])
wrong_2 = wrong(y, [parab1, parab2])

def wrong_json(wrong_1, wrong_2, filename_x='wrong_1.json', filename_y='wrong_2.json'):
    with open(filename_x, 'w') as f:
        json.dump(wrong_1, f, indent=2)
    with open(filename_y, 'w') as f:
        json.dump(wrong_2, f, indent=2)

wrong_json(wrong_1, wrong_2)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

ax1.plot(n, x, 'bo-', linewidth=0.8, markersize=4)
ax1.plot(n, line1, 'r-', linewidth=1.5)
ax1.plot(n, line2, 'orange', linewidth=1.5)
wrong_n_x = [point[0] for point in wrong_1]
wrong_x = [point[1] for point in wrong_1]
ax1.plot(wrong_n_x, wrong_x, 'ro', markersize=8)
ax1.grid(True, alpha=0.3)
ax1.legend()

ax2.plot(n, y, 'ro-', linewidth=0.8, markersize=4)
ax2.plot(n, parab1, 'g-', linewidth=1.5)
ax2.plot(n, parab2, 'm-', linewidth=1.5)

wrong_n_y = [point[0] for point in wrong_2]
wrong_y = [point[1] for point in wrong_2]
ax2.plot(wrong_n_y, wrong_y, 'ro', markersize=8)
ax2.grid(True, alpha=0.3)
ax2.legend()

plt.tight_layout()
plt.show()