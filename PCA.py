#Hedefim parolanın güçlülüğünü test eden bir masaüstü uyguluma tasarlamak aynı zamanda girilen şifreleri "şifreleyerek" saklayacak.


import tkinter as tk
from tkinter import ttk, messagebox
import re
import base64
import os
import hashlib
from tkinter import PhotoImage

 
def analiz_et(parola: str) -> dict:
    """Parolayı analiz eder, kriterler ve puan döndürür."""
    kriterler = {
        "8+ karakter":          len(parola) >= 8,
        "Büyük harf (A-Z)":     bool(re.search(r"[A-Z]", parola)),
        "Küçük harf (a-z)":     bool(re.search(r"[a-z]", parola)),
        "Rakam (0-9)":          bool(re.search(r"[0-9]", parola)),
        "Özel karakter (!@#$)": bool(re.search(r"[^A-Za-z0-9]", parola)),
        "12+ karakter (bonus)": len(parola) >= 12,
    }
    puan = sum(kriterler.values())
    return {"kriterler": kriterler, "puan": puan}
 
 
def guc_etiketi(puan: int) -> tuple:
    """Puana göre etiket ve renk döndürür."""
    seviyeler = [
        (1, "Çok Zayıf",  "#E24B4A"),
        (2, "Zayıf",      "#EF9F27"),
        (3, "Orta",       "#FAC775"),
        (4, "İyi",        "#639922"),
        (5, "Güçlü",      "#1D9E75"),
        (6, "Çok Güçlü",  "#0F6E56"),
    ]
    for esik, etiket, renk in seviyeler:
        if puan <= esik:
            return etiket, renk
    return seviyeler[-1][1], seviyeler[-1][2]
 
 
def onerileri_olustur(kriterler: dict) -> list:
    """Eksik kriterler için öneri listesi döndürür."""
    mesajlar = {
        "8+ karakter":          "En az 8 karakter kullanın",
        "Büyük harf (A-Z)":     "En az bir büyük harf ekleyin (A-Z)",
        "Küçük harf (a-z)":     "En az bir küçük harf ekleyin (a-z)",
        "Rakam (0-9)":          "En az bir rakam ekleyin (0-9)",
        "Özel karakter (!@#$)": "Özel karakter ekleyin: !@#$%^&*",
        "12+ karakter (bonus)": "12+ karakter kullanarak gücü artırın",
    }
    return [mesajlar[k] for k, v in kriterler.items() if not v]
 
 

 
class ParolaKontrolUygulamasi:
    ARKA_PLAN   = "#1E1E2E"
    KART_RENK   = "#2A2A3E"
    METIN       = "#CDD6F4"
    METIN_SOLUK = "#6C7086"
    KENARLIK    = "#45475A"
    VURGU       = "#CBA6F7"
    
    def __init__(self, kok: tk.Tk):
        self.kok = kok
        self.kok.title("Parola Güçlülük Kontrolü")
        self.kok.geometry("560x820")
        self.kok.resizable(False, False)
        self.kok.configure(bg=self.ARKA_PLAN)
 
        self.goster_var = tk.BooleanVar(value=False)
        self.panel_acik = False
        self.sifre_satirlari = []
        self._arayuz_olustur()
 
        icon = PhotoImage(file="PCA.png")
        self.kok.iconphoto(True, icon)
    
    def _arayuz_olustur(self):

        canvas = tk.Canvas(self.kok, bg=self.ARKA_PLAN, highlightthickness=0)
        scrollbar = tk.Scrollbar(self.kok, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)
 
        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)
 
        ana = tk.Frame(canvas, bg=self.ARKA_PLAN, padx=30, pady=30)
        ana_pencere = canvas.create_window((0, 0), window=ana, anchor="nw")
 
        def _yeniden_boyutlandir(e):
            canvas.configure(scrollregion=canvas.bbox("all"))
            canvas.itemconfig(ana_pencere, width=canvas.winfo_width())
 
        ana.bind("<Configure>", _yeniden_boyutlandir)
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(ana_pencere, width=e.width))
 
        def _fare_scroll(e):
            canvas.yview_scroll(int(-1 * (e.delta / 120)), "units")
        canvas.bind_all("<MouseWheel>", _fare_scroll)
 
       
        tk.Label(ana, text="🔐 Parola Güçlülük Kontrolü",
                 bg=self.ARKA_PLAN, fg=self.VURGU,
                 font=("Segoe UI", 16, "bold")).pack(anchor="w")
        tk.Label(ana,
                 text="Parolanızı yazın — güçlülüğü anında görün.",
                 bg=self.ARKA_PLAN, fg=self.METIN_SOLUK,
                 font=("Segoe UI", 10)).pack(anchor="w", pady=(2, 20))
 
      
        giris_cerceve = tk.Frame(ana, bg=self.KART_RENK,
                                  highlightbackground=self.KENARLIK,
                                  highlightthickness=1, pady=4, padx=8)
        giris_cerceve.pack(fill="x", pady=(0, 8))
 
        self.parola_degisken = tk.StringVar()
        self.parola_degisken.trace_add("write", self._guncelle)
 
        self.giris = tk.Entry(giris_cerceve,
                              textvariable=self.parola_degisken,
                              show="●", font=("Consolas", 14),
                              bg=self.KART_RENK, fg=self.METIN,
                              insertbackground=self.METIN,
                              relief="flat", bd=0)
        self.giris.pack(side="left", fill="x", expand=True, ipady=8)
 
        goster_btn = tk.Checkbutton(giris_cerceve, text="Göster",
                                     variable=self.goster_var,
                                     command=self._gorunurlugu_degistir,
                                     bg=self.KART_RENK, fg=self.METIN_SOLUK,
                                     selectcolor=self.KART_RENK,
                                     activebackground=self.KART_RENK,
                                     activeforeground=self.VURGU,
                                     font=("Segoe UI", 9), bd=0,
                                     cursor="hand2")
        goster_btn.pack(side="right", padx=4)
 
        
        cerceve_bar = tk.Frame(ana, bg=self.ARKA_PLAN)
        cerceve_bar.pack(fill="x", pady=(4, 2))
 
        self.etiket_degisken = tk.StringVar(value="—")
        tk.Label(cerceve_bar, text="Güç skoru",
                 bg=self.ARKA_PLAN, fg=self.METIN_SOLUK,
                 font=("Segoe UI", 9)).pack(side="left")
        self.guc_etiketi_label = tk.Label(cerceve_bar,
                                          textvariable=self.etiket_degisken,
                                          bg=self.ARKA_PLAN, fg=self.METIN_SOLUK,
                                          font=("Segoe UI", 9, "bold"))
        self.guc_etiketi_label.pack(side="right")
 
        stil = ttk.Style()
        stil.theme_use("default")
        stil.configure("Guc.Horizontal.TProgressbar",
                       troughcolor=self.KENARLIK,
                       background=self.VURGU,
                       thickness=10)
        self.bar = ttk.Progressbar(ana, style="Guc.Horizontal.TProgressbar",
                                   maximum=6, value=0, length=500)
        self.bar.pack(fill="x", pady=(2, 20))
 
        
        tk.Label(ana, text="Kriterler", bg=self.ARKA_PLAN, fg=self.METIN_SOLUK,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 6))
 
        izgara = tk.Frame(ana, bg=self.ARKA_PLAN)
        izgara.pack(fill="x", pady=(0, 16))
        izgara.columnconfigure(0, weight=1)
        izgara.columnconfigure(1, weight=1)
 
        self.kriter_etikletleri: dict = {}
        kriterler_listesi = [
            "8+ karakter", "Büyük harf (A-Z)",
            "Küçük harf (a-z)", "Rakam (0-9)",
            "Özel karakter (!@#$)", "12+ karakter (bonus)",
        ]
        for i, isim in enumerate(kriterler_listesi):
            satir, sutun = divmod(i, 2)
            cerceve = tk.Frame(izgara, bg=self.KART_RENK,
                                highlightbackground=self.KENARLIK,
                                highlightthickness=1)
            cerceve.grid(row=satir, column=sutun,
                         padx=(0 if sutun else 0, 6 if sutun == 0 else 0),
                         pady=4, sticky="ew", ipadx=10, ipady=6)
 
            nokta = tk.Label(cerceve, text="●", bg=self.KART_RENK,
                             fg=self.KENARLIK, font=("Segoe UI", 10))
            nokta.pack(side="left", padx=(8, 6))
 
            tk.Label(cerceve, text=isim, bg=self.KART_RENK,
                     fg=self.METIN_SOLUK, font=("Segoe UI", 9)).pack(side="left")
 
            self.kriter_etikletleri[isim] = nokta
 
        izgara.columnconfigure(0, uniform="col")
        izgara.columnconfigure(1, uniform="col")
 
        
        tk.Label(ana, text="Öneriler", bg=self.ARKA_PLAN, fg=self.METIN_SOLUK,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 6))
 
        self.oneri_cerceve = tk.Frame(ana, bg=self.KART_RENK,
                                       highlightbackground=self.KENARLIK,
                                       highlightthickness=1)
        self.oneri_cerceve.pack(fill="x")
 
        self.oneri_metin = tk.Label(self.oneri_cerceve,
                                     text="Şifrenizi yazmaya başlayın…",
                                     bg=self.KART_RENK, fg=self.METIN_SOLUK,
                                     font=("Segoe UI", 10), justify="left",
                                     anchor="w", wraplength=460)
        self.oneri_metin.pack(fill="x", padx=14, pady=12)
 
        
        kaydet_btn = tk.Button(ana, text="💾  Bu şifreyi kaydet",
                               bg=self.KART_RENK, fg=self.VURGU,
                               font=("Segoe UI", 10), relief="flat",
                               activebackground=self.KENARLIK,
                               activeforeground=self.VURGU,
                               cursor="hand2", bd=0, pady=8,
                               command=self._kaydet_sor)
        kaydet_btn.pack(fill="x", pady=(16, 4))
 
         
        tk.Button(ana, text="🗂  Şifrelerim",
                  bg=self.KART_RENK, fg=self.METIN,
                  font=("Segoe UI", 10), relief="flat",
                  activebackground=self.KENARLIK,
                  activeforeground=self.METIN,
                  cursor="hand2", bd=0, pady=8,
                  command=self._sifrelerim_toggle).pack(fill="x", pady=(0, 8))
 
        
        self.sifrelerim_panel = tk.Frame(ana, bg=self.KART_RENK,
                                          highlightbackground=self.KENARLIK,
                                          highlightthickness=1)
 
        
        giris_f = tk.Frame(self.sifrelerim_panel, bg=self.KART_RENK)
        giris_f.pack(fill="x", padx=12, pady=(12, 6))
 
        tk.Label(giris_f, text="Ana şifre:",
                 bg=self.KART_RENK, fg=self.METIN_SOLUK,
                 font=("Segoe UI", 9)).pack(side="left", padx=(0, 8))
 
        self.ana_sifre_var = tk.StringVar()
        self.ana_sifre_giris = tk.Entry(giris_f, textvariable=self.ana_sifre_var,
                                         show="●", font=("Consolas", 11),
                                         bg=self.ARKA_PLAN, fg=self.METIN,
                                         insertbackground=self.METIN,
                                         relief="flat", bd=0, width=20)
        self.ana_sifre_giris.pack(side="left", fill="x", expand=True, ipady=5)
 
        tk.Button(giris_f, text="Gir", command=self._sifrelerim_goster,
                  bg=self.VURGU, fg=self.ARKA_PLAN,
                  font=("Segoe UI", 9, "bold"), relief="flat",
                  cursor="hand2", padx=10, pady=4).pack(side="left", padx=(8, 0))
 
        self.ana_sifre_giris.bind("<Return>", lambda e: self._sifrelerim_goster())
 
        
        self.liste_cerceve = tk.Frame(self.sifrelerim_panel, bg=self.KART_RENK)
        self.liste_cerceve.pack(fill="x", padx=12, pady=(0, 12))
 
        
        tk.Label(ana,
                 text="🔒  Parolanız cihazınızdan dışarı çıkmaz.",
                 bg=self.ARKA_PLAN, fg=self.METIN_SOLUK,
                 font=("Segoe UI", 8)).pack(pady=(4, 0))
 
        self.giris.focus()
 
    
 
    def _gorunurlugu_degistir(self):
        self.giris.config(show="" if self.goster_var.get() else "●")
 
    def _guncelle(self, *_):
        parola = self.parola_degisken.get()
        if not parola:
            self._sifirla()
            return
 
        sonuc     = analiz_et(parola)
        puan      = sonuc["puan"]
        kriterler = sonuc["kriterler"]
        etiket, renk = guc_etiketi(puan)
 
        
        self.bar["value"] = puan
        stil = ttk.Style()
        stil.configure("Guc.Horizontal.TProgressbar", background=renk)
 
        self.etiket_degisken.set(etiket)
        self.guc_etiketi_label.config(fg=renk)
 
        
        for isim, nokta in self.kriter_etikletleri.items():
            gecti = kriterler.get(isim, False)
            nokta.config(fg="#1D9E75" if gecti else self.KENARLIK)
 
        
        oneriler = onerileri_olustur(kriterler)
        if oneriler:
            metin = "\n".join(f"  • {o}" for o in oneriler)
        else:
            metin = "✓  Harika! Parolanız tüm kriterleri karşılıyor."
        self.oneri_metin.config(text=metin,
                                fg="#1D9E75" if not oneriler else self.METIN_SOLUK)
 
    def _ana_sifre_hash_dosyasi(self):
        return "ana_sifre.hash"
 
    def _ana_sifre_kayitli_mi(self): 
        return os.path.exists(self._ana_sifre_hash_dosyasi())
 
    def _ana_sifre_hash(self, sifre: str) -> str:
        return hashlib.sha256(sifre.encode()).hexdigest()
 
    def _ana_sifre_dogru_mu(self, sifre: str) -> bool:
        if not self._ana_sifre_kayitli_mi():
            return False
        if os.path.getsize(self._ana_sifre_hash_dosyasi()) == 0:
            return False
        with open(self._ana_sifre_hash_dosyasi(), "r") as f:
            kayitli = f.read().strip()
        return kayitli == self._ana_sifre_hash(sifre)
 
    def _sifrelerim_toggle(self):
        if self.panel_acik:
            self.sifrelerim_panel.pack_forget()
            self.panel_acik = False
            self.ana_sifre_var.set("")
            for w in self.liste_cerceve.winfo_children():
                w.destroy()
        else:
            self.sifrelerim_panel.pack(fill="x", pady=(0, 8))
            self.panel_acik = True
            self.ana_sifre_giris.focus()
 
    def _sifrelerim_goster(self):
        giriLen_sifre = self.ana_sifre_var.get()
 
        if not self._ana_sifre_kayitli_mi() or os.path.getsize(self._ana_sifre_hash_dosyasi()) == 0:
            
            cevap = messagebox.askyesno(
                "Ana Şifre Belirle",
                "Henüz bir ana şifre belirlemediniz.\n"
                "Girdiğiniz şifre ana şifreniz olarak kaydedilsin mi?"
            )
            if not cevap:
                return
            with open(self._ana_sifre_hash_dosyasi(), "w") as f:
                f.write(self._ana_sifre_hash(giriLen_sifre))
            messagebox.showinfo("Tamam", "Ana şifreniz kaydedildi.")
 
        if not self._ana_sifre_dogru_mu(giriLen_sifre):
            messagebox.showerror("Hatalı Şifre", "Ana şifre yanlış.")
            self.ana_sifre_var.set("")
            return
 
        
        for w in self.liste_cerceve.winfo_children():
            w.destroy()
 
        if not os.path.exists("sifrelerim.txt"):
            tk.Label(self.liste_cerceve,
                     text="Henüz kayıtlı şifre yok.",
                     bg=self.KART_RENK, fg=self.METIN_SOLUK,
                     font=("Segoe UI", 9)).pack(anchor="w", pady=6)
            return
 
        with open("sifrelerim.txt", "r", encoding="utf-8") as f:
            satirlar = [s.strip() for s in f.readlines() if s.strip()]
 
        self.sifre_satirlari = []
 
        for satir in satirlar:
            if ": " not in satir:
                continue
            isim, sifreli = satir.split(": ", 1)
            gercek = base64.b64decode(sifreli.encode()).decode()
 
            satir_f = tk.Frame(self.liste_cerceve, bg=self.KART_RENK)
            satir_f.pack(fill="x", pady=3)
 
            tk.Label(satir_f, text=f"{isim}:",
                     bg=self.KART_RENK, fg=self.METIN,
                     font=("Segoe UI", 9, "bold"), width=14, anchor="w"
                     ).pack(side="left")
 
            goster_var = tk.BooleanVar(value=False)
            deger_label = tk.Label(satir_f, text="●●●●●●●●",
                                   bg=self.KART_RENK, fg=self.METIN_SOLUK,
                                   font=("Consolas", 9))
            deger_label.pack(side="left", padx=(4, 8))
 
            def goster_gizle(lbl=deger_label, val=gercek, var=goster_var):
                if var.get():
                    lbl.config(text=val, fg=self.METIN)
                else:
                    lbl.config(text="●●●●●●●●", fg=self.METIN_SOLUK)
 
            tk.Checkbutton(satir_f, text="göster",
                           variable=goster_var,
                           command=goster_gizle,
                           bg=self.KART_RENK, fg=self.METIN_SOLUK,
                           selectcolor=self.KART_RENK,
                           activebackground=self.KART_RENK,
                           font=("Segoe UI", 8), bd=0,
                           cursor="hand2").pack(side="left")
 
            self.sifre_satirlari.append((isim, gercek))
 
    def _kaydet_sor(self):
        parola = self.parola_degisken.get()
        if not parola:
            messagebox.showwarning("Uyarı", "Önce bir şifre girin.")
            return
 
        cevap = messagebox.askyesno("Şifreyi Kaydet",
                                    "Bu şifreyi kaydetmek istiyor musunuz?")
        if not cevap:
            return
 
        pencere = tk.Toplevel(self.kok)
        pencere.title("Neyin şifresi?")
        pencere.geometry("360x180")
        pencere.configure(bg=self.ARKA_PLAN)
        pencere.resizable(False, False)
        pencere.grab_set()
 
        tk.Label(pencere, text="Neyin şifresi olduğunu yazın:",
                 bg=self.ARKA_PLAN, fg=self.METIN,
                 font=("Segoe UI", 11)).pack(pady=(24, 8))
 
        isim_degisken = tk.StringVar()
        isim_giris = tk.Entry(pencere, textvariable=isim_degisken,
                              font=("Segoe UI", 12),
                              bg=self.KART_RENK, fg=self.METIN,
                              insertbackground=self.METIN,
                              relief="flat", bd=0)
        isim_giris.pack(fill="x", padx=24, ipady=8)
        isim_giris.focus()
 
        def kaydet():
            isim = isim_degisken.get().strip()
            if not isim:
                messagebox.showwarning("Uyarı", "Lütfen bir isim girin.", parent=pencere)
                return
            self._dosyaya_kaydet(isim, parola)
            pencere.destroy()
            messagebox.showinfo("Kaydedildi", f'"{isim}" sifresi kaydedildi.')
 
        tk.Button(pencere, text="Kaydet", command=kaydet,
                  bg=self.VURGU, fg=self.ARKA_PLAN,
                  font=("Segoe UI", 10, "bold"), relief="flat",
                  cursor="hand2", pady=6).pack(fill="x", padx=24, pady=16)
 
        pencere.bind("<Return>", lambda e: kaydet())
 
    def _dosyaya_kaydet(self, isim: str, parola: str):
        sifreli = base64.b64encode(parola.encode()).decode()
        satir = f"{isim}: {sifreli}\n"
        with open("sifrelerim.txt", "a", encoding="utf-8") as f:
            f.write(satir)
 
    def _sifirla(self):
        self.bar["value"] = 0
        self.etiket_degisken.set("—")
        self.guc_etiketi_label.config(fg=self.METIN_SOLUK)
        for nokta in self.kriter_etikletleri.values():
            nokta.config(fg=self.KENARLIK)
        self.oneri_metin.config(text="Şifrenizi yazmaya başlayın…",
                                fg=self.METIN_SOLUK)
 
 

 
if __name__ == "__main__":
    kok = tk.Tk()
    uygulama = ParolaKontrolUygulamasi(kok)
    kok.mainloop()