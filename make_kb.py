# make_kb.py: creates one file per knowledge base entry inside /kb
import os

entries = [
    # ---- the 5 entries given in the assignment ----
    ("kb-001", "storage",
        "Keep Daily Brew cold brew refrigerated at 2-6°C. Once opened, finish within 7 days. "
        "Store coffee beans in an airtight container away from sunlight; use within 4 weeks of opening."),
    ("kb-002", "brewing",
        "For cold brew at home, mix 1 part coarse-ground coffee with 8 parts cold water, "
        "steep in the fridge for 12-16 hours, then strain."),
    ("kb-003", "health-safety",
     "Daily Brew products are food, not medicine. For pregnancy, heart conditions, or "
     "medication questions, advise the customer to consult their doctor. Never give medical advice."),
    ("kb-004", "orders",
     "Orders ship in 1-2 business days. Delivery takes 3-7 business days depending on pin code. "
     "For order status, ask for the order number and hand over to the support team."),
    ("kb-005", "caffeine",
     "One 200 ml bottle of Daily Brew cold brew has about 150 mg caffeine. "
     "One cup of our instant coffee has about 60 mg."),

    # ---- my own entries ----
    ("kb-006", "products",
     "Daily Brew Classic Cold Brew comes in a 200 ml x 6 pack. Price is Rs 540 (MRP Rs 600). "
     "We also sell a Hazelnut Cold Brew in the same pack size."),
    ("kb-007", "products",
     "Daily Brew coffee beans come in a 250 g pack for Rs 399. They are medium roast and "
     "available as whole beans or ground."),
    ("kb-008", "products",
     "Daily Brew Instant Coffee is Rs 249 per jar. One jar makes about 50 cups."),
    ("kb-009", "brewing",
     "To make instant coffee, mix 1 teaspoon with 150 ml hot water or hot milk. "
     "For iced coffee, dissolve it in a little hot water first, then add cold water or milk and ice."),
    ("kb-010", "brewing",
     "To brew our beans in a French press, use 1 part coarse-ground coffee to 15 parts hot water "
     "(about 93°C) and steep for 4 minutes before pressing."),
    ("kb-011", "storage",
     "Unopened cold brew bottles stay fresh for 90 days from the manufacturing date "
     "if kept refrigerated. The date is printed on the bottle."),
    ("kb-012", "caffeine",
     "A cup (about 200 ml) brewed from Daily Brew beans has roughly 100 mg caffeine. "
     "Actual caffeine depends on how strong you brew it."),
    ("kb-013", "offers",
     "Use code BREW15 for flat 15% off on your first order. "
     "Delivery is free on orders above Rs 499."),
    ("kb-014", "orders",
     "Orders can be cancelled before they are shipped by contacting the support team. "
     "Once an order is shipped it cannot be cancelled."),
    ("kb-015", "orders",
     "Cold brew is perishable, so opened products cannot be returned. If an item arrives damaged "
     "or is wrong, tell support within 48 hours of delivery with a photo. Refunds take 5-7 business days."),
    ("kb-016", "orders",
     "We accept UPI, debit and credit cards, net banking and cash on delivery."),
    ("kb-017", "support",
     "The support team is available Monday to Saturday, 9 AM to 7 PM IST. "
     "Email: support@dailybrew.example"),
    ("kb-018", "orders",
     "We deliver across India. A few remote pin codes may not be serviceable; "
     "you can check your pin code at checkout."),
]

os.makedirs("kb", exist_ok=True)

for entry_id, topic, text in entries:
    content = f"id: {entry_id}\ntopic: {topic}\ntext: {text}\n"
    with open(f"kb/{entry_id}.txt", "w", encoding="utf-8") as f:
        f.write(content)

print("Created", len(entries), "knowledge base files in /kb")