
dep1_airport = ['BOH', 'boh', 'bournemouth', 'Bournemouth', 'Bournemouth International']
dep2_aiport = ['LPL', 'lpl', 'Liverpool John Lennon', 'liverpool john lennon']
airports = ['JFK','John F Kennedy', 'ORY', 'Paris-Only', 'MAD', 'Madrid-Barajas', 'AMS', 'Amsterdam Schiphol', 'CAI', 'Cairo International']
aircraft_type = {'mnb': [int(8), int(2650), int(180), int(8)], 'lnb': [int(7), int(5600), int(220), int(10)], 'mwb': [int(5), int(4050), int(406), int(14)]}
# the line above stores all of the data for the aircraft types e.g medium narrow body aircraft stores the 
# running cost per seat per 100 km which is 8, stored in int(8), and it goes for all the rest

# the distance between Liverpool John Lennon and all the others listed in the airports list in kilometers:
LPL_Dist = {'jfk': int(5326), 'ory': int(629), 'mad': int(1429), 'ams': int(524), 'cai': int(3776)}
# the distance between bournemouth aiport and all the others listed in the airpots list in kilometers
LIV_Dist = {'jfk': int(5486), 'ory': int(379), 'mad': int(1151), 'ams': int(489), 'cai': int(3584)}


def defineall(tair, ovsea, numfcseats, pfcseat, pstanseats, ukdep):
    calc = NotImplemented
    numof_stanardc_seats = NotImplemented
    checkDistance = False
    if tair == 'mnb' or tair == 'Medium Narrow Body' or tair== 'MNB': # checking what type of aircraft it is with 3 different accepted strings
        flightcost_perseat = aircraft_type['mnb'][0] # this value will be 8, it calls the value stored in aircraft type on what type of aircraft the user entered, in this case it's mnb
        numof_stanardc_seats = aircraft_type['mnb'][2] - int(numfcseats) * int(2) # standard class seats is the third value in aircraft type minus the number of first class seats multiplied by 2
        calc = calculation(ovsea, flightcost_perseat, numfcseats, pfcseat, numof_stanardc_seats, pstanseats, ukdep) # calling the calculation function, see below
        if calc != NotImplemented and calc != None and aircraft_type['mnb'][1] >= calc[0]:
            checkDistance = True
    elif tair == 'lnb' or tair == 'Large Narrow Body' or tair == 'LNB':
        flightcost_perseat = aircraft_type['lnb'][0] 
        numof_stanardc_seats = aircraft_type['lnb'][2] - int(numfcseats) * int(2)
        calc = calculation(ovsea, flightcost_perseat, numfcseats, pfcseat, numof_stanardc_seats, pstanseats, ukdep)
        if calc != NotImplemented and calc != None and aircraft_type['lnb'][1] >= calc[0]:
            checkDistance = True
    elif tair == 'mwb' or tair == 'Medium Wide Body' or tair == 'MWB':
        flightcost_perseat = aircraft_type['mwb'][0] 
        numof_stanardc_seats = aircraft_type['mwb'][2] - int(numfcseats) * int(2)
        calc = calculation(ovsea, flightcost_perseat, numfcseats, pfcseat, numof_stanardc_seats, pstanseats, ukdep) # calls the calculation function, see below
        print(calc, '1')
        if calc != NotImplemented and calc != None and aircraft_type['mwb'][1] >= calc[0]:
            checkDistance = True
            print('2')
    if checkDistance == True:
        checkDistance = False
        return calc


def calculation(ovsea,flightcost_perseat,numfcseats,pfcseat,numof_stanardc_seats,pstanseats, ukdeparture): # the calculation function with a lot of arguments from main.py
    intairport = loop_airportlist(ovsea) #it returns what airport the user has entered in if valid
    if ukdeparture == 'BOH':
        distance_of_airport = airport_distance_1(intairport) 
    elif ukdeparture == 'LPL':
        distance_of_airport = airport_distance_2(intairport)
    if distance_of_airport != NotImplemented and security(flightcost_perseat, numfcseats, pfcseat, numof_stanardc_seats, pstanseats) == True: # making sure the variable is valid 
        flightcost_perseat = flightcost_perseat * distance_of_airport / 100 # calculating the flight cost per seat
        flight_cost = flightcost_perseat * int(numfcseats) # calculating the total flight cost
        flight_income = int(numfcseats) * float(pfcseat) + int(numof_stanardc_seats) * float(pstanseats) # Calculating the total flight income
        print(flight_income, 'income', flight_cost, 'cost')
        flight_profit = flight_income - flight_cost # calculating the flight profit
        print(flight_profit, 'profit')
        return [distance_of_airport, flightcost_perseat, flight_cost, flight_income, flight_profit]


#The first two functions loop the two dep list in the top 2 lines and returns the value True if the user entered any of those shown in the list in the departure airport entry
def loop_list_dep1(ukdepair):
    for x in dep1_airport:
        if x == ukdepair:
            return True

def loop_list_dep2(ukdepair):
    for x in dep2_aiport:
        if x == ukdepair:
            return True

# looping through the list stored in airports to see if the user has entered in any of them that is shown in the list and return whatever valid airport they put
def loop_airportlist(intairport):
    for v in(airports):
        if intairport == v:
            return intairport

#this function will take in what the user has entered in the airport they plan to travel to which is the variable intairport
# it will then compare it to the valid airports that are exactly in the airports list and return the value
def airport_distance_1(intairport):
    distance = NotImplemented
    if intairport == 'JFK' or intairport == 'John F Kennedy':
        distance = LIV_Dist['jfk']
    elif intairport == 'ORY' or intairport == 'Paris-Only':
        distance = LIV_Dist['ory']
    elif intairport == 'MAD' or intairport == 'Madrid-Barajas':
        distance = LIV_Dist['mad']
    elif intairport == 'AMS' or intairport == 'Amsterdam Schiphol':
        distance = LIV_Dist['ams']
    elif intairport == 'CAI' or intairport == 'Cairo International':
        distance = LIV_Dist['cai']
    print(distance,'distance')
    return distance

def airport_distance_2(intairport):
    distance = NotImplemented
    if intairport == 'JFK' or intairport == 'John F Kennedy':
        distance = LPL_Dist['jfk']
    elif intairport == 'ORY' or intairport == 'Paris-Only':
        distance = LPL_Dist['ory']
    elif intairport == 'MAD' or intairport == 'Madrid-Barajas':
        distance = LPL_Dist['mad']
    elif intairport == 'AMS' or intairport == 'Amsterdam Schiphol':
        distance = LPL_Dist['ams']
    elif intairport == 'CAI' or intairport == 'Cairo International':
        distance = LPL_Dist['cai']
    print(distance,'distance')
    return distance

def security(flight_cost_perseat,numfirstcseats, pricefirstcseat, numofstandardc_seats, priceofstandardc_seats):
    if int(numofstandardc_seats) / 2 - int(numfirstcseats) * 2 > 0:
        print(int(numofstandardc_seats) / 2 - int(numfirstcseats) * 2, 'the thing to calculate if first class seats ')
        return True
    else: return 'TMFCS' # too many first class seats

