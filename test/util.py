def time_to_minutes(time_str):
    #use the datetime.now().strftime("%H:%M") this format only!
    hours, minutes = map(int, time_str.split(':'))
    total_minutes = hours * 60 + minutes
    return total_minutes
