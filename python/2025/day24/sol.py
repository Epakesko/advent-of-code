lines = open("input.txt", "r").read().splitlines()

values = {}
new_vars = []
operations = {}

for i, line in enumerate(lines):
    if line == "":
        break
    variable, value = line.split(": ")
    values[variable] = int(value)
    new_vars.append(variable)


def calc(var1, op, var2):
    if op == "AND":
        return values[var1] & values[var2]
    elif op == "OR":
        return values[var1] | values[var2]
    elif op == "XOR":
        return values[var1] ^ values[var2]
    else:
        print("Invalid operator")
        return None


def process(line):
    var1, op, var2, _, res = line.split(" ")
    if (var1 in new_vars and var2 in values) or (var2 in new_vars and var1 in values):
        operations[res] = (var1, op, var2)
        return (res, calc(var1, op, var2))
    return (res, None)


start = i + 1
while new_vars:
    new_new_vars = []
    for i in range(start, len(lines)):
        line = lines[i]
        new_var, res = process(line)
        if res is None:
            continue
        values[new_var] = res
        new_new_vars.append(new_var)
    new_vars = new_new_vars

result_z = list(map(lambda x: str(values[x]), reversed(sorted(filter(lambda key: key[0] == "z", values)))))
print("".join(result_z))


def track(var):
    if var not in operations:
        return var
    op = operations[var]
    return (track(op[0]), op[1], track(op[2]))


for z in reversed(sorted(filter(lambda key: key[0] == "z", values))):
    print(z, track(z))
