import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

# Stock prices (fixed)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2700,
    "AMZN": 3300,
    "MSFT": 300
}

portfolio = []
total_investment = 0


# ➕ Add stock function
def add_stock():
    global total_investment

    name = entry_name.get().upper()
    qty = entry_qty.get()

    if name == "" or qty == "":
        messagebox.showerror("Error", "Please enter all fields")
        return

    try:
        qty = int(qty)
    except:
        messagebox.showerror("Error", "Quantity must be a number")
        return

    if name in stock_prices:
        price = stock_prices[name]
        investment = price * qty
        total_investment += investment

        portfolio.append((name, qty, price, investment))

        listbox.insert(tk.END, f"{name} | Qty:{qty} | Value:{investment}")
        label_total.config(text=f"Total Investment: {total_investment}")

        entry_name.delete(0, tk.END)
        entry_qty.delete(0, tk.END)
    else:
        messagebox.showerror("Error", "Stock not found")


# 📈 Show graph
def show_graph():
    if not portfolio:
        messagebox.showerror("Error", "No data to plot")
        return

    names = [item[0] for item in portfolio]
    values = [item[3] for item in portfolio]

    plt.figure()
    plt.bar(names, values)
    plt.title("Stock Investment Distribution")
    plt.xlabel("Stocks")
    plt.ylabel("Investment Value")
    plt.show()


# 💾 Save data
def save_data():
    with open("portfolio.txt", "w") as file:
        for item in portfolio:
            file.write(f"{item[0]}, {item[1]}, {item[2]}, {item[3]}\n")
        file.write(f"\nTotal Investment: {total_investment}")

    messagebox.showinfo("Saved", "Data saved successfully!")


# 🎨 GUI Setup
root = tk.Tk()
root.title("Stock Portfolio Tracker")
root.geometry("500x500")

# Title
tk.Label(root, text="Stock Portfolio Tracker", font=("Arial", 16)).pack(pady=10)

# Input fields
tk.Label(root, text="Stock Name").pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Quantity").pack()
entry_qty = tk.Entry(root)
entry_qty.pack()

# Buttons
tk.Button(root, text="Add Stock", command=add_stock, bg="green", fg="white").pack(pady=5)
tk.Button(root, text="Show Graph", command=show_graph, bg="blue", fg="white").pack(pady=5)
tk.Button(root, text="Save Data", command=save_data, bg="orange").pack(pady=5)

# Listbox
listbox = tk.Listbox(root, width=50)
listbox.pack(pady=10)

# Total label
label_total = tk.Label(root, text="Total Investment: 0", font=("Arial", 12))
label_total.pack()

# Run app
root.mainloop()