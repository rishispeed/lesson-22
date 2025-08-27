my_dict={"rainy":2,
         "sunny":2,
         "cold":2,
         "moderate":2,
         }
print(f"this is your original dict{my_dict}")
k=2
result=0
for key in my_dict:
    if my_dict[key]==k:
        result=result+1
print(f"This is frequency for k {result}")