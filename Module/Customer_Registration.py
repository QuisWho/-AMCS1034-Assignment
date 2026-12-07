#ChatGPT teaching
customers = []
customer = {
    "Customer name":"",
    "contact": '',
    "CustomerID": ''
    }

def registration(customer_name,contact):

    customer_name = input("Enter your name")
    customer["Customer name"] = customer_name
    password = input("Enter contact")
    customer["contact"] = contact
    customer_id = "C" + str(len(customers) + 1).zfill(3)

    # Save dictionary into list
    customers.append(customer)