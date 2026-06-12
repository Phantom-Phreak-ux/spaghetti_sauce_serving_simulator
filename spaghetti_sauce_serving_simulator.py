#Enmanuel Perez
#Lab 2
#Complete

# This program takes the number of servings from user and provides them with the number of ingredients per serving requested.

# Input the number of servings of spaghetti sauce

xservings= float(input('Enter the number of servings of spaghetti sauce you want to make? '))

# Initalize ingredients

tomato_sauce= 2
tomato_paste= 1/3
garlic= 2
oregano= 1

# Calculate number of ingredients per 1 serving

tomato_sauce= tomato_sauce /4
tomato_paste= tomato_paste /4
garlic= garlic /4
oregano= oregano / 4

# Calculating the amount of ingredients for xservings


tomato_sauce= tomato_sauce * xservings
tomato_paste= tomato_paste * xservings
garlic= garlic * xservings
oregano= oregano * xservings

# Display number of ingredients per xservings

print(f'To make {xservings: .1f} servings of sphagetti sauce, you will need:')
print(f' {tomato_sauce: .2f} cups of tomato sauce ')
print(f' {tomato_paste: .2f} cups of tomato paste ')
print(f' { garlic: .2f} cloves of garlic ')
print(f' {oregano: .2f} table spoons of oregano ')


    
    
