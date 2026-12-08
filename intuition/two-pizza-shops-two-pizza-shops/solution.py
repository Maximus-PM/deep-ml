def move_shops(homes, shops):
    clusters = [[] for _ in shops]

    # 1. Assign each home to its nearest shop
    for hx, hy in homes:
        nearest_idx = min(
            range(len(shops)),
            key=lambda i: (hx - shops[i][0]) ** 2 + (hy - shops[i][1]) ** 2,
        )
        clusters[nearest_idx].append((hx, hy))

    # 2. Move each shop to the mean of its customers (or keep it put if empty)
    new_shops = []
    for shop, customers in zip(shops, clusters):
        if not customers:
            new_shops.append(list(shop))
        else:
            avg_x = sum(x for x, _ in customers) / len(customers)
            avg_y = sum(y for _, y in customers) / len(customers)
            new_shops.append([avg_x, avg_y])

    return new_shops
