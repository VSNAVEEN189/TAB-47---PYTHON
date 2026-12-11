print("===== Average =====")

def calculate_average(*args):
    total = 0 
    
    for num in args:
        total += num
        average = total/3
        
    return average

print(calculate_average(3,6,74,3))