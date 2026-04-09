# Question 1: Minutes to readable format
def convert_minutes(minutes):
    hours = minutes // 60
    mins = minutes % 60
    
    if hours == 1:
        return f"{hours} hr {mins} minutes"
    else:
        return f"{hours} hrs {mins} minutes"


# Question 2: Remove duplicate characters
def unique_string(s):
    result = ""
    
    for ch in s:
        if ch not in result:
            result += ch
            
    return result


# Testing both functions
print(convert_minutes(130))
print(convert_minutes(110))

print(unique_string("programming"))