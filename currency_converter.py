def curr_to_dollar(country_name):
    with open("currency.txt") as f:
        data = f.readlines()

    Currencydict = {}
    for line in data:
        parsed = line.split(" ")   
        Currencydict[parsed[0]] = parsed[3]
    
    return Currencydict[country_name]

def dollar_to_curr(country_name):
    with open("currency.txt") as f:
        data2 = f.readlines()

    Countrydict = {}
    for line in data2:
        parsed = line.split(" ")   
        Countrydict[parsed[0]] = parsed[2]
    
    return Countrydict[country_name]

def country(country_name):
    with open("currency.txt") as f:
        data = f.readlines()

    Count_Curr = {}
    for line in data:
        parsed = line.split(" ")
        Count_Curr[parsed[0]] = parsed[1] 

    return Count_Curr[country_name]

ch = 'y'
while (ch!='n'):
    print("WELCOME TO CURRENCY CONVERTER!")
    choice = input("For Dollar to Other Currency conversion, Press D\nPress C othervise: ")

    match choice:
        case 'D': 
            country_name = input("Which Country's currency do you choose? ")
            print(f"1 {country_name} {country(country_name)} = {curr_to_dollar(country_name)} Dollars")
            ch=input("Do you want to continue? (y/n)\n")
        case 'C':
            country_name = input("Which Country's currency do you choose? ")
            print(f"1 Dollar = {dollar_to_curr(country_name)} {country_name} {country(country_name)}")
            ch=input("Do you want to continue? (y/n)\n")