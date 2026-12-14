
import tkinter as tk
from tkinter import ttk, messagebox

from analyzer import analyze_password
from password_generator import generate_alternatives
from common_passwords import is_common_password
from password_history import (
    is_password_reused,
    save_password
)

# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()

root.title("SecurePass | Password Strength Analyzer")
root.geometry("1100x820")
root.minsize(900, 720)
root.configure(bg="#0B1120")

try:
    root.state("zoomed")
except tk.TclError:
    pass

# ==========================================
# COLORS
# ==========================================

BG = "#0B1120"
CARD = "#172338"
INPUT = "#24344D"

WHITE = "#FFFFFF"
MUTED = "#A7B4C8"

BLUE = "#3B82F6"
GREEN = "#22C55E"
RED = "#EF4444"
YELLOW = "#FACC15"

# ==========================================
# HEADER
# ==========================================

header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=30, pady=(18, 12))

tk.Label(
    header,
    text="🛡  SecurePass",
    font=("Arial", 25, "bold"),
    bg=BG,
    fg=WHITE
).pack(anchor="w")

tk.Label(
    header,
    text="PASSWORD SECURITY ANALYZER",
    font=("Arial", 10, "bold"),
    bg=BG,
    fg=BLUE
).pack(anchor="w", pady=4)

tk.Label(
    header,
    text="Analyze passwords • Improve security • Generate alternatives",
    font=("Arial", 10),
    bg=BG,
    fg=MUTED
).pack(anchor="w")

# ==========================================
# MAIN CONTENT
# ==========================================

content = tk.Frame(root, bg=BG)
content.pack(
    fill="both",
    expand=True,
    padx=30,
    pady=8
)

content.grid_columnconfigure(0, weight=1)
content.grid_columnconfigure(1, weight=1)
content.grid_rowconfigure(0, weight=1)

# ==========================================
# LEFT COLUMN
# ==========================================

left = tk.Frame(content, bg=BG)

left.grid(
    row=0,
    column=0,
    sticky="nsew",
    padx=(0, 10)
)

# ==========================================
# PASSWORD INPUT CARD
# ==========================================

input_card = tk.Frame(
    left,
    bg=CARD,
    padx=20,
    pady=18
)

input_card.pack(fill="x", pady=(0, 12))

tk.Label(
    input_card,
    text="🔐  Analyze Your Password",
    font=("Arial", 16, "bold"),
    bg=CARD,
    fg=WHITE
).pack(anchor="w", pady=(0, 15))

tk.Label(
    input_card,
    text="Enter your password",
    font=("Arial", 10),
    bg=CARD,
    fg=MUTED
).pack(anchor="w")

password_entry = tk.Entry(
    input_card,
    font=("Arial", 14),
    bg=INPUT,
    fg=WHITE,
    insertbackground=WHITE,
    show="*",
    relief="flat",
    bd=0
)

password_entry.pack(
    fill="x",
    ipady=11,
    pady=10
)

# SHOW / HIDE PASSWORD

show_var = tk.BooleanVar(value=False)

def toggle_password():

    if show_var.get():
        password_entry.config(show="")
    else:
        password_entry.config(show="*")

tk.Checkbutton(
    input_card,
    text="Show Password",
    variable=show_var,
    command=toggle_password,
    bg=CARD,
    fg=MUTED,
    selectcolor=INPUT,
    activebackground=CARD,
    activeforeground=WHITE,
    font=("Arial", 10)
).pack(anchor="w")

# OPTIONAL HISTORY CONSENT

remember_var = tk.BooleanVar(value=False)

tk.Checkbutton(
    input_card,
    text="Remember password in local history (hashed)",
    variable=remember_var,
    bg=CARD,
    fg=MUTED,
    selectcolor=INPUT,
    activebackground=CARD,
    activeforeground=WHITE,
    font=("Arial", 9)
).pack(anchor="w", pady=(8, 0))

# ==========================================
# STRENGTH CARD
# ==========================================

strength_card = tk.Frame(
    left,
    bg=CARD,
    padx=20,
    pady=18
)

strength_card.pack(fill="x", pady=6)

tk.Label(
    strength_card,
    text="📊  Password Strength",
    font=("Arial", 15, "bold"),
    bg=CARD,
    fg=WHITE
).pack(anchor="w")

strength_label = tk.Label(
    strength_card,
    text="Not analyzed yet",
    font=("Arial", 14, "bold"),
    bg=CARD,
    fg=YELLOW
)

strength_label.pack(anchor="w", pady=10)

# PROGRESS BAR

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "green.Horizontal.TProgressbar",
    troughcolor=INPUT,
    background=GREEN,
    thickness=13
)

style.configure(
    "yellow.Horizontal.TProgressbar",
    troughcolor=INPUT,
    background=YELLOW,
    thickness=13
)

style.configure(
    "red.Horizontal.TProgressbar",
    troughcolor=INPUT,
    background=RED,
    thickness=13
)

progress = ttk.Progressbar(
    strength_card,
    maximum=6,
    style="green.Horizontal.TProgressbar"
)

progress.pack(fill="x", pady=5)

score_label = tk.Label(
    strength_card,
    text="Score: 0 / 6",
    font=("Arial", 10),
    bg=CARD,
    fg=MUTED
)

score_label.pack(anchor="w", pady=5)

# ==========================================
# RIGHT COLUMN
# ==========================================

right = tk.Frame(content, bg=BG)

right.grid(
    row=0,
    column=1,
    sticky="nsew",
    padx=(10, 0)
)

# ==========================================
# SECURITY REQUIREMENTS
# ==========================================

check_card = tk.Frame(
    right,
    bg=CARD,
    padx=20,
    pady=18
)

check_card.pack(fill="x", pady=(0, 12))

tk.Label(
    check_card,
    text="✓  Security Requirements",
    font=("Arial", 15, "bold"),
    bg=CARD,
    fg=WHITE
).pack(anchor="w", pady=(0, 12))

requirements = [
    "At least 12 characters",
    "Uppercase letters",
    "Lowercase letters",
    "Numbers",
    "Special characters",
    "Not a common password",
    "Not previously used"
]

check_labels = {}

checks_frame = tk.Frame(
    check_card,
    bg=CARD
)

checks_frame.pack(fill="x")

for i, requirement in enumerate(requirements):

    label = tk.Label(
        checks_frame,
        text="○  " + requirement,
        font=("Arial", 9),
        bg=CARD,
        fg=MUTED,
        anchor="w"
    )

    label.grid(
        row=i // 2,
        column=i % 2,
        sticky="w",
        padx=5,
        pady=8
    )

    check_labels[requirement] = label

# ==========================================
# SUGGESTIONS CARD
# ==========================================

suggestion_card = tk.Frame(
    right,
    bg=CARD,
    padx=20,
    pady=18
)

suggestion_card.pack(
    fill="both",
    expand=True,
    pady=6
)

tk.Label(
    suggestion_card,
    text="💡  Security Suggestions",
    font=("Arial", 15, "bold"),
    bg=CARD,
    fg=WHITE
).pack(anchor="w", pady=(0, 12))

suggestion_label = tk.Label(
    suggestion_card,
    text="Enter a password and click Analyze Password.",
    font=("Arial", 10),
    bg=CARD,
    fg=MUTED,
    justify="left",
    anchor="nw",
    wraplength=420
)

suggestion_label.pack(
    fill="both",
    expand=True,
    anchor="nw"
)

# ==========================================
# UPDATE CHECKLIST
# ==========================================

def update_checklist(checks, not_reused):

    results = {
        "At least 12 characters": checks["length"],
        "Uppercase letters": checks["uppercase"],
        "Lowercase letters": checks["lowercase"],
        "Numbers": checks["numbers"],
        "Special characters": checks["special"],
        "Not a common password": checks["common"],
        "Not previously used": not_reused
    }

    for requirement, passed in results.items():

        if passed:

            check_labels[requirement].config(
                text="✓  " + requirement,
                fg=GREEN
            )

        else:

            check_labels[requirement].config(
                text="○  " + requirement,
                fg=RED
            )

# ==========================================
# ANALYZE PASSWORD
# ==========================================

def check_password():

    password = password_entry.get()

    if not password:

        messagebox.showwarning(
            "Password Required",
            "Please enter a password first."
        )

        return

    # Analyze password
    strength, score, suggestions, checks = (
        analyze_password(password)
    )

    # Check password history
    reused = is_password_reused(password)

    # Save only with user's consent
    if not reused and remember_var.get():

        save_password(password)

    # Display strength
    if reused:

        strength_label.config(
            text=f"{strength} - PREVIOUSLY USED",
            fg=RED
        )

        progress.config(
            style="red.Horizontal.TProgressbar"
        )

        suggestions.append(
            "This password was used previously. Choose a different password."
        )

    else:

        strength_label.config(
            text=strength
        )

        if strength == "Strong":

            strength_label.config(fg=GREEN)

            progress.config(
                style="green.Horizontal.TProgressbar"
            )

        elif strength == "Medium":

            strength_label.config(fg=YELLOW)

            progress.config(
                style="yellow.Horizontal.TProgressbar"
            )

        else:

            strength_label.config(fg=RED)

            progress.config(
                style="red.Horizontal.TProgressbar"
            )

    # Update score
    score_label.config(
        text=f"Score: {score} / 6"
    )

    progress["value"] = score

    # Update requirements
    update_checklist(checks, not reused)

    # Update suggestions
    if suggestions:

        result = "\n\n".join(
            "•  " + item
            for item in suggestions
        )

        suggestion_label.config(
            text=result,
            fg=YELLOW
        )

    else:

        suggestion_label.config(
            text="✓ All basic security checks passed!",
            fg=GREEN
        )

# ==========================================
# PASSWORD GENERATOR CARD
# ==========================================

generator_card = tk.Frame(
    root,
    bg=CARD,
    padx=22,
    pady=15
)

generator_card.pack(
    fill="x",
    padx=30,
    pady=(8, 5)
)

tk.Label(
    generator_card,
    text="⚡  Strong Password Generator",
    font=("Arial", 15, "bold"),
    bg=CARD,
    fg=WHITE
).pack(anchor="w")

tk.Label(
    generator_card,
    text="Generate three secure alternatives (16 characters each). Double-click one to analyze it.",
    font=("Arial", 9),
    bg=CARD,
    fg=MUTED
).pack(anchor="w", pady=5)

# ALTERNATIVE LIST

alternatives_list = tk.Listbox(
    generator_card,
    height=3,
    font=("Consolas", 11),
    bg=INPUT,
    fg=WHITE,
    selectbackground=BLUE,
    selectforeground=WHITE,
    relief="flat",
    activestyle="none"
)

alternatives_list.pack(
    fill="x",
    pady=8
)

# GENERATE THREE ALTERNATIVES

def create_passwords():

    alternatives_list.delete(0, tk.END)

    try:

        alternatives = generate_alternatives(
            count=3,
            length=16
        )

        for password in alternatives:

            alternatives_list.insert(
                tk.END,
                password
            )

    except ValueError as error:

        messagebox.showerror(
            "Generation Error",
            str(error)
        )

# SELECT GENERATED PASSWORD

def select_password(event=None):

    selected = alternatives_list.curselection()

    if not selected:
        return

    password = alternatives_list.get(selected[0])

    password_entry.delete(0, tk.END)

    password_entry.insert(0, password)

    show_var.set(True)

    password_entry.config(show="")

    check_password()

alternatives_list.bind(
    "<Double-Button-1>",
    select_password
)

# ==========================================
# BUTTONS
# ==========================================

buttons = tk.Frame(
    root,
    bg=BG
)

buttons.pack(
    fill="x",
    padx=30,
    pady=10
)

buttons.grid_columnconfigure(
    (0, 1, 2, 3),
    weight=1
)

def create_button(parent, text, command, color):

    return tk.Button(
        parent,
        text=text,
        command=command,
        font=("Arial", 10, "bold"),
        bg=color,
        fg=WHITE,
        activebackground=color,
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        pady=12
    )

# ANALYZE BUTTON

analyze_button = create_button(
    buttons,
    "🔍 ANALYZE",
    check_password,
    BLUE
)

analyze_button.grid(
    row=0,
    column=0,
    sticky="ew",
    padx=4
)

# GENERATE BUTTON

generate_button = create_button(
    buttons,
    "⚡ GENERATE 3",
    create_passwords,
    "#059669"
)

generate_button.grid(
    row=0,
    column=1,
    sticky="ew",
    padx=4
)

# COPY BUTTON

def copy_password():

    password = password_entry.get()

    if not password:

        messagebox.showwarning(
            "No Password",
            "Please enter or select a password first."
        )

        return

    root.clipboard_clear()

    root.clipboard_append(password)

    root.update()

    messagebox.showinfo(
        "Copied",
        "Password copied to clipboard."
    )

copy_button = create_button(
    buttons,
    "📋 COPY",
    copy_password,
    "#475569"
)

copy_button.grid(
    row=0,
    column=2,
    sticky="ew",
    padx=4
)

# CLEAR BUTTON

def clear_fields():

    password_entry.delete(0, tk.END)

    alternatives_list.delete(0, tk.END)

    strength_label.config(
        text="Not analyzed yet",
        fg=YELLOW
    )

    progress["value"] = 0

    score_label.config(
        text="Score: 0 / 6"
    )

    suggestion_label.config(
        text="Enter a password and click Analyze Password.",
        fg=MUTED
    )

    for requirement in requirements:

        check_labels[requirement].config(
            text="○  " + requirement,
            fg=MUTED
        )

clear_button = create_button(
    buttons,
    "✖ CLEAR",
    clear_fields,
    "#B91C1C"
)

clear_button.grid(
    row=0,
    column=3,
    sticky="ew",
    padx=4
)

# ==========================================
# FOOTER
# ==========================================

tk.Label(
    root,
    text="SecurePass | Python Cybersecurity Project | SQLite + PBKDF2",
    font=("Arial", 9),
    bg=BG,
    fg=MUTED
).pack(pady=(2, 12))

# ==========================================
# START APPLICATION
# ==========================================

root.mainloop()