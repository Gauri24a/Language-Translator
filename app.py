from tkinter import *
from tkinter import ttk
from googletrans import Translator, LANGUAGES
from gtts import gTTS
import os
import playsound
import re

# Initialize the main window
root = Tk()
root.geometry('1100x400')  # Ensure enough space for widgets
root.resizable(0, 0)  # Disable resizing
root['bg'] = 'skyblue'
root.title('Language Translator')

# Title Label
Label(root, text="Language Translator", font="Arial 20 bold", bg='skyblue').pack(pady=10)

# Input Label and Text Area
Label(root, text="Enter Text", font="Arial 13 bold", bg='skyblue').place(x=50, y=70)
input_text = Text(root, font='Arial 12', height=6, width=50, wrap=WORD)
input_text.place(x=50, y=110)

# Output Label and Text Area
Label(root, text="Translated Text", font="Arial 13 bold", bg='skyblue').place(x=600, y=70)
output_text = Text(root, font='Arial 12', height=6, width=50, wrap=WORD)
output_text.place(x=600, y=110)
output_text.config(state=DISABLED)  # Make output area read-only

# Language Dropdown
Label(root, text="Select Language", font="Arial 13 bold", bg='skyblue').place(x=50, y=260)
language = list(LANGUAGES.values())
ch_lang = ttk.Combobox(root, values=language, width=30)
ch_lang.place(x=50, y=300)
ch_lang.set("CHOOSE LANGUAGE")

# Function to format text with capitalization and basic grammar rules
def format_text(text):
    text = text.strip()
    sentences = re.split(r'(\.|!|\?)', text)
    formatted_text = ''.join(sentence.capitalize() for sentence in sentences if sentence)
    return formatted_text

# Translate Function
def translate_text():
    translator = Translator()
    selected_language = ch_lang.get().lower()
    language_code = None

    # Find the language code based on user selection
    for code, name in LANGUAGES.items():
        if name.lower() == selected_language:
            language_code = code
            break

    if not language_code:
        output_text.config(state=NORMAL)
        output_text.delete(1.0, END)
        output_text.insert(END, "Please select a valid language!")
        output_text.config(state=DISABLED)
        return
    try:
        # Get input text
        text_to_translate = input_text.get(1.0, END).strip()
        if not text_to_translate:
            output_text.config(state=NORMAL)
            output_text.delete(1.0, END)
            output_text.insert(END, "Input text cannot be empty!")
            output_text.config(state=DISABLED)
            return

        # Translate text
        translated = translator.translate(text_to_translate, dest=language_code)
        formatted_translated_text = format_text(translated.text)

        output_text.config(state=NORMAL)
        output_text.delete(1.0, END)
        output_text.insert(END, formatted_translated_text)
        output_text.config(state=DISABLED)
    except Exception as e:
        output_text.config(state=NORMAL)
        output_text.delete(1.0, END)
        output_text.insert(END, f"Error: {str(e)}")
        output_text.config(state=DISABLED)

# Copy Function
def copy_text():
    try:
        output_text.config(state=NORMAL)
        translated_text = output_text.get(1.0, END).strip()
        output_text.config(state=DISABLED)

        if translated_text:
            root.clipboard_clear()
            root.clipboard_append(translated_text)
            root.update()  # Update the clipboard
            output_text.config(state=NORMAL)
            output_text.delete(1.0, END)
            output_text.insert(END, "Translated text copied to clipboard!")
            output_text.config(state=DISABLED)
        else:
            output_text.config(state=NORMAL)
            output_text.delete(1.0, END)
            output_text.insert(END, "No text to copy!")
            output_text.config(state=DISABLED)
    except Exception as e:
        output_text.config(state=NORMAL)
        output_text.delete(1.0, END)
        output_text.insert(END, f"Error copying text: {str(e)}")
        output_text.config(state=DISABLED)

# Speak Function
def speak_text():
    try:
        output_text.config(state=NORMAL)
        translated_text = output_text.get(1.0, END).strip()
        output_text.config(state=DISABLED)

        if translated_text:
            # Language detection or set the desired language code
            selected_language = ch_lang.get().lower()
            language_code = None

            for code, name in LANGUAGES.items():
                if name.lower() == selected_language:
                    language_code = code
                    break

            if not language_code:
                output_text.config(state=NORMAL)
                output_text.delete(1.0, END)
                output_text.insert(END, "Please select a valid language!")
                output_text.config(state=DISABLED)
                return

            # Generate speech and play it
            tts = gTTS(text=translated_text, lang=language_code)
            tts.save("temp_audio.mp3")
            playsound.playsound("temp_audio.mp3")
            os.remove("temp_audio.mp3")
        else:
            output_text.config(state=NORMAL)
            output_text.delete(1.0, END)
            output_text.insert(END, "No text to speak!")
            output_text.config(state=DISABLED)
    except Exception as e:
        output_text.config(state=NORMAL)
        output_text.delete(1.0, END)
        output_text.insert(END, f"Error speaking text: {str(e)}")
        output_text.config(state=DISABLED)

# Translate Button
Button(root, text="Translate", font="Arial 13 bold", command=translate_text).place(x=500, y=300)

# Copy Button
Button(root, text="Copy", font="Arial 13 bold", command=copy_text).place(x=600, y=300)

# Speak Button
Button(root, text="Speak", font="Arial 13 bold", command=speak_text).place(x=700, y=300)

# Run the Application
root.mainloop() 