import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from menu import menu

# Dictionary to hold cart items
order_items = {}

# Function to update the cart display
def update_cart(cart_frame, total_label):
    for widget in cart_frame.winfo_children():
        widget.destroy()

    total_amount = sum(menu[i]['price']*q for i,q in order_items.items())

    # Add each item as a small box
    for item_name, qty in order_items.items():
        box = tk.Frame(cart_frame, bd=2, relief="groove", padx=10, pady=5, bg="#fff")
        box.pack(fill=tk.X, pady=5)

        tk.Label(box, text=item_name, font=("Arial", 12, "bold"), bg="#fff").pack(side=tk.LEFT)
        tk.Label(box, text=f"Qty: {qty}", font=("Arial", 12), bg="#fff").pack(side=tk.LEFT, padx=20)
        tk.Label(box, text=f"Rs. {menu[item_name]['price']*qty}", font=("Arial", 12), bg="#fff").pack(side=tk.LEFT, padx=20)

        # Remove button for each item
        tk.Button(box, text="Remove", bg="red", fg="white",
                  command=lambda i=item_name: remove_item(i, cart_frame, total_label)).pack(side=tk.RIGHT)

    total_label.config(text=f"Total Amount: Rs.{total_amount}")

# Function to add item to cart
def add_item(item, qty_var, cart_frame, total_label):
    qty = qty_var.get()
    if qty <= 0:
        return
    order_items[item] = order_items.get(item, 0) + qty
    update_cart(cart_frame, total_label)

# Function to remove item from cart
def remove_item(item, cart_frame, total_label):
    if item in order_items:
        del order_items[item]
    update_cart(cart_frame, total_label)

# Function to clear the cart
def clear_order(cart_frame, total_label):
    order_items.clear()
    update_cart(cart_frame, total_label)

# Function to save the order
def save_order(cart_frame, total_label):
    if not order_items:
        messagebox.showinfo("Info", "No items in the cart to place order.")
        return

    total_amount = sum(menu[i]['price']*q for i,q in order_items.items())

    with open("orders.txt", "a") as f:
        f.write("New Order\n")
        for item, qty in order_items.items():
            f.write(f"{item} x {qty} = Rs.{menu[item]['price']*qty}\n")
        f.write(f"Total: Rs.{total_amount}\n")
        f.write("-"*30 + "\n")

    messagebox.showinfo("Success", "Order placed successfully!")

    # Auto-clear cart after order
    order_items.clear()
    update_cart(cart_frame, total_label)

# Function to start the GUI
def start_gui():
    root = tk.Tk()
    root.title("Food Order System")
    root.geometry("900x600")
    root.configure(bg="#f7f7f7")

    # Heading
    tk.Label(root, text="Order our Best Food Options", font=("Arial", 20, "bold"), bg="#f7f7f7").pack(pady=20)

    # Menu frame
    menu_frame = tk.Frame(root, bg="#f7f7f7")
    menu_frame.pack(pady=10)

    images = {}
    qty_vars = {}

    # Horizontal menu items
    for idx, (item_name, details) in enumerate(menu.items()):
        frame = tk.Frame(menu_frame, bd=2, relief="groove", padx=10, pady=10, bg="#fff")
        frame.grid(row=0, column=idx, padx=10)

        # Load image
        img = Image.open(details["image"])
        img = img.resize((120, 120))
        photo = ImageTk.PhotoImage(img)
        images[item_name] = photo
        tk.Label(frame, image=photo, bg="#fff").pack()

        tk.Label(frame, text=item_name, font=("Arial", 12, "bold"), bg="#fff").pack(pady=5)
        tk.Label(frame, text=f"Rs. {details['price']}", font=("Arial", 10), bg="#fff").pack()

        # Quantity
        qty_vars[item_name] = tk.IntVar()
        qty_vars[item_name].set(1)
        tk.Spinbox(frame, from_=1, to=20, textvariable=qty_vars[item_name], width=5).pack(pady=5)

    # Cart Frame (dynamic height)
    cart_frame = tk.Frame(root, bd=2, relief="ridge", padx=10, pady=10, bg="#eaeaea")
    cart_frame.pack(fill=tk.BOTH, padx=20, pady=20, expand=False)

    # Total label
    total_label = tk.Label(root, text="Total Amount: Rs.0", font=("Arial", 14, "bold"), bg="#f7f7f7")
    total_label.pack(pady=5)

    # Add Buttons for menu items
    for item_name in menu.keys():
        tk.Button(menu_frame.grid_slaves(row=0, column=list(menu.keys()).index(item_name))[0],
                  text="Add",
                  bg="#ff6600", fg="white",
                  command=lambda i=item_name: add_item(i, qty_vars[i], cart_frame, total_label)).pack(pady=5)

    # Bottom Buttons
    btn_frame = tk.Frame(root, bg="#f7f7f7")
    btn_frame.pack(pady=10)

    tk.Button(btn_frame, text="Clear Order", bg="red", fg="white",
              command=lambda: clear_order(cart_frame, total_label)).pack(side=tk.LEFT, padx=10)
    tk.Button(btn_frame, text="Place/Save Order", bg="green", fg="white",
              command=lambda: save_order(cart_frame, total_label)).pack(side=tk.LEFT, padx=10)

    root.mainloop()
