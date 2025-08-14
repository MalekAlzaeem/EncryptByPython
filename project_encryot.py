import tkinter as tk



def exit_program():
    root.destroy()   



root = tk.Tk()
root.title("CRYPTOGRAPHY")
root.geometry("700x470+400+200")
root.configure(bg='beige')

label = tk.Label(root, text="Welcome!")
label.pack(pady=20)

button_frame1 = tk.Frame(root)
button_frame1.pack(pady=20)

button_frame2 = tk.Frame(root)
button_frame2.pack(pady=20)

button_frame3 = tk.Frame(root)
button_frame3.pack(pady=20)

open_button = tk.Button(button_frame1, text="All" ,bg='orange' , height=3, width=15, )
open_button.pack(side=tk.LEFT,padx=5)

open_button2 = tk.Button(button_frame1, text="Caesar" ,bg='orange' , height=3, width=15, )
open_button2.pack(side=tk.LEFT,padx=5)

open_button = tk.Button(button_frame2, text="Polyalphaptk" ,bg='orange' , height=3, width=15, )
open_button.pack(side=tk.LEFT,padx=5)

open_button2 = tk.Button(button_frame2, text="Alphabet" ,bg='orange' , height=3, width=15, )
open_button2.pack(side=tk.LEFT,padx=5)

open_button2 = tk.Button(button_frame3, text="Veganer" ,bg='orange' , height=3, width=15,)
open_button2.pack(side=tk.LEFT,padx=5)


open_button2 = tk.Button(button_frame3, text="Mixde" ,bg='orange' , height=3, width=15, )
open_button2.pack(side=tk.LEFT,padx=5)


exit_button = tk.Button(root, text="EXIT" ,bg='orange' , height=2, width=34, command=exit_program)
exit_button.pack(pady=10)

root.mainloop()