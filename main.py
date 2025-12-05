import sys
from TuringMachine import q_start
import contextlib

if __name__ == '__main__':
    if len(sys.argv) == 3:
        s = sys.argv[1]
        output_file = sys.argv[2]
        with open(output_file, "w", encoding="utf-8") as f:
            with contextlib.redirect_stdout(f):
                start_string = f"----------------------    Evaluating String s = {s}    ----------------------"
                end_string = "-" * len(start_string)
                print(start_string)
                q_start.check_string(s, 0)
                print(end_string)
