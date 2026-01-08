import customtkinter as ctk

# --- Configuration ---
ctk.set_appearance_mode("Dark")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern Calculator")
        self.root.geometry("300x400")
        
        # Display Screen
        self.display = ctk.CTkEntry(root, width=280, height=50, font=("Arial", 24))
        self.display.pack(pady=20)
        
        # Create Buttons
        self.create_buttons()

    def add_to_display(self, value):
        current_text = self.display.get()
        self.display.delete(0, "end")
        self.display.insert(0, current_text + value)

    def clear_display(self):
        self.display.delete(0, "end")

    def calculate(self):
        try:
            expression = self.display.get()
            # Note: eval() is powerful but can be risky in complex apps. Fine for a simple calculator.
            result = eval(expression)
            self.display.delete(0, "end")
            self.display.insert(0, str(result))
        except Exception as e:
            self.display.delete(0, "end")
            self.display.insert(0, "Error")

    def create_buttons(self):
        buttons_frame = ctk.CTkFrame(self.root)
        buttons_frame.pack()

        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            'C', '0', '=', '+'
        ]

        row = 0
        col = 0

        for button_text in buttons:
            if button_text == "=":
                cmd = self.calculate
            elif button_text == "C":
                cmd = self.clear_display
            else:
                cmd = lambda x=button_text: self.add_to_display(x)
            
            btn = ctk.CTkButton(buttons_frame, text=button_text, width=60, height=60, 
                                font=("Arial", 18), command=cmd)
            btn.grid(row=row, column=col, padx=5, pady=5)
            
            col += 1
            if col > 3:
                col = 0
                row += 1

# --- Main Execution ---
if __name__ == "__main__":
    root = ctk.CTk()
    app = CalculatorApp(root)
    root.mainloop()