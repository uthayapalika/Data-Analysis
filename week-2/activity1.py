import pandas as pd
shop_order_set = pd.DataFrame({    
	"order": ["001","002","003","004","005","006","007","008"],    
	"method": ["Standard", "Express", "Standard", "Express", "Standard", "Express", "Standard", "Express"],
    "items": [1, 2, 3, 4, 2, 1,4,3],
    "value": [12, 23, 31, 38, None, 15,42,29],
    "delivery_days": [4, 1, 3, 2, 5, 2, 4, 1],
    "rating": ["Fair","Excellent","Good","Good","Poor","Good","Fair","Excellent"],
    "late": ["Yes","No","No","No","Yes","No","Yes","No"],
})


print("Shop Order Data:")
print(shop_order_set)

#AVERAGE VALUE OF ORDERS
average_order_value = shop_order_set["value"].mean()
print(f"Average Order Value: {average_order_value}")

#MISSING VALUES
missing_values = shop_order_set["value"].isnull().sum()
print(f"Missing Values: {missing_values}")

missingvalue = shop_order_set["value"].sum()/7

print(f"Missing value: {missingvalue}")

