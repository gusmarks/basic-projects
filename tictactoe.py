import tkinter
#set all intual variables and make the starting message and board
def initulize():
    global player
    global victory
    player=1
    victory =0
    createMesssage()
    createBoard()
def printVictoryAndReset(winner):
    messageWidget = mainscreen.nametowidget(".frametop.gameMessage")
    messageWidget.config(text="winner is player "+str(winner)+"\n restting...")
    mainscreen.after(3000,initulize)
def checkVictory(grid):  
    for i in range(3): 
        if grid[i][0].cget("text") == grid[i][1].cget("text") == grid[i][2].cget("text") !="   ":
            return( grid[i][0].cget("text"))
    for i in range(3):
        if grid[0][i].cget("text") == grid[1][i].cget("text") == grid[2][i].cget("text") !="   ":
            return grid[0][i].cget("text")    
    if grid[0][0].cget("text") == grid[1][1].cget("text") == grid[2][2].cget("text") !="   ":
            return grid[0][0].cget("text")    
    if grid[0][2].cget("text") == grid[1][1].cget("text") == grid[2][0].cget("text") !="   ":
            return grid[0][2].cget("text")
def makeMove(entry,grid):
    global player
    global victory
    if player ==1 and entry.cget("text")!= " O ":
        entry.config(text=" X ")
        player =2
    elif player ==2 and entry.cget("text")!= " X ":
        entry.config(text=" O ")
        player =1
    else:
        print("invalid") 
    victory=checkVictory(grid)
    print(type(victory))
    if victory==" X ":
        printVictoryAndReset(victory)
    elif victory ==" O ":
        printVictoryAndReset(victory)  
    elif victory is None:
        printVictoryAndReset("tie")
def createMesssage():
    frametop= tkinter.Frame(mainscreen,name = "frametop")
    frametop.grid(row=0, column=0, sticky="nsew", padx=30, pady=10)
    gameMessage= tkinter.Label(frametop,text ="Lets Play!",name = "gameMessage")
    gameMessage.grid(row="0",column="5")   
def createBoard():
    frameBottom= tkinter.Frame(mainscreen)
    frameBottom.grid(row=1, column=0, sticky="nsew", padx=30, pady=10)
    gameBoardButtonGrid=[[" " for _ in range(3)] for _ in range(3)]
    i=0
    for sublist in gameBoardButtonGrid:
        j=0
        for entry in sublist:
            entry = tkinter.Button(frameBottom,text="    " )
            gameBoardButtonGrid[i][j]=entry
            gameBoardButtonGrid[i][j].config(command=lambda btn=entry: makeMove(btn,gameBoardButtonGrid))
            gameBoardButtonGrid[i][j].grid(row=str(i+4),column=str(j+4),sticky="   ")
            j+= 1
        i+= 1
mainscreen = tkinter.Tk()
mainscreen.title("TicTacToe")
initulize()
mainscreen.mainloop()