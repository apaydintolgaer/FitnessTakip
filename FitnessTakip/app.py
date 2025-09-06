import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

def vki_hesapla():
    try:
        kilo = float(entry_kilo.get())
        boy = float(entry_boy.get()) / 100 
        
        if boy == 0:
            messagebox.showerror("Hata", "Boy sıfır olamaz!")
            label_sonuc_vki.config(text="VKİ: Hata")
            return

        vki = kilo / (boy ** 2)
        label_sonuc_vki.config(text=f"VKİ: {vki:.2f}")

        if vki < 18.5:
            kategori = "Zayıf"
        elif 18.5 <= vki < 24.9:
            kategori = "Normal Kilolu"
        elif 25 <= vki < 29.9:
            kategori = "Fazla Kilolu"
        elif 30 <= vki < 34.9:
            kategori = "Obez (Sınıf I)"
        elif 35 <= vki < 39.9:
            kategori = "Obez (Sınıf II)"
        else:
            kategori = "Aşırı Obez (Sınıf III)"
        
        label_sonuc_vki_kategori.config(text=f"Kategori: {kategori}")

    except ValueError:
        messagebox.showerror("Hata", "Lütfen boy ve kilo alanlarına geçerli sayılar girin.")
    except Exception as e:
        messagebox.showerror("Hata", f"Bir hata oluştu: {e}")

def bmh_hesapla():
    try:
        kilo = float(entry_kilo.get())
        boy = float(entry_boy.get())
        yas = int(entry_yas.get())
        cinsiyet = combo_cinsiyet.get()

        if cinsiyet == "Erkek":
            bmh = (10 * kilo) + (6.25 * boy) - (5 * yas) + 5
        elif cinsiyet == "Kadın":
            bmh = (10 * kilo) + (6.25 * boy) - (5 * yas) - 161
        else:
            messagebox.showerror("Hata", "Lütfen cinsiyet seçiniz.")
            label_sonuc_bmh.config(text="BMH:")
            return
        
        label_sonuc_bmh.config(text=f"Bazal Metabolizma Hızı (BMH): {bmh:.2f} kcal")
        return bmh

    except ValueError:
        messagebox.showerror("Hata", "Lütfen tüm kişisel bilgi alanlarına geçerli değerler girin.")
        return None
    except Exception as e:
        messagebox.showerror("Hata", f"Bir hata oluştu: {e}")
        return None

def gunluk_kalori_ihtiyaci_hesapla():
    bmh = bmh_hesapla()
    if bmh is None:
        return

    aktivite_seviyesi = combo_aktivite_seviyesi.get()
    aktivite_carpani = {
        "Hareketsiz (Çok az veya hiç egzersiz)": 1.2,
        "Az Aktif (Hafif egzersiz/spor, 1-3 gün/hafta)": 1.375,
        "Orta Aktif (Orta egzersiz/spor, 3-5 gün/hafta)": 1.55,
        "Çok Aktif (Yoğun egzersiz/spor, 6-7 gün/hafta)": 1.725,
        "Ekstra Aktif (Çok yoğun egzersiz/spor, günde 2 kez)": 1.9
    }

    if aktivite_seviyesi not in aktivite_carpani:
        messagebox.showerror("Hata", "Lütfen geçerli bir aktivite seviyesi seçin.")
        label_sonuc_gunluk_kalori.config(text="Günlük Kalori İhtiyacı:")
        return

    gunluk_kalori = bmh * aktivite_carpani[aktivite_seviyesi]
    label_sonuc_gunluk_kalori.config(text=f"Günlük Kalori İhtiyacı: {gunluk_kalori:.2f} kcal")
    return gunluk_kalori

def kalori_takip_ekle():
    try:
        eklenen_kalori = float(entry_kalori_ekle.get())
        hedef_kalori_str = label_sonuc_gunluk_kalori.cget("text").split(":")[1].strip().replace("kcal", "").strip()
        
        if hedef_kalori_str == "-":
            messagebox.showwarning("Uyarı", "Lütfen önce günlük kalori ihtiyacınızı hesaplayın.")
            return

        hedef_kalori = float(hedef_kalori_str)
        
        suanki_kalori_str = label_sonuc_toplam_tuketilen_kalori.cget("text").split(":")[1].strip().replace("kcal", "").strip()
        if suanki_kalori_str == "-":
            suanki_kalori = 0.0
        else:
            suanki_kalori = float(suanki_kalori_str)

        yeni_toplam_kalori = suanki_kalori + eklenen_kalori
        kalan_kalori = hedef_kalori - yeni_toplam_kalori

        label_sonuc_toplam_tuketilen_kalori.config(text=f"Toplam Tüketilen Kalori: {yeni_toplam_kalori:.2f} kcal")
        label_sonuc_kalan_kalori.config(text=f"Kalan Kalori: {kalan_kalori:.2f} kcal")
        
        entry_kalori_ekle.delete(0, tk.END) 

    except ValueError:
        messagebox.showerror("Hata", "Lütfen geçerli bir kalori değeri girin.")
    except Exception as e:
        messagebox.showerror("Hata", f"Bir hata oluştu: {e}")

def ilerleme_kaydet():
    try:
        kilo = float(entry_kilo.get())

        messagebox.showinfo("İlerleme Kaydedildi", f"Güncel kilonuz ({kilo} kg) kaydedildi. Bu özellik ileride daha detaylı olacaktır.")
    except ValueError:
        messagebox.showerror("Hata", "Lütfen geçerli bir kilo değeri girin.")

def temizle():
    for entry in [entry_kullanici_adi, entry_yas, entry_boy, entry_kilo, entry_kalori_ekle]:
        entry.delete(0, tk.END)
    combo_cinsiyet.set('') 
    combo_aktivite_seviyesi.set('') 

    label_sonuc_vki.config(text="VKİ: -")
    label_sonuc_vki_kategori.config(text="Kategori: -")
    label_sonuc_bmh.config(text="Bazal Metabolizma Hızı (BMH): -")
    label_sonuc_gunluk_kalori.config(text="Günlük Kalori İhtiyacı: -")
    label_sonuc_toplam_tuketilen_kalori.config(text="Toplam Tüketilen Kalori: -")
    label_sonuc_kalan_kalori.config(text="Kalan Kalori: -")

def toggle_fullscreen(event=None):
    if pencere.attributes('-fullscreen'):
        pencere.attributes('-fullscreen', False)
    else:
        pencere.attributes('-fullscreen', True)


pencere = tk.Tk()
pencere.title("Fitness Takip Uygulaması")

pencere.attributes('-fullscreen', True) 

pencere.bind('<Escape>', toggle_fullscreen)

pencere.resizable(False, False) 

pencere.config(bg="lightblue")

main_frame = ttk.Frame(pencere, padding="20 20 20 20")
main_frame.pack(fill=tk.BOTH, expand=True) 

style = ttk.Style()
style.configure("Custom.TFrame", background="lightblue")
main_frame.configure(style="Custom.TFrame")


main_frame.columnconfigure(0, weight=1)
main_frame.columnconfigure(1, weight=1)

for i in range(20): 
    main_frame.rowconfigure(i, weight=1)


row_num = 0

def add_labeled_entry(label_text, master_frame):
    global row_num
    label = ttk.Label(master_frame, text=label_text, background="lightblue") 
    label.grid(row=row_num, column=0, padx=5, pady=5, sticky="e")
    entry = ttk.Entry(master_frame) 
    entry.grid(row=row_num, column=1, padx=5, pady=5, sticky="ew") 
    row_num += 1
    return entry

def add_labeled_combobox(label_text, options, master_frame):
    global row_num
    label = ttk.Label(master_frame, text=label_text, background="lightblue") 
    label.grid(row=row_num, column=0, padx=5, pady=5, sticky="e")
    combo = ttk.Combobox(master_frame, values=options, state="readonly")
    combo.grid(row=row_num, column=1, padx=5, pady=5, sticky="ew")
    row_num += 1
    return combo

frame_kisisel_bilgiler = ttk.LabelFrame(main_frame, text="Kişisel Bilgiler", padding="15 15 15 15")
frame_kisisel_bilgiler.grid(row=row_num, column=0, columnspan=2, padx=15, pady=15, sticky="ew")
frame_kisisel_bilgiler.columnconfigure(0, weight=1)
frame_kisisel_bilgiler.columnconfigure(1, weight=1)
style.configure("TLabelframe.Label", background="lightblue") 
row_num += 1

current_frame_row_num = 0 

def add_labeled_entry_to_frame(label_text, frame):
    global current_frame_row_num
    label = ttk.Label(frame, text=label_text, background="lightblue")
    label.grid(row=current_frame_row_num, column=0, padx=5, pady=5, sticky="e")
    entry = ttk.Entry(frame)
    entry.grid(row=current_frame_row_num, column=1, padx=5, pady=5, sticky="ew")
    current_frame_row_num += 1
    return entry

def add_labeled_combobox_to_frame(label_text, options, frame):
    global current_frame_row_num
    label = ttk.Label(frame, text=label_text, background="lightblue")
    label.grid(row=current_frame_row_num, column=0, padx=5, pady=5, sticky="e")
    combo = ttk.Combobox(frame, values=options, state="readonly")
    combo.grid(row=current_frame_row_num, column=1, padx=5, pady=5, sticky="ew")
    current_frame_row_num += 1
    return combo

entry_kullanici_adi = add_labeled_entry_to_frame("Kullanıcı Adı:", frame_kisisel_bilgiler)
entry_yas = add_labeled_entry_to_frame("Yaş:", frame_kisisel_bilgiler)
combo_cinsiyet = add_labeled_combobox_to_frame("Cinsiyet:", ["Erkek", "Kadın"], frame_kisisel_bilgiler)
entry_boy = add_labeled_entry_to_frame("Boy (cm):", frame_kisisel_bilgiler) 
entry_kilo = add_labeled_entry_to_frame("Kilo (kg):", frame_kisisel_bilgiler) 

frame_kalori_aktivite = ttk.LabelFrame(main_frame, text="Kalori ve Aktivite", padding="15 15 15 15")
frame_kalori_aktivite.grid(row=row_num, column=0, columnspan=2, padx=15, pady=15, sticky="ew")
frame_kalori_aktivite.columnconfigure(0, weight=1)
frame_kalori_aktivite.columnconfigure(1, weight=1)
row_num += 1

current_frame_row_num = 0 

def add_labeled_entry_to_kalori_frame(label_text, frame):
    global current_frame_row_num
    label = ttk.Label(frame, text=label_text, background="lightblue")
    label.grid(row=current_frame_row_num, column=0, padx=5, pady=5, sticky="e")
    entry = ttk.Entry(frame)
    entry.grid(row=current_frame_row_num, column=1, padx=5, pady=5, sticky="ew")
    current_frame_row_num += 1
    return entry

def add_labeled_combobox_to_kalori_frame(label_text, options, frame):
    global current_frame_row_num
    label = ttk.Label(frame, text=label_text, background="lightblue") 
    label.grid(row=current_frame_row_num, column=0, padx=5, pady=5, sticky="e")
    combo = ttk.Combobox(frame, values=options, state="readonly")
    combo.grid(row=current_frame_row_num, column=1, padx=5, pady=5, sticky="ew")
    current_frame_row_num += 1
    return combo

combo_aktivite_seviyesi = add_labeled_combobox_to_kalori_frame(
    "Aktivite Seviyesi:", 
    ["Hareketsiz (Çok az veya hiç egzersiz)", 
     "Az Aktif (Hafif egzersiz/spor, 1-3 gün/hafta)", 
     "Orta Aktif (Orta egzersiz/spor, 3-5 gün/hafta)", 
     "Çok Aktif (Yoğun egzersiz/spor, 6-7 gün/hafta)", 
     "Ekstra Aktif (Çok yoğun egzersiz/spor, günde 2 kez)"],
    frame_kalori_aktivite
)
entry_kalori_ekle = add_labeled_entry_to_kalori_frame("Tüketilen Kalori Ekle:", frame_kalori_aktivite)

ttk.Button(main_frame, text="VKİ Hesapla", command=vki_hesapla).grid(row=row_num, column=0, columnspan=2, pady=10, sticky="ew")
row_num += 1

ttk.Button(main_frame, text="BMH Hesapla", command=bmh_hesapla).grid(row=row_num, column=0, columnspan=2, pady=10, sticky="ew")
row_num += 1

ttk.Button(main_frame, text="Günlük Kalori İhtiyacı Hesapla", command=gunluk_kalori_ihtiyaci_hesapla).grid(row=row_num, column=0, columnspan=2, pady=10, sticky="ew")
row_num += 1

ttk.Button(main_frame, text="Kalori Ekle", command=kalori_takip_ekle).grid(row=row_num, column=0, columnspan=2, pady=10, sticky="ew")
row_num += 1

ttk.Button(main_frame, text="İlerleme Kaydet (Kilo)", command=ilerleme_kaydet).grid(row=row_num, column=0, columnspan=2, pady=10, sticky="ew")
row_num += 1

ttk.Button(main_frame, text="Temizle", command=temizle).grid(row=row_num, column=0, columnspan=2, pady=10, sticky="ew")
row_num += 1

label_sonuc_vki = ttk.Label(main_frame, text="VKİ: -", font=("Arial", 12, "bold"), background="lightblue") 
label_sonuc_vki.grid(row=row_num, column=0, columnspan=2, pady=5, sticky="w")
row_num += 1

label_sonuc_vki_kategori = ttk.Label(main_frame, text="Kategori: -", font=("Arial", 12, "bold"), background="lightblue") 
label_sonuc_vki_kategori.grid(row=row_num, column=0, columnspan=2, pady=5, sticky="w")
row_num += 1

label_sonuc_bmh = ttk.Label(main_frame, text="Bazal Metabolizma Hızı (BMH): -", font=("Arial", 12, "bold"), background="lightblue") 
label_sonuc_bmh.grid(row=row_num, column=0, columnspan=2, pady=5, sticky="w")
row_num += 1

label_sonuc_gunluk_kalori = ttk.Label(main_frame, text="Günlük Kalori İhtiyacı: -", font=("Arial", 12, "bold"), background="lightblue") 
label_sonuc_gunluk_kalori.grid(row=row_num, column=0, columnspan=2, pady=5, sticky="w")
row_num += 1

label_sonuc_toplam_tuketilen_kalori = ttk.Label(main_frame, text="Toplam Tüketilen Kalori: -", font=("Arial", 12, "bold"), background="lightblue") 
label_sonuc_toplam_tuketilen_kalori.grid(row=row_num, column=0, columnspan=2, pady=5, sticky="w")
row_num += 1

label_sonuc_kalan_kalori = ttk.Label(main_frame, text="Kalan Kalori: -", font=("Arial", 12, "bold"), background="lightblue") 
label_sonuc_kalan_kalori.grid(row=row_num, column=0, columnspan=2, pady=5, sticky="w")
row_num += 1


pencere.mainloop()