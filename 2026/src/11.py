input = open("2026/inputs/11.txt").readlines()

acc = 2026
for line in input:
    tokens = line.split(" = ")[1].split()

    match tokens:
        case *_, ">", num if acc <= int(num):
            continue
        case *_, "<", num if acc >= int(num):
            continue

    match tokens[:3]:
        case num, "-", "acc":
            acc = int(num) - acc
        case num, "+", "acc":
            acc += int(num)
        case "acc", "-", num:
            acc -= int(num)
        case "acc", "+", num:
            acc += int(num)

print(acc)
