from tkinter import *
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
import pyperclip

def translate_text():
    text = input_text.get("1.0", END).strip()

    if text == "":
        messagebox.showwarning("Warning", "Please enter text")
        return

    src_lang = language_codes[source_lang.get()]
    dest_lang = language_codes[target_lang.get()]

    try:
        translated = GoogleTranslator(
            source=src_lang,
            target=dest_lang
        ).translate(text)

        output_text.delete("1.0", END)
        output_text.insert(END, translated)

    except Exception as e:
        messagebox.showerror("Error", str(e))

# Function to copy translated text
def copy_text():
    translated = output_text.get("1.0", END).strip()

    if translated:
        pyperclip.copy(translated)
        messagebox.showinfo("Copied", "Text copied to clipboard!")

# Language dictionary
language_codes = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "French": "fr",
    "German": "de",
    "Spanish": "es"
}

# Main window
root = Tk()
root.title("Language Translation Tool")
root.geometry("700x500")

Label(root, text="Enter Text", font=("Arial", 12)).pack()

input_text = Text(root, height=6, width=70)
input_text.pack(pady=5)

frame = Frame(root)
frame.pack(pady=10)

Label(frame, text="Source Language").grid(row=0, column=0, padx=10)

source_lang = ttk.Combobox(
    frame,
    values=list(language_codes.keys()),
    state="readonly"
)
source_lang.grid(row=0, column=1)
source_lang.set("English")

Label(frame, text="Target Language").grid(row=0, column=2, padx=10)

target_lang = ttk.Combobox(
    frame,
    values=list(language_codes.keys()),
    state="readonly"
)
target_lang.grid(row=0, column=3)
target_lang.set("Hindi")

Button(
    root,
    text="Translate",
    command=translate_text,
    bg="lightblue"
).pack(pady=10)

Label(root, text="Translated Text", font=("Arial", 12)).pack()

output_text = Text(root, height=6, width=70)
output_text.pack(pady=5)

Button(
    root,
    text="Copy Translation",
    command=copy_text,
    bg="lightgreen"
).pack(pady=10)

root.mainloop()