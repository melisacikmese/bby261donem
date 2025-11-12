import tkinter as tk
from tkinter import messagebox
import random
import xml.etree.ElementTree as ET

def kelimeleri_yukle():
    agac = ET.parse("kelimeler.xml")
    kok = agac.getroot()
    kelimeler = []

    for kelime in kok.findall("kelime"):
        ipucu = kelime.find("ipucu").text
        cevap = kelime.find("cevap").text.lower()
        kelimeler.append((ipucu, cevap))

    return kelimeler

class AdamAsmacaUygulamasi:
    def __init__(self, pencere):
        self.pencere = pencere
        pencere.title("Adam Asmaca")
        pencere.geometry("500x500")
        pencere.configure(bg="#F5EBDD")

        self.kelimeler = kelimeleri_yukle()
        self.anasayfa_olustur()

    def temizle(self):
        for oge in self.pencere.winfo_children():
            oge.destroy()

    def anasayfa_olustur(self):
        self.temizle()

        tk.Label(self.pencere, text="Adam Asmaca Oyununa Hoş Geldin!", font=("Helvetica", 16, "bold"),bg="#F5EBDD", fg="#5A4634").pack(pady=40)

        tk.Label(self.pencere,text="İpucuna göre kelimeyi tahmin et!\nHer yanlışta adam biraz daha asılıyor!", bg="#F5EBDD", fg="#5A4634", font=("Arial", 12)).pack(pady=20)

        tk.Button(self.pencere, text="Oyuna Başla",bg="#E6D5B8", fg="#5A4634",command=self.oyun_baslat, width=20).pack(pady=10)

        tk.Button(self.pencere, text="Çıkış",bg="#E6D5B8", fg="#5A4634",command=self.pencere.quit, width=20).pack(pady=10)

    def oyun_baslat(self):
        self.temizle()

        self.kalan_hak = 6
        self.bilinen_harfler = []

        self.ipucu, self.kelime = random.choice(self.kelimeler)

        self.kelime_gosterge = tk.StringVar()
        self.kelime_guncelle()

        tk.Label(self.pencere, text="İpucu:",bg="#F5EBDD", fg="#5A4634", font=("Arial", 12, "bold")).pack(pady=5)
        tk.Label(self.pencere, text=self.ipucu,bg="#F5EBDD", fg="#5A4634", wraplength=400).pack(pady=5)

        self.tuval = tk.Canvas(self.pencere, width=200, height=200,bg="#F5EBDD", highlightthickness=0)
        self.tuval.pack(pady=10)

        tk.Label(self.pencere, textvariable=self.kelime_gosterge,font=("Courier", 20, "bold"), bg="#F5EBDD", fg="#5A4634").pack(pady=10)

        self.harf_girdisi = tk.Entry(self.pencere, font=("Arial", 14))
        self.harf_girdisi.pack()

        tk.Button(self.pencere, text="Tahmin Et",bg="#E6D5B8", fg="#5A4634",command=self.harf_tahmin_et).pack(pady=10)

        alt_cerceve = tk.Frame(self.pencere, bg="#F5EBDD")
        alt_cerceve.pack(pady=10)

        tk.Button(alt_cerceve, text="Ana Sayfa", bg="#E6D5B8", fg="#5A4634",command=self.anasayfa_olustur, width=12).pack(side="left", padx=10)
        tk.Button(alt_cerceve, text="Tekrar Başla", bg="#E6D5B8", fg="#5A4634",command=self.oyun_baslat, width=12).pack(side="right", padx=10)

    def kelime_guncelle(self):
        gosterilen = ""
        for harf in self.kelime:
            if harf in self.bilinen_harfler:
                gosterilen += harf + " "
            else:
                gosterilen += "_ "
        self.kelime_gosterge.set(gosterilen.strip())

    def harf_tahmin_et(self):
        harf = self.harf_girdisi.get().lower()
        self.harf_girdisi.delete(0, tk.END)

        if not harf.isalpha() or len(harf) != 1:
            messagebox.showwarning("Uyarı", "Lütfen tek bir harf gir!")
            return

        if harf in self.bilinen_harfler:
            messagebox.showinfo("Bilgi", "Bu harfi zaten tahmin ettin.")
            return

        if harf in self.kelime:
            self.bilinen_harfler.append(harf)
            self.kelime_guncelle()

            if all(h in self.bilinen_harfler for h in self.kelime):
                messagebox.showinfo("Tebrikler!", f"Kelimeyi buldun: {self.kelime.upper()}")
                self.anasayfa_olustur()
        else:
            self.kalan_hak -= 1
            self.adam_ciz()
            if self.kalan_hak == 0:
                messagebox.showerror("Kaybettin!", f"Doğru cevap: {self.kelime.upper()}")
                self.anasayfa_olustur()

    def adam_ciz(self):
        self.tuval.delete("all")

        if self.kalan_hak <= 5:
            self.tuval.create_line(50, 180, 150, 180) 
        if self.kalan_hak <= 4:
            self.tuval.create_line(100, 180, 100, 40)  
        if self.kalan_hak <= 3:
            self.tuval.create_line(100, 40, 150, 40)    
        if self.kalan_hak <= 2:
            self.tuval.create_line(150, 40, 150, 60)   
        if self.kalan_hak <= 1:
            self.tuval.create_oval(140, 60, 160, 80)    
        if self.kalan_hak <= 0:
            self.tuval.create_line(150, 80, 150, 120)  
            self.tuval.create_line(150, 90, 140, 110)  
            self.tuval.create_line(150, 90, 160, 110)  
            self.tuval.create_line(150, 120, 140, 140) 
            self.tuval.create_line(150, 120, 160, 140)  

if __name__ == "__main__":
    pencere = tk.Tk()
    uygulama = AdamAsmacaUygulamasi(pencere)
    pencere.mainloop()