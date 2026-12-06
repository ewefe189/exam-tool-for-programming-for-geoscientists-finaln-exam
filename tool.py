import matplotlib.pyplot as plt
"""AI using announcement: For all functions that clarify I write it before the
class exam, AI might be only used during the earlier development
of these functions before this class exam. During debugging step,
boarding the application of the function and comment making,
some proper AI suggestion is applied, No AI tool used in this class test.
All question logic written in exam is my own work.
I promise that I obey the rules of this class test whole time.
Also, all the record of the tool functions or code I will used in final exam
can be found in Github in my private account, and the repository is
https://github.com/ewefe189/exam-tool-for-programming-for-geoscientists-finaln-exam
but it will need a verification code to sign in new devices,
so if anything you need to check my github account, I will help
I set the repository to private to prevent other students to look that
might cause plagarism problems.
"""
"""Clarification: This function is modified from homework3 that
I submitted to ESESIS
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
original form: The work submission time in ESESIS
It is modified after the first submission
"""
"""place:route = r"C:\\Users\\HI\\Desktop\\codes\\instruction\\tool.py"
"""
# convert a list from a csv to a dictionary


def dictify(ls: list, lst: list, auto_convert: bool) -> dict:
    """
    This is for transfering a list from a csv to a dictionary

    Args:
        ls: This is the list of file data, please note that only one dimensional
        array can be supported.
        lst: This is the list of the header, and it is used for generating keys 
        for the returned dict, please note that only one dimensional
        array can be supported.
        auto_convert: This is a bool switch to determine whether numbers in str 
        will be converted to int or float form in the returned list
    returns:
        The return will be a dict, which is a processed dict of all the data
        from the csv file, in a row of csv,
        we have index, student number, and grade for a particular student.
        example:
        enter ls=['1,200001,79,A*', '2,200002,43,D', '3,200003,66,A'], set
        auto_convert to True, lst=['index', 'student number', 'grade', 'level']
        return
        {'index':[1,2,3],'student number':
        [200001,200002,200003],grade:[79,43,66], level:['A*','D','A']},
        which means in the csv file, When auto_convert is False:
        return
        {'index':['1','2','3'], 'student number':
        ['200001','200002','200003'], grade:['79','43','66'],
        level:['A*','D','A']}
    """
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
"""Clarification: This function is pre-written by me in after-class free time
before the class test,This is used to fetch data from original csv file,
use dictify() above to process the data or just return raw one.
it is a use of pre-written code from tool.py
place:route = r"C:\\Users\\HI\\Desktop\\codes\\instruction\\tool.py"
"""
# This is used for fetch all data from a csv file


def get_data_from_csv(file_name: str,
    rename_column: list | None,
    auto_convert: bool,
    Is_dict: bool) -> dict | tuple[list, list]:
    """
        This is for fetching data from a csv file, the use dictify function to 
        transform the data to a dict, you can also choose to return a raw list
        by set Is_dict to False.

        Args:
            file_name: The file name should contain '.csv' at the end of the
            string and the function will read the string to find the csv in you
            laptop.
            rename_column: This is the list of the header, and it is used for
            generating keys for the returned dict, please note that only one
            dimensional array can be supported, and when Is_dict = False, this
            argument will not be used, because the function no longer need to
            generate keys the dict returned, and it return a list instead.
            auto_convert: This is a bool switch to determine whether numbers in
            str will be converted to int or float form in the returned list
            Is_dict: set true to require the function return a list, while False
            will return a tuple(list, header)instead
        returns:
            The return will be a dict, which is a processed dict of all the data
            from the csv file, in a row
            of csv,we have index, student number, and grade for a particular
            student. Or if Is_dict = False, a raw list from the csv will be
            returned.
        examples:
            e.g.enter file_name = "students_grades.csv" it will find the file
            in your laptop, In the csv we have
            index   student number   grade  level
               1      200001           79     A*
               2      200002           43     D
               3      200003           66     A
            will return{'index':[1,2,3],'student number':
            [200001,200002,200003],grade:[79,43,66], grade:['79','43','66']},
            or ['1,200001,79,A*', '2,200002,43,D', '3,200003,66,A'] when
            Is_dict = False
        """
    # set an initial data dictionary
    data = {}
    # check the str to confirm the csv file is on
    if ".csv" not in file_name:
        print("Error, no csv file detected")
        return None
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
        # close the file
        file.close()
        # modified in 27/11/2026, return both file_data and file_header
        return file_data, file_header
    # close the file
    file.close()
    return data
# This function is only for bar, barh and plot chart adjust
"""Clarification: This is a function for all past paper 2024Q5, 2025, 2025resit
and I created and moved to tool.py as a tool function
it is a use of pre-write code by me.
place:route = r"C:\\Users\\HI\\Desktop\\codes\\instruction\\tool.py
"""



def quick_graph(grid_style: dict | None,
                title: dict | str,
                xlim: list | None,
                ylim: list | None,
                xlabel: dict | str | None,
                ylabel: dict | str | None,
                xticks: dict | int | float | None,
                yticks: dict | int | float | None):
    """
        This is a quick graph function for deal with all graph format problems
        please note that the function can only work when matplotlib.pyplot is
        imported.
        Args:
            grid_style: This is used for generate grid for a bar, barh, plot
            graph, please set it to None when you need pie chart
            title: This is for write the title for a chart, it cannot be set
            to None, because all graph need one
            xlim: This is used for limit the x value in a garph, and it is only
            used for bar, barh, plot graph, not pie, please enter None for
            pie chart. Please note it only support a one dimensional list with
            two number, which the first means low limit, the second means high
            limit.
            ylim: This is used for limit the y value in a graph, and it is only
            used for bar, barh, plot graph, not pie, please enter None for
            pie chart. Please note it only support a one dimensional list with
            two number, which the first means low limit, the second means high
            limit.
            xlabel: This is used for write the x value in a garph, and it is only
            used for bar, barh, plot graph, not pie, please enter None for
            pie chart.
            ylabel: This is used for limit the y value in a garph, and it is only
            used for bar, barh, plot graph, not pie, please enter None for
            pie chart.
            xticks: set your xticks for bar, barh, plot graph, not pie,
            please enter None for pie chart. When enter a number int or float
            , this will used to set the commonly used rotation value
            yticks: set your yticks for bar, barh, plot graph, not pie,
            please enter None for pie chart. When enter a number int or float
            , this will used to set the commonly used rotation value
        returns:
            no returns
    """
    # For all kwargs, we have default mode when we cannot get info from it from
    # given dict, all kwargs we check from the dict from arguments are commonly
    # used kwargs for following functions from matplotlib.pyplot
    # grid(), title(), xlim(), ylim(), xlabel(), ylabel(), xticks()
    # e.g. in plt.grid(linestyle=grid_style.get("linestyle", '--')
    #    , color=grid_style.get("color", 'grey'))
    # The grid_style will be a dict, then the code will use get() from dict
    # to find the key in dict which is Kwargs in plt.grid(), when fail to find
    # default value '--' will be used.all other, dict argument will be processed
    # in the same way in all matplotlib function used in this function
    # almost all argument can be set to None for the plt function not to run
    # especially in pie chart, it don't need many of the plt function to format
    # the graph.
    # Write the grid for the graph, when it is dict, for None, we don't run it
    if type(grid_style) is dict:
        plt.grid(linestyle=grid_style.get("linestyle", '--')
        , color=grid_style.get("color", 'grey'))
    # Write the title for the graph, when it is dict
    if type(title) is dict:
        plt.title(title.get("text", 'title'),
    weight=title.get("weight", 'bold'),
    fontsize=title.get("fontsize", 16),
    pad=title.get("pad", 12),
    color=title.get("color", "black"),
    loc=title.get("loc", "center"))
    # When it is a str, we will write it in the simpliest way in plt.title
    else:
        plt.title(title)
    # we will only set a xlim or ylim when a list entered.
    # It will use the first number in list as minimum, second as maximum
    if type(xlim) is list:
        plt.xlim(xlim[0], xlim[1])
    # ylim as same as xlim
    if type(ylim) is list:
        plt.ylim(ylim[0], ylim[1])
    # write xlabel for the graph
    if type(xlabel) is dict:
        plt.xlabel(xlabel.get("text", 'x'),
    weight=xlabel.get("weight", 'bold'),
    fontsize=xlabel.get("fontsize", 12),
    color=xlabel.get("color", "black"),
    labelpad=xlabel.get("labelpad", 5),
    loc=xlabel.get("loc", "center"))
    # when it is a str, we will write the label in the simpliest way plt.xlabel
    elif type(xlabel) is str:
        plt.xlabel(xlabel)
    # the y_label will be the same as xlabel
    if type(ylabel) is dict:
        plt.ylabel(ylabel.get("text", 'y'),
    weight=ylabel.get("weight", 'bold'),
    fontsize=ylabel.get("fontsize", 12),
    color=ylabel.get("color", "black"),
    labelpad=ylabel.get("labelpad", 5),
    loc=ylabel.get("loc", "center"))
    # write y-label for graph, as comment above as x-label
    elif type(ylabel) is str:
        plt.ylabel(ylabel)
    # adjust xticks based on argument requirement
    if type(xticks) is dict:
        plt.xticks(rotation=xticks.get("rotation", 60),
    fontweight=xticks.get("weight", 'normal'),
    ha=xticks.get("ha", "center"),
    va=xticks.get("va", "top"),
    color=xticks.get("color", "black"))
    elif type(xticks) is float or type(xticks) is int:
        plt.xticks(rotation=xticks)
    # adjust yticks based on argument requirement
    if type(yticks) is dict:
        plt.yticks(rotation=yticks.get("rotation", 0),
    fontweight=yticks.get("weight", 'normal'),
    ha=yticks.get("ha", "right"),
    va=yticks.get("va", "center"),
    color=yticks.get("color", "black"))
    elif type(yticks) is float or type(yticks) is int:
        plt.yticks(rotation=yticks)
    # make the graph fit the picture
    plt.tight_layout()
    # show the drawed graph
    plt.show()
# This will write the processed data into a txt file for checking.
"""Clarification: This function is copied from tool.py pre-written by me 
place:route = r"C:\\Users\\HI\\Desktop\\codes\\instruction\\tool.py
I write it in free time for writing dict or list to a txt file
"""


def write_txt(txt_name: str | None, data: list | dict, space: str):
    """
        This will write the processed data into a txt file for checking.
        Args:
            txt_name: This is for open a named file or create a new file use
            the given name, If enter None, the default name 'test.txt' will be
            generate.
            data: When data is a list, the function will write them line by line
            using the third argument space between data in same row, please note
            only one dimensional array is supported, and each object in argument
            should be str, which represent every row in csv file. When data is
            a dict, The function will directly convert them to str then print.
            space: the space is used for replacing ',' in each line in given
            list.
        returns:
            no returns
    """
    # When data is dict, process it as said above
    if type(data) is dict:
        # open a file, when txt_name is None, use defalut name "test.txt"
        # else use the given name
        file = open("test.txt" if txt_name is None else txt_name, "w")
        # write the data into the file
        file.write(str(data))
        # close the file
        file.close()
    else:
        # convert the data into a two demensional array
        data_row = [i.strip().split(',') for i in data]
        # set a loop index
        n = 0
        # copy a piece of data for further processing
        data_copy = []
        # loop all list element in the two demensional array
        for i in data_row:
            # make them into a row again
            data_copy.append(space.join(i) + '\n')
            # index plus 1 for each loop
            n += 1
        # open a file, when txt_name is None, use defalut name "text.txt"
        # else use the given name
        file = open("text.txt" if txt_name is None else txt_name, "w")
        # write the data into the file
        for i in data_copy:
            file.write(i)
        # close the file
        file.close()
