class FoodItem:
    def __init__(self, code, name, category, price, availability):
        self.code = code
        self.name=name
        self.category=category
        self.price=price
        self.availability=availability
    
menu=[]
with open("menu.txt","r") as f:
    m=f.readlines()
    for line in m:
        line=line.strip()
        data=line.split("|")
        data[3]=int(data[3])
        fi=FoodItem(data[0],data[1],data[2],data[3],data[4])
        menu.append(fi)
def display():
        c=[]
        for item in menu:
            c.append(item.category)
        c=set(c)
        print("======== College Canteen ==========")
        for g in c:
            print(g)
            for item in menu:
                a="Unavailable"
                if item.category==g:
                    if item.availability=="Y":
                        a="Available"
                    print(f"{item.code} - {item.name} - {item.price} - {a}")
display()
order=[]
o="Y"
while o!="N":
    code=input("Enter food code: ")
    item={}
    f=False
    for food in menu:
        if food.code==code :
            f=True
            a=food.availability
            n=food.name
            p=food.price
            break
    if f and a=="Y":
        print(n)
        print(f"Price: Rs.{p}")
        quantity=int(input("Enter quantity: "))
        if quantity<=0:
            print("Please enter a valid quantity!")
        else:
            print(f"Total: Rs.{quantity*p}")
            item["food"]=food
            item["quantity"]=quantity
            order.append(item)
    elif f and a=="N":
        print("Sorry! This item is currently unavailable.")
    else:
        print("Invalid food code!")
    o=input("Do you want to add another item? (Y/N): ")
print("Your order:")
for item in order:
    print(f'{item["food"].name} - {item["quantity"]}')
