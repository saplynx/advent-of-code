def rotate(current, direction, rotations):
    rotations = rotations % 100
    if direction == "L":
        if current < rotations:
            current = 100 + current - rotations

        else :
            current = current - rotations

    else:
        current = (current + rotations) % 100

    return current

def parseInputs(inputStr):
    direction = inputStr[:1]
    rotations = int(inputStr[1:])

    return direction, rotations

def inputFromFile(fileName):
    inputs = []
    with open(fileName, "r") as file:
        for line in file:
            inputs.append(line.strip())

    return inputs

def main(x = 50):
    current = x
    pwd = 0

    inputs = inputFromFile("input.txt")

    for i in inputs:
        current = rotate(current, *parseInputs(i))

        if current == 0:
            pwd += 1

    with open("output.txt", "w") as file:
        file.write(f"{pwd}\n")

    return pwd

print(main())

