import sys

# Part 1: sum every distinct number the screen can show after at most 3 button presses, starting from 0
path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(path) as file:
  text = file.read()

# parse text into a list of buttons, e.g. "[*9]" -> something you can apply
#       example buttons: [9] [*9] [/2] [1->9] [oct] [bksp]
buttons = text.split()

# one function per button kind; check against the page's examples:
#       append: 0 -[3]-> 3 -[3]-> 33       multiply: 123 -[*11]-> 1353
#       divide: 118 -[/7]-> 16 -[/7]-> 2   replace:  101 -[1->8]-> 808, 0 -[0->8]-> 8
#       oct:    123 -> 173 -> 255          bksp:     26 -> 2 -> 0 -> 0
def apply_button(number, button):
    # Implement the logic for each button type here
    if button.startswith('[') and button.endswith(']'):
        action = button[1:-1]
        if action.isdigit():  # append
            return int(str(number) + action)
        elif action.startswith('*'):  # multiply
            return number * int(action[1:])
        elif action.startswith('/'):  # divide
            return number // int(action[1:])
        elif '->' in action:  # replace
            old, new = action.split('->')
            return int(str(number).replace(old, new))
        elif action == 'oct':  # convert to octal
            return int(oct(number)[2:])
        elif action == 'bksp':  # backspace
            return int(str(number)[:-1]) if len(str(number)) > 1 else 0
    return number

# only run the search when executed directly, not when 2.py imports apply_button
if __name__ == "__main__":
    # find every number reachable with at most 3 presses (0 presses = the starting 0)
    reachable = {0}
    for button1 in buttons:
        reachable.add(apply_button(0, button1))
        for button2 in buttons:
            reachable.add(apply_button(apply_button(0, button1), button2))
            for button3 in buttons:
                reachable.add(apply_button(apply_button(apply_button(0, button1), button2), button3))

    print(sum(reachable))  # small_input.txt should give 4268
