import copy
# Initial shopping cart (nested: list[dict, dict, list])
cart = [
    {"sku": "A100", "qty": 1, "tags": ["hot"]},
    {"sku": "B200", "qty": 2, "tags": []},
    ["coupon10"]  # third element is a list — extra items like coupons
]

# 1) Create three copies
alias_cart = cart             # TODO: assignment (alias)
shallow_cart = copy.copy(cart)  # TODO: shallow copy (or cart.copy() / cart[:])
deep_cart = copy.deepcopy(cart)  # TODO: deep copy

print("1) id(cart)        =", id(cart))
print("   id(alias_cart)  =", id(alias_cart))
print("   id(shallow_cart)=", id(shallow_cart))
print("   id(deep_cart)   =", id(deep_cart))

# 2) Modify the top-level structure: append a new dictionary to cart
cart.append({"sku": "C300", "qty": 1, "tags": ["new"]})
print("\n2) After cart.append(...)")
print("   lens:", len(cart), len(alias_cart),
      len(shallow_cart), len(deep_cart))
# Expected: alias grows with cart; shallow & deep remain same length

# 3) Modify a nested mutable object: increase qty of first item
cart[0]["qty"] += 1
print("\n3) After cart[0]['qty'] += 1")
print("   qtys:",
      cart[0]["qty"],
      alias_cart[0]["qty"],
      shallow_cart[0]["qty"],
      deep_cart[0]["qty"])
# Note: Expected: alias & shallow are affected; deep is not

# 4) Modify an inner list: add 'promo' tag to first item
cart[0]["tags"].append("promo")
print("\n4) After cart[0]['tags'].append('promo')")
print("   tags:",
      cart[0]["tags"],
      alias_cart[0]["tags"],
      shallow_cart[0]["tags"],
      deep_cart[0]["tags"])
# Expected: alias & shallow share the same inner list; deep remains unchanged

# 5) Modify the third element (a sublist): add 'gift'
cart[2].append("gift")
print("\n5) After cart[2].append('gift')")
print("   cart[2]        =", cart[2])
print("   alias_cart[2]  =", alias_cart[2])
print("   shallow_cart[2]=", shallow_cart[2])
print("   deep_cart[2]   =", deep_cart[2])
# Expected: alias & shallow both change; deep stays the same

# 6) Replace the second item entirely (top-level rebind)
cart[1] = {"sku": "REPLACED", "qty": 999, "tags": ["xxx"]}
print("\n6) After cart[1] = {...}  (top-level REBIND)")
print("   cart[1]        =", cart[1])
print("   alias_cart[1]  =", alias_cart[1])
print("   shallow_cart[1]=", shallow_cart[1])
print("   deep_cart[1]   =", deep_cart[1])
# Expected: alias follows (same object); shallow & deep stay unchanged

# 7) Identity and equality checks
print("\n7) Identity & equality checks")
# ??? What's the result
print("   alias is cart?        ", alias_cart is cart)
# ??? What's the result
print("   shallow is cart?      ", shallow_cart is cart)
# ??? What's the result
print("   deep is cart?         ", deep_cart is cart)
print("   shallow[0] is cart[0]?", shallow_cart[0]
      is cart[0])  # Tr??? What's the resultue
print("   deep[0] is cart[0]?   ", deep_cart[0]
      is cart[0])    # ??? What's the result
print("   shallow == cart?      ", shallow_cart == cart)
print("   deep == cart?         ", deep_cart == cart)

# 8) Rebinding alias_cart to a new object
alias_cart = ["I am new"]
print("\n8) Rebind alias_cart to a NEW object")
print("   alias_cart     =", alias_cart)  # Note that
print("   cart (unchanged)", cart)
# Expected: rebinding only changes the variable reference, not the original object
