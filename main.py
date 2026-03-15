import tkinter as tk
from tkinter import ttk
import os 
from PIL import Image, ImageTk

class ImageCollection :
    def __init__ (self,root:tk.Tk, image_folder:str):
        self.root = root
        self.root.title('ImageCollection')
        self.root.geometry("900x600")
        self.root.configure(bg = "#d9d9d9")
        self.image_folder = image_folder
        self.image_paths = self.load_images()
        self.index = 0

        if not self.image_paths :
            raise ValueError("No images found in this specified folder !")

        
        self.images = []
        self.resize_images()


        tk.Label(root,image = self.images[0]).grid(row=0,column=0)        
        tk.Label(root,image = self.images[1]).grid(row=0,column=1)        
        tk.Label(root,image = self.images[2]).grid(row=0,column=2)        
        tk.Label(root,image = self.images[3]).grid(row=1,column=0)        
        tk.Label(root,image = self.images[4]).grid(row=1,column=1)        
        tk.Label(root,image = self.images[5]).grid(row=1,column=2)        


    def load_images(self):
        supported_formats = (".jpg",".jpeg",".png",".gif",".bmp")
        return[
            os.path.join(self.image_folder,file)
            for file in os.listdir(self.image_folder)
            if file.lower().endswith(supported_formats)
        ]
        
    def resize_images(self):
        img1 = Image.open("images/img1.jpg").resize((200,250))
        tk1 = ImageTk.PhotoImage(img1)
        self.images.append(tk1)
        
        img2 = Image.open("images/img2.jpg").resize((400,250))
        tk2 = ImageTk.PhotoImage(img2)
        self.images.append(tk2)
        
        img3 = Image.open("images/img3.jpg").resize((200,250))
        tk3 = ImageTk.PhotoImage(img3)
        self.images.append(tk3)

        img4 = Image.open("images/img4.jpg").resize((200,350))
        tk4 = ImageTk.PhotoImage(img4)
        self.images.append(tk4)

        img5 = Image.open("images/img5.jpg").resize((400,350))
        tk5 = ImageTk.PhotoImage(img5)
        self.images.append(tk5)

        img6 = Image.open("images/img6.jpg").resize((200,350))
        tk6 = ImageTk.PhotoImage(img6)
        self.images.append(tk6)
        
if __name__ == "__main__":
    root = tk.Tk()
    folder_path = "images"
    app = ImageCollection(root,folder_path)
    root.mainloop()

