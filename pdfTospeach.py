import gtts
from pypdf import PdfReader
from tkinter import *
from tkinter import filedialog, messagebox, ttk
import pygame
import threading
import time
import pyautogui
audio_file = "output.mp3"

def convert_pdf():
    filename = filedialog.askopenfilename(title="Wybierz plik PDF", filetypes=[("PDF files", "*.pdf")])
    if not filename:
        return
    
    progress_bar.start()
    progress_label.config(text="Konwersja trwa...")
    Gui.update_idletasks()

    def worker():
        try:
            reader = PdfReader(filename)
            text = ""
            total_pages = len(reader.pages)

            
            for i, page in enumerate(reader.pages):
                text += page.extract_text() or ""
                progress_bar["value"] = (i + 1) / total_pages * 100
                Gui.update_idletasks()
                time.sleep(0.1)

            if not text.strip():
                messagebox.showerror("Błąd", "Brak tekstu w pliku PDF!")
                return

            tts = gtts.gTTS(text, lang="pl")
            tts.save(audio_file)

            progress_label.config(text="Zakończono konwersję ✅")
        except Exception as e:
            messagebox.showerror("Błąd", str(e))
        finally:
            progress_bar.stop()

    threading.Thread(target=worker, daemon=True).start()


def play_audio():
    def _play():
        pygame.mixer.init()
        pygame.mixer.music.load(audio_file)
        pygame.mixer.music.set_volume(volume_var.get()) 
        pygame.mixer.music.play()
        progress_label.config(text="Odtwarzanie...")
    threading.Thread(target=_play, daemon=True).start()


def stop_audio():
    pygame.mixer.music.stop()
    progress_label.config(text="Zatrzymano ⏹")


def pause_audio():
    pygame.mixer.music.pause()
    progress_label.config(text="Pauza ⏸")


def unpause_audio():
    pygame.mixer.music.unpause()
    progress_label.config(text="Wznowiono ▶")


def change_volume(value):
    vol = float(value)
    pygame.mixer.music.set_volume(vol)

width, height = pyautogui.size()
x = int(width*0.3)
y = int(width*0.25)
cx = int(width*0.4)
cy = int(height*0.2)
# --- GUI ---
Gui = Tk()
Gui.title("PDF → Mowa")
Gui.geometry(f"{x}x{y}+{cx}+{cy}")

Label(Gui, text="Konwerter PDF → MP3 (Polski lektor)", font=("Arial", 13, "bold")).pack(pady=10)

# Przyciski
Button(Gui, text="📄 Konwertuj PDF → MP3", command=convert_pdf, width=30).pack(pady=5)
Button(Gui, text="▶ Odtwórz", command=play_audio, width=30).pack(pady=3)
Button(Gui, text="⏸ Pauza", command=pause_audio, width=30).pack(pady=3)
Button(Gui, text="⏯ Wznów", command=unpause_audio, width=30).pack(pady=3)
Button(Gui, text="⏹ Zatrzymaj", command=stop_audio, width=30).pack(pady=3)

# Pasek postępu
progress_label = Label(Gui, text="")
progress_label.pack(pady=5)

progress_bar = ttk.Progressbar(Gui, orient=HORIZONTAL, length=300, mode='determinate')
progress_bar.pack(pady=5)


Label(Gui, text="Głośność:").pack(pady=(10, 0))
volume_var = DoubleVar(value=0.8)  
volume_scale = Scale(Gui, from_=0, to=1, resolution=0.05, orient=HORIZONTAL,
                     variable=volume_var, command=change_volume, length=250)
volume_scale.pack()

Gui.mainloop()









