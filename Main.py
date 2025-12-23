import tkinter as tk
import time
from datetime import datetime
#create main window
root=tk.Tk()
root.title("Live Digital Clock")
root.geometry("400x200")
root.resizable(True,True)
root.config(bg="#1e1e2f")#background color
#create and style labels
time_label=tk.Label(root,font=("Arail",40,"bold"),fg="#00ffcc",bg="#1e1e2f")
time_label.pack(pady=20)
date_lable=tk.Label(root,font=("Arial",16,"bold"),fg="#ffffff",bg="#1e1e2f")
date_lable.pack()
#function to update time every second 
def update_time():
    current_time=time.strftime("%I:%M:%S %p")#12 hour format with AM/PM
    current_date=datetime.now().strftime("%A, %d %B %Y")#Day, Date Month Year
    time_label.config(text=current_time)
    date_lable.config(text=current_date)
#the following line schedule the function to run again after 1000 miliseconds(1 second)
    root.after(1000,update_time)
update_time() #start the clock
root.mainloop() #run the GUI loop