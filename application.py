import os
from tkinter import *
from tkinter.messagebox import showerror
from tkinter.filedialog import askopenfilename, asksaveasfilename

file = None

def open_file():
    global file
    file = askopenfilename(defaultextension='.txt', 
                           filetypes=[('All Files', '*.*'), 
                                     ('Text Documents', '*.txt')])
    if file:
        try:
            window.title(os.path.basename(file) + ' - Notepad')
            text_area.delete(1.0, END)
            with open(file, 'r') as f:
                text_area.insert(1.0, f.read())
            update_status()
        except Exception as e:
            showerror("Error", f"Cannot open file: {e}")

def new_file():
    global file
    file = None
    window.title('Untitled - Notepad')
    text_area.delete(1.0, END)
    update_status()

def save_file():
    global file
    if not file:
        file = asksaveasfilename(initialfile='Untitled.txt',
                                  defaultextension='.txt',
                                  filetypes=[('All Files', '*.*'), 
                                            ('Text Documents', '*.txt')])
        if not file:
            return
    try:
        with open(file, 'w') as f:
            f.write(text_area.get(1.0, END))
        window.title(os.path.basename(file) + ' - Notepad')
        update_status()
    except Exception as e:
        showerror("Error", f"Cannot save file: {e}")

def open_draw_window():
    draw_win = Toplevel(window)
    draw_win.title("Drawing Window")
    
    canvas = Canvas(draw_win, width=500, height=500, bg="white")
    canvas.pack()

    drawn_objects = []

    is_drawing = True

    def draw(event):
        x, y = event.x, event.y
        if is_drawing:
            drawn_object = canvas.create_oval(x-2, y-2, x+2, y+2, fill="black", width=2)
            drawn_objects.append(drawn_object)
        else:
            for obj in drawn_objects:
                coords = canvas.coords(obj)
                if abs(x - (coords[0] + coords[2]) / 2) < 10 and abs(y - (coords[1] + coords[3]) / 2) < 10:
                    canvas.delete(obj)
                    drawn_objects.remove(obj)

    canvas.bind("<B1-Motion>", draw)

    def toggle_erase():
        nonlocal is_drawing
        is_drawing = not is_drawing
        if is_drawing:
            erase_button.config(text="Erase")
        else:
            erase_button.config(text="Draw")

    erase_button = Button(draw_win, text="Erase", command=toggle_erase)
    erase_button.pack(pady=5)

def update_status(event=None):
    words = len(text_area.get(1.0, 'end-1c').split())
    status_bar.config(text=f"Words: {words}")

def delete(event=None):
    text_area.delete(1.0, END)
    update_status()

def select_all(event=None):
    text_area.tag_add(SEL, "1.0", END)
    text_area.mark_set(INSERT, "1.0")
    text_area.see(INSERT)

def copy(event=None):
    text_area.event_generate("<<Copy>>")

def paste(event=None):
    text_area.event_generate("<<Paste>>")

def cut(event=None):
    text_area.event_generate("<<Cut>>")

def undo(event=None):
    text_area.edit_undo()

def redo(event=None):
    text_area.edit_redo()

def help_index():
    help_win = Toplevel(window)
    help_win.title('Help Index')
    help_win.geometry('300x250')
    Label(help_win, text='This is a simple text editor.\nUse it to open, create, and save text files.').pack(pady=20)

def about():
    about_win = Toplevel(window)
    about_win.title('About')
    about_win.geometry('300x250')
    Label(about_win, text='Notepad but better :)').pack(pady=30)
    Label(about_win, text='Developed using Python, by notrxft').pack(pady=5)
    Label(about_win, text='Version 1.0.4, Feb 25 2025').pack()

window = Tk()
window.geometry('600x500')
window.title('Untitled - Notepad')

if os.path.exists('main_win.ico'):
    window.iconphoto(False, PhotoImage(file='main_win.ico'))

text_area = Text(window, font=('Comic Sans MS', 12), wrap='word', undo=True)
text_area.pack(expand=True, fill=BOTH, padx=5, pady=5)
text_area.bind("<KeyRelease>", update_status)

scrollbar = Scrollbar(text_area)
text_area.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=text_area.yview)
scrollbar.pack(side=RIGHT, fill=Y)

menubar = Menu(window)
filemenu = Menu(menubar, tearoff=0)
filemenu.add_command(label="New", command=new_file, accelerator='Ctrl+N')
filemenu.add_command(label="Open", command=open_file, accelerator='Ctrl+O')
filemenu.add_command(label="Save", command=save_file, accelerator='Ctrl+S')
filemenu.add_separator()
filemenu.add_command(label="Exit", command=window.quit)
menubar.add_cascade(label="File", menu=filemenu)

editmenu = Menu(menubar, tearoff=0)
editmenu.add_command(label="Undo", command=undo, accelerator='Ctrl+Z')
editmenu.add_command(label="Redo", command=redo, accelerator='Ctrl+Y')
editmenu.add_separator()
editmenu.add_command(label="Cut", command=cut, accelerator='Ctrl+X')
editmenu.add_command(label="Copy", command=copy, accelerator='Ctrl+C')
editmenu.add_command(label="Paste", command=paste, accelerator='Ctrl+V')
editmenu.add_command(label="Delete", command=delete, accelerator='Alt+R')
editmenu.add_command(label="Select All", command=select_all, accelerator='Ctrl+A')
editmenu.add_separator()
menubar.add_cascade(label="Edit", menu=editmenu)

helpmenu = Menu(menubar, tearoff=0)
helpmenu.add_command(label="Help Index", command=help_index)
helpmenu.add_command(label="About", command=about)
menubar.add_cascade(label="Help", menu=helpmenu)

drawmenu = Menu(menubar, tearoff=0)
drawmenu.add_command(label="Open Drawing Window", command=open_draw_window)
menubar.add_cascade(label="Draw", menu=drawmenu)

status_bar = Label(window, text="Words: 0", anchor='e')
status_bar.pack(fill=X, side=BOTTOM)

window.config(menu=menubar)
window.mainloop()