import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
from PyPDF2 import PdfMerger
import img2pdf
import os

class ImageToPDFApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Resimden PDF'ye Dönüştürücü")
        self.images = []
        self.thumbnails = []
        self.pdf_files = []
        self.pdf_listbox = None

        self.setup_ui()

    def setup_ui(self):
        frame = tk.Frame(self.root)
        frame.pack(padx=10, pady=5)

        tk.Button(frame, text="Resim Ekle", command=self.select_images).grid(row=0, column=0, padx=5)
        tk.Button(frame, text="Seçiliyi Kaldır", command=self.remove_selected).grid(row=0, column=1, padx=5)
        tk.Button(frame, text="↑", command=self.move_up).grid(row=0, column=2)
        tk.Button(frame, text="↓", command=self.move_down).grid(row=0, column=3)
        tk.Button(frame, text="PDF'ye Dönüştür", command=self.convert_to_pdf).grid(row=0, column=4, padx=5)

        self.listbox = tk.Listbox(self.root, width=60, height=8)
        self.listbox.pack(padx=10, pady=5)

        # Önizleme alanı
        preview_frame = tk.LabelFrame(self.root, text="Önizleme", padx=5, pady=5)
        preview_frame.pack(padx=10, pady=5, fill="both", expand=True)

        self.canvas = tk.Canvas(preview_frame, height=150)
        self.scrollbar = tk.Scrollbar(preview_frame, orient="horizontal", command=self.canvas.xview)
        self.canvas.configure(xscrollcommand=self.scrollbar.set)

        self.preview_container = tk.Frame(self.canvas)
        self.canvas.create_window((0, 0), window=self.preview_container, anchor="nw")

        self.canvas.pack(side="top", fill="both", expand=True)
        self.scrollbar.pack(side="bottom", fill="x")

        self.preview_container.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

        merge_frame = tk.LabelFrame(self.root, text="PDF Birleştirme", padx=5, pady=5)
        merge_frame.pack(padx=10, pady=10, fill="both", expand=True)

        btn_frame = tk.Frame(merge_frame)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="PDF Ekle", command=self.add_pdf).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Seçiliyi Kaldır", command=self.remove_pdf).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="↑", command=self.move_pdf_up).grid(row=0, column=2)
        tk.Button(btn_frame, text="↓", command=self.move_pdf_down).grid(row=0, column=3)
        tk.Button(btn_frame, text="PDF'leri Birleştir", command=self.merge_pdfs).grid(row=0, column=4, padx=5)

        self.pdf_listbox = tk.Listbox(merge_frame, width=60, height=8)
        self.pdf_listbox.pack(padx=10, pady=5)

    def select_images(self):
        files = filedialog.askopenfilenames(filetypes=[("Resim Dosyaları", "*.jpg *.jpeg *.png *.bmp")])
        for f in files:
            if f not in self.images:
                self.images.append(f)
                self.listbox.insert(tk.END, os.path.basename(f))
        self.update_previews()

    def remove_selected(self):
        selected = self.listbox.curselection()
        for i in reversed(selected):
            self.listbox.delete(i)
            del self.images[i]
        self.update_previews()

    def move_up(self):
        selected = self.listbox.curselection()
        for i in selected:
            if i > 0:
                self.images[i], self.images[i-1] = self.images[i-1], self.images[i]
                self.refresh_listbox(i, i-1)
        self.update_previews()

    def move_down(self):
        selected = self.listbox.curselection()
        for i in reversed(selected):
            if i < len(self.images) - 1:
                self.images[i], self.images[i+1] = self.images[i+1], self.images[i]
                self.refresh_listbox(i, i+1)
        self.update_previews()

    def refresh_listbox(self, i1, i2):
        items = list(self.listbox.get(0, tk.END))
        items[i1], items[i2] = items[i2], items[i1]
        self.listbox.delete(0, tk.END)
        for item in items:
            self.listbox.insert(tk.END, item)
        self.listbox.selection_set(i2)

    def update_previews(self):
        for widget in self.preview_container.winfo_children():
            widget.destroy()
        self.thumbnails.clear()

        for idx, path in enumerate(self.images):
            try:
                img = Image.open(path)
                img.thumbnail((100, 100))
                thumb = ImageTk.PhotoImage(img)
                self.thumbnails.append(thumb)
                lbl = tk.Label(self.preview_container, image=thumb)
                lbl.grid(row=0, column=idx, padx=5)
            except Exception as e:
                print(f"Önizleme hatası: {e}")

    def convert_to_pdf(self):
        if not self.images:
            messagebox.showwarning("Uyarı", "Lütfen en az bir resim seçin.")
            return

        output_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF dosyası", "*.pdf")])
        if not output_path:
            return

        try:
            with open(output_path, "wb") as f:
                f.write(img2pdf.convert(self.images))
            messagebox.showinfo("Başarılı", "PDF başarıyla oluşturuldu.")
        except Exception as e:
            messagebox.showerror("Hata", f"PDF oluşturulamadı:\n{e}")

    def add_pdf(self):
        files = filedialog.askopenfilenames(filetypes=[("PDF Dosyaları", "*.pdf")])
        for f in files:
            if f not in self.pdf_files:
                self.pdf_files.append(f)
                self.pdf_listbox.insert(tk.END, os.path.basename(f))

    def remove_pdf(self):
        selected = self.pdf_listbox.curselection()
        for i in reversed(selected):
            self.pdf_listbox.delete(i)
            del self.pdf_files[i]

    def move_pdf_up(self):
        selected = self.pdf_listbox.curselection()
        for i in selected:
            if i > 0:
                self.pdf_files[i], self.pdf_files[i - 1] = self.pdf_files[i - 1], self.pdf_files[i]
                self.refresh_pdf_listbox(i, i - 1)

    def move_pdf_down(self):
        selected = self.pdf_listbox.curselection()
        for i in reversed(selected):
            if i < len(self.pdf_files) - 1:
                self.pdf_files[i], self.pdf_files[i + 1] = self.pdf_files[i + 1], self.pdf_files[i]
                self.refresh_pdf_listbox(i, i + 1)

    def refresh_pdf_listbox(self, i1, i2):
        items = list(self.pdf_listbox.get(0, tk.END))
        items[i1], items[i2] = items[i2], items[i1]
        self.pdf_listbox.delete(0, tk.END)
        for item in items:
            self.pdf_listbox.insert(tk.END, item)
        self.pdf_listbox.selection_set(i2)

    def merge_pdfs(self):
        if not self.pdf_files:
            messagebox.showwarning("Uyarı", "Lütfen en az iki PDF dosyası ekleyin.")
            return

        output_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF dosyası", "*.pdf")])
        if not output_path:
            return

        try:
            merger = PdfMerger()
            for pdf in self.pdf_files:
                merger.append(pdf)
            merger.write(output_path)
            merger.close()
            messagebox.showinfo("Başarılı", "PDF dosyaları başarıyla birleştirildi.")
        except Exception as e:
            messagebox.showerror("Hata", f"PDF birleştirme başarısız:\n{e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = ImageToPDFApp(root)
    root.mainloop()