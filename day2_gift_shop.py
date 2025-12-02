def getInvalidIdSumPart1(filename: str, debug: bool = False) -> int:
    total = 0
    
    with open(filename) as file:
        lines = file.read().strip()
        pairs = lines.split(",")
    
    for pair in pairs:
        start, end = pair.split("-")
        
        for i in range(int(start), int(end)+1):
            str_num = str(i)
            if len(str_num)&1 == 1: continue
            
            number_part1 = str_num[0:len(str_num)//2]
            number_part2 = str_num[len(str_num)//2:]
            
            if number_part1 == number_part2:
                total += i
                if debug:
                    print(f"- Invalid ID found: {i} between {start} and {end}")
    
    return total


def is_repeating(s: str) -> bool:
    s_len = len(s)
    
    for pattern_len in range(1, s_len//2 + 1):
        if s_len % pattern_len == 0 and s[:pattern_len] * (s_len // pattern_len) == s:
            return True
    return False

def getInvalidIdSumPart2(filename: str, debug: bool = False) -> int:
    total = 0
    
    with open(filename) as file:
        lines = file.read().strip()
        pairs = lines.split(",")
    
    for pair in pairs:
        start, end = pair.split("-")
        
        for i in range(int(start), int(end)+1):
            if i <= 10:
                continue
            
            str_num = str(i)
            
            if is_repeating(str_num):
                total += i
                if debug:
                    print(f"- Invalid ID found: {i} between {start} and {end}")
    
    return total


if __name__ == '__main__':
    print(f"Answer: {getInvalidIdSumPart1("day2_input.txt")}")
    print(f"Answer: {getInvalidIdSumPart2("day2_input.txt")}")