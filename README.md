1. Install python if not stalled.
2. Run TuringMachine.py for example test strings.
    ```python TuringMachine.py```
3. Run main.py to test a specific string.
    ```python main.py 01010#01010 output.txt```
3. Output files will be generated that contain the process of the turing machine and the result.
An example output file is shown below for the string 01#.
```
----------------------    Evaluating String s = 01#    ----------------------
Find center of string #:
 ↓        0 ->  ,R    Start Node -> q_1
 01# 
  ↓       1 ->  ,R    q_1 -> q_1
 01# 
Found center, now look for leftmost unmatched character:
   ↓      # ->  ,L    q_1 -> q_2
 01# 
Found 1, look for right matching 1:
  ↓       1 -> x,R    q_2 -> q_6
 0x# 
   ↓      # ->  ,R    q_6 -> q_7
 0x# 
    ↓
 0x#
Reject String s = 0x#
-----------------------------------------------------------------------------
```