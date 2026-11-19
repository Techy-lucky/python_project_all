def analyse(orders):
    revenue = {}
    product_counts = {}
    customer_status = {}

    for order in orders:
        cust = order['customer']
        status = order['status']

        if cust not in customer_status:
            customer_status[cust] = set()
        customer_status[cust].add(status)

        if status != 'CANCELLED':
            if cust not in revenue:
                revenue[cust] = 0.0
            
            for item in order['items']:
                name, qty, price = item
                revenue[cust] += qty * price

                if name not in product_counts:
                    product_counts[name] = 0
                product_counts[name] += qty

    sorted_prods = sorted(product_counts.items(), key=lambda x: (-x[1], x[0]))
    top_products = sorted_prods[:2]

    fully_delivered = [
        cust for cust, statuses in customer_status.items() 
        if len(statuses) == 1 and 'DELIVERED' in statuses
    ]
    fully_delivered.sort()

    return {
        'revenue': revenue,
        'top_products': top_products,
        'fully_delivered': fully_delivered
    }

orders = [
    {'id': 101, 'customer': 'Asha', 'status': 'DELIVERED', 'items': [('keyboard', 2, 1499.0), ('mouse', 1, 599.0)]},
    {'id': 102, 'customer': 'Ravi', 'status': 'CANCELLED', 'items': [('monitor', 1, 10999.0)]},
    {'id': 103, 'customer': 'Asha', 'status': 'DELIVERED', 'items': [('cable', 5, 199.0)]},
    {'id': 104, 'customer': 'Meera', 'status': 'SHIPPED', 'items': [('keyboard', 1, 1499.0), ('monitor', 1, 10999.0)]},
    {'id': 105, 'customer': 'Ravi', 'status': 'DELIVERED', 'items': [('mouse', 3, 599.0)]}
]

result = analyse(orders)
# print("{")
print(f"  revenue: {result['revenue']},")
print(f"  top_products: {result['top_products']},")
print(f"  fully_delivered: {result['fully_delivered']}")
# print("}")