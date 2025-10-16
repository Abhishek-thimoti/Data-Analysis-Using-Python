# Method 1: using Lambda Function 
kg_to_lb = lambda Kg: kg * 2.20462
kg = float(input("Enter weight in kilograms (Method 1):"))
print(f"{kg} kilogram is {kg_to_lb(kg):2f} pounds\n")
