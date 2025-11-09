Python Project Report
By- Niranjan S, 241701040
Project Title
DIGITAL CLOCK USING TKINTER
Project Overview
This report outlines the development of a Digital Clock using Python and Tkinter. The project demonstrates the use of Tkinter widgets and time module to create a real-time clock interface.
Technologies Used
●	Python: The primary programming language for the project.
●	Tkinter: Python's standard GUI (Graphical User Interface) toolkit used for creating the game window, drawing elements, and handling events.
Project Structure
The project is organized into several modules, each responsible for a specific aspect of the game:

●	main.py: Initializes the game window and sets up the main game loop.
●	game_board.py: Manages the game's maze, pellets, and other static elements.
●	player.py: Handles the player's movement, score, and interactions.
●	ghost.py: Implements the AI and movement of the ghost characters.
●	utils.py: Contains utility functions and constants used throughout the project.


Program
importtkinterastk
importtime
root=tk.Tk()
root.title("DigitalClock")
root.geometry("400x200")
root.config(bg="black")

label=tk.Label(root,font=("Arial",40,"bold"),bg="black",fg="cyan")
label.pack(anchor="center",expand=True)

defupdate_time():
current_time=time.strftime("%H:%M:%S")
label.config(text=current_time)
label.after(1000,update_time)
update_time()root.mainloop()
W,H,G,S=400,400,20,40
root=tk.Tk();c=tk.Canvas(root,width=W,height=H,bg="black");c.pack()
x,y,d,run,mouth,score=100,100,"Right",False,1,0
dots,txt=[],None

def draw_p():
    c.delete("p");s={"Right":30,"Left":210,"Up":120,"Down":300}[d]
    c.create_arc(x,y,x+G,y+G,start=s,extent=300 if mouth else 360,fill="yellow",outline="",tags="p")

def move():
    global x,y,mouth,score
    if not run:return
    step=8
    if d=="Right":x+=step
    if d=="Left":x-=step
    if d=="Up":y-=step
    if d=="Down":y+=step
    x%=W;y%=H;mouth^=1;draw_p()
    pb=c.bbox("p")
    for dot in dots[:]:
        db=c.bbox(dot)
        if pb and pb[0]<db[2] and pb[2]>db[0] and pb[1]<db[3] and pb[3]>db[1]:
            c.delete(dot);dots.remove(dot);score+=10;c.itemconfig(txt,text=f"Score:{score}")
    if not dots:over();return
    root.after(S,move)

def key(e):
    global d
    if e.keysym in["Up","Down","Left","Right"]:d=e.keysym
    if e.keysym=="space":start()
    if e.keysym=="Return":home()

def start():
    global run,x,y,score,txt,dots
    c.delete("all");run=True;x=y=100;score=0;dots=[]
    for i in range(2,W//G-2):
        for j in range(2,H//G-2):
            if(i+j)%3==0:dots.append(c.create_oval(i*G+7,j*G+7,i*G+13,j*G+13,fill="white"))
    txt=c.create_text(5,5,text="Score:0",fill="white",anchor="nw",font=("Arial",12))
    draw_p();move()

def over():
    global run;run=False;c.delete("all")
    c.create_text(W/2,H/2-20,text="GAME OVER",fill="red",font=("Arial",20,"bold"))
    c.create_text(W/2,H/2+10,text=f"Final Score:{score}",fill="white")
    c.create_text(W/2,H/2+40,text="Press ENTER",fill="gray")

def home():
    c.delete("all")
    c.create_text(W/2,H/2-30,text="MINI PAC-MAN",fill="yellow",font=("Arial",20,"bold"))
    c.create_text(W/2,H/2+10,text="Press SPACE to start",fill="gray")

root.bind("<Key>",key);home();root.mainloop()


Conclusion
The DIGITAL CLOCK USING TKINTER project successfully demonstrates the use of Python and Tkinter to create a simple, interactive game. This report provides an overview of its design, features, and potential for future development.

