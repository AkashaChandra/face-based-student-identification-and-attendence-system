def run_program(filename):
    try:
        base_path = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_path, filename)

def run_program(filename):
    try:
        base_path = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_path, filename)

        if not os.path.exists(file_path):
            messagebox.showerror("Error", filename + " not found!")
            return

        subprocess.Popen(
            [sys.executable, file_path],
            cwd=base_path,
            creationflags=subprocess.CREATE_NEW_CONSOLE
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))