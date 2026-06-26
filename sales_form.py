import tkinter as tk
from tkinter import messagebox
import csv
from pathlib import Path
from datetime import datetime
CSV_FILE=Path("sales_data.csv")

# Create the CSV file with headers if it doesn't exist yet
if not CSV_FILE.exists():
    with CSV_FILE.open("w",newline="",encoding="utf-8") as file:
        writer=csv.writer(file)
        writer.writerow(["DATE","PRODUCT","REGION","UNITS_SOLD","UNITS_PRICE","SALES"])

def save_sales_data():
    date = date_entry.get().strip()
    product=product_entry.get().strip()
    region=region_entry.get().strip()
    units=units_entry.get().strip()
    price=price_entry.get().strip()

    #Basic validation
    if not all([date,product,region,units,price]):
        messagebox.showwarning("Missing Data","Please fill in all fields.")
        return
    try:
        #Validate date and numbers
        datetime.strptime(date,"%Y-%m-%d")
        units=int(units)
        price=float(price)

        if units<=0 or price<=0:
            raise ValueError
    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Use date format YYYY-MM-DD, and enter positive values for units and price."
        )
        return
    sales=units*price

    #Save rows to CSV
    with CSV_FILE.open("a",newline="",encoding="utf-8") as file:
        writer=csv.writer(file)
        writer.writerow([date,product,region,units,price,sales])

    messagebox.showinfo(
        "Saved",
        f"Sales record saved successfully.\nTotal Sales: ₹{sales:,.2f}"
    )

    #Clear form after saving 
    product_entry.delete(0,tk.END)
    region_entry.delete(0,tk.END)
    units_entry.delete(0,tk.END)
    price_entry.delete(0,tk.END)
    date_entry.insert(0,datetime.today().strftime("%Y-%m-%d"))

#Create application window
root=tk.Tk()
root.title("Sales Data Entry Form")
root.geometry("420x350")
root.resizable(False,False)

#Form title
tk.Label(
    root,
    text="Sales Data Entry Form",
    font=("Arial",16,"bold")
).pack(pady=15)

form_frame=tk.Frame(root)
form_frame.pack(padx=30,pady=10)

#Labels and input fields
fields=["Date (YYYY-MM-DD)","Product","Region","Units Sold", "Unit Price"]
for row,field in enumerate(fields):
    tk.Label(form_frame,text=field,anchor="w",width=18).grid(
        row=row,column=0,padx=5,pady=8,sticky="w"
    )
date_entry=tk.Entry(form_frame,width=25)
product_entry=tk.Entry(form_frame,width=25)
region_entry=tk.Entry(form_frame,width=25)
units_entry=tk.Entry(form_frame,width=25)
price_entry=tk.Entry(form_frame,width=25)

entries=[date_entry,product_entry,region_entry,units_entry,price_entry]

for row,entry in enumerate(entries):
    entry.grid(row=row,column=1,padx=5,pady=8)

#Default date = today
date_entry.insert(0,datetime.today().strftime("%Y-%m-%d"))

#Save button
tk.Button(root,
          text="Save Sales Record",
          command=save_sales_data,
          font=("Arial",11,"bold"),
          padx=15,
          pady=8).pack(pady=20)

root.mainloop()