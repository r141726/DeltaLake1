dbutils.widgets.text("load_date", "2026-01-01")

load_date = dbutils.widgets.get("load_date")

dbutils.fs.mkdirs(f'/Workspace/Users/temp86172@gmail.com/DeltaLake1/new_folder/{load_date}')