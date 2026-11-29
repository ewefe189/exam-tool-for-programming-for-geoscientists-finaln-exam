"""Table of content
lecture 1:
1.I. some basics,2.I.basic .[] ,.[]f, .[]e, .[]E, .[]g ,.[]%,
II.fillings
III.Group separator
IV.Number base b o x X, use # to output prefix
V.Other uses
VI.Some complex uses
lecture 2:
I.basic if else elif structure
II.use of "not" "or" "and" "()"
III. while loop: repeat code when the condition holds true
lecture 3:
I.calculation
II. different tool methods
III.Errors
lecture 4:
I.1 array
II.for loop
III.multi-dimensional array
IV. split and join
lecture 5:
I. imports
II.functions
III.sort
lecture 6:
I.open and read the file
II.dictionary
III.deal with the data
IV.write to csv file
V. close the file
lecture 7:
I.make an np array and reshape a matrix
II.linspace and zeros
III.np statistic
IV.copy()
V.do() somethings to the np array
VI. +-*/ @ and other calculation of np array
lecture 8:
I.bar(x, height, kwargs) and barh(y, width, kwargs)
II.plot(xdata,ydata,format, kwargs)
III.text(x,y,fontsize:num, color(str):e.g.'black')
IV.Set the title, x and y axis of the graph
V.plt.xticks(ticks, labels,) and yticks
VI.hist (data, kwargs)
V.pie(data, kwargs)
"""
# lecture 1
# Print the string "Hello world" to the console
# 1.I. some basics
print("Hello world")
# This is a variable, and the type is int
my_variable = 0

# Integer (int): whole number, no decimal point
my_int = 5

# String (str): sequence of characters, wrapped in quotes
my_str = "abcdefg"

# Boolean (bool): only two values: True or False
my_boolean = True

# Float (float): number with a decimal point
my_float = 3.1415926

# Define two string variables
hello_variable = "Hello"
world_variable = "world!"

# String concatenation: join multiple strings together with +
combined_variable = hello_variable +" cruel "+ world_variable

# input(): get text input from the user, returns a string
user_input = input("enter")
# -------------------THE USEAGE OF FORMAT SPECIFERS--------------------------
# Alignment syntax: fill character
# I.basic .[] ,.[]f, .[]e, .[]E, .[]g ,.[]%
# Scientific notation e / E
# `f` means **fixed-point notation**, shows a fixed number of decimal places
number = "abcdefg"
print(f"{number:.3}")  # Output:abc it will only preserve the first three of string
# Default precision = 6 decimal digits.
print(f"{3.14159:f}")      # Output:3.141590
print(f"{3.14159:.2f}")    # Output:3.14
# ⚠️ Zero padding cannot be used together with custom fill characters(* -)
print(f"{314.15:.2e}")  # Output:3.14e+02
print(f"{314.15:.2E}")  # Output:3.14E+02
# g / G format: auto‑switch between f/e, automatically strip trailing redundant zeros
# Precision = total number of significant digits! Different from f format
# significant digits do not include 0
print(f"{3.1400:.3g}")  # Output:3.14
print(f"{0.0001234:.2g}")  # Output:0.00012
print(f"{2178343.1400:.6g}")  # Output:2.17834e+06
# % percentage :.x%
r = 0.2567
print(f"{r:.2%}")  # Output:25.67%
# II.fillings
#  ^ center
# > will fill the blank in the left
# < will fill the blank in the right
print(f"{123:*<8}")  # Output:123*****
print(f"{123:->8}")  # Output:-----123
print(f"{123:*^8}")  # Output:**123***
print(f"{123:8d}")  # Output:     123
# III.Group separator , / _ thousands separator, mutually exclusive
print(f"{1234567:,}")  # Output:1,234,567
print(f"{1234567:_}")  # Output:1_234_567
# IV.Number base b o x X, use # to output prefix
print(f"{10:b}")    # Output:1010 binary(2->10)
print(f"{10:o}")    # Output:12   octal(8->10)
print(f"{10:x}")    # Output:a    lowercase hexadecimal(16->10)
print(f"{10:X}")    # Output:A    uppercase hexadecimal
# V.Other uses
# Integer d decimal
n = 12
print(f"{n:04d}")  # Output:0012  width 4, pad with leading zero
# Rare format specifiers
print(f"{65:c}")    # Output:A  c: convert number to Unicode character
# VI.Some complex uses
print(f"{123:>8.2f}")  # Output:  123.00
x = 120
print(f"{x:*>10.2f}")  # Output:****120.00
# combination of many * to fill 2* before numbers
print(f"{1234567:*>10,}")  # Output:*1,234,567
# This shows [fillings][group separater][precision]
print(f"{1929220.20:*^18,.2f}")  # Output:***1,929,220.20***
# Important notes
# 1. Width: minimum width; content will not be truncated if longer than width
# for example:
print(f"{2.2403449:<1}")  # Output:2.2403449
# 2. Fill character must be a single character and used with an alignment symbol
# print(f"{12:*6d}") This is wrong, but
print(f"{12:6d}")  # THis is correct since there is no fill but default fill is
# for left side blank
# Output:    12

# lecture 2
# Demonstrate if, elif, else conditional statements
# I.basic if else elif structure, and elif and else is not compulsory
a = 7
if a > 10:  # Check the first condition
    print("a is greater than 10")
    a = 10
elif a > 5:  # Check this condition if the if-block is false
    print("a is greater than 5")
    print("a is also not greater than 10")
    a = 5
else:  # Run this block when all above conditions are false
    print("a is NOT greater than 5")
    a = 0

# Multiple assignment: assign values to several variables in one line
a, b, c, d, e = 5, 15, -2.3, "cat", "dog"
# don't let multiple variable equal to more or less objects like a,b = 3
# The codes below shows different conditions of if, elif, else statements
# There is == != > < represent equal, not equal, higher than, less than
if a > 10:
    print("a>10 True")
elif b != a:  # != means "not equal to"
    print("b!=a True")
else:
    print("a is equal to b and both a and b is higher than 10.")
# II.use of "not" "or" "and" "()"
if not (c <= 10):  # not will reverse the computed result
    print("c>10")
elif a > 5 or b > 15:  # or: only one condition needs to be true
    print("a>5 or b>15")
elif a > 5 and b > 15:  # and : two condition needs to be true
    print("a>5 and b>15")
elif b >= 5 or (c > 0 and d != "cat"):
    # complex samples
    print("b>=5 or (c>0 and d!='cat') True")
else:
    print("")

# III. while loop: repeat code when the condition holds true
x = 0
while x < 10:
    print("Do some task")
    x = x + 1  # increment counter to avoid infinite loop
    # x += 1 is same as x = x + 1
print("End")
#  lecture 3
#  I.calculation
a = 10
b = 3000
c = a + b  # variable c is also an int
print(c)  # Output:3010, integer addition: 10 + 3000 = 3010

a = 10.5
b = 300.56
c = a - b  # variable c is also a float
print(c)  # Output:-290.06, float subtraction: 10.5 - 300.56 = -290.06

a = True
b = False
c = a or b  # variable c is also now a bool
print(c)  # Output:True, logical OR: returns True if at least one operand is True

a = "My string"
b = "is text."
c = a + b  # variable c is also string
print(c)  # Output:My stringis text., + concatenates two strings without extra space

s = "Ganymede"
print(len(s))  # Output:8, len() returns the number of characters in the string

s = "Mercury"
print(s[:3])  # Output:Mer, slice [:3] takes characters at index 0, 1, 2

s = "Jupiter"
s2 = s[3:6].upper()  # upper fuction,"ITE"
# II. different tool methods
# Objects have methods– functions that work with/on the object’s data.
# Methods are accessed using the '.' operator.
# e.g. capitalize() is a method of the class str.
# e.g. float.is_integer() returns True if the number has no decimal places.

# str.count() : count occurrences of a substring
print(("Moon"+"Mars")[2:].count("o"))  # a.count(str) will count the number of str in a
# Output: 1

# str.isnumeric() : check if the character is numeric digit
print("Jupiter"[4].isnumeric())   # '0','1'...'9' return True, else return False
# Output: False

# str.capitalize() : make the first character uppercase, rest lowercase
s = "hello"
print(s.capitalize())
# Output: Hello

# float.is_integer() : check whether float has no fractional part
f1 = 12.0
f2 = 12.34
print(f1.is_integer())
# Output: True
print(f2.is_integer())
# Output: False

s2 = "!!!"
print((s.replace("l", s2[-2:])).count("!"))
# Output: 4
# III.Errors
try:  # The try block - code runs while watching for ANY thrown exceptions
    print(3/0)  # ZeroDivisionError: division by zero
    print(int("cat"))  # ValueError
    print(10 + "text")  # TypeError
except ZeroDivisionError:
    # Raised when dividing by zero
    print("Error – can’t divide by zero")
except ValueError:
    # Raised when value has correct type but invalid content, e.g. int("cat")
    print("Error – input not a number")
except TypeError:
    # Raised when operation uses incompatible types, e.g. 10 + "text"
    print("Error – wrong type used")
except Exception:
    # Catches every other exception we did not list above
    print("Arggg… unknown error thrown")
#  lecture 4
# I.1 array
my_list = [1, 100, 999]
for element in my_list:
    print(element)  # loop through each item inside the list and print it
# II.for loop
num = 0
for i in range(10):  # 0-9, runs 10 times
    for k in range(3, 12):  # 3-11, runs 9 times
        for l in range(3, 12, 2):  # 3,5,7,9,11, step size = 2
            num += 1  # 10 * 9 * 5 = 450 times total print calls
print(num)  # Output:450
print(list(range(6)))  # range(6) generates 0 to 5, converted to list [0,1,2,3,4,5]
# III.multi-dimensional array
a = [[2, 4], [3, 6], [4, 8]]  # nested list (list containing other lists)
b = a[1][1]  # access the 2nd inner list, then its 2nd element
print(b)  # output:6
c = ["2", "3", "4", "5", "6", "7"]
# IV. split and join 
d = "".join(c)  # join all string elements in c into one single string
print(d)  # output:234567

print([x+7 for x in range(5)])  # list comprehension: create new list [7, 8, 9, 10, 11]

s = "1.1,2.2,3.3"
parts = s.split(",")   # split the string at every comma, returns a list of substrings
print(parts)  # output:['1.1', '2.2', '3.3']
nums = [float(p) for p in parts]  # list comprehension: convert each string to float
print(nums)  # output:[1.1, 2.2, 3.3]
#  lecture 5
# I. imports
import math  # import Module .py file package math.sin() or math.cos() to use
from math import sin, pi # import specific functions; no need to write module name
from math import *  # import all functions in math; no module name needed, but imports everything
from matplotlib.pyplot import * # import all functions from pyplot module inside matplotlib package
# The objects entered should be ordered (positional arguments)
# II.functions
def square_and_cube(a):
    # local variable: variables created inside the function, only accessible inside the function
    c = 0  # c is a local var
    global b  # declare b as global variable
    return (a**2, a**3)  # return square and cube as a tuple

s, c = square_and_cube(3)  # unpack the returned tuple into two variables
# The objects entered can be casually ordered (keyword arguments)

def add_and_power(add1, add2, power):
    return (add1+add2)**power  # return (sum of two inputs) raised to the given power

add_and_power(power=2, add1=1, add2=3)  # keyword arguments, order can be arbitrary
l = [2,2,4,5,6,7]
# III.sort
# two sorting methods for lists
# .sort() modifies the original list in-place directly
# sorted() returns a new sorted list; you must assign it to overwrite the original
l.sort(reverse = True)
print(l)  # Output: [7, 6, 5, 4, 2, 2]
# sorted(list, reverse =(True/False), key = an element for sorting nested structures)
my_list = [3,2,7,7,6,1,4]
my_list1 = sorted(my_list,reverse=True)
print(my_list1)  # Output: [7, 7, 6, 4, 3, 2, 1]
my_list2 = sorted(my_list,reverse=False)
print(my_list2)  # Output: [1, 2, 3, 4, 6, 7, 7]


# lecture 6
# I.open and read the file
a_file = open("test.csv", "r")  # Open test.csv file in read mode

header = a_file.readline()     # Read the first line (column header) of the file
print(header)  # Print the header line

data = a_file.readlines()    # Read all remaining lines into a list, each line is a string
print("data" + str(data))  # Print the list of all data rows
# II.dictionary
my_dict = {"one":1, "two":2, "three":3}
print(my_dict["two"])  # Output: 2, access value by dictionary key
# III.deal with the data
# !important use strip to delete ' ' before or after the string like " a b "->"a b"
# .strip() default mode will split the str by '`\t`' `\n`、 `\r` and ' '
print("   hello   world\tfoo\nbar   ".split())
# output: ['hello', 'world', 'foo', 'bar']
info = {}  # Create empty dictionary, key: first column value, value: [second, third column]
print(data[1])
# make a list by a csv to a dictionary,
# para: ls is the list of csv by readlines all info contained
# lst is the list of csv by read first line


def dictify(ls, lst):
    # Create a empty dict
    my_dict = {}
    for i in lst:
        # set every column to initialize my_dict like this{"a":[],"b":[], ...}
        my_dict[i] = []
    # Split one row by comma, unpack into three variables
    a = 0
    for i in ls:  # loop every items in list
        l_1 = []  # initialize a recorder list
        l_1 = i.strip().split(",")
        print("l_1" + str(l_1))
        # !important deal with damaged files do not need in the exam please delete it 
        if l_1 == ['"']:
            continue
        n = 0
        for s in my_dict:
            # append the specific list in dict with variable
            my_dict[s].append(l_1[n])
            n += 1  # add 1 for the index for the next loop to get correct l[n] 
        a += 1
    return my_dict  # return the final dict
var1, var2, var3 = header.strip().split(",")  # Split header string by comma, unpack into three variables
new_list = [var1, var2, var3]
my_dict = dictify(data, new_list)  # Build new dict: header as key, whole column list as value
print(my_dict)  # Print the column-based dictionary
# IV.write to csv file
# Write to test.csv
from homework3 import result_lst
datalines = [line.strip()+" \n" for line in result_lst]
a = open("test2.csv", "w")  # open output file for writing
a.writelines(datalines)      # write all lines from list
a.close()
# V. close the file
a_file.close()  # Important: close the file (missing in original code!)
# lecture 7
import numpy as np
# I.make an np array and reshape a matrix
an_array = np.array([1, 4.3, 5, 8.4, 12.2])  # make array from a list
print(an_array)
a = np.array([1,2,3,4,5,6,7,8,9])
b = a.reshape(3,3)
print(b)
"""[[1 2 3]
 [4 5 6]
 [7 8 9]]"""# print it

# II.linspace and zeros
# linspace makes arrays of number sequences
print(np.linspace(0, 10, 21))

print(np.zeros(10))              # zeros makes arrays of zero values

print(an_array[3])               # indexing works
print(an_array[2:])              # as does slicing
# III.np statistic
# 1.min
arr = [1,2,3,4,5,6]
min_val = np.min(arr)
print(min_val)  # output:1

# 2.max
max_val = np.max(arr)
print(max_val)  # output:6

# 3. median
median_val = np.median(arr)
print(median_val)   # output:3.5

# 4. 1/4
q1_val = np.quantile(arr, 0.25)
print(q1_val)  # output:2.25

# 5. 3/4
q3_val = np.quantile(arr, 0.75)
print(q3_val)  # output:4.75

# 5. mean
mean_val = np.mean(arr)
print(mean_val)  # output:3.5

an_array = np.array([[1, 2, 3, 4],
[5, 6, 7, 8],
[9, 10, 11, 12]])
print(an_array[1:3, 0:2])
# output:[[ 5  6]
# [ 9 10]]
print(an_array[1][1])  # output:6
a = an_array
print(a)
a[1][2] = 100
print(an_array[1][2])  # output:100
# IV.copy()
# So copy the matrix should use .copy()
an_array = np.array([[1, 2, 3, 4],
[5, 6, 7, 8],
[9, 10, 11, 12]])
a = an_array.copy()
a[1][2] = 100
print(an_array[1][2])  # output:7
# V.do() somethings to the np array
a_array = np.array([1, 2, 3, 4])  # for timing functions
# do something rto each one of them in arrays
def do(a):
    return a**2/3 + 7
big_array = [float(do(value)) for value in a_array]
big_array = np.array(big_array)
print(big_array)
big_array = [[float(do(x)) for x in row] for row in an_array]
big_array = np.array(big_array)
print(big_array)
"""[[ 7.33333333  8.33333333 10.         12.33333333]
 [15.33333333 19.         23.33333333 28.33333333]
 [34.         40.33333333 47.33333333 55.        ]]
"""
big_array = np.array(big_array)
print(big_array)
# VI. +-*/ @ and other calculation of np array
# make test array - all shown on 1d array, works same on 2d or more
test_array = np.linspace(0, 100, 11)   # make [0 10 20 ... 100]

# conditional indexing
# basic conditions - used to filter an array by a condition
filtered_test_array = test_array[test_array >= 90]
print(filtered_test_array)  # now [90 100]


filtered_test_array_2 = test_array[test_array % 30 == 0]
# filtered_test_array_2 now [0 30 60 90]
print(filtered_test_array_2)


# filtering again with compound conditions
# note: 1. Use of | for 'or' (use & for and)
# num which test_array**2 < 200 or test_array > 85 will be preserved
# & will preserve the num meet (test_array**2 < 200) and (test_array > 85)
# note: 2. Brackets around separate conditions - required
filtered_test_array_3 = test_array[ (test_array**2 < 200)| (test_array > 85)]

# filtered_test_array_3 now [0 10 90 100]
print(filtered_test_array_3)


# conditional indices to left of = are used to set selected elements
test_array[test_array <= 30] = -1
# test_array now [-1 -1 -1 -1 40 50 ... 90 100]
print(test_array)


# vectorization - mathematical operations on all elements at once

# re-set test array
test_array = np.linspace(0, 100, 11)   # remake [0 10 20 ... 100]

# use maths on an array - affects the entire array
array_plus_one = test_array + 1       # makes [1 11 21 ... ]
print(array_plus_one)

# *=, /=, +=, -= all work too
test_array *= 5   # test_array now [0 50 100 ... 500]
print(test_array)

# add two arrays - adds elements separately
# arrays have to be the same size
test_array += np.linspace(0, 10, 11)
# test_array now [0 51 102 153 ... 459 510]
print(test_array)


# also works with /, -, *
# divide [0 1 2 .. 10] by [10 11 12 ... 20]
division_results = np.linspace(0, 10, 11) / np.linspace(10, 20, 11)
print(division_results)   # [0 0.909 0.167 0.231 ... 0.475 0.5]


# works with _some_ functions - they have to be vectorization-aware
print(np.sin(division_results))       # Prints sines of everything in array

# @ is X for matrix in math
a = np.array([[1,2,3],[4,5,6],[7,8,9]])
b = np.array([[1,2,3],[4,5,6],[7,8,9]]) + 1
c = a @ b
print(c)
# lecture 8
import matplotlib.pyplot as plt
import numpy as np
# I.bar(x, height, kwargs) and barh(y, width, kwargs)
# ! important the barh has no height but the width is equal and replace height of bar()
# ! important 'red' = "red" it doesn't matter
"""
color: single colour (or list of colours)e.g color = 'red'
edgecolor: single colour or list of colours for lines around the bars. e.g. edgecolor=”blue”
linewidth: the width of the lines (0 means no lines) – this can also be a list of values. e.g. linewidth=2
align =”center” – if this is specified the position values are the middle of each bar rather than an
edge
"""
# !important, all arguments which allow you enter a list []
#  can also allow tuple() into the matplotlib function parameter
# e.g.[1, 2, 3, 4, 5, 6] = (1, 2, 3, 4, 5, 6)
eight = [10, 20, 15]
bars = plt.barh([1, 2, 3, 4, 5, 6], [3,4,6,23,31,9], align='edge',
color='red', edgecolor="blue", linewidth=2, label=['10', '20', '15', '7', '8', '4'])
# This will show a small label on the side space of the chart
"""
bottom(0-1): position of bottom of chart. e.g bottom=0.2
top(0-1): position of top of chart. e.g top=0.95
left(0-1): position of left of chart
right(0.1): position of right of chart"""
# the graph will be 0.1 -0.9 from left to right and 0.1-0.9 from bottom to top
plt.subplots_adjust(bottom = 0.1,top = 0.9,left =0.1,right =0.9)
# II.plot(xdata,ydata,format, kwargs)
# fmt: [color][line][marker]; DO NOT mix marker/linestyle kwargs if using fmt
# color: b:blue,g:green,r:red,c:cyan,m:magenta,y:yellow,k:black,w:write
# Note that color can be 'r' or 'red' for red color
# line: - solid, -- dashed, -. dashdot, : dotted,  = none
# marker: . , o s ^ v < > * + x p P h H
# Extra: markersize, mec, mfc, mew are safe to add
"""markerfacecolor(num), markeredgecolor(num): colours of fill and outline (respectively)
for markers.
markeredgewidth(num): width for points, e.g. markeredgewidth=0
marker(str): symbol for marker (see online documentation) – or “None” for ‘no marker
s’.linewidth: width of line in points
linestyle(str): style of line, e.g. “-“ (solid), “–“(dashed), “-.” (dash-dotted),
“None” (a default line!!!!!important).color: colour of the line
label(str): text to use in the legend for this data series. Note that you have to
actually MAKE a legend
with the legend function, or you won’t see the label. e.g label=”2011 marks”"""
plt.plot([1,2,3,4,5,6],[2,4,6,7,9,12],'c', marker='o', linewidth=2,
markersize=10, label='f(x)',markeredgewidth=3,markerfacecolor='red',
markeredgecolor='green', linestyle='--')
# !important scattered point graph should do following:
plt.plot([1,2,3,4,5,6],[2,4,6,7,9,12],'x')
# III.text(x,y,fontsize:num, color(str):e.g.'black')
# text(2:num, 4:num, '(2,2)':str, fontsize:num, color(str):e.g.'black')
# This will write a text (2,2) in coordinate(2,4) text color is black, size = 11
plt.text(2, 4, '(2,2)', fontsize=11, color='black')
# IV.Set the title, x and y axis of the graph
# x and y will be the range of graph
plt.xlim(0, 7)
plt.ylim(0, 12)
# title(text, kwargs) will be the title of the graph
plt.title("Graph")
# x and y will be the text below the graph and left side of the graph
plt.xlabel("x")
plt.ylabel("y")
# insert a legend (example of each bar or lines)
plt.legend()
#  linestyle(str), linewidth(str), color(str): as for plot
#  zorder(num):
"""- picture：0
- patch：1
- lines：2
- ：2.01
- text：3
- graph-example：5"""
plt.grid(linestyle='--', linewidth=1, color='grey',zorder = 2.5)
# V.plt.xticks(ticks, labels,) and yticks
plt.xticks(ticks=[1,2,3,4,5,6,7], labels=["a","b","c","d","e","f","g"])
plt.yticks(ticks=[2,4,6,8,10,12,14], labels=["a","b","c","d","e","f","g"])
plt.show()

# VI.hist (data, kwargs)
"""bins(list/tuple or int): either a number of bins to use, or a list of bin ‘edge’ values.
E.g. bins = [10, 20, 30, 40, 50] will
result in 4 (not 5) bins, 10-20, 20-30, 30-40, 40-50. Values on an edge go into the upper bin (i.e. 20
goes in 20-30 not 10-20).
density: set to True to make a normalised histogram
(a probability distribution, with an integral of 1)
color(str)
edgecolor(str)
linewidth(num)
alpha(float0-1): transparency
"""
data = np.random.normal(0, 1, 100)  # 1000个正态随机数
plt.hist(data, bins=5, alpha=1, edgecolor='red', linewidth=1, density=True)
plt.show()

# V.pie(data, kwargs)
"""
explode[a list/tuple] same length of b
labels: a list of strings providing the labels for each wedge
colors[a list/tuple] same length of b:colours for pie slices
labeldistance[num]: label distance to center
rotatelabels[bool]: set to True to rotate each label angle
autopct[str]:%[]f.[]"%% for one % e.g. autopct=”%.1f%%” for 1 d.p.
percentages
"""
lst = [0.1]*6
b = [38, 20, 11, 8, 11, 12]
header =['Quartzite', 'Basalt', 'Granite', 'Schist', 'Gneiss', 'Limestone']
plt.pie(b, labels=header, explode = lst,autopct="%.2f%%", rotatelabels =True, labeldistance=1)
plt.show()

