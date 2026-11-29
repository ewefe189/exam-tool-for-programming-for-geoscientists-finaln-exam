import matplotlib.pyplot as plt
import time
"""Clarification: This function is modified from homework3 that
I submited to ESESIS
Something I modify to make it to be used in more occasion:
# This is for dealing with some destroyed file
if l_1 == ['"']:
    continue
additional argument:  auto_convert
# This for user to choose whether or not converting numbers to their proper type
# proper type includes int and float
if auto_convert:
    # The numbers in the list which originally in str type will be
    # converted to int and float based on their form
    try:
        if float(l_1[n]).is_integer():
        my_dict[s].append(int(l_1[n]))
else:
        my_dict[s].append(float(l_1[n]))
    except ValueError:
        my_dict[s].append(l_1[n])
original time: The work submission time in ESESIS
modified time: 24/11/2026

"""
"""place:route = r"C:\\Users\\HI\\Desktop\\codes\\instruction\\tool.py"
"""
# make a list by a csv to a dictionary,
# para: ls is the list of csv by readlines all info contained
# lst is the list of csv by read first line
# When auto_convert is true, all numbers in str form
# will be convert to integral and float


def dictify(ls, lst, auto_convert):
    # Create a empty dict
    my_dict = {}
    for i in lst:
        # set every column to initialize my_dict like this{"a":[],"b":[], ...}
        my_dict[i] = []
    # Split one row by comma, unpack into three variables
    for i in ls:  # loop every items in list
        l_1 = []  # initialize a recorder list
        l_1 = i.strip().split(",")
        # print("l_1" + str(l_1))
        # This if statement is for dealing with some damaged files
        # It might be useless here, but doesn't matter
        """This is difference from homework3"""
        if l_1 == ['"']:
            continue
        n = 0
        for s in my_dict:
            # append the specific list in dict with variable
            # the auto_covert will convert all numbers present in list to their
            # proper type,so the dictionary generated can be graphed immediately
            if auto_convert:
                # The numbers in the list which originally in str type will be
                # converted to int and float based on their form
                try:
                    if float(l_1[n]).is_integer():
                        my_dict[s].append(int(l_1[n]))
                    else:
                        my_dict[s].append(float(l_1[n]))
                except ValueError:
                    my_dict[s].append(l_1[n])
            else:
                my_dict[s].append(l_1[n])
            n += 1  # add 1 for the index for the next loop to get correct l[n]
    return my_dict  # return the final dict
"""Clarification: This function all written by me in after-class free time
All things the function do is some easy and basic things, fetch data from
original csv file, use dictify() above to process the data or just return raw
one.
written time: 24/11/2026
"""
"""place:route = r"C:\\Users\\HI\\Desktop\\codes\\instruction\\tool.py"
"""

# This is used for fetch all data from a csv file
# rename_column can be a list if you want to rename the column of csv to what
# you want in the returned dictionary.
# para: file_name: str, rename_column(None/list), auto_convert: boolean
# Is_dict will determine the form that function return
# When true a dict {col1:, col2 , col3......} will be returned
# When false, a 1-dimension raw array will be returned ['row 1', 'row 2',...]
# Also the file_header will also be returned as second var when Is_dict = false


def get_data_from_csv(file_name, rename_column, auto_convert, Is_dict):
    # set an initial data dictionary
    data = {}
    # check the str to confirm the csv file is on
    if ".csv" not in file_name:
        print("Error, no csv file detected")
        return ValueError
    # open and read the data from csv file
    file = open(file_name, "r")
    # read the headline
    file_header = file.readline().strip().split(",")
    # read other lines
    file_data = file.readlines()
    # The columns can be renamed if you don't want the column names from the csv
    # enter None to clarify that you don't want to rename the column
    if Is_dict and rename_column is None:
        data = dictify(file_data, file_header, auto_convert)
    elif Is_dict:
        data = dictify(file_data, rename_column, auto_convert)
    # If you want raw data, Is_dict = False will do
    else:
        n = 0
        # It will use strip to clear all data then return
        for i in file_data:
            file_data[n] = i.strip()
            n += 1
        # modified in 27/11/2026, return both file_data and file_header
        return file_data, file_header
    # close the file
    file.close()
    return data
# This function is only for bar, barh and plot chart adjust
# This is allowed argument
# grid_style: dict, title: str/dict, xlim/ylim: list/others
# (others will not limit the boundary),  xlabel, ylabel:dict/str
"""Clarification: This is a function made in test.py for the past paper 2024Q5
and it was created and moved to tool.py as other tool function in 29/11/2026
so it is a re-use of prevariously made code. Who created it? I myself(not AI)
write and test it based on some python instruction for different kwargs used in
plt matplotlib.pyplot functions, but in debug step and further concern,
some proper AI instruction is asked"""



def quick_graph(grid_style, title, xlim, ylim, xlabel, ylabel, xticks, yticks):
    # For kwargs, we have '--' for default mode when
    # key "linestyle" not be found, and also all the common used kwargs is in
    # the grid(), title(), xlim(), ylim(), xlabel(), ylabel(), and the default
    # value are all set.e.g.grid_style.get("color", 'grey') will find the color
    # by the key"color", when it successsfully get it by key, the value will be
    # the function user entered value, but when it fail to get it by key,
    # the default value 'grey' will be used, all other kwargs are the same as
    # the color kwarg.
    # Write the grid for the graph
    plt.grid(linestyle=grid_style.get("linestyle", '--')
    , color=grid_style.get("color", 'grey'))
    # Write the title for the graph, when it is dict, default value is on
    # and the kwarg in the dict will be detected and used, others will be
    # in the default mode,
    if type(title) is dict:
        plt.title(title.get("text", 'title'),
    weight=title.get("weight", 'bold'),
    fontsize=title.get("fontsize", 16),
    pad=title.get("pad", 12),
    color=title.get("color", "black"),
    loc=title.get("loc", "center"))
    # but when it is a str, only the str will be entered into the argument for
    # the title function in plt to write the title
    else:
        plt.title(title)
    # please note that, if a non list object entered, the function will assume
    # the user do not need limit for x or y axis
    # but when a list entered, the xlim[0] will be the minimum, xlim[1] will be
    # the maximum, as the same as ylim[0], ylim[1].
    # set xlim and ylim
    if type(xlim) is list:
        plt.xlim(xlim[0], xlim[1])
    if type(ylim) is list:
        plt.ylim(ylim[0], ylim[1])
    # when xlabel is a dict, it will use the get function of dict as the title
    # function do as above comment for title said
    # write xlabel for the graph
    if type(xlabel) is dict:
        plt.xlabel(xlabel.get("text", 'x'),
    weight=xlabel.get("weight", 'bold'),
    fontsize=xlabel.get("fontsize", 12),
    color=xlabel.get("color", "black"),
    labelpad=xlabel.get("labelpad", 5),
    loc=xlabel.get("loc", "center"))
    # when it is not a dict, function will assume it as a str
    # and enter it to the plt xlabel() function to
    # draw x-label for the graph as above comment for title said
    else:
        plt.xlabel(xlabel)
    # write y-label for graph, as comment above as x-label
    if type(ylabel) is dict:
        plt.ylabel(ylabel.get("text", 'y'),
    weight=ylabel.get("weight", 'bold'),
    fontsize=ylabel.get("fontsize", 12),
    color=ylabel.get("color", "black"),
    labelpad=ylabel.get("labelpad", 5),
    loc=ylabel.get("loc", "center"))
    # write y-label for graph, as comment above as x-label
    else:
        plt.ylabel(ylabel)
    # adjust xticks based on argument requirement
    if type(xticks) is dict:
        plt.xticks(rotation=xticks.get("rotation", 60),
    fontweight=xticks.get("weight", 'normal'),
    ha=xticks.get("ha", "center"),
    va=xticks.get("va", "center"),
    color=xticks.get("color", "black"))
    else:
        plt.xticks(rotation=60)
    # adjust yticks based on argument requirement
    if type(yticks) is dict:
        plt.yticks(rotation=yticks.get("rotation", 0),
    fontweight=yticks.get("weight", 'normal'),
    ha=yticks.get("ha", "center"),
    va=yticks.get("va", "center"),
    color=yticks.get("color", "black"))
    else:
        plt.yticks(rotation=0)
    # make the graph fit the picture
    plt.tight_layout()
    # show the drawed graph
    plt.show()