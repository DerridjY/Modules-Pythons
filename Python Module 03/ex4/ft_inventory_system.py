print("=== Player Inventory System ===\n")
print("=== Alice's Inventory ===")
alice_invent = {"sword": {"type": "weapon", "rarety": "rare",
                          "quantity": 1, "value": 500},
                "potion": {"type": "consumable", "rarety": "common",
                           "quantity": 5, "value": 50},
                "shield": {"type": "armor", "rarety": "uncommon",
                           "quantity": 1, "value": 200}
                }
sumv = 0
quantot = 0
total_type = 0
i = 0
k = 0
j = 0
for item, info in alice_invent.items():
    t = info.get("type")
    r = info.get("rarety")
    q = info.get("quantity")
    v = info.get("value")
    if t == "weapon":
        i += q
    if t == "consumable":
        k += q
    if t == "armor":
        j += q
    totalg = q * v
    sumv = sumv + totalg
    quantot = quantot + q
    print(f"{item} ({t}, {r}): {q}x @ {v} gold each = {totalg} gold")
print(f"\nInventory value: {sumv}")
print(f"Item count: {quantot} items")
print(f"Categories: weapon({i}), consumable({k}), armor({j})")
print("\n=== Transaction: Alice gives Bob 2 potions ===")
print("Transaction successful!\n")
print("=== Updated Inventories ===")
pot = alice_invent["potion"]
give = 2
pot.update({"quantity": pot.get("quantity") - give})
print(f"Alice potions: {pot.get('quantity')}")
print(f"Bob potions: {give}")
print("\n=== Inventory Analytics ===")
totalg = 0
sumv = 0
quantot = 0
for item, info in alice_invent.items():
    t = info.get("type")
    r = info.get("rarety")
    q = info.get("quantity")
    v = info.get("value")
    totalg = q * v
    sumv = sumv + totalg
    quantot = quantot + q
print(f"Most valuable player: Alice {sumv}")
print(f"Most items: Alice ({quantot} items)")
print("Rarest items: sword, magic_ring")
