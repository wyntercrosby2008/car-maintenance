import tkinter as tk
from tkinter import ttk
import webbrowser
from urllib.parse import quote

# General repair price ranges
repairs = {
    "Oil change": (50, 100),
    "Brake pads": (150, 350),
    "Battery replacement": (120, 300),
    "New tires (4)": (400, 1000),
    "Alternator": (350, 800),
    "Check-engine diagnosis": (80, 200)
}


def estimate():
    try:
        car_year = int(year.get())
        if not 1980 <= car_year <= 2027:
            raise ValueError

        low, high = repairs[issue.get()]

        # Luxury vehicles and trucks generally cost more
        multiplier = {
            "Standard": 1,
            "Luxury": 1.5,
            "Truck / SUV": 1.2
        }[category.get()]

        # Small allowance for older vehicles
        if car_year < 2016:
            multiplier *= 1.1

        result.config(
            text=f"{car_year} {make.get()} {model.get()}\n"
                 f"Estimated cost: "
                 f"${low * multiplier:,.0f}–${high * multiplier:,.0f}"
        )
    except ValueError:
        result.config(text="Enter a valid car year.")


def maintenance():
    try:
        current = int(mileage.get())
        previous = int(last_oil.get())

        if previous < 0 or current < previous:
            raise ValueError

        next_oil = previous + 5000
        remaining = next_oil - current

        if remaining <= 0:
            message = "Oil change is due now."
        else:
            message = (
                f"Next oil change: {next_oil:,} miles\n"
                f"About {remaining:,} miles remaining."
            )

        maintenance_result.config(
            text=message
            + "\nAlso change oil after 6 months, whichever comes first."
            + "\nCheck tire pressure monthly."
            + "\nGeneral guidance: follow your owner's manual."
        )
    except ValueError:
        maintenance_result.config(
            text="Enter valid mileage. Last oil change cannot exceed current mileage."
        )


def find_shops():
    place = location.get().strip()

    if place:
        search = quote("auto repair shops near " + place)
        webbrowser.open(
            "https://www.google.com/maps/search/?api=1&query=" + search
        )
    else:
        shop_result.config(text="Enter your city or ZIP code.")


app = tk.Tk()
app.title("Car Maintenance")
app.geometry("500x850")

ttk.Label(
    app, text="Car Maintenance", font=("Arial", 20, "bold")
).pack(pady=12)


def entry(label, default=""):
    ttk.Label(app, text=label).pack()
    box = ttk.Entry(app, width=35)
    box.insert(0, default)
    box.pack(pady=4)
    return box


year = entry("Year", "2018")
make = entry("Make", "Toyota")
model = entry("Model", "Camry")
mileage = entry("Current mileage", "65000")

ttk.Label(app, text="Vehicle category").pack()
category = ttk.Combobox(
    app,
    values=["Standard", "Luxury", "Truck / SUV"],
    state="readonly"
)
category.current(0)
category.pack(pady=4)

ttk.Label(app, text="Issue / service").pack()
issue = ttk.Combobox(
    app, values=list(repairs), state="readonly", width=30
)
issue.current(0)
issue.pack(pady=4)

ttk.Button(
    app, text="Calculate Repair Cost", command=estimate
).pack(pady=10)

result = ttk.Label(app, text="", justify="center")
result.pack()

ttk.Label(
    app,
    text="General estimates only. Make/model do not change pricing.",
    wraplength=450
).pack(pady=8)

last_oil = entry("Mileage at last oil change", "62000")

ttk.Button(
    app, text="Check Maintenance", command=maintenance
).pack(pady=10)

maintenance_result = ttk.Label(
    app, text="", wraplength=450, justify="center"
)
maintenance_result.pack()

location = entry("City or ZIP code", "Philadelphia, PA")

ttk.Button(
    app, text="Find Nearby Mechanics", command=find_shops
).pack(pady=10)

shop_result = ttk.Label(app, text="")
shop_result.pack()

app.mainloop()
