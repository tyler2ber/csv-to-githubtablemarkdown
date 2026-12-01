
githubtablemarkdown = []


with open("files/example.csv", "r") as file:

    file_content = file.read()

    filecontent_split = file_content.split("\n")
    filecontent_split = filecontent_split[0:-1]
    print(f"\n{filecontent_split}\n")

    header = "|"
    for item in filecontent_split[0].split(","):
        header += f" {item} |"
    githubtablemarkdown.append(f"{header}\n") # add header to githubtablemarkdown
    print(header)

    header_divider = "|"
    for item in filecontent_split[0].split(","):
        header_divider += f" --- |"
    githubtablemarkdown.append(f"{header_divider}\n") # add header_divider to githubtablemarkdown
    print(header_divider)

    rows = "|"
    for item in filecontent_split[1:]:
        for itementry in item.split(","):
            rows += f" {itementry} |"
        rows += "\n|"
    rows = rows[0:-1]
    githubtablemarkdown.append(rows) # add rows to githubtablemarkdown
    print(rows)


with open("files/githubtablemarkdown.txt", "w") as file:
    for item in githubtablemarkdown:
        file.write(item)