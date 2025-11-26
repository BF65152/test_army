from fastapi import FastAPI , UploadFile
import csv
import io
from logic_add_soldiers import upload , add_soldier , add_room
from Residential_houses.class_houses import House

app = FastAPI()



@app.post("/upload-csv")
def upload_csv(file: UploadFile):

    if file.content_type != "text/csv":
         return {"error": "File must be a CSV"}

    content = file.file.read().decode("utf-8")

    reader = csv.reader(io.StringIO(content))
    next(reader)
    rows = list(reader)
    upload_km = upload(rows)
    
    room = add_soldier(upload_km)
    house = add_room(room)

    return house

@app.get("/print_list_soldiers")
def print_list_soldiers():
    house = House()
    print(house.rooms)
