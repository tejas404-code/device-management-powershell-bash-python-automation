import csv
with open("report.csv","w") as f:
    writer=csv.writer(f)
    writer.writerow(["Device","Status"])
    writer.writerow(["Mac","Compliant"])
