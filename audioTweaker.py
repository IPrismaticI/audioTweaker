import tkinter as tk
from tkinter import filedialog, Text

#Command line argument library
import sys

import wave

from tkinter import messagebox

CHUNK = 1024

#Base Class
class textEditor:
    #Init constructor
    def __init__(self, root, filename=None):
        #Store root variable for later reference
        self.root = root
        #Set window title
        self.root.title('audioTweaker')

        #Text widget for line numbers. Delete later if it makes things look weird.
        #-Black background, white foreground
        self.buttons = Text(self.root, height=12, bg='white', fg='black', state='disabled')
        #Place widget on left side of the window
        self.buttons.pack(side='top', fill='y',expand=True)

        #Menu bar
        self.menu = tk.Menu(self.root)
        #Attach to root window
        self.root.config(menu=self.menu)

        #Create a file submenu
        self.file_menu = tk.Menu(self.menu)
        #Add submenu to menu bar
        self.menu.add_cascade(label='file', menu=self.file_menu)
        #Add commands to submenu
        self.file_menu.add_command(label='Open',command=self.open_file)

        #Settings submenu
        self.appearance_menu = tk.Menu(self.menu)
        self.bg_menu = tk.Menu(self.appearance_menu)
        self.text_menu = tk.Menu(self.appearance_menu)
        self.menu.add_cascade(label="Settings",menu=self.appearance_menu)
        self.appearance_menu.add_cascade(label="Background Color",menu=self.bg_menu)
        self.appearance_menu.add_cascade(label="Text Color",menu=self.text_menu)
        #Define colors
        colors = ['white','black','red','green','blue','cyan','yellow','magenta','light grey','dark grey']
        #Set color list as options for background & text colors.
        for color in colors:
            self.bg_menu.add_command(label=color.capitalize(),command=lambda clr=color:self.set_bg(clr))
            self.text_menu.add_command(label=color.capitalize(),command=lambda clr=color:self.set_text(clr))

        #Check if filename was passed in using cmd line.
        if filename:
            self.open_file_from_path(filename)
    


    def set_bg(self, color):
        self.buttons.config(bg=color)

    def set_text(self, color):
        self.buttons.config(fg=color)

    def open_file(self):
        file_path = filedialog.askopenfilename(defaultextension=".wav", filetypes=[("All Files", "*.*"),("Wave Files", "*.wav")])
        #Check if file has been selected
        if file_path == "":
            file_path = None
        else:
            #Add open file name to title.
            self.root.title('audioTweaker - ',file_path)
            with wave.open(file_path, 'rb') as wf:
                # Instantiate PyAudio and initialize PortAudio system resources
                p = pyaudio.PyAudio()

                # Open stream
                stream = p.open(format=p.get_format_from_width(wf.getsampwidth()),channels=wf.getnchannels(),rate=wf.getframerate(),output=True)

                # Play samples from the wave file
                while len(data := wf.readframes(CHUNK)):
                    stream.write(data)

                # Close stream
                stream.close()
                # Release PortAudio system resources
                p.terminate()
    


if __name__ == "__main__":
    #Check if file name was entered in via command line
    filename = None
    if len(sys.argv) > 1:
        #Store filename if passed input > 1.
        filename = sys.argv[1]

    #Root Init
    root = tk.Tk()
    te = textEditor(root, filename)

    #Icon
    root.iconbitmap('icon.ico')

    #Start loop
    root.mainloop()
