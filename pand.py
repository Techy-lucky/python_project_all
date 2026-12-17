import pandas as pd
df = pd.read_csv("sales.csv")
print(df)
print('-'*40)
df["price_category"]= df["unit_price"].apply(
    lambda x:"premium" if x>100
    else "medium" if x>=30
    else "budget"
)
print(df[["product","unit_price","price_category"]])
print('-'*40)
df["discount"] = df["unit_price"]*0.10
df["Disc_Price"] = df["unit_price"]-df["discount"]
print(df[[
    "product",
    "unit_price",
    "discount",
    "Disc_Price"
]])
print('-'*40)
Disc_rates = {
    "Electronics":0.10,
    "Furniture":0.15,
    "Office Supplies":0.15,
    "Stationary":0.08
}
df["Discount_Rate"] = df["category"].map(Disc_rates)
df["final_price"] = (df["unit_price"]*(1-df["Discount_Rate"]))

print(df[[
    "product","category","unit_price","Discount_Rate","final_price"
]])
print('-'*40)
category_qty = df.groupby("category")["quantity"].sum()
print(category_qty)
print('-'*40)
category_report = df.groupby("category").agg(
    total_ord = ("order_id","count"),
    total_qty = ("quantity","sum"),
    total_rev = ("total_revenue","sum"),
    avg_order_revenue = ("total_revenue","mean"),
    avg_unit_price = ("unit_price","mean")
)
print(category_report.round(2))
print('-'*40)
print("Total revenue :",df["total_revenue"].sum())
print("Total Quantity sold :",df["quantity"].sum())
print("Average revenue per order :",df["total_revenue"].mean())
print("Highest order revenue :",df["total_revenue"].max())
print("Lowest order revenue :",df["total_revenue"].min())
print("Total orders :",df["order_id"].count())
print('-'*40)


group1 = pd.DataFrame({
    "Name":["lakshit","ram"],
    "marks":[87,96]
})
group2 = pd.DataFrame({
    "Name":["rohit","rohan"],
    "marks":[45,76]
})

combined = pd.concat([group1,group2],ignore_index=True)
print(combined)
print("-"*40)

student = pd.DataFrame({
    "Rno":[101,102,103],
    "Name":["lakshit","ram","rohan"]
})
marks = pd.DataFrame({
    "Rno":[101,102,103],
    "Python":[54,67,35],
    "DSA":[56,87,65],
    "ADBMS":[56,76,75],
    "NT":[54,86,45],
})

result = pd.merge(
    student,
    marks,
    on = "Rno"
)

print(result)
print("-"*40)

r1 = pd.merge(student,marks,on="Rno",how="inner")
print(r1)
print("-"*40)

r2 = pd.merge(student,marks,on="Rno",how="right")
print(r2)
print("-"*40)

r2 = pd.merge(student,marks,on="Rno",how="left")
print(r2)
print("-"*40)

sensor_data = pd.DataFrame({
    "date":["2026-12-01 09:00",
            "2026-12-01 10:00",
            "2026-12-01 11:00",
            "2026-12-02 09:00",
            "2026-12-02 10:00"
            ],
    "Temperature":[23,30,34,26,45],
    "Humidity":[56,34,87,67,83]
})

sensor_data["date"] = pd.to_datetime(sensor_data["date"])
print(sensor_data)
print("-"*40)

sensor_data["days"] = sensor_data["date"].dt.day
sensor_data["hours"] = sensor_data["date"].dt.hour
sensor_data["month"] = sensor_data["date"].dt.month
sensor_data["year"] = sensor_data["date"].dt.year

print(sensor_data)
print('-'*40)

sensor_data["dateonly"] = sensor_data["date"].dt.date
daily_average = sensor_data.groupby("dateonly")["Temperature"].mean()
print(daily_average)
print('-'*40)

# using line graph 

plt.plot(
    subjects,
    sub_avg,
    color = "green",
    marker = "o",
    linestyle = "-",
    linewidth = 2,
    markersize = 8
)
plt.title("subjects wise average")
plt.xlabel("subjects")
plt.ylabel("average marks")
plt.ylim(0,100)
plt.grid(True)
plt.show()

# bar

plt.bar(
    student,
    std_avg,
    color = ["red","blue","green","orange","purple"]
)
plt.title("students wise average")
plt.xlabel("students")
plt.ylabel("average marks")
plt.ylim(0,100)
plt.grid(axis ="y")
plt.show()


# multiple line plot

plt.plot(subjects,marks[0],marker="o",label="lakshit")
plt.plot(subjects,marks[1],marker="^",label="ram")
plt.plot(subjects,marks[2],marker="s",label="loobhit")
plt.plot(subjects,marks[3],marker="<",label="rohan")
plt.plot(subjects,marks[4],marker=">",label="ramesh")

plt.title("subjects wise student performance")
plt.xlabel("subjects")
plt.ylabel("marks")

plt.legend()
plt.grid(True)
plt.ylim(0,100)
plt.show()