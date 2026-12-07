from tkinter import Entry, Tk,Label,Button ,END ,messagebox
import json 
import random 

CARDS_FILE = "cards.json"
Current_QUESTION = "",
Current_ANSWER = "",
SCORE = 0

#setup window
window = Tk()
window.title("Welcome to FlashCards Game!")
window.geometry("480x520")
window.config(bg="#2b2b2b")
#make function add cards 
def Add_card():
    Question=Question_entry.get().strip()
    Answer=Answer_entry.get().strip()

    if len(Question) == 0 or len(Answer) == 0:
        messagebox.showwarning(title="Missing Data",message="Please Enter both answer and question first!")
        return
    new_data={
        Question: Answer
    }
    try:
        with open(CARDS_FILE,"r",encoding="utf-8") as file:
            data=json.load(file)
    except FileNotFoundError:
        with open(CARDS_FILE,"w",encoding="utf-8") as file:
            json.dump(new_data,file,indent=4,ensure_ascii=False)
       # messagebox.showwarning(title="File Not Found ",message="No saved words yet! Please add words first.")
    else:
        data.update(new_data)
        with open(CARDS_FILE,"w",encoding="utf-8") as file:
            json.dump(data,file,indent=4,ensure_ascii=False)
            Question_entry.delete(0,END)
            Answer_entry.delete(0,END)
            messagebox.showinfo(title ="Saved  ",message=f"Saved card '{Question}' successfully!")

#function to next cards 
def next_card():
    global Current_QUESTION , Current_ANSWER
    try:
        with open (CARDS_FILE,"r",encoding="utf-8")as file:
            data=json.load(file)

    except FileNotFoundError :
        messagebox.showwarning(title="No Cards ",message="No flashcards found! Please add a card first .")

    else :
        questions = list(data.keys())
        Current_QUESTION= random.choice(questions)
        Current_ANSWER=data[Current_QUESTION]
        card_label.config(text=f"What is the answer for : {Current_QUESTION}?")
        User_answer_entry.delete(0,END)

#function to check answer
def check_answer():
    global SCORE 
    if Current_QUESTION == "":
        messagebox.showwarning(title="No Question ",message="Please click 'New Question' to get a question first!")
        return
    user_answer=User_answer_entry.get().strip().lower()
    if len(user_answer) == 0:
        messagebox.showwarning(title="Missing Answer",message="Please enter your answer first!")
        return
    if user_answer == Current_ANSWER.strip().lower():
        SCORE +=1
        messagebox.showinfo(title="Correct!", message="Your answer is correct!")
        score_label.config(text=f"Your Score is: {SCORE}")
    else:
        messagebox.showwarning(title="Incorrect!", message=f"Your answer is incorrect!\n The correct answer is: {Current_ANSWER}")
    next_card()

section_label = Label(window, text="Add a New Flashcard  " ,font=("Arial",20),fg="#3b00fe",bg="black")
section_label.pack(pady=10)

#question label and entry

Question_label = Label(window, text="Question or English Word: " ,font=("Arial",16),fg="#ff8104",bg="black")
Question_label.pack(pady=10)
Question_entry =Entry(window , width =25,font =("Arial",13),bg="#FFFFFF",fg="black")
Question_entry.pack(pady=5)

#answer label and entry

Answer_label = Label(window, text="Correct Answer or Meaning: " ,font=("Arial",16),fg="#0afe3f",bg="black")
Answer_label.pack(pady=10)
Answer_entry =Entry(window , width =25,font =("Arial",13),bg="#ffffff",fg="black")
Answer_entry.pack(pady=5)

#save button
save_button = Button(window  , text ="Save Now ",font =("Arial ",16),bg="#19f512",fg="white",command= Add_card,cursor="hand2")
save_button.pack(pady=10)
#divider label
divider_label = Label(window, text="------------------- OR -------------------" ,font=("Arial",16),fg="#ffffff",bg="black")
divider_label.pack(pady=10)

#Score label and entry
score_label = Label (window , text = "Your Score is:",font =(("Arial", 16)),fg="#ffffff",bg="black")
score_label.pack(pady=10)
#card label and entry
card_label = Label (window , text = "Click 'New Question' to start!",font =(("Arial", 16)),fg="#ffffff",bg="black")
card_label.pack(pady=5)
User_answer_entry = Entry(window , width =25,font =("Arial",13),bg="#ffffff",fg="black")
User_answer_entry.pack(pady=10)

check_button= Button(window, text="Check Answer",font=("Arial",13),bd=5,bg="#15e86d",command=check_answer)
check_button.place(x=100,y=470)

next_button= Button(window, text="New Question ",font=("Arial",13), bd=5,bg="#8c9d42",command=next_card)
next_button.place(x=300,y=470)


window.mainloop()
