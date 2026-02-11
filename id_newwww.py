import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk, ImageDraw, ImageFont
import sqlite3
import os
from datetime import datetime
import io
import qrcode
from PIL import Image

#import barcode
#from barcode.writer import ImageWriter
import cv2
from pyzbar.pyzbar import decode

import smtplib
from email.message import EmailMessage
import threading


class LoginPage:
    def __init__(self, root, on_login_success):
        self.root = root
        self.on_login_success = on_login_success
        self.root.title("ID Card Generator - Login")
        self.root.geometry("1000x600")
        self.root.configure(bg='#0d47a1')
        
        # Initialize database for users
        self.init_user_database()
        
        self.create_login_interface()
    
    def init_user_database(self):
        """Initialize user database with default admin account"""
        self.conn = sqlite3.connect('id_cards.db')
        self.cursor = self.conn.cursor()
        
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                full_name TEXT,
                created_date TEXT
            )
        ''')
        
        # Check if admin exists, if not create default admin
        self.cursor.execute("SELECT * FROM users WHERE username = 'admin'")
        if not self.cursor.fetchone():
            self.cursor.execute('''
                INSERT INTO users (username, password, full_name, created_date)
                VALUES (?, ?, ?, ?)
            ''', ('admin', 'admin123', 'Administrator', datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
            self.conn.commit()
    
    def create_login_interface(self):
        """Create modern login interface"""
        # Main container
        main_frame = tk.Frame(self.root, bg='#0d47a1')
        main_frame.pack(expand=True, fill='both')
        
        # Left panel - Branding
        left_panel = tk.Frame(main_frame, bg='#0d47a1', width=500)
        left_panel.pack(side='left', fill='both', expand=True)
        left_panel.pack_propagate(False)
        
        # Logo and college name
        branding_frame = tk.Frame(left_panel, bg='#0d47a1')
        branding_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # Try to load logo
        try:
            logo_img = Image.open("sakec_logo.jpg")
            logo_img = logo_img.resize((120, 120), Image.Resampling.LANCZOS)
            self.logo_tk = ImageTk.PhotoImage(logo_img)
            
            logo_label = tk.Label(branding_frame, image=self.logo_tk, bg='#0d47a1')
            logo_label.pack(pady=20)
        except:
            pass
        
        tk.Label(
            branding_frame,
            text="SHAH & ANCHOR",
            font=('Segoe UI', 36, 'bold'),
            bg='#0d47a1',
            fg='white'
        ).pack()
        
        tk.Label(
            branding_frame,
            text="KUTCHHI ENGINEERING COLLEGE",
            font=('Segoe UI', 18),
            bg='#0d47a1',
            fg='#ffeb3b'
        ).pack(pady=5)
        
        tk.Label(
            branding_frame,
            text="━━━━━━━━━━━━━━━━━━━━━",
            font=('Segoe UI', 12),
            bg='#0d47a1',
            fg='#ffeb3b'
        ).pack(pady=10)
        
        tk.Label(
            branding_frame,
            text="ID Card Generator",
            font=('Segoe UI', 20),
            bg='#0d47a1',
            fg='white'
        ).pack()
        
        # Right panel - Login form
        right_panel = tk.Frame(main_frame, bg='white', width=500)
        right_panel.pack(side='right', fill='both')
        right_panel.pack_propagate(False)
        
        # Login form container
        login_container = tk.Frame(right_panel, bg='white')
        login_container.place(relx=0.5, rely=0.5, anchor='center')
        
        # Welcome text
        tk.Label(
            login_container,
            text="Welcome Back!",
            font=('Segoe UI', 28, 'bold'),
            bg='white',
            fg='#0d47a1'
        ).pack(pady=(0, 10))
        
        tk.Label(
            login_container,
            text="Please login to continue",
            font=('Segoe UI', 12),
            bg='white',
            fg='#7f8c8d'
        ).pack(pady=(0, 40))
        
        # Username field
        username_frame = tk.Frame(login_container, bg='white')
        username_frame.pack(pady=15, padx=40)
        
        tk.Label(
            username_frame,
            text="Username",
            font=('Segoe UI', 11, 'bold'),
            bg='white',
            fg='#2c3e50'
        ).pack(anchor='w', pady=(0, 5))
        
        username_entry_frame = tk.Frame(username_frame, bg='#ecf0f1', relief='flat')
        username_entry_frame.pack(fill='x')
        
        tk.Label(
            username_entry_frame,
            text="👤",
            font=('Segoe UI', 14),
            bg='#ecf0f1',
            fg='#7f8c8d'
        ).pack(side='left', padx=(10, 5))
        
        self.username_entry = tk.Entry(
            username_entry_frame,
            font=('Segoe UI', 12),
            bg='#ecf0f1',
            fg='#2c3e50',
            relief='flat',
            width=25,
            bd=0
        )
        self.username_entry.pack(side='left', ipady=8, fill='x', expand=True, padx=(0, 10))
        
        # Password field
        password_frame = tk.Frame(login_container, bg='white')
        password_frame.pack(pady=15, padx=40)
        
        tk.Label(
            password_frame,
            text="Password",
            font=('Segoe UI', 11, 'bold'),
            bg='white',
            fg='#2c3e50'
        ).pack(anchor='w', pady=(0, 5))
        
        password_entry_frame = tk.Frame(password_frame, bg='#ecf0f1', relief='flat')
        password_entry_frame.pack(fill='x')
        
        tk.Label(
            password_entry_frame,
            text="🔒",
            font=('Segoe UI', 14),
            bg='#ecf0f1',
            fg='#7f8c8d'
        ).pack(side='left', padx=(10, 5))
        
        self.password_entry = tk.Entry(
            password_entry_frame,
            font=('Segoe UI', 12),
            bg='#ecf0f1',
            fg='#2c3e50',
            relief='flat',
            show='●',
            width=25,
            bd=0
        )
        self.password_entry.pack(side='left', ipady=8, fill='x', expand=True, padx=(0, 10))
        
        # Login button
        login_btn = tk.Button(
            login_container,
            text="LOGIN",
            command=self.validate_login,
            font=('Segoe UI', 14, 'bold'),
            bg='#0d47a1',
            fg='white',
            relief='flat',
            cursor='hand2',
            width=30,
            height=2,
            activebackground='#1565c0',
            activeforeground='white',
            bd=0
        )
        login_btn.pack(pady=(30, 20))
        
        # Hover effect for login button
        def on_enter(e):
            login_btn.config(bg='#1565c0')
        
        def on_leave(e):
            login_btn.config(bg='#0d47a1')
        
        login_btn.bind('<Enter>', on_enter)
        login_btn.bind('<Leave>', on_leave)
        
        # Default credentials info
        info_frame = tk.Frame(login_container, bg='#fff3cd', relief='flat')
        info_frame.pack(pady=20, padx=40, fill='x')
        
        tk.Label(
            info_frame,
            text="ℹ️ Default Login",
            font=('Segoe UI', 10, 'bold'),
            bg='#fff3cd',
            fg='#856404'
        ).pack(anchor='w', padx=10, pady=(10, 5))
        
        tk.Label(
            info_frame,
            text="Username: admin | Password: admin123",
            font=('Segoe UI', 9),
            bg='#fff3cd',
            fg='#856404'
        ).pack(anchor='w', padx=10, pady=(0, 10))
        
        # Bind Enter key to login
        self.username_entry.bind('<Return>', lambda e: self.validate_login())
        self.password_entry.bind('<Return>', lambda e: self.validate_login())
        
        # Footer
        footer = tk.Frame(right_panel, bg='white', height=50)
        footer.pack(side='bottom', fill='x')
        
        tk.Label(
            footer,
            text="© 2024 SAKEC | All Rights Reserved",
            font=('Segoe UI', 9),
            bg='white',
            fg='#7f8c8d'
        ).pack(pady=15)
        
        # Focus on username entry
        self.username_entry.focus()
    
    def validate_login(self):
        """Validate user credentials"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return
        
        # Check credentials
        self.cursor.execute(
            "SELECT * FROM users WHERE username = ? AND password = ?",
            (username, password)
        )
        user = self.cursor.fetchone()
        
        if user:
            messagebox.showinfo("Success", f"Welcome, {user[3] or username}!")
            self.conn.close()
            # Clear login page and call success callback
            for widget in self.root.winfo_children():
                widget.destroy()
            self.on_login_success()
        else:
            messagebox.showerror("Error", "Invalid username or password")
            self.password_entry.delete(0, tk.END)
            self.password_entry.focus()


class IDCardGenerator:
    
    # 🔹 EMAIL CONFIGURATION
    EMAIL_SENDER = "patelhencycs2424@gmail.com"
    EMAIL_PASSWORD = "abc"
    EMAIL_RECEIVER = "hency1106@gmail.com"

    def scan_qr_with_camera(self):
        cap = cv2.VideoCapture(0)

        if not cap.isOpened():
            messagebox.showerror("Error", "Cannot access camera")
            return

        while True:
          ret, frame = cap.read()
          if not ret:
            break

          for qr in decode(frame):
              prn = qr.data.decode("utf-8").strip()
              cap.release()
              cv2.destroyAllWindows()

            # ✅ Handle attendance
              self.handle_barcode_scan(prn)

              messagebox.showinfo(
                "Attendance Marked",
                f"PRN {prn}\nAttendance recorded successfully!"
              )
              return

          cv2.imshow("Scan QR Code (Press Q to exit)", frame)

          if cv2.waitKey(1) & 0xFF == ord('q'):
              cap.release()
              cv2.destroyAllWindows()
              return





    def __init__(self, root):
        self.root = root
        self.root.title("ID Card Generator System - Shah & Anchor Kutchhi Engineering College")
        self.root.geometry("1200x700")
        self.root.configure(bg='#f5f7fa')
        
        # Initialize database
        self.init_database()
        
        # Store image paths temporarily
        self.student_photo_path = None
        self.student_sign_path = None
        self.principal_sign_path = None
        
        # Default logo (embedded as base64 or path)
        self.default_logo_path = None
        
        # Create main menu
        self.create_main_menu()


        # 🔹 Barcode scan support
        self.scanned_prn = ""
        self.root.bind("<Key>", self._barcode_key_listener)

    
    def init_database(self):
        """Initialize SQLite database with proper migration"""
        self.conn = sqlite3.connect('id_cards.db')
        self.cursor = self.conn.cursor()
        
        # Create table if not exists
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                class_name TEXT NOT NULL,
                father_name TEXT NOT NULL,
                mother_name TEXT NOT NULL,
                dob TEXT NOT NULL,
                mobile TEXT NOT NULL,
                address TEXT NOT NULL,
                blood_group TEXT,
                prn_no TEXT,
                session TEXT,
                student_photo BLOB,
                student_sign BLOB,
                principal_sign BLOB,
                created_date TEXT
            )
        ''')
        
        # Check if prn_no column exists, if not add it (for existing databases)
        self.cursor.execute("PRAGMA table_info(students)")
        columns = [column[1] for column in self.cursor.fetchall()]
        
        if 'prn_no' not in columns:
            print("Adding missing prn_no column...")
            self.cursor.execute("ALTER TABLE students ADD COLUMN prn_no TEXT")
            print("Column added successfully!")
        
        if 'session' not in columns:
            print("Adding missing session column...")
            self.cursor.execute("ALTER TABLE students ADD COLUMN session TEXT")
            print("Column added successfully!")
        
        self.conn.commit()
    
    def create_main_menu(self):
        """Create enhanced main menu interface with modern design"""
        # Clear window
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # ===== HEADER SECTION =====
        header = tk.Frame(self.root, bg='#0d47a1', height=150)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        # Top section with logo and title
        top_frame = tk.Frame(header, bg='#0d47a1')
        top_frame.pack(pady=20)

        # Logo (if available)
        try:
            logo_img = Image.open("sakec_logo.jpg")
            logo_img = logo_img.resize((80, 80), Image.Resampling.LANCZOS)
            self.logo_tk = ImageTk.PhotoImage(logo_img)
            
            logo_label = tk.Label(top_frame, image=self.logo_tk, bg='#0d47a1')
            logo_label.pack(side='left', padx=15)
        except:
            pass

        # Title container
        title_container = tk.Frame(top_frame, bg='#0d47a1')
        title_container.pack(side='left', padx=10)
        
        title = tk.Label(
            title_container,
            text="SHAH & ANCHOR",
            font=('Segoe UI', 32, 'bold'),
            bg='#0d47a1',
            fg='white'
        )
        title.pack(anchor='w')
        
        subtitle = tk.Label(
            title_container,
            text="KUTTCHI ENGINEERING COLLEGE",
            font=('Segoe UI', 18),
            bg='#0d47a1',
            fg='#ffeb3b'
        )
        subtitle.pack(anchor='w')
        
        # Decorative line
        line = tk.Frame(header, bg='#ffeb3b', height=4)
        line.pack(fill='x', side='bottom')
        
        # System title
        system_title = tk.Label(
            header,
            text="ID CARD SYSTEM ",
            font=('Segoe UI', 16, 'bold'),
            bg='#0d47a1',
            fg='white'
        )
        system_title.pack(side='bottom', pady=10)
        
        # ===== MAIN CONTENT AREA =====
        content = tk.Frame(self.root, bg='#f5f7fa')
        content.pack(expand=True, fill='both', padx=80, pady=40)
        
        # Welcome message
        welcome_frame = tk.Frame(content, bg='#f5f7fa')
        welcome_frame.pack(pady=(0, 30))
        
        welcome_label = tk.Label(
            welcome_frame,
            text="Welcome to ID Card Generator",
            font=('Segoe UI', 20, 'bold'),
            bg='#f5f7fa',
            fg='#2c3e50'
        )
        welcome_label.pack()
        
        welcome_subtext = tk.Label(
            welcome_frame,
            text="Please select an option below to continue",
            font=('Segoe UI', 12),
            bg='#f5f7fa',
            fg='#7f8c8d'
        )
        welcome_subtext.pack(pady=5)
        
        # ===== MENU BUTTONS GRID =====
        buttons_frame = tk.Frame(content, bg='#f5f7fa')
        buttons_frame.pack(expand=True)
        
        # Button configurations with modern styling
        buttons = [
            {
                'text': '➕ Generate New ID Card',
                'command': self.generate_new_card_window,
                'color': '#27ae60',
                'hover': '#2ecc71',
                'icon': '➕',
                'desc': 'Create a new student ID card'
            },
            {
                'text': '✏️ Edit ID Card',
                'command': self.edit_card_window,
                'color': '#e67e22',
                'hover': '#f39c12',
                'icon': '✏️',
                'desc': 'Modify existing ID card details'
            },
            {
                'text': '👁️ View/Print ID Card',
                'command': self.view_card_window,
                'color': '#3498db',
                'hover': '#5dade2',
                'icon': '👁️',
                'desc': 'View and print ID cards'
            },
            {
                'text': '🚪 Exit Application',
                'command': self.exit_application,
                'color': '#e74c3c',
                'hover': '#ec7063',
                'icon': '🚪',
                'desc': 'Close the application'
            }
        ]
        
        # Create buttons in 2x2 grid
        for idx, btn_config in enumerate(buttons):
            row = idx // 2
            col = idx % 2
            
            # Button container with shadow effect
            btn_container = tk.Frame(buttons_frame, bg='#ffffff', relief='flat')
            btn_container.grid(row=row, column=col, padx=20, pady=15, sticky='nsew')
            
            # Add subtle shadow effect
            shadow = tk.Frame(btn_container, bg='#d5d8dc', height=2)
            shadow.pack(side='bottom', fill='x')
            
            # Main button frame
            btn_frame = tk.Frame(btn_container, bg='#ffffff')
            btn_frame.pack(fill='both', expand=True, padx=2, pady=2)
            
            # Button
            btn = tk.Button(
                btn_frame,
                text=btn_config['text'],
                command=btn_config['command'],
                font=('Segoe UI', 16, 'bold'),
                bg=btn_config['color'],
                fg='white',
                width=25,
                height=3,
                relief='flat',
                cursor='hand2',
                activebackground=btn_config['hover'],
                activeforeground='white',
                bd=0
            )
            btn.pack(fill='both', expand=True, padx=3, pady=3)
            
            # Description label
            desc_label = tk.Label(
                btn_container,
                text=btn_config['desc'],
                font=('Segoe UI', 9),
                bg='#ffffff',
                fg='#7f8c8d'
            )
            desc_label.pack(pady=(5, 10))
            
            # Hover effects
            def on_enter(e, button=btn, hover_color=btn_config['hover']):
                button.config(bg=hover_color)
            
            def on_leave(e, button=btn, original_color=btn_config['color']):
                button.config(bg=original_color)
            
            btn.bind('<Enter>', on_enter)
            btn.bind('<Leave>', on_leave)
        
        # Configure grid weights for responsive layout
        buttons_frame.grid_columnconfigure(0, weight=1)
        buttons_frame.grid_columnconfigure(1, weight=1)
        buttons_frame.grid_rowconfigure(0, weight=1)
        buttons_frame.grid_rowconfigure(1, weight=1)
        
        # ===== FOOTER =====
        footer = tk.Frame(self.root, bg='#34495e', height=50)
        footer.pack(fill='x', side='bottom')
        
        footer_text = tk.Label(
            footer,
            text="© 2024 Shah & Anchor Kutchhi Engineering College | ID Card Management System v1.0",
            font=('Segoe UI', 9),
            bg='#34495e',
            fg='#ecf0f1'
        )
        footer_text.pack(pady=15)
    
    def lighten_color(self, color):
        """Lighten color for hover effect"""
        colors = {
            '#00897b': '#26a69a',
            '#ff6f00': '#ff8f00',
            '#1976d2': '#42a5f5',
            '#c62828': '#e53935'
        }
        return colors.get(color, color)
    
    def generate_new_card_window(self):
        """Window for generating new ID card"""
        window = tk.Toplevel(self.root)
        window.title("Generate New ID Card")
        window.geometry("900x850")
        window.configure(bg='#f0f4f8')
        
        # Reset image paths
        self.student_photo_path = None
        self.student_sign_path = None
        self.principal_sign_path = None
        
        # Header
        header = tk.Frame(window, bg='#0d47a1', height=60)
        header.pack(fill='x')
        tk.Label(header, text="Generate New ID Card", font=('Arial', 20, 'bold'),
                bg='#0d47a1', fg='white').pack(pady=15)
        
        # Main form frame with scrollbar
        main_frame = tk.Frame(window, bg='#f0f4f8')
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        canvas = tk.Canvas(main_frame, bg='#f0f4f8')
        scrollbar = ttk.Scrollbar(main_frame, orient='vertical', command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#f0f4f8')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Form fields
        fields = [
            ("Student Name:", "student_name"),
            ("Class:", "class_name"),
            ("PRN No. (e.g., 124BTIT1007):", "prn_no"),
            ("Father's Name:", "father_name"),
            ("Mother's Name:", "mother_name"),
            ("Date of Birth (DD/MM/YYYY):", "dob"),
            ("Mobile Number:", "mobile"),
            ("Address:", "address"),
            ("Blood Group:", "blood_group"),
            ("Session (e.g., 2024-25):", "session")
        ]
        
        entries = {}
        
        for i, (label, key) in enumerate(fields):
            frame = tk.Frame(scrollable_frame, bg='#f0f4f8')
            frame.pack(fill='x', pady=8, padx=20)
            
            tk.Label(frame, text=label, font=('Arial', 12, 'bold'),
                    bg='#f0f4f8', width=30, anchor='w').pack(side='left')
            
            if key == "address":
                entry = tk.Text(frame, font=('Arial', 11), height=3, width=35)
            else:
                entry = tk.Entry(frame, font=('Arial', 11), width=35)
            entry.pack(side='left', padx=10)
            entries[key] = entry
        
        # Image upload section
        img_frame = tk.Frame(scrollable_frame, bg='#f0f4f8')
        img_frame.pack(fill='x', pady=20, padx=20)
        
        tk.Label(img_frame, text="Upload Images:", font=('Arial', 14, 'bold'),
                bg='#f0f4f8').pack(anchor='w', pady=10)
        
        # Image buttons
        img_buttons = [
            ("📷 Upload Student Photo", lambda: self.upload_image('student_photo')),
            ("✍️ Upload Student Signature", lambda: self.upload_image('student_sign')),
            ("✍️ Upload Principal Signature", lambda: self.upload_image('principal_sign'))
        ]
        
        for text, command in img_buttons:
            btn = tk.Button(img_frame, text=text, command=command,
                          font=('Arial', 11), bg='#1976d2', fg='white',
                          width=35, height=1, cursor='hand2')
            btn.pack(pady=5)
        
        # Submit button
        submit_btn = tk.Button(scrollable_frame, text="Generate ID Card",
                              command=lambda: self.save_new_card(entries, window),
                              font=('Arial', 14, 'bold'), bg='#00897b', fg='white',
                              width=20, height=2, cursor='hand2')
        submit_btn.pack(pady=20)
        
        # Back button
        back_btn = tk.Button(scrollable_frame, text="← Back to Menu",
                           command=window.destroy,
                           font=('Arial', 11), bg='#6c757d', fg='white',
                           width=20, cursor='hand2')
        back_btn.pack(pady=10)
    
    def upload_image(self, img_type):
        """Upload image file"""
        file_path = filedialog.askopenfilename(
            title=f"Select {img_type.replace('_', ' ').title()}",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg *.gif *.bmp")]
        )
        
        if file_path:
            if img_type == 'student_photo':
                self.student_photo_path = file_path
                messagebox.showinfo("Success", "Student photo uploaded!")
            elif img_type == 'student_sign':
                self.student_sign_path = file_path
                messagebox.showinfo("Success", "Student signature uploaded!")
            elif img_type == 'principal_sign':
                self.principal_sign_path = file_path
                messagebox.showinfo("Success", "Principal signature uploaded!")
    
    def image_to_blob(self, file_path):
        """Convert image file to blob"""
        if not file_path or not os.path.exists(file_path):
            return None
        with open(file_path, 'rb') as file:
            return file.read()
    
    def save_new_card(self, entries, window):
        """Save new ID card to database"""
        try:
            # Get values
            data = {}
            for key, entry in entries.items():
                if isinstance(entry, tk.Text):
                    data[key] = entry.get("1.0", "end-1c").strip()
                else:
                    data[key] = entry.get().strip()
            
            # Validate required fields
            required = ['student_name', 'class_name', 'prn_no', 'father_name', 'mother_name', 'dob', 'mobile']
            for field in required:
                if not data.get(field):
                    messagebox.showerror("Error", f"Please fill {field.replace('_', ' ').title()}")
                    return
            
            # Convert images to blobs
            student_photo = self.image_to_blob(self.student_photo_path)
            student_sign = self.image_to_blob(self.student_sign_path)
            principal_sign = self.image_to_blob(self.principal_sign_path)
            
            # Insert into database
            self.cursor.execute('''
                INSERT INTO students (
                    student_name, class_name, father_name, mother_name, dob,
                    mobile, address, blood_group, prn_no, session,
                    student_photo, student_sign, principal_sign, created_date
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                data['student_name'], data['class_name'], data['father_name'],
                data['mother_name'], data['dob'], data['mobile'], data['address'],
                data.get('blood_group', ''), data['prn_no'],
                data.get('session', ''), student_photo, student_sign,
                principal_sign, datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ))
            
            self.conn.commit()
            
            messagebox.showinfo("Success", "ID Card generated successfully!")
            window.destroy()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save: {str(e)}")
    
    def edit_card_window(self):
        """Window for editing existing ID card"""
        window = tk.Toplevel(self.root)
        window.title("Edit ID Card")
        window.geometry("800x600")
        window.configure(bg='#f0f4f8')
        
        # Header
        header = tk.Frame(window, bg='#0d47a1', height=60)
        header.pack(fill='x')
        tk.Label(header, text="Edit ID Card", font=('Arial', 20, 'bold'),
                bg='#0d47a1', fg='white').pack(pady=15)
        
        # Search frame
        search_frame = tk.Frame(window, bg='#f0f4f8')
        search_frame.pack(fill='x', padx=20, pady=20)
        
        tk.Label(search_frame, text="Search by Name or PRN:",
                font=('Arial', 12, 'bold'), bg='#f0f4f8').pack(side='left', padx=10)
        
        search_entry = tk.Entry(search_frame, font=('Arial', 12), width=30)
        search_entry.pack(side='left', padx=10)
        
        search_btn = tk.Button(search_frame, text="🔍 Search",
                              command=lambda: self.search_students(search_entry.get(), listbox),
                              font=('Arial', 11), bg='#1976d2', fg='white', cursor='hand2')
        search_btn.pack(side='left', padx=5)
        
        # Listbox frame
        list_frame = tk.Frame(window, bg='#f0f4f8')
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side='right', fill='y')
        
        listbox = tk.Listbox(list_frame, font=('Arial', 11), yscrollcommand=scrollbar.set, height=15)
        listbox.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=listbox.yview)
        
        # Load all students
        self.load_students(listbox)
        
        # Buttons
        btn_frame = tk.Frame(window, bg='#f0f4f8')
        btn_frame.pack(pady=20)
        
        edit_btn = tk.Button(btn_frame, text="Edit Selected",
                            command=lambda: self.edit_selected_student(listbox, window),
                            font=('Arial', 12), bg='#ff6f00', fg='white',
                            width=15, cursor='hand2')
        edit_btn.pack(side='left', padx=10)
        
        delete_btn = tk.Button(btn_frame, text="Delete Selected",
                              command=lambda: self.delete_selected_student(listbox),
                              font=('Arial', 12), bg='#c62828', fg='white',
                              width=15, cursor='hand2')
        delete_btn.pack(side='left', padx=10)
        
        back_btn = tk.Button(window, text="← Back to Menu",
                           command=window.destroy,
                           font=('Arial', 11), bg='#6c757d', fg='white',
                           width=15, cursor='hand2')
        back_btn.pack(pady=10)
    
    def load_students(self, listbox):
        """Load all students into listbox"""
        listbox.delete(0, tk.END)
        self.cursor.execute("SELECT id, student_name, class_name, prn_no FROM students ORDER BY id DESC")
        students = self.cursor.fetchall()
        
        for student in students:
            prn = student[3] if student[3] else "No PRN"
            display_text = f"ID: {student[0]} | {student[1]} | Class: {student[2]} | PRN: {prn}"
            listbox.insert(tk.END, display_text)
    
    def search_students(self, query, listbox):
        """Search students by name or PRN number"""
        listbox.delete(0, tk.END)
        self.cursor.execute("""
            SELECT id, student_name, class_name, prn_no FROM students 
            WHERE student_name LIKE ? OR prn_no LIKE ?
            ORDER BY id DESC
        """, (f'%{query}%', f'%{query}%'))
        students = self.cursor.fetchall()
        
        if not students:
            messagebox.showinfo("No Results", "No matching students found")
            self.load_students(listbox)
            return
        
        for student in students:
            prn = student[3] if student[3] else "No PRN"
            display_text = f"ID: {student[0]} | {student[1]} | Class: {student[2]} | PRN: {prn}"
            listbox.insert(tk.END, display_text)
    
    def edit_selected_student(self, listbox, parent_window):
        """Edit selected student - FULLY FUNCTIONAL"""
        selection = listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a student to edit")
            return
        
        selected_text = listbox.get(selection[0])
        student_id = int(selected_text.split("|")[0].split(":")[1].strip())
        
        # Fetch student data
        self.cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
        student = self.cursor.fetchone()
        
        if not student:
            messagebox.showerror("Error", "Student not found")
            return
        
        # Create edit window
        edit_window = tk.Toplevel(parent_window)
        edit_window.title("Edit Student Details")
        edit_window.geometry("900x850")
        edit_window.configure(bg='#f0f4f8')
        
        # Header
        header = tk.Frame(edit_window, bg='#0d47a1', height=60)
        header.pack(fill='x')
        tk.Label(header, text="Edit Student Details", font=('Arial', 20, 'bold'),
                bg='#0d47a1', fg='white').pack(pady=15)
        
        # Main form frame with scrollbar
        main_frame = tk.Frame(edit_window, bg='#f0f4f8')
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        canvas = tk.Canvas(main_frame, bg='#f0f4f8')
        scrollbar = ttk.Scrollbar(main_frame, orient='vertical', command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#f0f4f8')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Form fields with pre-filled data
        fields = [
            ("Student Name:", "student_name", student[1]),
            ("Class:", "class_name", student[2]),
            ("PRN No.:", "prn_no", student[9]),
            ("Father's Name:", "father_name", student[3]),
            ("Mother's Name:", "mother_name", student[4]),
            ("Date of Birth:", "dob", student[5]),
            ("Mobile Number:", "mobile", student[6]),
            ("Address:", "address", student[7]),
            ("Blood Group:", "blood_group", student[8]),
            ("Session:", "session", student[10])
        ]
        
        entries = {}
        
        for i, (label, key, value) in enumerate(fields):
            frame = tk.Frame(scrollable_frame, bg='#f0f4f8')
            frame.pack(fill='x', pady=8, padx=20)
            
            tk.Label(frame, text=label, font=('Arial', 12, 'bold'),
                    bg='#f0f4f8', width=30, anchor='w').pack(side='left')
            
            if key == "address":
                entry = tk.Text(frame, font=('Arial', 11), height=3, width=35)
                entry.insert("1.0", value or "")
            else:
                entry = tk.Entry(frame, font=('Arial', 11), width=35)
                entry.insert(0, value or "")
            entry.pack(side='left', padx=10)
            entries[key] = entry
        
        # Image upload section
        img_frame = tk.Frame(scrollable_frame, bg='#f0f4f8')
        img_frame.pack(fill='x', pady=20, padx=20)
        
        tk.Label(img_frame, text="Update Images (Optional):", font=('Arial', 14, 'bold'),
                bg='#f0f4f8').pack(anchor='w', pady=10)
        
        # Reset temp paths for editing
        self.student_photo_path = None
        self.student_sign_path = None
        self.principal_sign_path = None
        
        img_buttons = [
            ("📷 Update Student Photo", lambda: self.upload_image('student_photo')),
            ("✍️ Update Student Signature", lambda: self.upload_image('student_sign')),
            ("✍️ Update Principal Signature", lambda: self.upload_image('principal_sign'))
        ]
        
        for text, command in img_buttons:
            btn = tk.Button(img_frame, text=text, command=command,
                          font=('Arial', 11), bg='#1976d2', fg='white',
                          width=35, height=1, cursor='hand2')
            btn.pack(pady=5)
        
        # Update button
        update_btn = tk.Button(scrollable_frame, text="Save Changes",
                              command=lambda: self.update_student(student_id, entries, student, edit_window, listbox),
                              font=('Arial', 14, 'bold'), bg='#00897b', fg='white',
                              width=20, height=2, cursor='hand2')
        update_btn.pack(pady=20)
        
        # Cancel button
        cancel_btn = tk.Button(scrollable_frame, text="Cancel",
                             command=edit_window.destroy,
                             font=('Arial', 11), bg='#6c757d', fg='white',
                             width=20, cursor='hand2')
        cancel_btn.pack(pady=10)
    
    def update_student(self, student_id, entries, old_student, edit_window, listbox):
        """Update student information in database"""
        try:
            # Get values
            data = {}
            for key, entry in entries.items():
                if isinstance(entry, tk.Text):
                    data[key] = entry.get("1.0", "end-1c").strip()
                else:
                    data[key] = entry.get().strip()
            
            # Get images - use new if uploaded, else keep old
            student_photo = self.image_to_blob(self.student_photo_path) if self.student_photo_path else old_student[11]
            student_sign = self.image_to_blob(self.student_sign_path) if self.student_sign_path else old_student[12]
            principal_sign = self.image_to_blob(self.principal_sign_path) if self.principal_sign_path else old_student[13]
            
            # Update database
            self.cursor.execute('''
                UPDATE students SET
                    student_name=?, class_name=?, father_name=?, mother_name=?, dob=?,
                    mobile=?, address=?, blood_group=?, prn_no=?, session=?,
                    student_photo=?, student_sign=?, principal_sign=?
                WHERE id=?
            ''', (
                data['student_name'], data['class_name'], data['father_name'],
                data['mother_name'], data['dob'], data['mobile'], data['address'],
                data.get('blood_group', ''), data['prn_no'], data.get('session', ''),
                student_photo, student_sign, principal_sign, student_id
            ))
            
            self.conn.commit()
            
            messagebox.showinfo("Success", "Student information updated successfully!")
            edit_window.destroy()
            self.load_students(listbox)  # Refresh the list
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update: {str(e)}")
    
    def delete_selected_student(self, listbox):
        """Delete selected student"""
        selection = listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a student to delete")
            return
        
        selected_text = listbox.get(selection[0])
        student_id = int(selected_text.split("|")[0].split(":")[1].strip())
        
        confirm = messagebox.askyesno("Confirm Delete",
                                     "Are you sure you want to delete this student's ID card?")
        if confirm:
            self.cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
            self.conn.commit()
            messagebox.showinfo("Success", "Student deleted successfully")
            self.load_students(listbox)
    
    def view_card_window(self):
        """Window for viewing and printing ID cards"""
        window = tk.Toplevel(self.root)
        window.title("View/Print ID Card")
        window.geometry("1000x700")
        window.configure(bg='#f0f4f8')
        
        # Header
        header = tk.Frame(window, bg='#0d47a1', height=60)
        header.pack(fill='x')
        tk.Label(header, text="View/Print ID Card", font=('Arial', 20, 'bold'),
                bg='#0d47a1', fg='white').pack(pady=15)
        
        # Search and list
        search_frame = tk.Frame(window, bg='#f0f4f8')
        search_frame.pack(fill='x', padx=20, pady=20)
        
        tk.Label(search_frame, text="Select Student:",
                font=('Arial', 12, 'bold'), bg='#f0f4f8').pack(side='left', padx=10)
        
        search_entry = tk.Entry(search_frame, font=('Arial', 12), width=30)
        search_entry.pack(side='left', padx=10)
        
        # Listbox
        list_frame = tk.Frame(window, bg='#f0f4f8')
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side='right', fill='y')
        
        listbox = tk.Listbox(list_frame, font=('Arial', 11), yscrollcommand=scrollbar.set, height=10)
        listbox.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=listbox.yview)
        
        self.load_students(listbox)
        
        # Buttons
        btn_frame = tk.Frame(window, bg='#f0f4f8')
        btn_frame.pack(pady=20)
        
        view_btn = tk.Button(btn_frame, text="👁️ View ID Card",
                            command=lambda: self.generate_id_card_image(listbox),
                            font=('Arial', 12, 'bold'), bg='#1976d2', fg='white',
                            width=20, height=2, cursor='hand2')
        view_btn.pack(side='left', padx=10)
        
        print_btn = tk.Button(btn_frame, text="🖨️ Save as Image",
                             command=lambda: self.save_id_card_image(listbox),
                             font=('Arial', 12, 'bold'), bg='#00897b', fg='white',
                             width=20, height=2, cursor='hand2')
        print_btn.pack(side='left', padx=10)
        scan_btn = tk.Button(btn_frame,text="📷 Scan QR (Laptop Camera)",command=self.scan_qr_with_camera,font=('Arial', 12, 'bold'),bg='#6a1b9a',fg='white',width=22,height=2,cursor='hand2'
        )
        scan_btn.pack(side='left', padx=10)

        
        back_btn = tk.Button(window, text="← Back to Menu",
                           command=window.destroy,
                           font=('Arial', 11), bg='#6c757d', fg='white',
                           width=15, cursor='hand2')
        back_btn.pack(pady=10)
    
    def generate_qr(self, prn_no):
      qr = qrcode.QRCode(
        version=3,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=6,
        border=2
    )
      qr.add_data(prn_no)
      qr.make(fit=True)

      qr_img = qr.make_image(fill_color="black", back_color="white")
      qr_img = qr_img.convert("RGB")
      qr_img = qr_img.resize((120, 120))

      return qr_img



    def create_id_card(self, student):
        """Create ID card image using PIL with enhanced design"""
        # Create card (600x950 pixels)
        card = Image.new('RGB', (600, 1020), 'white')

        draw = ImageDraw.Draw(card)
        
        # Try to load fonts
        try:
            title_font = ImageFont.truetype("arial.ttf", 28)
            heading_font = ImageFont.truetype("arialbd.ttf", 22)
            normal_font = ImageFont.truetype("arial.ttf", 16)
            small_font = ImageFont.truetype("arial.ttf", 13)
            name_font = ImageFont.truetype("arialbd.ttf", 20)
        except:
            title_font = ImageFont.load_default()
            heading_font = ImageFont.load_default()
            normal_font = ImageFont.load_default()
            small_font = ImageFont.load_default()
            name_font = ImageFont.load_default()
        
        # Header section with gradient effect (Navy Blue)
        draw.rectangle([(0, 0), (600, 130)], fill='#0d47a1')
        draw.rectangle([(0, 120), (600, 130)], fill='#ffeb3b')  # Yellow stripe
        
        # Decorative corner elements
        draw.polygon([(0, 0), (50, 0), (0, 50)], fill='#1565c0')
        draw.polygon([(600, 0), (550, 0), (600, 50)], fill='#1565c0')
        
        # School name with anchor symbol
        # 🔴 LOGO ON ID CARD (LEFT SIDE)
        try:
            logo = Image.open("sakec_logo.jpg")
            logo = logo.resize((60, 60))
            card.paste(logo, (60, 30), logo if logo.mode == 'RGBA' else None)
        except:
            pass

        # College name (shifted right to fit logo)
        draw.text((340, 35), "SHAH & ANCHOR", anchor="mm", fill='white', font=title_font)
        draw.text((340, 65), "KUTCHHI ENGINEERING COLLEGE", anchor="mm", fill='white', font=heading_font)

        draw.text((300, 85), f"Session: {student[10] or '2024-25'}", anchor="mm", fill='#ffeb3b', font=small_font)
        draw.text((300, 105), "━━━━━━━━━━━━━━━━━━━━━", anchor="mm", fill='#ffeb3b', font=small_font)
        
        # White card body with border
        draw.rectangle([(15, 145), (585, 920)], fill='white', outline='#0d47a1', width=4)
        draw.rectangle([(20, 150), (580, 915)], fill='white', outline='#ffeb3b', width=2)
        
        # Decorative side borders
        draw.rectangle([(25, 155), (30, 910)], fill='#0d47a1')
        draw.rectangle([(570, 155), (575, 910)], fill='#0d47a1')
        
        # Student photo with frame
        photo_x, photo_y = 225, 175
        draw.rectangle([(photo_x-5, photo_y-5), (photo_x+155, photo_y+185)], fill='#0d47a1')
        
        if student[11]:  # student_photo blob
            try:
                photo = Image.open(io.BytesIO(student[11]))
                photo = photo.resize((150, 180))
                card.paste(photo, (photo_x, photo_y))
            except:
                draw.rectangle([(photo_x, photo_y), (photo_x+150, photo_y+180)], fill='white', outline='black', width=2)
                draw.text((photo_x+75, photo_y+90), "Photo", anchor="mm", fill='gray', font=normal_font)
        else:
            draw.rectangle([(photo_x, photo_y), (photo_x+150, photo_y+180)], fill='white', outline='black', width=2)
            draw.text((photo_x+75, photo_y+90), "Photo", anchor="mm", fill='gray', font=normal_font)
        
        # Student name
        draw.rectangle([(40, 375), (560, 410)], fill='#0d47a1')
        draw.text((300, 392), student[1].upper(), anchor="mm", fill='white', font=name_font)
        
        # Class and PRN
        draw.text((300, 425), f"Class: {student[2]}", anchor="mm", fill='#0d47a1', font=heading_font)
        draw.text((300, 455), f"PRN: {student[9] or 'N/A'}", anchor="mm", fill='#333333', font=normal_font)
        
        # Decorative line
        draw.line([(50, 475), (550, 475)], fill='#ffeb3b', width=3)
        
        # Details section with better spacing
        y_pos = 500
        details = [
            ("Father Name", student[3]),
            ("Mother Name", student[4]),
            ("Date of Birth", student[5]),
            ("Mobile No.", student[6]),
            ("Blood Group", student[8] or "N/A"),
            ("Address", student[7] if len(student[7] or "") < 40 else student[7][:37] + "...")
        ]
        
        for i, (label, value) in enumerate(details):
            # Alternating background
            if i % 2 == 0:
                draw.rectangle([(35, y_pos-5), (565, y_pos+25)], fill='#f5f5f5')
            
            draw.text((50, y_pos), f"{label}:", fill='#0d47a1', font=normal_font)
            draw.text((240, y_pos), str(value), fill='#333333', font=normal_font)
            y_pos += 35
        
        # Barcode section
        draw.line([(50, y_pos+10), (550, y_pos+10)], fill='#ffeb3b', width=3)
        y_pos += 25
        
        try:
            qr_img = self.generate_qr(student[9] or "000000")
            card.paste(qr_img, (240, y_pos))

            y_pos += 60
        except:
            draw.rectangle([(150, y_pos), (450, y_pos+50)], outline='black', width=1)
            draw.text((300, y_pos+25), f"PRN: {student[9] or 'N/A'}", anchor="mm", fill='black', font=small_font)
            y_pos += 60
        
        # Signatures section
        y_sig = y_pos + 20
        
        # Student signature
        if student[12]:  # student_sign blob
            try:
                sign = Image.open(io.BytesIO(student[12]))
                sign = sign.resize((120, 50))
                card.paste(sign, (70, y_sig))
            except:
                draw.rectangle([(70, y_sig), (190, y_sig+50)], outline='gray', width=1)
        else:
            draw.rectangle([(70, y_sig), (190, y_sig+50)], outline='gray', width=1)
        
        draw.line([(70, y_sig+55), (190, y_sig+55)], fill='black', width=1)
        draw.text((130, y_sig+63), "Student Sign", anchor="mm", fill='black', font=small_font)
        
        # Principal signature
        if student[13]:  # principal_sign blob
            try:
                sign = Image.open(io.BytesIO(student[13]))
                sign = sign.resize((120, 50))
                card.paste(sign, (410, y_sig))
            except:
                draw.rectangle([(410, y_sig), (530, y_sig+50)], outline='gray', width=1)
        else:
            draw.rectangle([(410, y_sig), (530, y_sig+50)], outline='gray', width=1)
        
        draw.line([(410, y_sig+55), (530, y_sig+55)], fill='black', width=1)
        draw.text((470, y_sig+63), "Principal Sign", anchor="mm", fill='black', font=small_font)
        
        # Footer
        draw.rectangle([(0, 925), (600, 950)], fill='#0d47a1')
        draw.text((300, 937), "☎ Contact: 022-12345678 | www.shahandanchor.edu", anchor="mm", fill='white', font=small_font)
        
        return card
    
    def generate_id_card_image(self, listbox):
        """Generate and display ID card image"""
        selection = listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a student")
            return
        
        selected_text = listbox.get(selection[0])
        student_id = int(selected_text.split("|")[0].split(":")[1].strip())
        
        self.cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
        student = self.cursor.fetchone()
        
        if not student:
            messagebox.showerror("Error", "Student not found")
            return
        
        # Create ID card image
        card = self.create_id_card(student)
        
        # Display in new window
        display_window = tk.Toplevel()
        display_window.title("ID Card Preview")
        display_window.geometry("650x1000")
        display_window.configure(bg='#263238')


        
        
        # Convert PIL image to PhotoImage
        preview_card = card.resize((500, 770))
        photo = ImageTk.PhotoImage(preview_card)

        label = tk.Label(display_window, image=photo, bg='#263238')
        label.image = photo  # Keep reference
        label.pack(padx=20, pady=20)
        

    
    def save_id_card_image(self, listbox):
        """Save ID card as image file"""
        selection = listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a student")
            return
        
        selected_text = listbox.get(selection[0])
        student_id = int(selected_text.split("|")[0].split(":")[1].strip())
        
        self.cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
        student = self.cursor.fetchone()
        
        if not student:
            messagebox.showerror("Error", "Student not found")
            return
        
        # Create ID card
        card = self.create_id_card(student)
        
        # Save dialog
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")],
            initialfile=f"ID_Card_{student[1].replace(' ', '_')}.png"
        )
        
        if file_path:
            card.save(file_path)
            messagebox.showinfo("Success", f"ID card saved successfully!\n{file_path}")
    
    def exit_application(self):
        """Exit the application"""
        confirm = messagebox.askyesno("Exit", "Are you sure you want to exit?")
        if confirm:
            self.conn.close()
            self.root.destroy()
    # 🔹 BARCODE KEY LISTENER
    def _barcode_key_listener(self, event):
        if event.keysym == "Return":
            if self.scanned_prn:
                self.handle_barcode_scan(self.scanned_prn)
                self.scanned_prn = ""
        else:
            if len(event.char) == 1:
                self.scanned_prn += event.char

    # 🔹 HANDLE BARCODE SCAN
    def handle_barcode_scan(self, prn):
        self.cursor.execute(
            "SELECT student_name, prn_no FROM students WHERE prn_no = ?",
            (prn.strip(),)
        )
        student = self.cursor.fetchone()

        if student:
            student_name, prn_no = student
            threading.Thread(
                target=self.send_email_notification,
                args=(student_name, prn_no),
                daemon=True
            ).start()

    # 🔹 SEND EMAIL
    def send_email_notification(self, student_name, prn):
        try:
            msg = EmailMessage()
            msg["Subject"] = "Student Entry Notification"
            msg["From"] = self.EMAIL_SENDER
            msg["To"] = self.EMAIL_RECEIVER

            msg.set_content(
                f"""
Student Entry Alert

Student Name: {student_name}
PRN Number: {prn}

Status: Student has come to college.
Time: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}
                """
            )

            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                server.login(self.EMAIL_SENDER, self.EMAIL_PASSWORD)
                server.send_message(msg)

            print("Email sent successfully")

        except Exception as e:
            print("Email Error:", e)

if __name__ == "__main__":
    root = tk.Tk()
    
    # Create login page first
    def on_login_success():
        app = IDCardGenerator(root)
    
    login = LoginPage(root, on_login_success)
    root.mainloop()