orders = ["Pending", "Processing", "Delivered", "Failed"]

for status in orders:
    print("Order status:", status)
    if status == "Failed":
        print("Stopping process due to failure.")
        break
