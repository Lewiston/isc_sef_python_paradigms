import time

# Defining lights and time duration in seconds
lights = ["GREEN", "YELLOW", "RED"]
durations = [5, 2, 4]
index = 0

while True:
    light = lights[index]
    duration = durations[index]
    
    print(f"Current light: {light}")
    
    for second in range(duration):
        time.sleep(1)
        print(f"  {duration - second} seconds remaining")
    
    # Move to next light (cycle back to start)
    index = (index + 1) % len(lights)