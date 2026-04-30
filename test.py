import os.path
import webbrowser

import pandas as pd

data = {
    "name" : ["spongebob", "patrick", "squidward"],
    "age" : [30, 35, 50]
}

df = pd.DataFrame(data, index=["employee 1", "employee 2", "employee 3"])
df ["job"] = ["cook", "N/A", "casheir"]

new_row = pd.DataFrame([{"name": "sandy", "age": 28, "job": "engineer"},
                        {"name": "eugen", "age": 60, "job": "manager"}],
                       index=["employee 4", "employee 5"])
df = pd.concat([df, new_row])

print(df)



df = pd.read_csv("villa2.csv", encoding="utf-8-sig")
html_file = "Villa Data.html"
df.head(101).to_html(html_file, escape=False)
webbrowser.open("file://" +os.path.realpath(html_file))


