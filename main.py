from graph import app

while True:
    query = input("\nCustomer: ")

    result = app.invoke({
        "query": query
    })

    print("\nAgent Response:")
    print(result["response"])