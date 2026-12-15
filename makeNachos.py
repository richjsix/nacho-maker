import pyinputplus as pyin #imported the module as allis


# TODO: Using 'inputMenu()' for chip type.
chipType = pyin.inputMenu(['Yellow','White','Blue'],caseSensitive= False,prompt='Pick a chip: ' '\n')
print(chipType)

# TODO: Using 'inputMenu()' for the protein type.
proteinType = pyin.inputMenu(['Ground Beef', 'Diced Steaks','Grilled Chicken','Tofu'],numbered= True,prompt='Pick a protien''\n')
print(proteinType)

# TODO: Using 'inputYesNO()' to ask if they want cheese .
cheeseWanted = pyin.inputYesNo(prompt='Would you like cheese: \n')

# TODO: if yes using 'inputMenu()' to ask the for a certain cheese type.
cheeseType = pyin.inputMenu()

# TODO: Using 'inputYesNO()' to ask if they want it loaded or plain .

# TODO: Using 'inputInt()' to ask how many nachos plates they want . Make sure number is 1 or more.

# TODO: Come up with prices for each of these options , and have it display a total cost after the user enters their selections. 
CHIPS = {
    'Yellow': 3.99,
    'White': 4.50,
    'Blue': 5.50
}

PROTEIN ={
    'Ground Beef': 7.99,
    'Diced Steaks': 9.99,
    'Grilled Chicken': 6.99,
    'Tofu': 5.99
}

CHEESE ={
    'Con Queso': 1.99,
    'Blanco Queso':2.50,
    'Organic Queso': 3.10
}


#logic to add dictionary to pick from
#checkchips = pyin.inputMenu(list(CHIPS.keys()),prompt='Choose the cheese: \n')
#print(f'Price: ${CHIPS[checkchips]}')
