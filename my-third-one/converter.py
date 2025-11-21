# converter.py

def km_to_miles(kilometers):
    """Converts kilometers to miles."""
    # 1 kilometer is approximately 0.621371 miles
    miles = kilometers * 0.621371
    return miles

if __name__ == "__main__":
    print("--- Unit Converter Program ---")
    
    # Example usage for the first feature
    km_input = 10
    miles_output = km_to_miles(km_input)
    print(f"{km_input} kilometers is equal to {miles_output:.2f} miles")