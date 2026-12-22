# week03 - for loop demo with library books

books = {"Dune": 0, "War and Peace": 3, "Hamlet": 6}

for title, days_late in books.items():
    if days_late > 0:
        fee = days_late * 0.25
        print(f"{title}: ${fee:.2f} late fee")
    else:
        print(f"Title: {title} on time")
print("Done.")