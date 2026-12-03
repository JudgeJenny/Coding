#####################################
# There's a list of IDs of gizmos, contraptions and apparatuses.
# Find the three most common IDs in the input list and multiply them together.
# Find the three least common IDs in the input list and multiply them together.
#####################################

def create_dictionaries(IDs):
    # Make a list of dictionaries from a list of IDs and how many times they appear
    unique_IDs = {ID for ID in IDs}
    gadgets = []
    for ID in unique_IDs: gadgets.append({"ID": ID, "amount": IDs.count(ID)})
    return gadgets

def find_most_common(gadgets, IDs):
    most_common_IDs = []
    unique_amounts = {IDs.count(ID) for ID in IDs}
    unique_amounts = [amount for amount in unique_amounts]
    unique_amounts.sort(reverse=True)

    while len(most_common_IDs) < 3:
        for amount in unique_amounts:
            for gadget in gadgets:
                if gadget.get("amount") == amount: most_common_IDs.append(gadget.get("ID"))
                    
    print(f"The three most common IDs are {most_common_IDs[0]}, {most_common_IDs[1]}, and {most_common_IDs[2]}.")
    print("Multiplied together is", most_common_IDs[0]*most_common_IDs[1]*most_common_IDs[2])

def find_least_common(gadgets, IDs):
    least_common_IDs = []
    unique_amounts = {IDs.count(ID) for ID in IDs}

    while len(least_common_IDs) < 3:
        for amount in unique_amounts:
            for gadget in gadgets:
                if gadget.get("amount") == amount: least_common_IDs.append(gadget.get("ID"))
                    
    print(f"The three least common IDs are {least_common_IDs[0]}, {least_common_IDs[1]}, and {least_common_IDs[2]}.")
    print("Multiplied together is", least_common_IDs[0]*least_common_IDs[1]*least_common_IDs[2])

# Get the input and turn it into numbers
with open('input.txt', 'r') as file:
    IDs = [int(line.strip()) for line in file]

# Put the input into key value pairs
gadgets = create_dictionaries(IDs)

# Part 1 - find the most common IDs
find_most_common(gadgets, IDs)

# Part 2 - find the least common IDs
find_least_common(gadgets, IDs)
