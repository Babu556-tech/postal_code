import requests
import tkinter as tk
from tkinter import messagebox
def get_postal_data():
    pincode = entry.get().strip()
    if not pincode.isdigit() or len(pincode) != 6:
        messagebox.showerror("Error", "Enter a valid 6-digit PIN code")
        return

    url = f"https://api.postalpincode.in/pincode/{pincode}"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/120.0 Safari/537.36"
    }

    try:
        response = requests.get(url, headers=headers, timeout=8)
        data = response.json()

        if data[0]["Status"] != "Success":
            messagebox.showerror("Error", "Invalid PIN code or no data found.")
            return

        offices = data[0]["PostOffice"]
        result_box.delete(1.0, tk.END)
        for o in offices:
            area = o["Name"]
            district = o["District"]
            state = o["State"]
            result_box.insert(tk.END, f"{area} - {district}, {state}\n")

    except Exception as e:
        messagebox.showerror("Network Error", f"Could not fetch data:\n{e}")

# --- UI ---
root = tk.Tk()
root.title("Indian Postal Finder (Online)")
root.geometry("400x300")

tk.Label(root, text="Enter 6-digit PIN code:", font=("Segoe UI", 10)).pack(pady=10)
entry = tk.Entry(root, font=("Segoe UI", 12))
entry.pack(pady=5)
tk.Button(root, text="Search", command=get_postal_data, font=("Segoe UI", 10)).pack(pady=5)

result_box = tk.Text(root, height=10, width=45, font=("Consolas", 9))
result_box.pack(pady=10)

root.mainloop()
