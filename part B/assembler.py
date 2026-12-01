# Nand2Tetris Capstone - Hack Assembler
# Roll Number: 05
# K = 05

import sys


SYMBOLS = {
    "SP": 0,
    "LCL": 1,
    "ARG": 2,
    "THIS": 3,
    "THAT": 4,
    "SCREEN": 16384,
    "KBD": 24576
}


for i in range(16):
    SYMBOLS[f"R{i}"] = i


def clean_lines(filename):
   
    instructions = []

    with open(filename, "r") as file:
        for line in file:
            line = line.split("//")[0].strip()

            if line:
                instructions.append(line)

    return instructions

def first_pass(lines):
   
    instruction_address = 0
    instructions = []
    duplicate_labels = []

    for line in lines:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]

            if label in SYMBOLS:
                print(f"Warning: duplicate label '{label}'")
                duplicate_labels.append(label)
            else:
                SYMBOLS[label] = instruction_address

        else:
            instructions.append(line)
            instruction_address += 1

    return instructions, duplicate_labels



DEST = {
    "": "000", "M": "001", "D": "010", "MD": "011",
    "A": "100", "AM": "101", "AD": "110", "AMD": "111"
}

JUMP = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"
}

COMP = {
    "0":   "0101010",
    "1":   "0111111",
    "-1":  "0111010",
    "D":   "0001100",
    "A":   "0110000",
    "M":   "1110000",
    "!D":  "0001101",
    "!A":  "0110001",
    "!M":  "1110001",
    "-D":  "0001111",
    "-A":  "0110011",
    "-M":  "1110011",
    "D+1": "0011111",
    "A+1": "0110111",
    "M+1": "1110111",
    "D-1": "0001110",
    "A-1": "0110010",
    "M-1": "1110010",
    "D+A": "0000010",
    "D+M": "1000010",
    "D-A": "0010011",
    "D-M": "1010011",
    "A-D": "0000111",
    "M-D": "1000111",
    "D&A": "0000000",
    "D&M": "1000000",
    "D|A": "0010101",
    "D|M": "1010101"
}

def encode_instruction(line):

    # A-instruction: @value
    if line.startswith("@"):
        symbol = line[1:]

        if symbol.isdigit():
            address = int(symbol)
        else:
            if symbol not in SYMBOLS:
                SYMBOLS[symbol] = next_variable_address()
            address = SYMBOLS[symbol]

        return format(address, "016b")

    # C-instruction
    dest = ""
    jump = ""

    if ";" in line:
        line, jump = line.split(";")

    if "=" in line:
        dest, comp = line.split("=")
    else:
        comp = line

    dest = "".join(ch for ch in "ADM" if ch in dest)

    if comp not in COMP:
        raise ValueError(f"Invalid computation: {comp}")

    if dest not in DEST:
        raise ValueError(f"Invalid destination: {dest}")

    if jump not in JUMP:
        raise ValueError(f"Invalid jump: {jump}")

    return "111" + COMP[comp] + DEST[dest] + JUMP[jump]


def next_variable_address():
    used_addresses = set(SYMBOLS.values())
    address = 16

    while address in used_addresses:
        address += 1

    return address

def main():
    if len(sys.argv) != 2:
        print("Usage: python assembler.py file.asm")
        return

    input_file = sys.argv[1]

    try:
        lines = clean_lines(input_file)
        instructions, duplicate_labels = first_pass(lines)

        machine_code = []

        for line in instructions:
            machine_code.append(encode_instruction(line))

        output_file = input_file.rsplit(".", 1)[0] + ".hack"

        with open(output_file, "w") as file:
            file.write("\n".join(machine_code) + "\n")

        print(f"Assembly successful! Output: {output_file}")

    except Exception as error:
        print("Assembler error:", error)


if __name__ == "__main__":
    main()