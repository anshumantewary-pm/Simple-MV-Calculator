# Simple MV Calculator in Python

def mv_calculator():
    print("---- MV Calculator ----")
    
    try:
        M = float(input("Enter Money Supply (M): "))
        V = float(input("Enter Velocity of Money (V): "))
        
        MV = M * V
        print(f"\nResult: MV = {MV}")
    
    except ValueError:
        print("Please enter valid numeric values.")

# Run the calculator
mv_calculator()
