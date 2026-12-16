import pandas as pd
import matplotlib.pyplot as plt
#Create a date and column
sensor_data=pd.DataFrame({
    "Date":[
        "2026-12-01 09:00",
        "2026-12-01 10:00",
        "2026-12-01 11:00",
        "2026-12-02 12:00",
        "2026-12-02 10:00"
    ],
    "Temperature":[89,56,34,78,12],
    "Humidity:":[65,60,55,34,43]
})
sensor_data["Date"]=pd.to_datetime(sensor_data["Date"])
print(sensor_data)

#extract date Components
sensor_data["Day"]=sensor_data["Date"].dt.day
sensor_data["Hour"]=sensor_data["Date"].dt.hour
sensor_data["Month"]=sensor_data["Date"].dt.month
sensor_data["Year"]=sensor_data["Date"].dt.year
print(sensor_data)

#Daily average Temperature
sensor_data["Dateonly"]=sensor_data["Date"].dt.date
daily_avg=sensor_data.groupby(
    "Dateonly"
)["Temperature"].mean()
print(daily_avg)

#Histogram-
#Distribution of temperature
sensor_data["Temperature"].plot(
    kind="hist",
    title="Temperature destribution",
    bins=5
)
plt.show()