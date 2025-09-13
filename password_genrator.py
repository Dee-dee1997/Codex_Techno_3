import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import pyperclip
import re

class PasswordGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Password Generator")
        self.root.geometry("600x700")
        self.root.resizable(False, False)
        
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        self.bg_color = "#2c3e50"
        self.fg_color = "#ecf0f1"
        self.accent_color = "#3498db"
        self.success_color = "#27ae60"
        self.danger_color = "#e74c3c"
        
        self.root.configure(bg=self.bg_color)
        
        self.setup_ui()
        self.generated_password = ""
        
    def setup_ui(self):
        # Main frame
        main_frame = tk.Frame(self.root, bg=self.bg_color, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = tk.Label(main_frame, text="🔐 Advanced Password Generator", 
                              font=("Arial", 18, "bold"), bg=self.bg_color, fg=self.fg_color)
        title_label.pack(pady=(0, 20))
        
        # Password length section
        length_frame = tk.Frame(main_frame, bg=self.bg_color)
        length_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(length_frame, text="Password Length:", font=("Arial", 11), 
                bg=self.bg_color, fg=self.fg_color).pack(anchor=tk.W)
        
        length_control_frame = tk.Frame(length_frame, bg=self.bg_color)
        length_control_frame.pack(fill=tk.X, pady=(5, 0))
        
        self.length_var = tk.IntVar(value=12)
        self.length_scale = tk.Scale(length_control_frame, from_=4, to=128, orient=tk.HORIZONTAL,
                                   variable=self.length_var, bg=self.bg_color, fg=self.fg_color,
                                   highlightthickness=0, troughcolor=self.accent_color)
        self.length_scale.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        self.length_entry = tk.Entry(length_control_frame, textvariable=self.length_var, width=5,
                                   font=("Arial", 10), justify=tk.CENTER)
        self.length_entry.pack(side=tk.RIGHT, padx=(10, 0))
        self.length_entry.bind('<KeyRelease>', self.on_length_change)
        
        # Character types section
        char_frame = tk.LabelFrame(main_frame, text="Character Types", font=("Arial", 11, "bold"),
                                  bg=self.bg_color, fg=self.fg_color, bd=2, relief=tk.GROOVE)
        char_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.uppercase_var = tk.BooleanVar(value=True)
        self.lowercase_var = tk.BooleanVar(value=True)
        self.numbers_var = tk.BooleanVar(value=True)
        self.symbols_var = tk.BooleanVar(value=True)
        
        tk.Checkbutton(char_frame, text="Uppercase Letters (A-Z)", variable=self.uppercase_var,
                      bg=self.bg_color, fg=self.fg_color, selectcolor=self.bg_color,
                      font=("Arial", 10)).pack(anchor=tk.W, padx=10, pady=2)
        
        tk.Checkbutton(char_frame, text="Lowercase Letters (a-z)", variable=self.lowercase_var,
                      bg=self.bg_color, fg=self.fg_color, selectcolor=self.bg_color,
                      font=("Arial", 10)).pack(anchor=tk.W, padx=10, pady=2)
        
        tk.Checkbutton(char_frame, text="Numbers (0-9)", variable=self.numbers_var,
                      bg=self.bg_color, fg=self.fg_color, selectcolor=self.bg_color,
                      font=("Arial", 10)).pack(anchor=tk.W, padx=10, pady=2)
        
        tk.Checkbutton(char_frame, text="Symbols (!@#$%^&*)", variable=self.symbols_var,
                      bg=self.bg_color, fg=self.fg_color, selectcolor=self.bg_color,
                      font=("Arial", 10)).pack(anchor=tk.W, padx=10, pady=2)
        
        # Security rules section
        security_frame = tk.LabelFrame(main_frame, text="Security Rules", font=("Arial", 11, "bold"),
                                      bg=self.bg_color, fg=self.fg_color, bd=2, relief=tk.GROOVE)
        security_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.enforce_rules_var = tk.BooleanVar(value=True)
        tk.Checkbutton(security_frame, text="Enforce strong password rules", 
                      variable=self.enforce_rules_var, bg=self.bg_color, fg=self.fg_color,
                      selectcolor=self.bg_color, font=("Arial", 10)).pack(anchor=tk.W, padx=10, pady=2)
        
        self.avoid_ambiguous_var = tk.BooleanVar(value=False)
        tk.Checkbutton(security_frame, text="Avoid ambiguous characters (0, O, l, 1, I)", 
                      variable=self.avoid_ambiguous_var, bg=self.bg_color, fg=self.fg_color,
                      selectcolor=self.bg_color, font=("Arial", 10)).pack(anchor=tk.W, padx=10, pady=2)
        
        # Custom exclusions
        exclusion_frame = tk.Frame(security_frame, bg=self.bg_color)
        exclusion_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(exclusion_frame, text="Exclude characters:", bg=self.bg_color, fg=self.fg_color,
                font=("Arial", 10)).pack(anchor=tk.W)
        
        self.exclude_entry = tk.Entry(exclusion_frame, font=("Arial", 10), width=30)
        self.exclude_entry.pack(fill=tk.X, pady=(2, 0))
        
        # Generate button
        self.generate_btn = tk.Button(main_frame, text="🎲 Generate Password", 
                                    command=self.generate_password, bg=self.accent_color, 
                                    fg="white", font=("Arial", 12, "bold"), pady=10,
                                    relief=tk.FLAT, cursor="hand2")
        self.generate_btn.pack(fill=tk.X, pady=(0, 15))
        
        # Generated password display
        password_frame = tk.LabelFrame(main_frame, text="Generated Password", 
                                     font=("Arial", 11, "bold"), bg=self.bg_color, 
                                     fg=self.fg_color, bd=2, relief=tk.GROOVE)
        password_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.password_text = tk.Text(password_frame, height=3, font=("Courier", 12), 
                                   wrap=tk.WORD, bg="white", fg="black")
        self.password_text.pack(fill=tk.X, padx=10, pady=10)
        
        # Bind text change events to enable buttons when text is present
        self.password_text.bind('<KeyRelease>', self.on_password_change)
        self.password_text.bind('<Button-1>', self.on_password_change)
        self.password_text.bind('<FocusOut>', self.on_password_change)
        
        # Action buttons
        button_frame = tk.Frame(password_frame, bg=self.bg_color)
        button_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        self.copy_btn = tk.Button(button_frame, text="📋 Copy to Clipboard", 
                                command=self.copy_to_clipboard, bg=self.success_color, 
                                fg="white", font=("Arial", 10, "bold"), relief=tk.FLAT,
                                cursor="hand2", state=tk.DISABLED)
        self.copy_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        self.strength_btn = tk.Button(button_frame, text="🔍 Check Strength", 
                                    command=self.check_strength, bg="#f39c12", 
                                    fg="white", font=("Arial", 10, "bold"), relief=tk.FLAT,
                                    cursor="hand2", state=tk.DISABLED)
        self.strength_btn.pack(side=tk.LEFT)
        
        # Password strength indicator
        self.strength_frame = tk.Frame(main_frame, bg=self.bg_color)
        self.strength_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.strength_label = tk.Label(self.strength_frame, text="Password Strength: Not Generated", 
                                     font=("Arial", 10), bg=self.bg_color, fg=self.fg_color)
        self.strength_label.pack()
        
        self.strength_bar = tk.Frame(self.strength_frame, height=10, bg="#34495e")
        self.strength_bar.pack(fill=tk.X, pady=(5, 0))
        
        self.strength_indicator = tk.Frame(self.strength_bar, height=10, bg="#34495e")
        self.strength_indicator.pack(side=tk.LEFT)
        
    def on_password_change(self, event=None):
        """Enable buttons when there's text in the password field"""
        current_password = self.get_current_password()
        if current_password:
            self.copy_btn.config(state=tk.NORMAL)
            self.strength_btn.config(state=tk.NORMAL)
        else:
            self.copy_btn.config(state=tk.DISABLED)
            self.strength_btn.config(state=tk.DISABLED)
            self.strength_label.config(text="Password Strength: Not Generated")
            # Clear strength bar
            for widget in self.strength_bar.winfo_children():
                widget.destroy()
    
    def on_length_change(self, event):
        try:
            value = int(self.length_entry.get())
            if 4 <= value <= 128:
                self.length_scale.set(value)
        except ValueError:
            pass
    
    def get_character_set(self):
        charset = ""
        
        if self.uppercase_var.get():
            charset += string.ascii_uppercase
        if self.lowercase_var.get():
            charset += string.ascii_lowercase
        if self.numbers_var.get():
            charset += string.digits
        if self.symbols_var.get():
            charset += "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        # Remove ambiguous characters if requested
        if self.avoid_ambiguous_var.get():
            ambiguous = "0Ol1I"
            charset = ''.join(char for char in charset if char not in ambiguous)
        
        # Remove custom excluded characters
        excluded = self.exclude_entry.get()
        if excluded:
            charset = ''.join(char for char in charset if char not in excluded)
        
        return charset
    
    def generate_password(self):
        # Validate inputs
        if not any([self.uppercase_var.get(), self.lowercase_var.get(), 
                   self.numbers_var.get(), self.symbols_var.get()]):
            messagebox.showerror("Error", "Please select at least one character type!")
            return
        
        length = self.length_var.get()
        charset = self.get_character_set()
        
        if not charset:
            messagebox.showerror("Error", "No valid characters available for password generation!")
            return
        
        if self.enforce_rules_var.get() and length < 8:
            messagebox.showwarning("Warning", "For strong passwords, length should be at least 8 characters!")
        
        # Generate password
        if self.enforce_rules_var.get():
            password = self.generate_strong_password(length, charset)
        else:
            password = ''.join(random.choice(charset) for _ in range(length))
        
        self.generated_password = password
        self.password_text.delete(1.0, tk.END)
        self.password_text.insert(1.0, password)
        
        # Enable buttons
        self.copy_btn.config(state=tk.NORMAL)
        self.strength_btn.config(state=tk.NORMAL)
        
        # Auto-check strength
        self.check_strength()
    
    def generate_strong_password(self, length, charset):
        """Generate a password ensuring it meets strength requirements"""
        max_attempts = 50
        
        for attempt in range(max_attempts):
            password = ''.join(random.choice(charset) for _ in range(length))
            
            # Check if password meets minimum requirements
            has_upper = any(c.isupper() for c in password) if self.uppercase_var.get() else True
            has_lower = any(c.islower() for c in password) if self.lowercase_var.get() else True
            has_digit = any(c.isdigit() for c in password) if self.numbers_var.get() else True
            has_symbol = any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password) if self.symbols_var.get() else True
            
            if all([has_upper, has_lower, has_digit, has_symbol]):
                return password
        
        # If we can't generate a compliant password, return a basic one
        return ''.join(random.choice(charset) for _ in range(length))
    
    def get_current_password(self):
        """Get password from text field, whether generated or manually entered"""
        password_text = self.password_text.get(1.0, tk.END).strip()
        return password_text if password_text else None
    
    def copy_to_clipboard(self):
        current_password = self.get_current_password()
        if current_password:
            try:
                pyperclip.copy(current_password)
                messagebox.showinfo("Success", "Password copied to clipboard!")
            except Exception as e:
                # Fallback for systems without clipboard support
                self.root.clipboard_clear()
                self.root.clipboard_append(current_password)
                self.root.update()
                messagebox.showinfo("Success", "Password copied to clipboard!")
        else:
            messagebox.showwarning("No Password", "Please generate a password or enter one manually first!")
    
    def check_strength(self):
        current_password = self.get_current_password()
        if not current_password:
            messagebox.showwarning("No Password", "Please generate a password or enter one manually first!")
            return
        
        password = current_password
        score = 0
        feedback = []
        
        # Length check (more realistic scoring)
        if len(password) >= 16:
            score += 25
        elif len(password) >= 12:
            score += 20
        elif len(password) >= 8:
            score += 10
        else:
            score += 0
            feedback.append("Use at least 8 characters")
        
        # Character variety checks (must have multiple types for high scores)
        char_types = 0
        
        if any(c.islower() for c in password):
            score += 5
            char_types += 1
        else:
            feedback.append("Include lowercase letters")
            
        if any(c.isupper() for c in password):
            score += 5
            char_types += 1
        else:
            feedback.append("Include uppercase letters")
            
        if any(c.isdigit() for c in password):
            score += 5
            char_types += 1
        else:
            feedback.append("Include numbers")
            
        if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
            score += 15  # Symbols are most important
            char_types += 1
        else:
            feedback.append("Include symbols")
        
        # Bonus for character type diversity
        if char_types >= 4:
            score += 20  # All character types
        elif char_types >= 3:
            score += 15  # Three character types
        elif char_types >= 2:
            score += 10  # Two character types
        else:
            score += 0   # Only one character type
        
        # Complexity checks
        unique_chars = len(set(password))
        char_diversity = unique_chars / len(password) if len(password) > 0 else 0
        
        if char_diversity >= 0.9:
            score += 15
        elif char_diversity >= 0.7:
            score += 10
        elif char_diversity >= 0.5:
            score += 5
        else:
            feedback.append("Avoid repetitive characters")
        
        # Check for common patterns (major penalties)
        common_patterns = [
            'password', 'admin', 'user', 'login', 'welcome', 'qwerty',
            'abc', '123', '111', '000', 'test', 'temp', 'demo'
        ]
        
        password_lower = password.lower()
        for pattern in common_patterns:
            if pattern in password_lower:
                score -= 20
                feedback.append(f"Avoid common words like '{pattern}'")
                break
        
        # Check for dictionary words (simple check)
        if len(password) >= 4:
            # Check if it's mostly alphabetic (likely a dictionary word)
            alpha_ratio = sum(1 for c in password if c.isalpha()) / len(password)
            if alpha_ratio > 0.8 and len(password) <= 10:
                score -= 15
                feedback.append("Avoid dictionary words")
        
        # Sequential character penalty
        sequential_count = 0
        for i in range(len(password) - 2):
            if (ord(password[i]) + 1 == ord(password[i+1]) and 
                ord(password[i+1]) + 1 == ord(password[i+2])):
                sequential_count += 1
        
        if sequential_count > 0:
            score -= sequential_count * 5
            feedback.append("Avoid sequential characters (abc, 123)")
        
        # Ensure score doesn't go below 0 or above 100
        score = max(0, min(100, score))
        
        # Determine strength level and color
        if score >= 80:
            strength = "Very Strong"
            color = "#27ae60"  # Green
            width_percent = 100
        elif score >= 60:
            strength = "Strong"
            color = "#f39c12"  # Orange
            width_percent = 75
        elif score >= 40:
            strength = "Medium"
            color = "#e67e22"  # Dark orange
            width_percent = 50
        else:
            strength = "Weak"
            color = "#e74c3c"  # Red
            width_percent = 25
        
        # Update strength label
        self.strength_label.config(text=f"Password Strength: {strength} ({score}/100)")
        
        # Clear existing strength bar
        for widget in self.strength_bar.winfo_children():
            widget.destroy()
        
        # Force update to get correct width
        self.strength_bar.update_idletasks()
        
        # Create new strength indicator
        bar_width = self.strength_bar.winfo_width() if self.strength_bar.winfo_width() > 1 else 300
        indicator_width = int(bar_width * width_percent / 100)
        
        indicator = tk.Frame(self.strength_bar, height=10, bg=color, width=indicator_width)
        indicator.pack(side=tk.LEFT, fill=tk.Y)
        indicator.pack_propagate(False)  # Maintain the width
        
        # Add background for remaining space
        if width_percent < 100:
            remaining = tk.Frame(self.strength_bar, height=10, bg="#34495e")
            remaining.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Always show detailed feedback in a popup
        feedback_text = f"Password Analysis:\n\n"
        feedback_text += f"Length: {len(password)} characters\n"
        feedback_text += f"Unique characters: {len(set(password))}/{len(password)}\n"
        feedback_text += f"Character types: {sum([any(c.islower() for c in password), any(c.isupper() for c in password), any(c.isdigit() for c in password), any(c in '!@#$%^&*()_+-=[]{}|;:,.<>?' for c in password)])}/4\n"
        feedback_text += f"Overall Score: {score}/100\n"
        feedback_text += f"Strength Level: {strength}\n\n"
        
        if feedback:
            feedback_text += "Suggestions for improvement:\n"
            feedback_text += "\n".join(f"• {tip}" for tip in feedback)
        else:
            feedback_text += "✅ Your password meets all security criteria!"
        
        messagebox.showinfo("Password Strength Analysis", feedback_text)

def main():
    root = tk.Tk()
    app = PasswordGenerator(root)
    root.mainloop()

if __name__ == "__main__":
    main()