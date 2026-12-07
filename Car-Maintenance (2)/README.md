# Car Maintenance

Wynter, London, and Ray  
Wynter · First-year student, Class of 2030 · Temple University · CIS 1051 · Fall 2026

[Watch the silent driver’s challenge](Walkthrough.mp4)

Car Maintenance helps a driver answer three questions before calling a mechanic. What might a repair cost? How many miles are left before the next oil change? Which shops are nearby?

## Run the project

Download final.py and run `python final.py` from its folder with Python 3 and Tkinter installed. A desktop window opens with a sample 2018 Toyota Camry. The calculator works offline. The shop search opens Google Maps in your browser and requires internet access to load the results.

## Try it

1. Keep the sample car, select **Brake pads**, and click **Calculate Repair Cost**. The estimate is $150–$350. Change the year to 2014 and calculate again to see $165–$385.
2. With the current mileage at 65000 and the last oil change at 62000, click **Check Maintenance**. The next change is at 67,000 miles, leaving 2,000 miles. Set the current mileage to 67000 and check again to see the due-now message.
3. Enter Philadelphia, PA or your ZIP code and click **Find Nearby Mechanics** to open a local shop search.

## Coding challenges and design decisions

One challenge was estimating six different services without writing six separate calculations. A Python dictionary pairs each service with a low and high price. Selecting a service retrieves both numbers. The same calculation then adjusts each end of the range for the vehicle category and year. Make and model identify the car in the result. The prices are built-in estimates, so a driver still needs a quote from a shop.

Another challenge was deciding when a reminder should switch from “miles remaining” to “due now.” Subtracting the current mileage from the next service mileage gives one number to check. Zero means the car reached the interval exactly. A negative number means it passed the interval. Both cases display the same due-now message. A separate check catches entries like a last oil change at 68,000 miles when the odometer only reads 67,000.

The shop search has a smaller detail that matters. A city such as Philadelphia, PA contains spaces and a comma. Python’s quote function encodes that text so the browser receives the full search phrase in the Maps URL.
