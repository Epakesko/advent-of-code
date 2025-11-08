lines = open("input.txt", "r").read().splitlines()

keys = []
pins = []

for i in range(0, len(lines), 8):
    key = lines[i] == "....."
    size = [0] * 5
    for j in range(5):
        if not key:
            for k in range(5):
                if lines[i + 1 + k][j] == ".":
                    size[j] = k
                    break
            else:
                size[j] = k + 1
        else:
            for k in range(5):
                if lines[i + 5 - k][j] == ".":
                    size[j] = k
                    break
            else:
                size[j] = k + 1
    if key:
        keys.append(size)
    else:
        pins.append(size)

c = 0
for key in keys:
    for pin in pins:
        fit = True
        for i in range(5):
            if key[i] + pin[i] > 5:
                fit = False
                break
        if fit:
            c += 1

print(c)
