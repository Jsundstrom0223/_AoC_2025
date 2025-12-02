challenge_input = "d1_challenge_input.txt"
test_input = "d1_test_input.txt"

with open(challenge_input, "r") as input_file:
    instructions = input_file.readlines() 

def turn_lock(instructions):
    current = 50
    password = 0

    for i in instructions:
        direction = i[0]
        dial_turns = int(i[1:])

        if direction == "L":
            current = (current - dial_turns) % 100
        else:
            current = (current + dial_turns) % 100
        
        if current == 0:
            password += 1
    
    return password

password = turn_lock(instructions)
print(f"The password is {password}")