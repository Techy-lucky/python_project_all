df["price_category"]=df["unit_price"].apply(
    lambda x:"premium" if x>100
    else "medium" if x>=30
    else "budget"
)
print(df[["product","unit_price","price_category"]])