import tkinter as tk
import tkinter.font as tkfont

try:
    import customtkinter as ctk
except ImportError:
    ctk = None


def get_fancy_font_family():
    candidates = [
        "Segoe Script",
        "Brush Script MT",
        "French Script MT",
        "Lucida Handwriting",
        "Comic Sans MS",
        "URW Chancery L",
        "Times New Roman",
        "Helvetica",
    ]

    for family in candidates:
        try:
            tkfont.Font(family=family, size=12)
            return family
        except tk.TclError:
            continue

    return "Helvetica"


def build_icon_button(parent, text, command):
    if ctk is not None:
        return ctk.CTkButton(
            parent,
            text=text,
            width=28,
            height=28,
            corner_radius=14,
            border_width=0,
            fg_color="#2a2a2a",
            hover_color="#3a3a3a",
            text_color="white",
            command=command,
        )

    return tk.Button(
        parent,
        text=text,
        width=2,
        height=1,
        bg="#333333",
        fg="white",
        activebackground="#555555",
        activeforeground="white",
        command=command,
        relief="flat",
    )


def main():
    # This is the top-level application window that everything else will live inside.
    if ctk is not None:
        ctk.set_appearance_mode("dark")
        root = ctk.CTk()
    else:
        root = tk.Tk()
    root.title("Dashboard")

    # Start the window in full-screen mode by default.
    root.attributes('-fullscreen', True)

    # Allow the user to resize the window manually.
    root.resizable(True, True)

    # Split the main window into two horizontal sections:
    root.grid_rowconfigure(0, weight=1)  # Header row
    root.grid_rowconfigure(1, weight=9)  # Main content/body row

    # Each column gets equal weight, which means they will grow equally when the window is resized.
    root.grid_columnconfigure(0, weight=1)  # Left side
    root.grid_columnconfigure(1, weight=1)  # Middle
    root.grid_columnconfigure(2, weight=1)  # Right side

    # Create the header frame at the top of the window. Place the header frame in the first row, spanning all three columns.
    header = tk.Frame(root, bg="#111111")
    # sticky="nsew" means it should stretch to fill the whole space available in that row and column.
    header.grid(row=0, column=0, columnspan=3, sticky="nsew")

    # Create the body frame for the main content area.
    body = tk.Frame(root, bg="#1F1F1F")
    body.grid(row=1, column=0, columnspan=3, sticky="nsew")

    # Prevent the frames from shrinking to fit their children.
    header.grid_propagate(False)
    body.grid_propagate(False)

    # Make sure the header frame itself has a simple internal layout.
    # The row and column inside the header will be given weight so the label can be centered easily.
    header.grid_rowconfigure(0, weight=1)
    header.grid_columnconfigure(0, weight=1)

    # Force Tkinter to calculate the current window size before we choose a font size.
    root.update_idletasks()

    # Create the title label that appears inside the header.
    header_font_family = get_fancy_font_family()
    header_label = tk.Label(
        header,
        text="Dashboard",
        fg="white",
        bg=header.cget("bg"),
        anchor="center",
    )

    # Create small icon-style buttons for fullscreen and close actions.
    fullscreen_state = True

    def toggle_fullscreen():
        nonlocal fullscreen_state
        fullscreen_state = not fullscreen_state

        if fullscreen_state:
            root.attributes("-fullscreen", True)
            fullscreen_button.configure(text="⤡")
        else:
            root.attributes("-fullscreen", False)
            root.update_idletasks()

            screen_width = root.winfo_screenwidth()
            screen_height = root.winfo_screenheight()
            width = max(900, int(screen_width * 0.8))
            height = max(600, int(screen_height * 0.8))
            x = max(0, (screen_width - width) // 2)
            y = max(0, (screen_height - height) // 2)

            root.geometry(f"{width}x{height}+{x}+{y}")
            fullscreen_button.configure(text="⛶")

    fullscreen_button = build_icon_button(header, "⤡", toggle_fullscreen)
    close_button = build_icon_button(header, "✕", root.destroy)

    # Use the header frame's own height to decide how large the text should be.
    def update_header_font(event=None):
        header_height = max(1, header.winfo_height())
        new_font_size = max(1, int(header_height * 0.35))
        header_label.configure(font=(header_font_family, new_font_size))

    # Apply the initial font size right away.
    update_header_font()
    header.bind("<Configure>", update_header_font)
    root.bind("<Configure>", update_header_font)

    header_label.place(relx=0.5, rely=0.5, anchor="center")
    fullscreen_button.place(relx=0.88, rely=0.5, anchor="e")
    close_button.place(relx=0.98, rely=0.5, anchor="e")


if __name__ == "__main__":
    main()

    # Start the Tkinter event loop.
    tk.mainloop()