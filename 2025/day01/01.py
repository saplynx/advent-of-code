def rotate(current, direction, rotations):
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

def main(x = 50):
    current = x
    pwd = 0

    while True:
        inputStr = input()
        if not inputStr:
            break

        current = rotate(current, *parseInputs(inputStr))

        if current == 0:
            pwd += 1

    return pwd

print(main())

