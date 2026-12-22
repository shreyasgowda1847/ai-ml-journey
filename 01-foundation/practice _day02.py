import csv
workers=[["name","age","job","seed","fertile","diesel","date","amount"],["raju",21,"land worker","rani","DAP","2l","12-12-12",321],
         ["ramu",23,"land worker","kumbal","urea","23l","12-12-12",321],
         ["bhema",30,"land worker","rani","photash","30l","12-12-12",321],
         ["anju",32,"land worker","rani","supala","32l","12-12-12",321],
         ["msera",21,"land worker","rani","20-20","21l","12-12-12",321],
         ]
file_path="C:/Users/SMS/ai-ml-journey/01-foundation/workers.csv"
try:
    with open(file_path,"w")as file:
        writer=csv.writer(file)
        writer.writerows(workers)
        print("csv file created successfully")
except FileNotFoundError:
    print("csv file not found ")
except FileExistsError:
    print("csv file already exists ")
with open(file_path,"r") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        print(row)

