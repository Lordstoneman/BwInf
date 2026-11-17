from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import uvicorn

from PalmFamily import PalmFamily
from Expression_parser import Parser, EvalExpr

# - eine Auskunftskomponente, die Fragen wie
#   „Wer ist das älteste Kind des jüngsten
#   Halbbruders der Großmutter väterlicherseits
#   einer bestimmten Dattelpalme?“ beantworten
#   kann

app = FastAPI()

class DatePalm(BaseModel):
    uuid:str
    sex:str
    male_parent:str|None = None
    female_parent:str|None = None
    is_pollinated:bool
    planted_timestamp:int

class InfoExpr(BaseModel):
    question:str

DATABASE_FILENAME = "family/plants.json"

# ----------------------
# Helper functions to manage database etc.
# ----------------------
def load_palms(filename:str):
    with open(filename, 'r') as f:
        data = json.loads(f.read())
            
    return data

def save_database_to_file(filename:str, data:dict=None):
    global palm_family
    if data is None:
        data = palm_family.palms
    with open(filename, "w") as f:
        f.write(json.dumps(data))

def add_new_palm(palm:DatePalm):
    global palm_family
    dump = palm.model_dump()
    palm_family.palms.append(dump)
    palm_family.palms_map[dump.get("uuid")] = dump
    save_database_to_file(DATABASE_FILENAME)

def update_palm_database(palm_uuid:str, database_index:int, data:dict):
    global palm_family
    for key, item in data.items():
        if palm_family.palms[database_index].get("uuid") == palm_uuid:
            palm_family[database_index][key] = item
        else:
            raise HTTPException(status_code=422, detail="Error during updating values, please retry")

    save_database_to_file(DATABASE_FILENAME)


# data = load_palms(DATABASE_FILENAME)
# print(data)
# save_database_to_file(DATABASE_FILENAME, data)
# exit()

palm_family = PalmFamily(DATABASE_FILENAME)

# ---------------------
# information sector
# ---------------------
aliases = [
    # grandparents
    ("the paternal grandmother of", "the mother of the father of"),
    ("the maternal grandmother of", "the mother of the mother of"),
    ("the paternal grandfather of", "the father of the father of"),
    ("the maternal grandfather of", "the father of the mother of"),
    # simpler filters of gender
    ("the sons of", "the males of the children of"),
    ("the daughters of", "the females of the children of"),
    ("the brothers of", "the males of the siblings of"),
    ("the sisters of", "the females of the siblings of"),
    ("the half-brothers of", "the males of the half-siblings of"),
    ("the half-sisters of", "the females of the half-siblings of"),
    # simpler filter of multiples
    ("the youngest sibling of", "the youngest of the siblings of"),
    ("the oldest sibling of", "the oldest of the siblings of"),
    ("the youngest half-sibling of", "the youngest of the half-siblings of"),
    ("the oldest half-sibling of", "the oldest of the half-siblings of"),
    ("the youngest child of", "the youngest of the children of"),
    ("the oldest child of", "the oldest of the children of"),
    # combination of multiples and gender
    ("the youngest male of", "the youngest of the males of"),
    ("the oldest male of", "the oldest of the males of"),
    ("the youngest female of", "the youngest of the females of"),
    ("the oldest female of", "the oldest of the females of"),
    ("the youngest son of", "the youngest of the males of the children of"),
    ("the oldest son of", "the oldest of the males of the children of"),
    ("the youngest daughter of", "the youngest of the females of the children of"),
    ("the oldest daughter of", "the oldest of the females of the children of"),
    ("the youngest brother of", "the youngest of the males of the children of"),
    ("the oldest brother of", "the oldest of the males of the children of"),
    ("the youngest sister of", "the youngest of the females of the children of"),
    ("the oldest sister of", "the oldest of the females of the children of"),
    ("the youngest half-brother of", "the youngest of the males of the children of"),
    ("the oldest half-brother of", "the oldest of the males of the children of"),
    ("the youngest half-brother of", "the youngest of the females of the children of"),
    ("the oldest half-brother of", "the oldest of the females of the children of")
]
operators = [
    ("the father of", "father"),
    ("the mother of", "mother"),
    ("the children of", "children"),
    ("the siblings of", "siblings"),
    ("the half-siblings of", "half_siblings"),
    ("the oldest of", "oldest"),
    ("the youngest of", "youngest"),
    ("males", "males"),
    ("females", "females"),
    ("and", "and")
]
base_expressions = {
        "father" : {"func":palm_family.father, "arg_types":[(str,type(None))]},
        "mother" : {"func":palm_family.mother, "arg_types":[(str,type(None))]},
        "children" : {"func":palm_family.children, "arg_types":[(str,type(None))]},
        "siblings" : {"func":palm_family.siblings, "arg_types":[(str,type(None))]},
        "half_siblings" : {"func":palm_family.half_siblings, "arg_types":[(str,type(None))]},
        "oldest" : {"func":palm_family.oldest, "arg_types":[list]},
        "youngest" : {"func":palm_family.youngest, "arg_types":[list]},
        "males" : {"func":palm_family.males, "arg_types":[list]},
        "females" : {"func":palm_family.females, "arg_types":[list]},
        "and" : {"func":palm_family.merge, "arg_types":[(list,str,type(None)),(list,str,type(None))]}
    }
def get_info_from_expr(expression:str):
    global aliases, operators, base_expressions
    parsed = Parser(expression, operators, aliases=aliases).parse()
    evaluated = EvalExpr.evaluate_parsed(parsed, base_expressions)
    return evaluated


# ----------------------
# Endpoints
# ----------------------
@app.post("/info")
async def grab_palm_info(data:InfoExpr):
    answer = get_info_from_expr(data.question)
    if answer is None or answer == []:
        return {"message": "No such palm(s) found!"}

    return {"message":"Palm(s) found", "answer":answer}

@app.post("/add")
async def add_palm(palm : DatePalm):
    for existing_palm in palm_family.palms:
        if existing_palm.get("uuid") == palm.uuid:
            raise HTTPException(status_code=409, detail="palm has already been added ( equal uuid )")
    add_new_palm(palm)
    return {"message":"New palm received", "data":palm.model_dump()}

@app.patch("/update/{palm_uuid}")
async def update_palm(palm_uuid: str, data: dict):
    database_index = -1
    for idx, existing_palm in enumerate(palm_family.palms):
        if existing_palm.get("uuid") == palm_uuid:
            database_index = idx
    
    if database_index == -1:
        raise HTTPException(status_code=409, detail="the given palm does not exist")
    
    update_palm_database(palm_uuid, database_index, data)

    return {"message":"Palm successfully updated", "user":data}

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)