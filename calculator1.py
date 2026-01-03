
import tkinter

def add(a,b):
	return str(a + b)
	
def subtract(a,b):
	return a - b

def multiply(a,b):
	return a * b
	
def divide (a,b):
	return a / b
#button press
def runOperationBasicMath():
    output.delete("1.0", tkinter.END)
    
    a=int(variable1.get())
    b=int(variable2.get())
    operationSelection=Lb.curselection()
    operationSelection=operationSelection[0]
 
    if operationSelection == 0:
        output.insert(tkinter.END,add(a,b))
    elif operationSelection == 1:
        output.insert(tkinter.END,subtract(a,b))
    elif operationSelection == 2:
        output.insert(tkinter.END,multiply(a,b))
    elif operationSelection == 3:
        output.insert(tkinter.END,divide(a,b))
    else:
        print("Invalid input")



 
mainscreen = tkinter.Tk()
mainscreen.title("calculaor")

#selection grid

Lb = tkinter.Listbox(height= 4)
Lb.insert(1, 'Add')
Lb.insert(2, 'Subtract')
Lb.insert(3, 'Multiply')
Lb.insert(4, 'Divide')

Lb.grid(row="0",column="1")
#two entrys
variable1 = tkinter.Entry(mainscreen,selectbackground="lightblue", selectforeground="black")


variable2 = tkinter.Entry(mainscreen,selectbackground="lightblue",selectforeground="black")

variable1.grid(row="1",column="1")
variable2.grid(row="2",column="1")

#button
button = tkinter.Button(mainscreen,text="run operation",activebackground="black", activeforeground="white",
command= runOperationBasicMath)
button.grid(row="5",column="1")

#output screen
output = tkinter.Text(mainscreen,height=2,width=6)
output.grid(row="7",column="1")

mainscreen.mainloop()
#end ui


