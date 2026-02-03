def get_temp_threshold():
    with open('temp_input.txt', 'r') as file:
        content = file.read() 
        #first one is the low
        low_temp = float(content.split()[0])
        #second one is the high
        high_temp = float(content.split()[1])
    return low_temp, high_temp

def get_hum_threshold():
    with open('hum_input.txt', 'r') as file:
        content = file.read() 
        #first one is the low
        low_hum = float(content.split()[0])
        #second one is the high
        high_hum = float(content.split()[1])
    return low_hum, high_hum

def get_cur_temp():
    with open('temp_input.txt', 'r') as file:
        content = file.read() 
        #third one is the current temp
        cur_temp = float(content.split()[2])
    return cur_temp

def get_cur_hum():
    with open('hum_input.txt', 'r') as file:
        content = file.read() 
        #third one is the current temp
        cur_hum = float(content.split()[2])
    return cur_hum

def get_cur_water_status():
    with open('water_input.txt', 'r') as file:
        content = file.read() 
        #third one is the current temp
        cur_water_status = bool(content.split()[0])
    return cur_water_status

def get_light_threshold():
    with open('light_input.txt', 'r') as file:
        content = file.read() 
        #third one is the current temp
        light_open_time = content.split()[0]
        light_close_time = content.split()[1]
    return light_open_time, light_close_time


"""
from supabase import create_client
from datetime import datetime, time

# Fetch from Supabase
response = supabase.table('light_schedule').select('*').execute()
schedule = response.data[0]

print(schedule['start_time'])  # Output: "06:00:00"
print(type(schedule['start_time']))  # Output: <class 'str'>

# Convert to Python time object for comparison
start_time = datetime.strptime(schedule['start_time'], '%H:%M:%S').time()
end_time = datetime.strptime(schedule['end_time'], '%H:%M:%S').time()

# Get current time (time only, no date)
current_time = datetime.now().time()

# Compare
if start_time <= current_time <= end_time:
    print("✅ LED should be ON")
else:
    print("❌ LED should be OFF")
"""