import tkinter as tk # it can requre installing pillow, do it through CMD: pip install pillow
from tkinter import filedialog, messagebox# Folder: python_name\imageViewer | File: image.py
from PIL import Image, ImageTk 
''' PIL stands for Python Imaging Library - it is for image handling
Image - it provides image I/O and manipulation
ImageTK - converts Pillow images into tkinter-camptable images
filedialog - provides file and directory selection dialog (open file, save file, choose folder)
messagebox - provides standart modal message dialogs (info, warnings, errors)'''
class ImageViewerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Viewer")
        self.root.geometry("600x400")
        # Label to display image
        self.image_label = tk.Label(self.root, text="No image selected", bg="gray", fg="white")
        self.image_label.pack(fill=tk.BOTH, expand=True)
        # Button to browse images
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        self.browse_btn = tk.Button(btn_frame, text="Browse Image", command=self.browse_image)
        self.browse_btn.pack()
        self.current_img = None
    def browse_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[
                ("Image Files", "*.png;*.jpg;*.jpeg;*.bmp;*.gif;*.webp;"),
                ("All Files", "*.*")
            ]
        )
        if not file_path:
            return
        try:
            img = Image.open(file_path)
            # Resize to fit window, preserving aspect ratio
            max_w, max_h = self.root.winfo_width(), self.root.winfo_height()
            # Use LANCZOS resampling for quality
            img.thumbnail((max_w, max_h), Image.LANCZOS)
            self.current_img = ImageTk.PhotoImage(img)
            self.image_label.config(image=self.current_img, text="")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image:\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageViewerApp(root)
    root.mainloop()
