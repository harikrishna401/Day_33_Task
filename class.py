##import numpy as np
##
##arr = np.arange(1, 11)
##print("Array:", arr)
##

##import numpy as np
##
##arr = np.array([10, 20, 30, 40, 50])
##
##mean = np.mean(arr)
##median = np.median(arr)
##std = np.std(arr)
##
##print("Mean:", mean)
##print("Median:", median)
##print("Standard Deviation:", std)

##import numpy as np
##random_numbers = np.random.rand(10)
##print("Random Numbers:", random_numbers)


##import numpy as np
##
##arr = np.array([1, 2, 3, 4, 5, 6])
##
##reshaped = arr.reshape(2, 3)
##
##print("Original Array:", arr)
##print("Reshaped Array:\n", reshaped)

##import numpy as np
##
##arr = np.array([5, 10, 2, 8, 15])
##
##print("Maximum:", np.max(arr))
##print("Minimum:", np.min(arr))

##
##import numpy as np
##
##zeros = np.zeros(5)
##ones = np.ones(5)
##
##print("Zeros Array:", zeros)
##print("Ones Array:", ones)

##import matplotlib.pyplot as plt
##
##months = ["Jan","Feb","Mar","Apr"]
##sales = [100,150,200,180]
##
##plt.plot(months, sales)
##
##plt.show()

import matplotlib.pyplot as plt
##students = ["Ram","Sita","John"]
##marks = [85,90,78]
##
##plt.bar(students, marks)
##
##plt.show()
##
##height = [150,160,170,180]
##weight = [50,60,70,80]
##
##plt.scatter(height, weight)
##
##plt.show()


##ages = [18,19,20,21,22,22,23,24]
##
##plt.hist(ages)
##
##plt.show()

##x = [1,2,3]
##y = [2,4,6]
##
##plt.plot(x,y,label="Line")
##
##plt.title("Simple Graph")
##plt.xlabel("X Axis")
##plt.ylabel("Y Axis")
##plt.legend()
##
##plt.show()

##x = [1,2,3]
##
##y1 = [2,4,6]
##y2 = [1,3,5]
##
##plt.plot(x,y1,label="Line1")
##plt.plot(x,y2,label="Line2")
##
##plt.legend()
##plt.show()

##x = [1,2,3]
##y = [2,4,6]
##
##plt.plot(x,y,color="red",marker="o")
##
##plt.grid(True)
##
##plt.show()

##import pandas as pd
##
##data = {
##    "Name": ["Ram", "Sita", "John", "Asha"],
##    "Marks": [85, 90, 78, 88]
##}
##
##df = pd.DataFrame(data)
##
##df["Grade"] = ["A", "A+", "B", "A"]
##
###print(df)
#sorted_df = df.sort_values(by="Marks")

#print(sorted_df)
#

##from tkinter import *
##
##root = Tk()
##
##root.title("My Window")
##root.geometry("300x200")
##
##root.mainloop()

##from tkinter import *
##
##root = Tk()
##
##label = Label(root,text="Hello Tkinter")
##label.pack()
##
##button = Button(root,text="Click Me")
##button.pack()
##
##root.mainloop()

##from tkinter import *
##
##def add():
##    result.set(float(e1.get()) + float(e2.get()))
##
##def sub():
##    result.set(float(e1.get()) - float(e2.get()))
##
##def mul():
##    result.set(float(e1.get()) * float(e2.get()))
##
##def div():
##    result.set(float(e1.get()) / float(e2.get()))
##
##root = Tk()
##
##e1 = Entry(root)
##e2 = Entry(root)
##
##e1.pack()
##e2.pack()
##
##result = DoubleVar()
##
##Button(root,text="Add",command=add).pack()
##Button(root,text="Sub",command=sub).pack()
##Button(root,text="Mul",command=mul).pack()
##Button(root,text="Div",command=div).pack()
##
##Label(root,textvariable=result).pack()
##
##root.mainloop()

##from tkinter import *
##
##root = Tk()
##
##Label(root,text="Username").pack()
##Entry(root).pack()
##
##Label(root,text="Password").pack()
##Entry(root,show="*").pack()
##
##Button(root,text="Login").pack()
##
##root.mainloop()

##from tkinter import *
##from tkinter import messagebox
##
##def show():
##    messagebox.showinfo("Message","Button Clicked")
##
##root = Tk()
##
##Button(root,text="Click",command=show).pack()
##
##root.mainloop()

##from tkinter import *
##
##root = Tk()
##
##text = Text(root,height=5,width=30)
##text.pack()
##
##root.mainloop()

##from tkinter import *
##
##root = Tk()
##
##text = Text(root)
##text.pack()
##
##root.mainloop()

##from tkinter import *
##
##root = Tk()
##
##menu = Menu(root)
##root.config(menu=menu)
##
##filemenu = Menu(menu)
##menu.add_cascade(label="File",menu=filemenu)
##
##filemenu.add_command(label="New")
##filemenu.add_command(label="Open")
##
##root.mainloop()

##import sys
##from PyQt5.QtWidgets import QApplication,QWidget
##
##app = QApplication(sys.argv)
##
##window = QWidget()
##window.setWindowTitle("PyQt Window")
##window.resize(300,200)
##
##window.show()
##
##sys.exit(app.exec_())

##from PyQt5.QtWidgets import QApplication,QWidget,QPushButton,QLabel
##import sys
##
##app = QApplication(sys.argv)
##
##window = QWidget()
##
##label = QLabel("Hello",window)
##label.move(100,50)
##
##button = QPushButton("Click",window)
##button.move(100,100)
##
##window.show()
##
##sys.exit(app.exec_())

##from PyQt5.QtWidgets import *
##import sys
##
##app = QApplication(sys.argv)
##
##window = QWidget()
##
##layout = QVBoxLayout()
##
##layout.addWidget(QLabel("Username"))
##layout.addWidget(QLineEdit())
##
##layout.addWidget(QLabel("Password"))
##layout.addWidget(QLineEdit())
##
##layout.addWidget(QPushButton("Login"))
##
##window.setLayout(layout)
##window.show()
##
##sys.exit(app.exec_())

##from PyQt5.QtWidgets import *
##import sys
##
##def clicked():
##    label.setText("Button Clicked")
##
##app = QApplication(sys.argv)
##
##window = QWidget()
##
##button = QPushButton("Click")
##label = QLabel("Hello")
##
##button.clicked.connect(clicked)
##
##layout = QVBoxLayout()
##layout.addWidget(label)
##layout.addWidget(button)
##
##window.setLayout(layout)
##window.show()
##
##sys.exit(app.exec_())

import nltk
from nltk.tokenize import word_tokenize

text = "Natural Language Processing is interesting"

words = word_tokenize(text)

print(words)
