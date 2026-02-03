"""
This will be the logic of the system.
"""
"""
We need to fetch the information from the database.
On what is the treshold of the system.
"""
import db_input, arduino_control
import pandas as pd
import util
from datetime import datetime, time
# ======== Independent variables and dependent variables ========
# temperature
low_temp = db_input.get_temp_threshold()[0]
high_temp = db_input.get_temp_threshold()[1]
cur_temp = db_input.get_cur_temp()
# humidity
low_hum = db_input.get_hum_threshold()[0]
high_hum = db_input.get_hum_threshold()[1]
cur_hum = db_input.get_cur_hum()
# water level
cur_water_status = db_input.get_cur_water_status()
#light
# datetime.now().strftime("%H:%M") use for string casting to datetime type
light_open_time = util.time_to_minutes(db_input.get_light_threshold()[0])
light_close_time = util.time_to_minutes(db_input.get_light_threshold()[1])
# time
cur_time = util.time_to_minutes(datetime.now().strftime("%H:%M"))

input = {
    "low_temp": low_temp,
    "high_temp": high_temp,
    "cur_temp": cur_temp,
    "low_hum": low_hum,
    "high_hum": high_hum,
    "cur_hum": cur_hum,
    "cur_water_status": cur_water_status,
    "light_open_time": light_open_time,
    "light_close_time": light_close_time,
    "cur_time": cur_time,
}
output = {
    "fan": "off",
    "pump": "off",
    "water_tank_pump": "off",
    "led": "off"
}

# ======== Logic ======== 
# temperature
if cur_temp < low_temp:
    arduino_control.fan_off()
    output["fan"] = "off"
elif cur_temp > high_temp:
    arduino_control.fan_on()
    output["fan"] = "on"
else:
    print("Temperature is normal")
    output["fan"] = "off"

# humidity
if cur_hum < low_hum:
    arduino_control.pump_on()
    output["pump"] = "on"
elif cur_hum > high_hum:
    arduino_control.pump_off()
    output["pump"] = "off"
else:
    print("Humidity is normal")
    output["pump"] = "off"

# water level
if cur_water_status == False:
    arduino_control.water_tank_pump_on()
    output["water_tank_pump"] = "on"
else:
    arduino_control.water_tank_pump_off()
    output["water_tank_pump"] = "off"

# light
if cur_time >= light_open_time and cur_time <= light_close_time:
    arduino_control.led_on()
    output["led"] = "on"
else:
    arduino_control.led_off()
    output["led"] = "off"


print("------------------------------------")
print(pd.DataFrame(output, index=[0]))
print(pd.DataFrame(input, index=[0]))
