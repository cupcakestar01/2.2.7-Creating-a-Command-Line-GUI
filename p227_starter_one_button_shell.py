import subprocess
import tkinter as tk
import tkinter.scrolledtext as tksc
from tkinter import filedialog
import platform
import random

def do_command(command_type):
    url_val = url_entry.get().strip()
    
    if not url_val:
        url_val = "www.pltw.org"

    command_textbox.delete(1.0, tk.END)
    command_textbox.insert(tk.END, f"--- Executing {command_type} on {url_val} ---\n")
    command_textbox.update()

    if command_type == "tracert" and platform.system() != "Windows":
        cmd = ["traceroute", url_val]
    else:
        cmd = [command_type, url_val]

    try:
        process = subprocess.Popen(
            cmd, 
            stdout=subprocess.PIPE, 
            stderr=subprocess.STDOUT,
            text=True, 
            shell=True
        )
        
        for line in iter(process.stdout.readline, ''):
            command_textbox.insert(tk.END, line)
            command_textbox.see(tk.END) 
            command_textbox.update()
        process.stdout.close()
    except Exception as e:
        command_textbox.insert(tk.END, f"Error: {str(e)}")

def save_results():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        title="Save Command Output"
    )
    if file_path:
        with open(file_path, "w") as f:
            content = command_textbox.get(1.0, tk.END)
            f.write(content)

# --- GUI Construction ---
root = tk.Tk()
root.title("Lovely Network Tool")
root.geometry("700x550") # Set a fixed size so hearts stay within bounds
root.configure(bg='#f4cccc') 

# Using a Canvas allows us to place hearts randomly behind the widgets
canvas = tk.Canvas(root, bg='#f4cccc', highlightthickness=0)
canvas.place(relx=0, rely=0, relwidth=1, relheight=1)

# Add randomized hearts to the background
for _ in range(15):
    x = random.randint(10, 680)
    y = random.randint(10, 530)
    size = random.randint(10, 20)
    canvas.create_text(x, y, text="❤", fill="#cc0000", font=("Arial", size))

# Main Container (placed on top of the canvas)
frame = tk.Frame(root, bg='#f4cccc')
frame.place(relx=0.5, rely=0.5, anchor="center")

# Label with DARK RED text
url_label = tk.Label(frame, text="Enter Target Domain (e.g. www.pltw.org):", 
                     bg='#f4cccc', 
                     fg='#8b0000', # Dark Red
                     font=("Arial", 11, "bold"))
url_label.pack(anchor="w")

url_entry = tk.Entry(frame, width=60)
url_entry.pack(pady=5)

# Output results
command_textbox = tksc.ScrolledText(frame, height=12, width=70, bg="white")
command_textbox.pack(pady=10)

# Button Row
btn_frame = tk.Frame(frame, bg='#f4cccc')
btn_frame.pack(fill="x")

ping_btn = tk.Button(btn_frame, text="Ping", width=10, command=lambda: do_command("ping"))
ping_btn.pack(side="left", padx=5)

trace_btn = tk.Button(btn_frame, text="Tracert", width=10, command=lambda: do_command("tracert"))
trace_btn.pack(side="left", padx=5)

ns_btn = tk.Button(btn_frame, text="NSLookup", width=10, command=lambda: do_command("nslookup"))
ns_btn.pack(side="left", padx=5)

save_btn = tk.Button(btn_frame, text="Save Results", width=12, bg="#d9d9d9", command=save_results)
save_btn.pack(side="right", padx=5)

root.mainloop()