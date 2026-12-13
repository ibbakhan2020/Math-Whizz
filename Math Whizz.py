import tkinter
import tkinter.messagebox
import random
from tkinter import font
clicks = 0

screen = tkinter.Tk()

screen.minsize(300,260)

num1 = random.randint(1, 10)
num2 = random.randint(1, 10)

product = num1 * num2

def check_product():
    guess = answer.get()
    guess = int(guess)

    if guess > product:
        tkinter.messagebox.showinfo("Wrong", "Your Guess is too High")
    if guess < product:
        tkinter.messagebox.showinfo("Wrong", "Your Guess is too Low.")
    if guess == product:
        tkinter.messagebox.showinfo("Correct", "Good job!")


def give_hints():
    global clicks
    clicks += 1
    if clicks == 1:
        question_label.config(text="Guess the product between " + str(num1) + " and Num2")
        tkinter.messagebox.showinfo("Hint 1", "Here is your first hint")
    if clicks == 2:
        question_label.config(text="Guess the product between " + str(num1) + " and " + str(num2))
        tkinter.messagebox.showinfo("Hint 2", "Here is the 2nd number")
    if clicks > 2:
        tkinter.messagebox.showinfo("Error: Too much hints", "There are no hints left")

label = tkinter.Label(screen, text="Math Whizz", font= font.Font(size=30))
label.pack()

question_label = tkinter.Label(screen, text= "Guess a the product between Num1 and Num 2?")
question_label.place(x= 20, y=70)
answer = tkinter.Entry(screen, width=20)
answer.place(x=20, y=100)

btn_hint = tkinter.Button(screen, text="Hint", bg= "red", fg="white", width= 10, height= 4, command=give_hints)
btn_hint.place(x=175, y= 175)

btn_answer = tkinter.Button(screen, text= "Ok", command=check_product)
btn_answer.place(x=150, y=100)

screen.mainloop()
