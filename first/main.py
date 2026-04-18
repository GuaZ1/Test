import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
import cv2
import numpy as np

from config import MODELS_DIR, MATURITY_LABELS, GRADE_LABELS, MATURITY_CLASSES, GRADE_CLASSES
from image_processor import preprocess_image, segment_apple, extract_features, detect_defects, prepare_image_for_model


class AppleMaturityDetector:
    def __init__(self, master):
        self.master = master
        self.master.title("苹果成熟度与果品分级系统")
        self.master.geometry("1000x800")
        
        self.classifier = None
        self.current_image = None
        self.current_image_path = None
        
        self.setup_ui()
        self.load_models()
    
    def setup_ui(self):
        menu_frame = tk.Frame(self.master)
        menu_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.btn_upload = tk.Button(menu_frame, text="上传图像", command=self.upload_image, width=15)
        self.btn_upload.pack(side=tk.LEFT, padx=5)
        
        self.btn_folder = tk.Button(menu_frame, text="批量处理", command=self.batch_process, width=15)
        self.btn_folder.pack(side=tk.LEFT, padx=5)
        
        self.btn_camera = tk.Button(menu_frame, text="实时检测", command=self.realtime_detection, width=15)
        self.btn_camera.pack(side=tk.LEFT, padx=5)
        
        self.status_label = tk.Label(menu_frame, text="状态: 就绪", fg="green")
        self.status_label.pack(side=tk.RIGHT, padx=10)
        
        main_frame = tk.Frame(self.master)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        left_frame = tk.Frame(main_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        image_label = tk.Label(left_frame, text="图像预览")
        image_label.pack()
        
        self.canvas = tk.Canvas(left_frame, width=600, height=500, bg='gray')
        self.canvas.pack()
        
        right_frame = tk.Frame(main_frame, width=350)
        right_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10)
        right_frame.pack_propagate(False)
        
        result_label = tk.Label(right_frame, text="检测结果", font=("Arial", 14, "bold"))
        result_label.pack(pady=10)
        
        maturity_frame = tk.LabelFrame(right_frame, text="成熟度", padx=10, pady=10)
        maturity_frame.pack(fill=tk.X, pady=5)
        
        self.maturity_result = tk.Label(maturity_frame, text="--", font=("Arial", 16))
        self.maturity_result.pack()
        
        self.maturity_confidence = tk.Label(maturity_frame, text="置信度: --", font=("Arial", 10))
        self.maturity_confidence.pack()
        
        grade_frame = tk.LabelFrame(right_frame, text="果品分级", padx=10, pady=10)
        grade_frame.pack(fill=tk.X, pady=5)
        
        self.grade_result = tk.Label(grade_frame, text="--", font=("Arial", 16))
        self.grade_result.pack()
        
        self.grade_confidence = tk.Label(grade_frame, text="置信度: --", font=("Arial", 10))
        self.grade_confidence.pack()
        
        feature_frame = tk.LabelFrame(right_frame, text="特征信息", padx=10, pady=10)
        feature_frame.pack(fill=tk.X, pady=5)
        
        self.feature_text = tk.Text(feature_frame, height=8, width=35, font=("Arial", 9))
        self.feature_text.pack()
        
        self.btn_save = tk.Button(right_frame, text="保存结果", command=self.save_result, width=15)
        self.btn_save.pack(pady=10)
        
        self.progress = ttk.Progressbar(self.master, mode='determinate')
        self.progress.pack(fill=tk.X, padx=10, pady=5)
    
    def load_models(self):
        try:
            from model_trainer import AppleClassifier
            
            maturity_model_path = os.path.join(MODELS_DIR, 'maturity_model.h5')
            grade_model_path = os.path.join(MODELS_DIR, 'grade_model.h5')
            
            if os.path.exists(maturity_model_path) or os.path.exists(grade_model_path):
                self.classifier = AppleClassifier(maturity_model_path, grade_model_path)
                self.status_label.config(text="状态: 模型已加载", fg="green")
            else:
                self.status_label.config(text="状态: 使用特征规则模式（未找到模型）", fg="orange")
        except Exception as e:
            self.status_label.config(text=f"状态: 模型加载失败 - {str(e)}", fg="red")
    
    def upload_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
        )
        if file_path:
            self.current_image_path = file_path
            self.current_image = cv2.imread(file_path)
            self.process_image()
    
    def process_image(self):
        if self.current_image is None:
            return
        
        self.status_label.config(text="状态: 处理中...", fg="blue")
        self.master.update()
        
        hsv = preprocess_image(self.current_image)
        contours = segment_apple(hsv)
        features = extract_features(self.current_image, contours)
        defects = detect_defects(self.current_image, contours)
        
        if features is None:
            messagebox.showwarning("警告", "未检测到有效的苹果区域")
            self.status_label.config(text="状态: 检测失败", fg="red")
            return
        
        if self.classifier and self.classifier.maturity_model:
            img = prepare_image_for_model(self.current_image)
            if img is not None:
                maturity_class, maturity_conf = self.classifier.predict_maturity(img)
                grade_class, grade_conf = self.classifier.predict_grade(img)
                
                maturity = MATURITY_LABELS.get(maturity_class, "未知")
                grade = GRADE_LABELS.get(grade_class, "未知")
            else:
                maturity, maturity_conf = self.rule_based_maturity(features)
                grade, grade_conf = self.rule_based_grade(features, defects)
        else:
            maturity, maturity_conf = self.rule_based_maturity(features)
            grade, grade_conf = self.rule_based_grade(features, defects)
        
        self.maturity_result.config(text=maturity)
        self.maturity_confidence.config(text=f"置信度: {maturity_conf:.2%}")
        
        self.grade_result.config(text=grade)
        self.grade_confidence.config(text=f"置信度: {grade_conf:.2%}")
        
        self.display_features(features, defects)
        self.display_image()
        
        self.status_label.config(text="状态: 处理完成", fg="green")
    
    def rule_based_maturity(self, features):
        h_mean = features['h_mean']
        red_ratio = features['red_ratio']
        green_ratio = features['green_ratio']
        yellow_ratio = features['yellow_ratio']
        
        if red_ratio > 0.5:
            return MATURITY_LABELS['ripe'], 0.85
        elif red_ratio > 0.3:
            return MATURITY_LABELS['semi_ripe'], 0.75
        elif yellow_ratio > 0.3:
            return MATURITY_LABELS['semi_ripe'], 0.70
        elif green_ratio > 0.5:
            return MATURITY_LABELS['unripe'], 0.80
        else:
            return MATURITY_LABELS['semi_ripe'], 0.60
    
    def rule_based_grade(self, features, defects):
        area = features['area']
        circularity = features['circularity']
        defect_ratio = defects.get('defect_ratio', 0)
        
        score = 0
        
        if area > 50000:
            score += 30
        elif area > 30000:
            score += 20
        else:
            score += 10
        
        if circularity > 0.8:
            score += 30
        elif circularity > 0.6:
            score += 20
        else:
            score += 10
        
        if defect_ratio < 0.01:
            score += 40
        elif defect_ratio < 0.05:
            score += 20
        else:
            score += 5
        
        if score >= 80:
            return GRADE_LABELS['grade_1'], 0.85
        elif score >= 50:
            return GRADE_LABELS['grade_2'], 0.75
        else:
            return GRADE_LABELS['grade_3'], 0.65
    
    def display_features(self, features, defects):
        self.feature_text.delete(1.0, tk.END)
        
        text = f"面积: {features['area']:.0f} px²\n"
        text += f"宽高比: {features['aspect_ratio']:.2f}\n"
        text += f"圆度: {features['circularity']:.2f}\n"
        text += f"色调均值(H): {features['h_mean']:.1f}\n"
        text += f"饱和度均值(S): {features['s_mean']:.1f}\n"
        text += f"亮度均值(V): {features['v_mean']:.1f}\n"
        text += f"红色比例: {features['red_ratio']:.2%}\n"
        text += f"绿色比例: {features['green_ratio']:.2%}\n"
        text += f"黄色比例: {features['yellow_ratio']:.2%}\n"
        text += f"瑕疵比例: {defects.get('defect_ratio', 0):.2%}\n"
        
        self.feature_text.insert(tk.END, text)
    
    def display_image(self):
        if self.current_image is None:
            return
        
        display_img = self.current_image.copy()
        hsv = preprocess_image(display_img)
        contours = segment_apple(hsv)
        
        if contours:
            largest_contour = max(contours, key=cv2.contourArea)
            x, y, w, h = cv2.boundingRect(largest_contour)
            cv2.rectangle(display_img, (x, y), (x+w, y+h), (0, 255, 0), 2)
        
        display_img = cv2.cvtColor(display_img, cv2.COLOR_BGR2RGB)
        
        h, w = display_img.shape[:2]
        scale = min(600/w, 500/h)
        new_w, new_h = int(w * scale), int(h * scale)
        display_img = cv2.resize(display_img, (new_w, new_h))
        
        img_pil = Image.fromarray(display_img)
        img_tk = ImageTk.PhotoImage(img_pil)
        
        self.canvas.delete("all")
        self.canvas.config(width=new_w, height=new_h)
        self.canvas.create_image(0, 0, anchor=tk.NW, image=img_tk)
        self.canvas.image = img_tk
    
    def batch_process(self):
        folder_path = filedialog.askdirectory(title="选择图像文件夹")
        if not folder_path:
            return
        
        image_files = []
        for file in os.listdir(folder_path):
            if file.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp')):
                image_files.append(os.path.join(folder_path, file))
        
        if not image_files:
            messagebox.showwarning("警告", "未找到图像文件")
            return
        
        results = []
        total = len(image_files)
        
        for i, file_path in enumerate(image_files):
            self.progress['value'] = (i + 1) / total * 100
            self.master.update()
            
            self.current_image = cv2.imread(file_path)
            if self.current_image is None:
                continue
            
            hsv = preprocess_image(self.current_image)
            contours = segment_apple(hsv)
            features = extract_features(self.current_image, contours)
            defects = detect_defects(self.current_image, contours)
            
            if features is None:
                continue
            
            maturity, maturity_conf = self.rule_based_maturity(features)
            grade, grade_conf = self.rule_based_grade(features, defects)
            
            results.append({
                'file': os.path.basename(file_path),
                'maturity': maturity,
                'maturity_conf': maturity_conf,
                'grade': grade,
                'grade_conf': grade_conf
            })
        
        self.progress['value'] = 0
        
        result_window = tk.Toplevel(self.master)
        result_window.title("批量处理结果")
        result_window.geometry("600x400")
        
        tree = ttk.Treeview(result_window, columns=('文件', '成熟度', '分级'), show='headings')
        tree.heading('文件', text='文件')
        tree.heading('成熟度', text='成熟度')
        tree.heading('分级', text='分级')
        
        tree.column('文件', width=200)
        tree.column('成熟度', width=100)
        tree.column('分级', width=100)
        
        for result in results:
            tree.insert('', tk.END, values=(
                result['file'],
                result['maturity'],
                result['grade']
            ))
        
        tree.pack(fill=tk.BOTH, expand=True)
        
        messagebox.showinfo("完成", f"批量处理完成，共处理 {len(results)} 张图像")
    
    def realtime_detection(self):
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            messagebox.showerror("错误", "无法打开摄像头")
            return
        
        cv2.namedWindow("实时检测 - 按 Q 退出", cv2.WINDOW_NORMAL)
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            hsv = preprocess_image(frame)
            contours = segment_apple(hsv)
            features = extract_features(frame, contours)
            
            if features:
                maturity, _ = self.rule_based_maturity(features)
                defects = detect_defects(frame, contours)
                grade, _ = self.rule_based_grade(features, defects)
                
                cv2.putText(frame, f"Maturity: {maturity}", (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                cv2.putText(frame, f"Grade: {grade}", (10, 70), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                
                if contours:
                    largest_contour = max(contours, key=cv2.contourArea)
                    x, y, w, h = cv2.boundingRect(largest_contour)
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            
            cv2.imshow("实时检测 - 按 Q 退出", frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()
    
    def save_result(self):
        if self.current_image is None:
            messagebox.showwarning("警告", "没有可保存的结果")
            return
        
        save_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if save_path:
            with open(save_path, 'w', encoding='utf-8') as f:
                f.write(f"图像路径: {self.current_image_path}\n")
                f.write(f"成熟度: {self.maturity_result.cget('text')}\n")
                f.write(f"果品分级: {self.grade_result.cget('text')}\n")
                f.write(f"\n特征信息:\n")
                f.write(self.feature_text.get(1.0, tk.END))
            
            messagebox.showinfo("成功", f"结果已保存到 {save_path}")


def main():
    root = tk.Tk()
    app = AppleMaturityDetector(root)
    root.mainloop()


if __name__ == "__main__":
    main()
