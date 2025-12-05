class Node:
    def __init__(self,name):
        self.name = name

    def set_transitions(self, transitions):
        self.transitions = transitions

    def check_string(self,s,i):
        # use -1 for blank symbol at beginning of string
        # use -2 for blank symbol at end of string
        # otherwise use the character at current index
        if i == -1:
            transition_symbol = i
        elif i >= len(s):
            transition_symbol = -2
        else:
            transition_symbol = s[i]
        # If the current character is within the transitions, retrieve transition information
        # Otherwise reject the string
        if transition_symbol in self.transitions.keys():
            write_symbol, direction, next_node, description = self.transitions[transition_symbol]
        else:
            # Auto-reject anything that does not have a valid transition
            head_string = " " * len(s)
            head_string = head_string[:i] + "\u2193" + head_string[i + 1:]
            print(f"\t{head_string}")
            print(f"\t{s}")
            print(f'Reject String s = {s}')
            return
        # Print the description if available
        if description != None and description != "":
            print(f"{description}:")

        # Update the head for next iteration
        if direction == "R":
            next_i = i + 1
        elif direction == "L":
            next_i = i - 1
        else:
            next_i = i

        # Fancy print the tape head at correct index
        if i == -1:
            head_string = "\u2193" + " " * len(s) + " "
        elif i == len(s):
            head_string = " "+ " " * len(s) + "\u2193"
        else:
            head_string = " " * len(s)
            head_string = " " +  head_string[:i] + "\u2193" + head_string[i + 1:] + " "

        # as -1, -2 is the blank symbol, replace with space for write symbol
        if transition_symbol == -1 or transition_symbol == -2:
            transition_symbol = "_"

        # if no write_symbol use a ' ' to fill
        if write_symbol == "" or write_symbol == None:
            head_string += "     " + transition_symbol + " -> " + " " + "," + direction
        else:
            head_string += "     " + transition_symbol + " -> " + write_symbol + "," + direction

        # print the strings for current state

        head_string += "    " + self.name + " -> " + next_node.name
        print(f"\t{head_string}")
        if write_symbol != None and write_symbol != "":
            s = s[:i] + write_symbol + s[i+1:]
        print(f"\t {s} ")
        next_node.check_string(s, next_i)

class AcceptNode(Node):
    def check_string(self,s,i):
        print(f"String accepted.")