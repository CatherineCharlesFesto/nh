from tkinter import *
window=Tk()
window.title("Product Calculator")
window.geometry("300x200")


label_num1 = Label(window, text="Enter first number:")
label_num1.pack()

entry_num1 = Entry(window)
entry_num1.pack()

label_num2 = Label(window, text="Enter second number:")
label_num2.pack()

entry_num2 = Entry(window)
entry_num2.pack()

# Create a button to trigger the calculation
calculate_button = Button(window, text="Calculate Product",)
calculate_button.pack(pady=10)


window.mainloop()

        
