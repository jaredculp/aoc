input = [x.strip() for x in open("2026/inputs/04.txt").readlines()]


def find_valid_instruction(barcode: str) -> str:
    # try cyclical instructions from shortest to longest until there's a match
    for length in range(1, len(barcode) + 1):
        instr = {}

        for i, color in enumerate(barcode):
            if color == "?":
                continue

            # i is the current spot in the barcode
            # length is the size of the instruction we are building
            # instruction repeats to fill the barcode, so use modulo
            position = i % length

            # conflicting known color rules out this instruction length
            if position in instr and instr[position] != color:
                break

            instr[position] = color
        else:
            # no break, we found a match. fill wildcards with arbitrary "r"
            return "".join(instr.get(i, "r") for i in range(length))

    raise ValueError("")


print(sum(len(find_valid_instruction(i)) for i in input))
print(len(find_valid_instruction("".join(input))))
