import tkinter as tk 
FONT= "Courier"
morse_code = {
'A':'.-', 'B':'-...', 'C':'-.-.',
'D':'-..', 'E':'.', 'F':'..-.',
'G':'--.', 'H':'....', 'I':'..',
'J':'.---', 'K':'-.-', 'L':'.-..',
'M':'--', 'N':'-.', 'O':'---',
'P':'.--.', 'Q':'--.-', 'R':'.-.',
'S':'...', 'T':'-', 'U':'..-',
'V':'...-', 'W':'.--', 'X':'-..-',
'Y':'-.--', 'Z':'--..'
}

def pressed():
    text = entry.get().upper()
    morse=""
    for letter in text:
        if letter in morse_code:
            morse += morse_code[letter]
        elif letter ==" ":
            morse+= "/"
    output.config(text = morse)

def reset():
    entry.delete(0 , tk.END)
    output.config(text = "")
    entry.focus()


window =tk. Tk()
window.title("Morse Code Converter")
window . config(padx=400 , pady=300 , bg="#054505")
window.config(padx=50 , pady=50 , bg="#054505")

entry = tk.Entry(width =40 , font =( FONT , 24 , "bold" ))
entry.pack(pady=10)
entry.place(x=150, y=90)

convert_button = tk.Button(text = "Converter" , font =( FONT , 24 , "bold" ), fg = "#000000" , bg = "#ffffff" , highlightthickness=0 , command = pressed)
convert_button.pack(pady=10)
convert_button.place(x=690, y=200)

reset_button= tk.Button(text = "Reset" , font =( FONT , 24 , "bold" ), fg = "#000000" , bg = "#ffffff" , highlightthickness=0 , command = reset)
reset_button.pack(pady=10)
reset_button.place(x=190, y=200)

output = tk.Label(text = "" , width=40, wraplength = 350 , font = ( FONT , 24 , "bold" ), fg = "#000000" , bg = "#ffffff" , highlightthickness=0 )
output.pack(pady=10)
output.place(x=150, y=310)



window.mainloop()