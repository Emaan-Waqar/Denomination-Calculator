

import tkinter as tk
from tkinter import messagebox
def calculate_denomination():
  try:
    amount=int(entry.get())
    denoms=[2000,500,200,100,50,20,10,5,2,1]
    result=""
    for d in denoms:
      count=amount//d
      if(count>0):
        result+=f"{d} x {count}\n"
      amount%=d
    output.delete("1.0",tk.END)
    output.insert(tk.END,result)
  except:
    messagebox.showerror("Invalid Input","Please Enter a Valid Input")
      
    
window=tk.Tk()
window.title("Denomination Calculator")
window.geometry("300x350")
tk.Label(window,text="Enter the amount",font=("Arial",12)).pack(pady=5)
entry=tk.Entry(window,font=('Arial',12))
entry.pack(pady=5)
tk.Button(window,text="Calculate",font=('Arial',12),command=calculate_denomination).pack(pady=10)
output=tk.Text(window,height=12,width=25,font=("Arial",12))
output.pack(pady=5)
window.mainloop()
