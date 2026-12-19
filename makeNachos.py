import pyinputplus as pyin #imported the module as allis

#========================
# INGREDIENT PRICES
#========================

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

EXTRAS ={
    'Loaded': 2.99,
    'Plain': 0.00
}

#========================
# CUSTOMER ORDER
#=======================

print('🌮 WELCOME TO NACHO MAKER! 🌮\n')


# TODO: Using 'inputMenu()' for chip type.
chipType = pyin.inputMenu(['Yellow','White','Blue'],caseSensitive= False,prompt='Pick a chip type: \n')


# TODO: Using 'inputMenu()' for the protein type.
proteinType = pyin.inputMenu(['Ground Beef', 'Diced Steaks','Grilled Chicken','Tofu'],numbered= True,prompt='Pick a protien: \n')


# TODO: Using 'inputYesNO()' to ask if they want cheese .
cheeseWanted = pyin.inputYesNo(prompt='Would you like cheese? (yes/no):')

# TODO: if yes using 'inputMenu()' to ask the for a certain cheese type.
cheeseType = None

if cheeseWanted == 'yes':
    cheeseType = pyin.inputMenu(['Con Queso','Blanco Queso','Organic Queso'],numbered=True,prompt='What tyoe if cheese would you like?\n')


# TODO: Using 'inputYesNO()' to ask if they want it loaded or plain .
extra = pyin.inputMenu(['Loaded','Plain'],numbered=True,prompt='Would like Loaded or Plain nachos?\n')


# TODO: Using 'inputInt()' to ask how many nachos plates they want . Make sure number is 1 or more.
numberofplates = pyin.inputInt(prompt='How many nachos plates you want? ',min=1)

# TODO: Come up with prices for each of these options , and have it display a total cost after the user enters their selections. 

#===========================
#  PRICE CALCULATIONS
#===========================

#Retrieve the price from dictionaries
chipPrice = CHIPS[chipType]

proteinPrice = PROTEIN[proteinType]

extraPrice = EXTRAS[extra]


# Calculate cheese price
cheesePrice = 0

if cheeseWanted == 'yes':
    cheesePrice = CHEESE[cheeseType]

# Calculate price for one plate
platePrice = (chipPrice + proteinPrice + cheesePrice + extraPrice)

# Calculate total order price
totalCost = platePrice * numberofplates


#===========================
# CUSTOMER RECEIPT
#===========================

print('\n============ NACHO Receipt==========')

print(f"Chips: {chipType} - ${cheesePrice:.2f}")

print(f"Protein: {proteinType} - ${proteinPrice:.2f}")

if cheeseWanted == 'yes':
    print(f'Cheese: {cheeseType} - ${cheesePrice}')
else:
    print('Cheese: None')

print(f'Style: {extra} - ${extraPrice:.2f}')
print('---------------')
print(f'Price per plate: ${platePrice:.2f}')
print(f'Number of plates: {numberofplates}')
print(f'TOTAL COST: ${totalCost:.2f}')
print('=========================================')
print('\nThank you for ordering!')




