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
    for i in ls:  # loop every items in list
        l_1 = []  # initialize a recorder list
        try:
            l_1 = i.strip().split(",")
        except:
            if i.strip().split(",") == "":
                continue
            else:
                print("Error")
        n = 0
        for s in my_dict:
            # append the specific list in dict with variable
            my_dict[s].append(l_1[n])
            n += 1  # add 1 for the index for the next loop to get correct l[n]
    return my_dict  # return the final dict

# open two files


SilurianTrilobites = open("SilurianTrilobites.csv", "r")
SilurianIntervals = open("SilurianIntervals.csv", "r")
# get the header of two files
s1, s2, s3, s4 = SilurianTrilobites.readline().strip().split(",")
si1, si2, si3 = SilurianIntervals.readline().strip().split(",")
# change the column name simplier
s1, s2, s3, s4 = "s1", "s2", "s3", "s4"
# get dictionary of two files
SilurianTrilobites_dict = dictify(SilurianTrilobites.readlines(), [s1, s2, s3,
s4])
SilurianIntervals_dict = dictify(SilurianIntervals.readlines(), [si1, si2, si3])
print(SilurianTrilobites_dict)
print(SilurianIntervals_dict)

# get a interval available list for further justify
all_interval = SilurianIntervals_dict["Interval"]

# This is for rejecting all not in requirement list
# para: (name, genus, int1, int2) = different information of a certain gene
# int1 -> early_interval, int2 -> late_interval


def reject(name, genus, int1, int2):
    # loop all character in the name
    # justify whether or not they are alphabetical
    for i in name.strip().split()[0]:
        num = ord(i)
        if 97 > num > 90 or num > 122 or num < 65 and num != 32:
            return True
    # return the reject = True, When the genus is not 'species'or 'genus'
    if genus != 'species' and genus != 'genus':
        return True
    # return True when interval 1 is not in the listed interval
    # and interval 1 is not in the listed interval and it is not \n
    if not ((int1 in all_interval) and (int2.strip() in all_interval or
    int2.strip() == "")):
        return True
    return False
# find the min_ma and max_ma interval of the parameter interval


def find_int(interval):
    if interval.strip() not in all_interval:
        return "", ""
    n = 0
    a, b = 0, 0
    for i in all_interval:
        if i == interval.strip():
            a = SilurianIntervals_dict["max_ma"][n]
            b = SilurianIntervals_dict["min_ma"][n]
        n += 1
    return a, b
# a list will record


result_lst = []
# a index recorder for obtaining the information in following loop
index = 0
# loop the name to find all info of the certain name
for name in SilurianTrilobites_dict["s1"]:
    # get all other info from SilurianTrilobites_dict
    genus = SilurianTrilobites_dict["s2"][index]
    int1 = SilurianTrilobites_dict["s3"][index]
    int2 = SilurianTrilobites_dict["s4"][index]
    # index will be add 1 for each loop time
    index += 1
    if reject(name, genus, int1, int2):
        continue
    a, b = find_int(int1)
    c, d = find_int(int2)
    # when there is a late interval the min one will be reset
    if d != "":
        b = d
    result_lst.append(f"{name.strip().split()[0]}" +
    f" {str(a).strip()} {str(b).strip()}")
# comprehension tostrip newlines
# also has to add a newline again before I can write it back
datalines = [line.strip()+" \n" for line in result_lst]
print(datalines)
a = open("test.txt", "w")  # open output file for writing
a.writelines(datalines)      # write all lines from list
a.close()                    # ... and close it
SilurianTrilobites.close()
SilurianIntervals.close()   # close the file we have opened