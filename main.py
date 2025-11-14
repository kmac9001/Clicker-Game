#launch the ui and coordinate other modules(?)

from tkinter import *
import random


root = Tk()
root.title("Clicker Game")
root.geometry("640x480")
root.minsize(500,300)

text1 = Label(root, text="Proto build")
text1.place(x=0,y=0)

#point and point modifiers
global points
global added
global multed

#auto points
global auto_clicks
global auto_click_interval

#upgrade costs
global added_cost
global multed_cost
global ac_cost
global aci_cost

#value definitions
points = 0
added = 0
multed = 1

auto_clicks = 0
auto_click_interval = 10000

added_cost = 10
multed_cost = 20
ac_cost = 40
aci_cost = 60

points_desc = Label(root, text="Points:")
points_desc.place(relx=0,rely=.10)

points_text = Label(root, text="0", justify="left")
points_text.place(relx=.1,rely=0.1)

big_button_frame = Frame(root, bg="blue")
big_button_frame.place(relheight = .5, relwidth = .5, relx = .25, rely = .25)

def increase_points():
    global points
    global added
    global multed
    
    points += (1 + added) * multed
    
    points_text.config(text=str(points))
    
more_points = Button(big_button_frame, text="Points", command=increase_points, font=("Courier", 20))
more_points.place(relheight=1, relwidth=1, x=0,y=0)

def shop_window():
    global points
    global shop_points_text
    global win
    
    win = Toplevel()
    win.wm_title("Shop")
    win.minsize(600,100)    

    shop_points_desc = Label(win, text="Points:")
    shop_points_desc.place(x=10,y=10)

    shop_points_text = Label(win, text=str(points), justify="left")
    shop_points_text.place(x=60,y=10)
    
    buy_added_desc_text = "Cost = "+ str(added_cost)
    buy_added_desc = Label(win, text=buy_added_desc_text)
    buy_added_desc.place(x = 10, y = 60)
    
    buy_multed_desc_text  = "Cost = "+ str(multed_cost)
    buy_multed_desc = Label(win, text=buy_multed_desc_text)
    buy_multed_desc.place(x=100, y = 60)
    
    buy_auto_num_desc_text = "Cost = " + str(ac_cost)
    buy_auto_num_desc = Label(win, text=buy_auto_num_desc_text)
    buy_auto_num_desc.place(x=220, y=60)
    
    buy_auto_int_desc_text = "Cost = " + str(aci_cost)
    buy_auto_int_desc = Label(win, text=buy_auto_int_desc_text)
    buy_auto_int_desc.place(x=320,y=60)
    
    def buy_add_click():
        
        global points
        global added
        global added_cost
        
        if(points >= added_cost):
            points -= added_cost
            added += 1
            added_cost = added_cost + int(added_cost*1.2)
        
            badtt = "Cost = " + str(added_cost)
            buy_added_desc.config(text=badtt)
        
    buy_added_button = Button(win, text="Buy +1 click", command=buy_add_click)
    buy_added_button.place(x = 10, y = 35)
    
    def buy_mult_click():
        
        global points
        global multed
        global multed_cost
        
        if(points >= multed_cost):
            points -= multed_cost
            multed += 1
            multed_cost = multed_cost + int(multed_cost*1.3)
        
            bmdtt = "Cost = " + str(multed_cost)
            buy_multed_desc.config(text=bmdtt)
            
    buy_multed_button = Button(win, text="Buy +100% clicks", command=buy_mult_click)
    buy_multed_button.place(x=100,y=35)
    
    def buy_auto_click():
        
        global auto_clicks
        global points
        global ac_cost
        
        if(points >= ac_cost):
            points -= ac_cost
            auto_clicks += 1
            ac_cost = ac_cost + int(ac_cost*1.6)
            
            acdt = "Cost = " + str(ac_cost)
            buy_auto_num_desc.config(text=acdt)
            
    buy_auto_click_button = Button(win, text="Buy auto click", command=buy_auto_click)
    buy_auto_click_button.place(x=220,y=35)
    
    def buy_auto_interval():
        
        global auto_click_interval
        global points
        global aci_cost
        
        if(points >= aci_cost):
            points -= aci_cost
            if((auto_click_interval - int(auto_click_interval/5))>=1):
                auto_click_interval = auto_click_interval - int(auto_click_interval / 5)
            aci_cost = aci_cost + int(aci_cost*2)
            
            acidt = "Cost = " + str(aci_cost)
            buy_auto_int_desc.config(text=acidt)
            
    buy_auto_click_interval_button = Button(win, text = "Buy faster auto click", command=buy_auto_interval)
    buy_auto_click_interval_button.place(x=320,y=35)
    
    
    def wref():
        global points
        shop_points_text.config(text=str(points))
        root.after(10, wref)
    
    wref()
        
    
shop_button = Button(root, text="Shop", command=shop_window)
shop_button.place(relx=.75, rely=.1)

def auto_points():
    global auto_clicks
    global auto_click_interval
    
    for x in range(auto_clicks):
        increase_points()
        
    root.after(auto_click_interval, auto_points)
    
    
    
def rref():
    global points
    
    points_text.config(text=str(points))
    root.after(10, rref)
    
            
rref()
auto_points()
root.mainloop()