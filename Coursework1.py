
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


def transpose(square):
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
        
        elements = [k for k in range(n)]
        for i in range(n):
            if square[i][j] not in elements: #Checking the cost of each individual column
                continue
            else:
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
# if the cost has decreased. Note: cost = 0 --> correct latin square.

def solve_randomly(square: list):
    """
    This method of solving invloves selecting a random character (not a given) and randomising it within the list
    of elements corresponding to the order of the matrix. If the total cost is smaller or equal to the total cost of the
    square inputted into the function, then the square is replaced by the one with the 'improved' cost.
    """
    

    elements = [k for k in range(n)]
    
    random_row = rd.choice(elements)
    random_comumn = rd.choice(elements)

    new_square = copy.deepcopy(square)
    if GIVEN_SQUARE[random_row][random_comumn] == -1:
        new_square[random_row][random_comumn] = rd.choice(elements)


    if total_cost(new_square) <= total_cost(square):
        square = new_square

    return square



ran = 10000
l = []
l2 = []
l3 = []
p = 0
while total_cost(square) != 0:
    p += 1
    square = solve_randomly(square)
    l.append(cost(square))
    l2.append(total_cost(square))
    l3.append(cost(transpose(square)))
plt.plot(range(p), l, label="cost of square") 
plt.plot(range(p), l2, label="total cost of square") 
plt.plot(range(p), l3, label="cost of transposed square") 

print_square(square)
print("\n".join(str(square[i]) for i in range(n)))

plt.xlabel("Iterations")
plt.title("Score as we randomise one element")
plt.legend()
plt.show()



    

