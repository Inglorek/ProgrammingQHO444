import matplotlib.pyplot as plt

def display_line(x,y):
    """display the line"""
    plt.plot(x,y)
    # Open the window with the finished plot
    plt.show()


def run_task1():
    """Crete the data for task 1 """
    x_values = [1,2,3,4,5]
    y_values = [1,4,9,16,25]
    display_line(x_values,y_values)


run_task1()

def small():
    """Plot small square as red dot"""
    x = [4,6,6,4,4]
    y = [4,4,6,6,4]
    plt.plot(x, y, 'ro:')

def medium():
    """Plot medium square as red dot"""
    x = [2,8,8,2,2]
    y = [2,2,8,8,2]
    plt.plot(x, y, 'gs--')


def large():
    """Plot large square as red dot"""
    x = [0,10,10,0,0]
    y = [0,10,10,0,0]
    plt.plot(x, y, 'bp-')


def run_task2():
    """Draw all three squares on one plot and display them """
    small()
    medium()
    large()
    # Show once, after all three squares have been added to the same plot
    plt.show()


run_task2()

