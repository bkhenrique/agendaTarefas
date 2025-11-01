import tkinter as tk

root = tk.Tk()
root.title("Teste")
root.geometry("300x200")

label = tk.Label(root, text="Tkinter funcionando!")
label.pack(pady=50)

button = tk.Button(root, text="Fechar", command=root.quit)
button.pack()

root.mainloop()

