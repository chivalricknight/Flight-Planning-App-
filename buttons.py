import tkinter
from tkinter.constants import END; from main import submitfunction; 

def ClearButtonFunc():
    uk_entry.delete(0,END)
    oversea_entry.delete(0,END)
    tof_aircraft.delete(0,END)
    num_firstc_seats.delete(0, END)
    pfirstclass_seat.delete(0,END)
    pstandard_seat.delete(0,END)
    
app = tkinter.Tk()

widthof_entryand_label = .28

uk_entry = tkinter.Entry(app, font=40) #entry of the UK airport
uk_entry.place(relx=0, rely=.1, relwidth=widthof_entryand_label, relheight=.1) # relx and rely is the position of the entry

uk_label = tkinter.Label(app, font='BOLD', text='UK Departure Airport') #UK label stating this is the deperature fill out box
uk_label.place(relwidth=widthof_entryand_label, relheight=0.08)

oversea_entry = tkinter.Entry(app, font=40) # entry of the oversea airport
oversea_entry.place(relx=.45, rely=.1,relwidth=widthof_entryand_label, relheight=.1)

oversea_label = tkinter.Label(app, font='BOLD', text='Oversea airport') #Oversea label stating this is the oversea airport fill out box
oversea_label.place(relx=.45, relwidth=widthof_entryand_label, relheight= 0.08)

tof_aircraft = tkinter.Entry(app, font=40) # type of aircraft entry 
tof_aircraft.place(relx=0, rely= 0.35, relwidth=widthof_entryand_label, relheight=.1) # aircraft entry size and position

tof_aircraft_label = tkinter.Label(app, font='BOLD', text='Type of aircraft')
tof_aircraft_label.place(rely=0.25, relwidth=widthof_entryand_label, relheight=0.08)

num_firstc_seats = tkinter.Entry(app, font=40) # the number of first class seats entry
num_firstc_seats.place(relx=0.45, rely=0.35, relwidth=widthof_entryand_label, relheight=.1)

num_firstc_seats_label = tkinter.Label(app, font='BOLD', text='Number of first class seats') # the label of the number of first class seats
num_firstc_seats_label.place(rely=0.25, relx=0.45, relheight=0.08, relwidth=widthof_entryand_label)

pfirstclass_seat = tkinter.Entry(app, font=40) #the entry of the price of the first class seat
pfirstclass_seat.place(rely=0.6, relheight=.1, relwidth=widthof_entryand_label)

pfirst_seat_label = tkinter.Label(app,font='BOLD', text='Price of the first class seat' ) # the label of the price of the first class seat
pfirst_seat_label.place(rely=0.5, relheight=0.08, relwidth=widthof_entryand_label)

pstandard_seat = tkinter.Entry(app, font=40) # the entry box for the price of a standard seat
pstandard_seat.place(rely=0.6, relx=0.45, relheight=0.1, relwidth=widthof_entryand_label)

pstand_seat_label = tkinter.Label(app, font='BOLD', text='Price of a standard seat') # the label for the price of a standard seat
pstand_seat_label.place(rely=0.5, relx=0.45, relheight= 0.08, relwidth=widthof_entryand_label)

SubmitButton = tkinter.Button(app, text='Submit', font=40, command=lambda: submitfunction(uk_entry.get(), oversea_entry.get(), tof_aircraft.get(), num_firstc_seats.get(), pfirstclass_seat.get(), pstandard_seat.get()))
SubmitButton.place(rely=.75,relx=0.45, relheight=0.08, relwidth=.3)
#The two lines above create the submit button and position it; all the code after command basically gets all the data from everything that has been entered in the entry boxes
# the lambda is like temporary memory, meaning everything in the entry boxes is re-defined everytime you click the submit button

ClearButton = tkinter.Button(app, text='Clear', font=40, command=lambda: ClearButtonFunc())
ClearButton.place(rely=.75, relx=0.1, relheight=0.08, relwidth=.3)

distance_of_airports_label = tkinter.Label(app,font=('Courier',8), text='Distance: ')
distance_of_airports_label.place(rely=0.1, relx=0.73, relheight=0.03, relwidth=widthof_entryand_label)

flight_cost_perseat_label = tkinter.Label(app,font=('Courier',7), text='Flight cost per seat: ')
flight_cost_perseat_label.place(rely=0.15, relx=0.73, relheight=0.03, relwidth=widthof_entryand_label)

flight_cost = tkinter.Label(app,font=('Courier',8), text='Flight cost: ')
flight_cost.place(rely=0.2, relx=0.73, relheight=0.03, relwidth=widthof_entryand_label)

flight_income = tkinter.Label(app,font=('Courier',8), text='Flight Income: ')
flight_income.place(rely=0.25, relx=0.73, relheight=0.03, relwidth=widthof_entryand_label)

flight_profit_label = tkinter.Label(app,font=('Courier',8),text='Flight profit: ')
flight_profit_label.place(rely=0.3, relx=0.73, relheight=0.03, relwidth=widthof_entryand_label)

app.title('Flight details')
app.geometry('700x600')
app.mainloop()

