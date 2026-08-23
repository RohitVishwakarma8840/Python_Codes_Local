names = ["roport.csv", "rp.pdf", "rohti.csv"]

for file in names:
    if not file.endswith('.csv'):
        print("this is not csv")
        break
else:
    print("All are csv")
