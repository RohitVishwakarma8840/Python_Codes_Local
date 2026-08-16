// a p n a c o l l e g e 
// 0 1 2 3 4 5 6 7 8 9 10 

indexes of the python in here 


<!-- Python Slicing — Complete Concept -->

The basic syntax is:

# <!-- sequence[start : stop : step] -->

# Important rule

<!-- The stop index is NOT included. -->


text = "apnacollege"

# Extracting 'apna' (indices 0 to 3)
print(text[0:4])      # 'apna' (stop index 4 is excluded)

# Extracting 'college' (indices 4 to 10)
print(text[4:11])     # 'college'

# Using Default Values
print(text[:4])       # 'apna'    (omitting start defaults to 0)
print(text[4:])       # 'college' (omitting stop defaults to length)

# Using Step Values
print(text[0:11:2])   # 'ancleg'  (takes every 2nd character)

# Reversing a String
print(text[::-1])     # 'egellocanpa' (negative step reverses direction)



# Positive:    0    1    2    3    4    5    6    7    8    9   10   (From Left)
            +----+----+----+----+----+----+----+----+----+----+----+
  String:   | a  | p  | n  | a  | c  | o  | l  | l  | e  | g  | e  |
            +----+----+----+----+----+----+----+----+----+----+----+
 Negative:  -11  -10   -9   -8   -7   -6   -5   -4   -3   -2   -1   (From Right)