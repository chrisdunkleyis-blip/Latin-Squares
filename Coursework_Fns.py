
import random as rd
import copy
import matplotlib.pyplot as plt

with open(input("Enter Matrix file: "), "r") as f:
    line = f.readline().split()
    n = int(line[0]) #Gives us the order of the matrices.
    
    square = []
    #adding in our givens
    givens = 0
    for i in range(n):
        line = f.readline().split()
        row = []
        for j in range(n):            
            row.append(int(line[j]))
            if int(line[j]) != -1:
                givens += 1
        square.append(row)
print("There are", n, "rows and columns")
print("There are", givens, "givens")


def transpose(square: list):
    """
    This function 'transposes a matrix'. i.e. changes each row into a column and vice versa
    """

    square_transposed = []
    for j in range(n):
        row = []
        for i in range(n):
            row.append(square[i][j])
        square_transposed.append(row)

    return square_transposed


GIVEN_SQUARE = copy.deepcopy(square) #Saving the values for use in our solving functions.


def cost(square: list):
    """
    Calculates the number of elements missing in each column and returns the total.
    """
    
    total_cost = 0
    for j in range(n):
        
        elements = list(range(n))
        for i in range(n):
            if square[i][j] in elements: #Checking the cost of each individual column
                elements.remove(square[i][j])
    
        total_cost += len(elements)

    return total_cost



def total_cost(square: list):
    """
    Returns the cost of the transposed matrix and the original matrix.
    This is essentially the total elements missing in a given matrix.
    """

    return cost(square) + cost(transpose(square))




#now we can make it look much nicer
def print_square(square: list):
    """
    This function prints the matrix in a neat format. It replaces the non given values, which are originally '-1'
    on the matrices obtained from the files inputted, and shows a dot ('.') instead for less confusion. 
    If the square given is one with zero givens, it will return the root solution.
    """
    

    if cost(GIVEN_SQUARE) == (n*n): #The matrix is only consisting of -1 as entries

        root_solution = []
        for i in range(n):
            row = []
            for j in range(n):
                row.append((i + j) % n)
            root_solution.append(row)

        for row in root_solution:
            nice_row = [str(entry) for entry in row]
            print(" |".join(f"{entry:>3} " for entry in nice_row))
        print("This is the Root Solution")
    else:    
        for row in square:
                nice_row = ["." if entry == -1 else str(entry) for entry in row]
                print(" |".join(f"{entry:>3} " for entry in nice_row))
        print("Your Matrix!")
    
    print("File is read correctly")
#note: the dot's value is still -1, this was simply just for presentation







#Now using the cost function, and when it is not equal to zero, choose a random character (not a given) to randomise. Then check
# if the cost has decreased. Note: total_cost = 0 --> correct latin square.

def solve_randomly(square: list):
    """
    This method of solving invloves selecting a random character (not a given) and randomising it within the list
    of elements corresponding to the order of the matrix. If the total cost is smaller or equal to the total cost of the
    square inputted into the function, then the square is replaced by the one with the 'improved' cost.
    """
    elements = [k for k in range(n)]

    while total_cost(square) != 0:

        random_row = rd.choice(elements)
        random_comumn = rd.choice(elements)

        new_square = copy.deepcopy(square)
        if GIVEN_SQUARE[random_row][random_comumn] == -1:    
            new_square[random_row][random_comumn] = rd.choice(elements)
            if rd.random() < 0.001:
                square = new_square
            if total_cost(new_square) <= total_cost(square):
                square = new_square
                

    return square


def initialise_square(square: list):

    
    empty_rows = []

    for i in range(n):
        row = [j for j in range(n)]
        empty_positions = []
        for j in range(n):
            if square[i][j] != -1:
                row.remove(square[i][j])
            else:
                empty_positions.append(j)

        empty_rows.append(empty_positions)
    
        for p in range(len(empty_positions)):
            square[i][empty_positions[p]] = row[p]

    return square, empty_rows






def solve_initialised(square: list):

    square, empty_rows = initialise_square(square)

    passes = 0
    while cost(square) != 0:
        
        passes += 1

        if passes  == 500:
            print("Failed at cost:", cost(square))
            return None
        
        for i in range(n):
            for a in range(len(empty_rows[i])):
             for b in range(a + 1, len(empty_rows[i])):

                j1 = empty_rows[i][a]
                j2 = empty_rows[i][b]

                old_cost = cost(square)

                square[i][j1], square[i][j2] = square[i][j2], square[i][j1]

                new_cost = cost(square)

                if new_cost > old_cost:
                    square[i][j1], square[i][j2] = square[i][j2], square[i][j1]

   
    return square





def remove_prop(square: list, p: float):


    if not 0 <= p <= 1:
        raise ValueError

    square_1 = copy.deepcopy(square)

    probability_of_removal = 1 - p
    for i in range(n):
        for j in range(n):
            if rd.random() <= probability_of_removal:
                square_1[i][j] = -1

    return square_1





            