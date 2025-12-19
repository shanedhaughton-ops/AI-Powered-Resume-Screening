"""Full-screen lock screen GUI for Windows.

The application opens in full-screen mode, stays on top of other windows,
and only closes when the correct shutdown code is entered.
"""

import tkinter as tk
from tkinter import messagebox


SHUTDOWN_CODE = "1234"


def build_ui(root: tk.Tk) -> tuple[tk.Entry, tk.Frame]:
    """Create the UI elements and return the code entry widget and wrapper frame."""
    root.title("Secure Access")
    root.attributes("-fullscreen", True)
    root.attributes("-topmost", True)
    root.configure(bg="#0b1a3a")

    # Intercept attempts to close the window via the title bar or key combos.
    root.protocol("WM_DELETE_WINDOW", lambda: None)
    root.bind("<Alt-F4>", lambda event: "break")
    root.bind("<Escape>", lambda event: "break")
    root.bind("<Control-KeyPress-w>", lambda event: "break")

    wrapper = tk.Frame(root, bg="#0b1a3a")
    wrapper.pack(expand=True)

    title = tk.Label(
        wrapper,
        text="System Locked",
        fg="white",
        bg="#0b1a3a",
        font=("Segoe UI Semibold", 42),
    )
    title.pack(pady=(0, 20))

    prompt = tk.Label(
        wrapper,
        text="Enter the shutdown code to close this screen.",
        fg="#c7d5ff",
        bg="#0b1a3a",
        font=("Segoe UI", 18),
    )
    prompt.pack(pady=(0, 30))

    entry = tk.Entry(
        wrapper,
        width=12,
        font=("Consolas", 24),
        justify="center",
        show="*",
        relief="flat",
    )
    entry.pack(pady=(0, 16))
    entry.focus_set()

    status = tk.Label(
        wrapper,
        text="This screen will remain until the correct code is provided.",
        fg="#8fa0d1",
        bg="#0b1a3a",
        font=("Segoe UI", 12),
    )
    status.pack(pady=(0, 24))

    return entry, wrapper


def main() -> None:
    root = tk.Tk()
    code_entry, wrapper = build_ui(root)

    def validate(event=None) -> None:  # type: ignore[override]
        code = code_entry.get().strip()
        if code == SHUTDOWN_CODE:
            messagebox.showinfo("Access Granted", "Correct code entered. Shutting down.")
            root.destroy()
        else:
            messagebox.showerror("Access Denied", "Incorrect code. The screen remains active.")
            code_entry.delete(0, tk.END)

    submit = tk.Button(
        wrapper,
        text="Submit Code",
        command=validate,
        font=("Segoe UI Semibold", 18),
        fg="#0b1a3a",
        bg="#c7d5ff",
        activebackground="#9fb5ff",
        activeforeground="#0b1a3a",
        relief="flat",
        padx=20,
        pady=8,
    )
    submit.pack(pady=(0, 20))

    root.bind("<Return>", validate)
    root.mainloop()


if __name__ == "__main__":
    main()
