import os
import json
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
import cv2
from config import DATASET_DIR, MATURITY_CLASSES, GRADE_CLASSES, MATURITY_LABELS, GRADE_LABELS


class AppleAnnotator:
    def __init__(self, master):
        self.master = master
        self.master.title("苹果成熟度与分级标注工具")
        self.master.geometry("900x700")
        
        self.images = []
        self.current_idx = 0
        self.annotations = {}
        self.current_image_path = None
        
        self.setup_ui()
        
    def setup_ui(self):
        control_frame = tk.Frame(self.master)
        control_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.btn_load = tk.Button(control_frame, text="加载图像文件夹", command=self.load_images)
        self.btn_load.pack(side=tk.LEFT, padx=5)
        
        self.btn_save = tk.Button(control_frame, text="保存标注", command=self.save_annotations)
        self.btn_save.pack(side=tk.LEFT, padx=5)
        
        self.btn_load_annotations = tk.Button(control_frame, text="加载已有标注", command=self.load_annotations)
        self.btn_load_annotations.pack(side=tk.LEFT, padx=5)
        
        self.image_label = tk.Label(control_frame, text="当前图像: 0 / 0")
        self.image_label.pack(side=tk.RIGHT, padx=10)
        
        nav_frame = tk.Frame(self.master)
        nav_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.btn_prev = tk.Button(nav_frame, text="上一张 (←)", command=self.prev_image, width=15)
        self.btn_prev.pack(side=tk.LEFT, padx=5)
        
        self.btn_next = tk.Button(nav_frame, text="下一张 (→)", command=self.next_image, width=15)
        self.btn_next.pack(side=tk.RIGHT, padx=5)
        
        self.canvas = tk.Canvas(self.master, width=800, height=500, bg='gray')
        self.canvas.pack(pady=10)
        
        maturity_frame = tk.LabelFrame(self.master, text="成熟度标注", padx=10, pady=5)
        maturity_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.maturity_var = tk.StringVar(value="")
        
        for i, (class_name, label) in enumerate(zip(MATURITY_CLASSES, [MATURITY_LABELS[c] for c in MATURITY_CLASSES])):
            rb = tk.Radiobutton(
                maturity_frame, 
                text=label, 
                variable=self.maturity_var, 
                value=class_name,
                command=self.on_annotation_change
            )
            rb.pack(side=tk.LEFT, padx=20)
        
        grade_frame = tk.LabelFrame(self.master, text="果品分级", padx=10, pady=5)
        grade_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.grade_var = tk.StringVar(value="")
        
        for i, (class_name, label) in enumerate(zip(GRADE_CLASSES, [GRADE_LABELS[c] for c in GRADE_CLASSES])):
            rb = tk.Radiobutton(
                grade_frame, 
                text=label, 
                variable=self.grade_var, 
                value=class_name,
                command=self.on_annotation_change
            )
            rb.pack(side=tk.LEFT, padx=20)
        
        self.master.bind('<Left>', lambda e: self.prev_image())
        self.master.bind('<Right>', lambda e: self.next_image())
        self.master.bind('<Key-1>', lambda e: self.set_maturity(0))
        self.master.bind('<Key-2>', lambda e: self.set_maturity(1))
        self.master.bind('<Key-3>', lambda e: self.set_maturity(2))
        self.master.bind('<Key-4>', lambda e: self.set_maturity(3))
        self.master.bind('<Key-5>', lambda e: self.set_grade(0))
        self.master.bind('<Key-6>', lambda e: self.set_grade(1))
        self.master.bind('<Key-7>', lambda e: self.set_grade(2))
        
    def load_images(self):
        folder_path = filedialog.askdirectory(title="选择图像文件夹")
        if folder_path:
            self.images = []
            for file in os.listdir(folder_path):
                if file.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp')):
                    self.images.append(os.path.join(folder_path, file))
            
            if self.images:
                self.images.sort()
                self.current_idx = 0
                self.show_image()
                self.update_image_label()
                messagebox.showinfo("成功", f"已加载 {len(self.images)} 张图像")
            else:
                messagebox.showwarning("警告", "未找到图像文件")
    
    def show_image(self):
        if 0 <= self.current_idx < len(self.images):
            self.current_image_path = self.images[self.current_idx]
            
            img = cv2.imread(self.current_image_path)
            if img is not None:
                img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                
                h, w = img.shape[:2]
                scale = min(800/w, 500/h)
                new_w, new_h = int(w * scale), int(h * scale)
                img = cv2.resize(img, (new_w, new_h))
                
                img_pil = Image.fromarray(img)
                img_tk = ImageTk.PhotoImage(img_pil)
                
                self.canvas.delete("all")
                self.canvas.config(width=new_w, height=new_h)
                self.canvas.create_image(0, 0, anchor=tk.NW, image=img_tk)
                self.canvas.image = img_tk
                
                self.load_current_annotation()
    
    def load_current_annotation(self):
        if self.current_image_path and self.current_image_path in self.annotations:
            annotation = self.annotations[self.current_image_path]
            self.maturity_var.set(annotation.get('maturity', ''))
            self.grade_var.set(annotation.get('grade', ''))
        else:
            self.maturity_var.set('')
            self.grade_var.set('')
    
    def on_annotation_change(self):
        if self.current_image_path:
            maturity = self.maturity_var.get()
            grade = self.grade_var.get()
            
            if maturity or grade:
                self.annotations[self.current_image_path] = {
                    'maturity': maturity,
                    'grade': grade
                }
    
    def prev_image(self):
        if self.current_idx > 0:
            self.current_idx -= 1
            self.show_image()
            self.update_image_label()
    
    def next_image(self):
        if self.current_idx < len(self.images) - 1:
            self.current_idx += 1
            self.show_image()
            self.update_image_label()
    
    def update_image_label(self):
        self.image_label.config(text=f"当前图像: {self.current_idx + 1} / {len(self.images)}")
    
    def set_maturity(self, idx):
        if idx < len(MATURITY_CLASSES):
            self.maturity_var.set(MATURITY_CLASSES[idx])
            self.on_annotation_change()
    
    def set_grade(self, idx):
        if idx < len(GRADE_CLASSES):
            self.grade_var.set(GRADE_CLASSES[idx])
            self.on_annotation_change()
    
    def save_annotations(self):
        if not self.annotations:
            messagebox.showwarning("警告", "没有标注数据可保存")
            return
        
        save_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json")],
            initialdir=DATASET_DIR,
            title="保存标注文件"
        )
        
        if save_path:
            with open(save_path, 'w', encoding='utf-8') as f:
                json.dump(self.annotations, f, ensure_ascii=False, indent=2)
            messagebox.showinfo("成功", f"标注已保存到 {save_path}")
    
    def load_annotations(self):
        load_path = filedialog.askopenfilename(
            filetypes=[("JSON files", "*.json")],
            initialdir=DATASET_DIR,
            title="加载标注文件"
        )
        
        if load_path:
            try:
                with open(load_path, 'r', encoding='utf-8') as f:
                    self.annotations = json.load(f)
                messagebox.showinfo("成功", f"已加载 {len(self.annotations)} 条标注")
                if self.images:
                    self.load_current_annotation()
            except Exception as e:
                messagebox.showerror("错误", f"加载标注失败: {str(e)}")


def main():
    root = tk.Tk()
    app = AppleAnnotator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
