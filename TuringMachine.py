from TuringMachineNode import Node, AcceptNode
import contextlib

# Create and Initialize all states
q_accept = AcceptNode("q_accept")
q_start = Node("Start Node")
q_1 = Node("q_1")
q_2 = Node("q_2")
q_3 = Node("q_3")
q_4 = Node("q_4")
q_5 = Node("q_5")
q_6 = Node("q_6")
q_7 = Node("q_7")
q_8 = Node("q_8")
q_9 = Node("q_9")
q_10 = Node("q_10")

# Define All Transitions
q_start.set_transitions({
    "0": ("","R",q_1,"Find center of string #"),
    "1": ("","R",q_1,"Find center of string #"),
    "#": ("","R",q_10,"Check for string s = #")
})

q_1.set_transitions({
    "0": ("","R",q_1,""),
    "1": ("","R",q_1,""),
    "#": ("","L",q_2,"Found center, now look for leftmost unmatched character")
})

q_2.set_transitions({
    "x": ("","L",q_2,""),
    "0": ("x","R",q_3,"Found 0, look for right matching 0"),
    "1": ("x","R",q_6,"Found 1, look for right matching 1"),
    -1: ("","R",q_8,"Reached leftend of string, check for matching rightend")
})

q_3.set_transitions({
    "x": ("","R",q_3,""),
    "#": ("","R",q_4,"")
})

q_4.set_transitions({
    "x": ("","R",q_4,""),
    "0": ("x","L",q_5,"Found matching 0, check next leftmost character")
})

q_5.set_transitions({
    "x": ("","L",q_5,""),
    "#": ("","L",q_2,""),
})

q_6.set_transitions({
    "x": ("","R",q_6,""),
    "#": ("","R",q_7,"")
})

q_7.set_transitions({
    "x": ("","R",q_7,""),
    "1": ("x","L",q_5,"Found matching 1, check next leftmost character")
})

q_8.set_transitions({
    "x": ("","R",q_8,""),
    "#": ("","R",q_9,"")
})

q_9.set_transitions({
    "x": ("","R",q_9,""),
    -2: ("","R",q_accept,"Found matching rightend of string")
})

q_10.set_transitions({
    -2 : ("","R",q_accept,"")
})




if __name__ == "__main__":
    # Strings to check if they are rejected or accepted
    eval_strings = ["01#","01#10","#10","0100#0010","010#010"]
    count = 0
    for s in eval_strings:
        output_file = f"{s}.txt"
        with open(output_file, "w", encoding="utf-8") as f:
            with contextlib.redirect_stdout(f):
                start_string = f"----------------------    Evaluating String s = {s}    ----------------------"
                end_string = "-"*len(start_string)
                print(start_string)
                q_start.check_string(s,0)
                print(end_string)