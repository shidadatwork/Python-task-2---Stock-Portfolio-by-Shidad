# --- CodeAlpha Task 2: Stock Portfolio Tracker (Tkinter UI) ---
# Author: [Your Name]
# Description: A simple GUI to track stock investments using predefined prices.

import tkinter as tk
from tkinter import ttk, messagebox

# ---------------- STOCK DATA ----------------
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "AMZN": 135,
    "GOOGL": 140,
    "MSFT": 330
}

portfolio = {}  # To store user's stocks and quantities


# ---------------- FUNCTIONS ----------------
def add_stock():
    """Add a stock and its quantity to the portfolio."""
    stock = stock_var.get().upper()
    qty = qty_var.get()

    if not stock or not qty:
        messagebox.showwarning("Missing Input", "Please enter both stock symbol and quantity.")
        return

    if stock not in stock_prices:
        messagebox.showerror("Invalid Stock", f"{stock} not found in price list.")
        return

    try:
        qty = int(qty)
        if qty <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Invalid Quantity", "Quantity must be a positive number.")
        return

    portfolio[stock] = portfolio.get(stock, 0) + qty
    update_display()


def update_display():
    """Update the text area with the current portfolio."""
    text_box.delete(1.0, tk.END)
    total = 0

    for stock, qty in portfolio.items():
        value = stock_prices[stock] * qty
        total += value
        text_box.insert(tk.END, f"{stock}: {qty} × ${stock_prices[stock]} = ${value}\n")

    total_label.config(text=f"💰 Total Investment: ${total}")


def save_portfolio():
    """Save portfolio to a text file."""
    if not portfolio:
        messagebox.showwarning("Empty Portfolio", "Nothing to save.")
        return

    total = 0
    with open("portfolio_summary.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write("========================\n")
        for stock, qty in portfolio.items():
            value = stock_prices[stock] * qty
            total += value
            file.write(f"{stock}: {qty} × ${stock_prices[stock]} = ${value}\n")
        file.write(f"\nTotal Investment: ${total}\n")

    messagebox.showinfo("File Saved", "Saved as 'portfolio_summary.txt'.")


def clear_portfolio():
    """Clear all entries."""
    portfolio.clear()
    text_box.delete(1.0, tk.END)
    total_label.config(text="💰 Total Investment: $0")
    messagebox.showinfo("Cleared", "Portfolio cleared.")


# ---------------- UI SETUP ----------------
root = tk.Tk()
root.title("📊 Stock Portfolio Tracker — CodeAlpha")
root.geometry("520x480")
root.resizable(False, False)
root.config(bg="#f4f4f4")

# Heading
tk.Label(root, text="📈 Stock Portfolio Tracker", font=("Arial", 18, "bold"), bg="#f4f4f4").pack(pady=10)

# Input frame
frame = tk.Frame(root, bg="#f4f4f4")
frame.pack(pady=5)

tk.Label(frame, text="Stock Symbol:", font=("Arial", 12), bg="#f4f4f4").grid(row=0, column=0, padx=5, pady=5)
stock_var = tk.StringVar()
stock_combo = ttk.Combobox(frame, textvariable=stock_var, values=list(stock_prices.keys()), width=10)
stock_combo.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame, text="Quantity:", font=("Arial", 12), bg="#f4f4f4").grid(row=0, column=2, padx=5, pady=5)
qty_var = tk.StringVar()
tk.Entry(frame, textvariable=qty_var, width=10).grid(row=0, column=3, padx=5, pady=5)

tk.Button(frame, text="➕ Add Stock", command=add_stock, bg="#4CAF50", fg="white",
          font=("Arial", 10, "bold"), width=12).grid(row=0, column=4, padx=10)

# Portfolio display
text_box = tk.Text(root, height=12, width=60, font=("Consolas", 11))
text_box.pack(pady=10)

# Total label
total_label = tk.Label(root, text="💰 Total Investment: $0", font=("Arial", 14, "bold"),
                       bg="#f4f4f4", fg="#333")
total_label.pack(pady=5)

# Bottom buttons
btn_frame = tk.Frame(root, bg="#f4f4f4")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="💾 Save to File", command=save_portfolio, bg="#2196F3", fg="white",
          font=("Arial", 10, "bold"), width=14).grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="🗑 Clear", command=clear_portfolio, bg="#f44336", fg="white",
          font=("Arial", 10, "bold"), width=10).grid(row=0, column=1, padx=10)
tk.Button(btn_frame, text="❌ Exit", command=root.destroy, bg="#9E9E9E", fg="white",
          font=("Arial", 10, "bold"), width=10).grid(row=0, column=2, padx=10)

# Run app
root.mainloop()
