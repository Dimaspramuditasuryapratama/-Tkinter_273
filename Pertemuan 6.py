from tkinter import *

root = Tk()
root.geometry("500x400")
root.title("Aplikasi Prediksi Prodi Pilihan")

def getvals():
    # Ambil semua nilai dari entry
    nilai_input = [v.get() for v in nilai_vars]
    print("Semua Nilai:", nilai_input)
    
    # Contoh hasil prediksi (masih statis)
    result = "Teknologi Informasi"
    resultLabel.config(text=result)
    print(result)

# Judul 
Label(root, text="Prediksi Prodi", font="elephant 15 bold").grid(row=0, column=3)

# List untuk menyimpan semua variabel nilai
nilai_vars = []

# Membuat label dan entry dengan loop
for i in range(10):
    Label(root, text=f"Nilai {i+1}").grid(row=i+1, column=2)
    var = StringVar()
    Entry(root, textvariable=var).grid(row=i+1, column=3)
    nilai_vars.append(var)

# Tombol dan label hasil
Button(root, text="Cek Prediksi", command=getvals).grid(row=11, column=3)
resultLabel = Label(root, text="", font="elephant 12 bold")
resultLabel.grid(row=12, column=3)

root.mainloop()