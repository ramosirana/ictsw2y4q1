from pyscript import display, Element

storename = "Mikainan!"
owner = "Miggy!"
yearfounded = 6767
hourz = "9:00 AM - 10:00 PM"

menu = [
    {"product": "Tapsilog", "price": 120},
    {"product": "Spamsilog", "price": 120},
    {"product": "Tocilog", "price": 120},
    {"product": "Hotsilog", "price": 130},
    {"product": "Bacsilog", "price": 130},
]

tax_rate = 0.05


display(storename, target="storeName")
display(f"Owner: {owner}", target="owNer")
display(f"Est: {yearfounded}", target="yearfouNded")
display(f"Hours: {hourz}", target="busiNesshours")


rows = ""
for item in menu:
    taxed_price = round(item['price'] * (1 + tax_rate), 2)
    rows += f"<tr><td>{item['product']}</td><td>₱{item['price']}</td><td>₱{taxed_price}</td></tr>"


Element("menuTable").element.innerHTML = rows


display(f"Current Tax Rate: {int(tax_rate*100)}%", target="taxInfo")