def getZeroCountPart1(fileName: str) -> int:
    zero_count = 0
    dial = 50
    
    with open(fileName) as file:
        for line in file:
            direction= line[0]
            number = int(line[1:].strip())
            
            step = -1 if direction == 'L' else 1
            dial = dial + (step * number)
            dial = dial % 100

            if dial == 0:
                zero_count += 1
            
            print(f"- The dial is rotated {line.strip():4s} to point at {dial:2d}.")
    
    return zero_count


def getZeroCountPart2(fileName: str) -> int:
    zero_count = 0
    dial = 50
    
    with open(fileName) as file:
        for line in file:
            direction= line[0]
            number = int(line[1:].strip())
            
            step = -1 if direction == 'L' else 1
            
            for i in range (number):
                dial = (dial + step) % 100
                if dial == 0:
                    zero_count += 1
    
    return zero_count


if __name__ == '__main__':
    print(f"Answer: {getZeroCountPart1("day1_input.txt")}")
    print(f"Answer: {getZeroCountPart2("day1_input.txt")}")