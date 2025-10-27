import json
from fastapi import FastAPI
from pydantic import BaseModel


app=FastAPI()

with open("/mnt/c/Users/hp/OneDrive/Desktop/shipping_data.json")as f:

    _data=json.load(f)
    # print(_data)
f.close()
class shipping_data(BaseModel):
    order_id: str
    customer_name: str
    region: str
    shipping_address: str
    weight_kg: float
    shipping_cost_usd: float
    status: str
    order_date: str
    delivery_date:str
    
@app.get("/get-data/{_id}")
def get_data(_id:str):
    for rec in _data:
        if rec["order_id"] == _id:
            return rec
        else:
            {"not found"}

@app.get("/get-data-region/{_region}")
def get_data(_region:str):
    _list=[]
    for rec in _data:
        if rec["region"] == _region:
             _list.append(rec["customer_name"])
    return _list

@app.put("/insert-data/")
def insert_data(_shipping:shipping_data):
    new_record=_shipping.dict()
    # _data.append(new_record)
    for rec in _data:
        if rec.get("order_id")== new_record["order_id"]:
            return {"message": f"Order ID {new_record['order_id']} already exists"}
        
    _data.append(new_record)
    with open("/mnt/c/Users/hp/OneDrive/Desktop/shipping_data.json", "w") as f:
        json.dump(_data,f, indent=1)
    return {"message": "Data inserted successfully", "record": new_record} 

@app.post("/post_data/")
def update_data(_order_id:str,updated_data:shipping_data):
    _upgraded_data=updated_data.dict()
    if _data:
        for rec in _data:
            if rec.get("order_id")== _order_id:
                rec["customer_name"] =_upgraded_data["customer_name"]
                rec["region"] = _upgraded_data["region"]
                rec["shipping_address"] = _upgraded_data["shipping_address"]
                rec["weight_kg"] = _upgraded_data["weight_kg"]
                rec["shipping_cost_usd"] = _upgraded_data["shipping_cost_usd"]
                rec["status"] = _upgraded_data["status"]
                rec["order_date"] = _upgraded_data["order_date"]
                rec["delivery_date"] = _upgraded_data["delivery_date"]
                with open("/mnt/c/Users/hp/OneDrive/Desktop/shipping_data.json", "w") as f:
                    json.dump(_data, f, indent=4)
                return {"message":"Shipping data updated sucessfully", "data":rec}
        else:
            return {"message":"No relevent Shipping data found to update"}
    else:
        return {"message":"Data doesn't exists"}

@app.delete("/delete-data/")
def delete_data(_order_id:str):
    for rec in _data:
        if rec["order_id"] == _order_id:
            _data.remove(rec)
            with open("/mnt/c/Users/hp/OneDrive/Desktop/shipping_data.json", "w") as f:
                    json.dump(_data, f, indent=4)
                    return {"message": "data successfully deleted"}
        return {"message": "data doesn't exists"}
    else:
        return {"message": "database doesn't exists"}










