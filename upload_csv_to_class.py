from fastapi import FastAPI , UploadFile
import csv
import io
from Soldiers.class_soldiers import Soldier
app = FastAPI()
lisr_soldiers = []

@app.post("/upload-csv")
def upload_csv(file: UploadFile):

    if file.content_type != "text/csv":
         return {"error": "File must be a CSV"}

    content = file.file.read().decode("utf-8")

    reader = csv.reader(io.StringIO(content))
    next(reader)
    rows = list(reader)


    for r in rows:
        a = Soldier(r[0],r[1],r[2],r[3],r[4],r[5])
        lisr_soldiers.append(a)

    return lisr_soldiers