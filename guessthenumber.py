import tkinter as tk
import random
secret=random.randint(1,100)
#window=tk.tk()
guess=input("enter a number:")
if(guess==secret):
    print("correct!")
else:
    print("incorrect")
print("correct is secret")
    
