import settings; import buttons

def submitfunction(ukdep, ovsea, tair, numfcseats, pfcseat, pstanseats): # these variables in the brackets are what the user has entered in order of what was put in the submit button function in buttons.py
    main_calculations = NotImplemented
    if settings.loop_list_dep1(ukdep) == True: # if the airport is from bournemouth then
        ukdep = 'BOH'
        main_calculations = settings.defineall(tair, ovsea, numfcseats, pfcseat, pstanseats, ukdep) # the single function that has all the calculations done, check settings
    elif settings.loop_list_dep2(ukdep) == True: # if the airport is from liverpool john lennon then
        ukdep = 'LPL'
        main_calculations = settings.defineall(tair, ovsea, numfcseats, pfcseat, pstanseats, ukdep)
    print(main_calculations, 'main calculations')
    return initiateDataText(main_calculations)

def initiateDataText(DATA):
    buttons.distance_of_airports_label.configure(text='Distance: '+ str(DATA[0]) + 'km')
    buttons.flight_cost_perseat_label.configure(text='Flight cost per seat: ' + '£' + str(DATA[1]))
    buttons.flight_cost.configure(text='Flight cost: '  + '£' + str(DATA[2]))
    buttons.flight_income.configure(text='Flight income: '  + '£' +str(DATA[3]))
    buttons.flight_profit_label.configure(text='Flight profit: '  + '£' + str(DATA[4]))
