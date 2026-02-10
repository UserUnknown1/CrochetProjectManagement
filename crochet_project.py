import csv


def SaveProject(inp=None):
    with open("CrochettoMake.csv", "a") as field:
        rows = ["Project", "Status"]
        fields = inp
        writer = csv.DictWriter(field, fieldnames=rows)
        writer.writerow(fields)


param1 = input("What project are you working on:")
param2 = input("Where are you on that project right now?")
project = {"Project": param1, "Status": param2}

SaveProject(project)
