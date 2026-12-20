import time
import random
import threading
import pyperclip
import pyautogui
import customtkinter as ctk
from PIL import Image
a=""" 
⚠️KEMO⚠️
































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































✔️"""
ctk.set_appearance_mode("dark")
class KemoSpamApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("")
        self.geometry("560x730")
        self.resizable(False, False)
        self.configure(fg_color="#000000")
        self.calisiyor = False
        self.varsayilan_mesaj = a
        self.terminal_font = ("DejaVu Sans Mono", 12)
        self.acilis_ekrani()
    def glitch_uret(self, metin, oran):
        karakterler = "░▒▓#@$%&*!?/\\|<>^~01"
        sonuc = ""
        for ch in metin:
            if ch in ["\n", " "]:
                sonuc += ch
            elif random.random() < oran:
                sonuc += random.choice(karakterler)
            else:
                sonuc += ch
        return sonuc
    def acilis_ekrani(self):
        self.acilis_frame = ctk.CTkFrame(self, fg_color="#000000")
        self.acilis_frame.pack(expand=True, fill="both")
        self.ascii_art = (
            " ██ ▄█▀▓█████  ███▄ ▄███▓ ▒█████  \n"
            " ██▄█▒ ▓█   ▀ ▓██▒▀█▀ ██▒▒██▒  ██▒\n"
            "▓███▄░ ▒███   ▓██    ▓██░▒██░  ██▒\n"
            "▓██ █▄ ▒▓█  ▄ ▒██    ▒██ ▒██   ██░\n"
            "▒██▒ █▄░▒████▒▒██▒   ░██▒░ ████▓▒░\n"
            "▒ ▒▒ ▓▒░░ ▒░ ░░ ▒░   ░  ░░ ▒░▒░▒░ \n"
            "░ ░▒ ▒░ ░ ░  ░░  ░      ░  ░ ▒ ▒░ \n"
            "░ ░░ ░    ░   ░      ░   ░ ░ ░ ▒  \n"
            "░  ░      ░  ░       ░       ░ ░  \n\n"
            "https://github.com/kemo-astra1620 \n"
        )
        self.kayan_yazi = ctk.CTkLabel(
            self.acilis_frame, text="",
            font=("DejaVu Sans Mono", 11, "bold"), text_color="#FFFFFF", justify="left"
        )
        self.kayan_yazi.place(relx=0.5, rely=0.28, anchor="center")
        self.terminal_log = ctk.CTkLabel(
            self.acilis_frame, text="[root@kemo ~]# ./kemo-spam",
            font=("DejaVu Sans Mono", 11), text_color="#CCCCCC"
        )
        self.terminal_log.place(relx=0.5, rely=0.53, anchor="center")
        self.yukleniyor_label = ctk.CTkLabel(
            self.acilis_frame, text="[--------------------] 0% |",
            font=("DejaVu Sans Mono", 12, "bold"), text_color="#FFFFFF"
        )
        self.yukleniyor_label.place(relx=0.5, rely=0.62, anchor="center")
        self.animasyon_adim = 0
        self.spinner = ["|", "/", "-", "\\"]
        self.animasyon_oynat()
    def animasyon_oynat(self):
        satirlar = self.ascii_art.split("\n")
        toplam_satir = len(satirlar)
        if self.animasyon_adim <= 100:
            yuzde = self.animasyon_adim
            if yuzde <= 45:
                ilerleme = yuzde / 45.0
                acilan_satir = int(toplam_satir * ilerleme)
                gorunen_satirlar = []
                for i in range(toplam_satir):
                    if i >= toplam_satir - acilan_satir:
                        if i == toplam_satir - acilan_satir:
                            gorunen_satirlar.append(self.glitch_uret(satirlar[i], 0.35))
                        else:
                            gorunen_satirlar.append(self.glitch_uret(satirlar[i], 0.05))
                    else:
                        gorunen_satirlar.append(" " * len(satirlar[i]))
                titreme_x = 0.5 + random.uniform(-0.004, 0.004)
                self.kayan_yazi.configure(text="\n".join(gorunen_satirlar))
                self.kayan_yazi.place(relx=titreme_x, rely=0.28, anchor="center")
            else:
                if yuzde % 14 == 0:
                    bozulma = 0.06
                    titreme_x = 0.5 + random.uniform(-0.005, 0.005)
                else:
                    bozulma = 0.0
                    titreme_x = 0.5
                self.kayan_yazi.configure(text=self.glitch_uret(self.ascii_art, bozulma))
                self.kayan_yazi.place(relx=titreme_x, rely=0.28, anchor="center")
            dolu = int((yuzde / 100) * 20)
            bos = 20 - dolu
            simge = self.spinner[(yuzde // 2) % 4]
            self.yukleniyor_label.configure(
                text=f"[{'█' * dolu}{'-' * bos}] {yuzde}% {simge}"
            )
            if yuzde == 20:
                self.terminal_log.configure(text="[ OK ] Decrypting visual matrix...")
            elif yuzde == 50:
                self.terminal_log.configure(text="[ OK ] Synchronizing memory blocks...")
            elif yuzde == 80:
                self.terminal_log.configure(text="[ OK ] Bypassing security protocols...")
            elif yuzde == 100:
                self.terminal_log.configure(
                    text="[ ✓ ] SYSTEM READY - INITIALIZING INTERFACE...",
                    text_color="#00FF66",
                    font=("DejaVu Sans Mono", 12, "bold")
                )
                self.kayan_yazi.configure(text=self.ascii_art)
            self.animasyon_adim += 1
            self.after(65, self.animasyon_oynat)
        else:
            self.after(1500, self.ana_ekrana_gec)
    def ana_ekrana_gec(self):
        self.acilis_frame.destroy()
        self.arayuz_olustur()
    def arayuz_olustur(self):
        self.baslik_label = ctk.CTkLabel(
            self, text="[ KEMO-SPAM ]", font=("DejaVu Sans Mono", 20, "bold"), text_color="#FFFFFF"
        )
        self.baslik_label.pack(pady=(15, 2))
        self.alt_baslik = ctk.CTkLabel(
            self, text="root@kemo:~# https://github.com/kemo-astra1620", font=("DejaVu Sans Mono", 11), text_color="#888888"
        )
        self.alt_baslik.pack(pady=(0, 10))
        resim = ctk.CTkImage(Image.open("fsociety.jpeg"), size=(180, 180))
        self.resim_label = ctk.CTkLabel(self, image=resim, text="")
        self.resim_label.pack(pady=5)
        self.mod_var = ctk.StringVar(value="oto")
        self.mod_frame = ctk.CTkFrame(self, fg_color="#0A0A0A", border_width=1, border_color="#FFFFFF")
        self.mod_frame.pack(pady=10, padx=20, fill="x")
        self.radio_oto = ctk.CTkRadioButton(
            self.mod_frame, text="1- Detonator¿", variable=self.mod_var, value="oto",
            command=self.mod_degisti, font=self.terminal_font, text_color="#FFFFFF",
            fg_color="#FFFFFF", hover_color="#CCCCCC", border_color="#FFFFFF"
        )
        self.radio_oto.pack(side="left", padx=20, pady=15)
        self.radio_ozel = ctk.CTkRadioButton(
            self.mod_frame, text="2- Prıvate message", variable=self.mod_var, value="ozel",
            command=self.mod_degisti, font=self.terminal_font, text_color="#FFFFFF",
            fg_color="#FFFFFF", hover_color="#CCCCCC", border_color="#FFFFFF"
        )
        self.radio_ozel.pack(side="right", padx=20, pady=15)
        self.mesaj_label = ctk.CTkLabel(self, text="> PAYLOAD (MESAJ):", anchor="w", font=self.terminal_font, text_color="#FFFFFF")
        self.mesaj_label.pack(padx=25, pady=(10, 0), fill="x")
        self.mesaj_entry = ctk.CTkEntry(
            self, placeholder_text="Enter a message...", font=self.terminal_font,
            fg_color="#000000", text_color="#FFFFFF", border_color="#FFFFFF", border_width=1
        )
        self.mesaj_entry.pack(padx=25, pady=(5, 15), fill="x")
        self.mesaj_entry.insert(0, self.varsayilan_mesaj)
        self.mesaj_entry.configure(state="disabled")
        self.limit_label = ctk.CTkLabel(self, text="> LIMIT:", anchor="w", font=self.terminal_font, text_color="#FFFFFF")
        self.limit_label.pack(padx=25, pady=(5, 0), fill="x")
        self.limit_entry = ctk.CTkEntry(
            self, placeholder_text="Örn: 50", font=self.terminal_font,
            fg_color="#000000", text_color="#FFFFFF", border_color="#FFFFFF", border_width=1
        )
        self.limit_entry.pack(padx=25, pady=(5, 15), fill="x")
        self.hiz_label = ctk.CTkLabel(self, text="> DELAY: 0.30 sn", anchor="w", font=self.terminal_font, text_color="#FFFFFF")
        self.hiz_label.pack(padx=25, pady=(5, 0), fill="x")
        self.hiz_slider = ctk.CTkSlider(
            self, from_=0.1, to=2.0, number_of_steps=19, command=self.hiz_guncelle,
            fg_color="#333333", progress_color="#FFFFFF", button_color="#FFFFFF", button_hover_color="#CCCCCC"
        )
        self.hiz_slider.set(0.3)
        self.hiz_slider.pack(padx=25, pady=(5, 20), fill="x")
        self.durum_label = ctk.CTkLabel(
            self, text="[STATUS]: READY", font=("DejaVu Sans Mono", 13, "bold"), text_color="#FFFFFF"
        )
        self.durum_label.pack(pady=10)
        self.buton_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.buton_frame.pack(pady=15, padx=20, fill="x")
        self.baslat_btn = ctk.CTkButton(
            self.buton_frame, text="[ EXECUTE ]", font=("DejaVu Sans Mono", 13, "bold"),
            fg_color="#FFFFFF", text_color="#000000", hover_color="#CCCCCC",
            border_width=1, border_color="#FFFFFF", height=40, command=self.baslat_thread
        )
        self.baslat_btn.pack(side="left", expand=True, padx=5, fill="x")
        self.durdur_btn = ctk.CTkButton(
            self.buton_frame, text="[ KILL ]", font=("DejaVu Sans Mono", 13, "bold"),
            fg_color="#000000", text_color="#FFFFFF", hover_color="#222222",
            border_width=1, border_color="#FFFFFF", height=40, state="disabled", command=self.durdur
        )
        self.durdur_btn.pack(side="right", expand=True, padx=5, fill="x")
    def mod_degisti(self):
        if self.mod_var.get() == "auto":
            self.mesaj_entry.configure(state="normal")
            self.mesaj_entry.delete(0, "end")
            self.mesaj_entry.insert(0, self.varsayilan_mesaj)
            self.mesaj_entry.configure(state="disabled")
        else:
            self.mesaj_entry.configure(state="normal")
            self.mesaj_entry.delete(0, "end")
    def hiz_guncelle(self, deger):
        self.hiz_label.configure(text=f"> DELAY: {deger:.2f} sn")
    def baslat_thread(self):
        try:
            limit = int(self.limit_entry.get().replace(",", "").strip())
            if limit <= 0:
                raise ValueError
        except ValueError:
            self.durum_label.configure(text="[ERROR]: INVALID COUNT")
            return
        mesaj = self.mesaj_entry.get()
        if not mesaj.strip():
            self.durum_label.configure(text="[ERROR]: EMPTY PAYLOAD")
            return
        self.calisiyor = True
        self.baslat_btn.configure(state="disabled")
        self.durdur_btn.configure(state="normal")
        self.mesaj_entry.configure(state="disabled")
        self.limit_entry.configure(state="disabled")
        gecikme = round(self.hiz_slider.get(), 2)
        thread = threading.Thread(target=self.spam_islemi, args=(mesaj, limit, gecikme), daemon=True)
        thread.start()
    def spam_islemi(self, mesaj, limit, gecikme):
        pyperclip.copy(mesaj)
        for saniye in range(10, 0, -1):
            if not self.calisiyor:
                self.arayuzu_sifirla("[ABORTED]")
                return
            self.durum_label.configure(text=f"[WAIT]: CLICK TARGET ({saniye}s)")
            time.sleep(1)
        for i in range(1, limit + 1):
            if not self.calisiyor:
                self.arayuzu_sifirla(f"[KILLED]: {i-1}/{limit} SENT")
                return
            self.durum_label.configure(text=f"[RUNNING]: {i} / {limit}")
            pyautogui.hotkey('ctrl', 'v')
            time.sleep(gecikme)
            pyautogui.press('enter')
        self.arayuzu_sifirla(f"[DONE]: {limit} SENT")
    def durdur(self):
        self.calisiyor = False
        self.durum_label.configure(text="[KILLING PROCESS...]")
    def arayuzu_sifirla(self, son_mesaj):
        self.calisiyor = False
        self.durum_label.configure(text=son_mesaj)
        self.baslat_btn.configure(state="normal")
        self.durdur_btn.configure(state="disabled")
        self.limit_entry.configure(state="normal")
        if self.mod_var.get() == "ozel":
            self.mesaj_entry.configure(state="normal")
if __name__ == "__main__":
    app = KemoSpamApp()
    app.mainloop()
