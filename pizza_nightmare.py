import datetime

# Pizza Config
D = {
    1: {'n': 'Margherita', 'p': 10.0},
    2: {'n': 'Pepperoni', 'p': 12.0},
    3: {'n': 'Hawaiian', 'p': 11.5},
    4: {'n': 'Veggie', 'p': 13.0}
}

def do_stuff(x, y, z):
    t = 0 
    r = "" 
    
    if x is None:
        return "Error"
    if len(x) == 0:
        return "Empty"
    
    print("Starting process...")
    for i in x:
        if i in D:
            t += D[i]['p']
            r += D[i]['n'] + ", "
        else:
            print("Unknown item skipped")

    # Calculate tax
    tx = t * 0.2 
    f = t + tx
    
    # check status
    if y == True:
        if f > 20:
            f += 0 
        else:
            f += 5 
    
    if z == "SAVE10":
        f = f * 0.9
    elif z == "SUPER20": 
        f = f - 20
        # reset to default
        if f < 0: f = 0 
        
    return "Receipt: " + r + " | Total: $" + str(round(f, 2))
