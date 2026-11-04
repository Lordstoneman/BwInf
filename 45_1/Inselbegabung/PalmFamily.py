from Expression_parser import Parser, EvalExpr
import json

class PalmFamily:
    def __init__(self, family_filename:str):
        self.palms : list = None
        self.palms_map : dict = dict()
        self.load_family(family_filename)

    def load_family(self, family_filename:str):
        with open(family_filename, 'r') as f:
            self.palms = json.loads(f.read())

        for palm in self.palms:
            self.palms_map[palm.get("uuid")] = palm

    # -------------------------
    # Information/Merge Functions
    # - grab information for a specific palm
    # - merge 2 palms into an object of multiple palms
    #   or merge 2 sets of palm trees
    # -------------------------

    def info(self, palm_uuid:str):
        return self.palms_map.get(palm_uuid)
    
    def merge(self, palm_uuid1:None|str|list[str], palm_uuid2:None|str|list[str]) -> list[str]:
        merged_list = []

        if isinstance(palm_uuid1, list):
            merged_list.extend(palm_uuid1)
        elif isinstance(palm_uuid1, str):
            merged_list.append(palm_uuid1)

        if isinstance(palm_uuid2, list):
            merged_list.extend(palm_uuid2)
        elif isinstance(palm_uuid2, str):
            merged_list.append(palm_uuid2)

        return list(set(merged_list))
            
    # -------------------------
    # Relationship Functions
    # - return one or multiple palm(s) which are in 
    #   some way related to the given one
    # -------------------------

    def father(self, palm_uuid:str|None) -> str|None:
        if palm_uuid is None: return None
        return self.info(palm_uuid).get("male_parent")

    def mother(self, palm_uuid:str|None) -> str|None:
        if palm_uuid is None: return None
        return self.info(palm_uuid).get("female_parent")
    
    def children(self, palm_uuid:str|None)-> list[str]:
        if palm_uuid is None: return []
        return [palm.get("uuid") for palm in self.palms if palm.get("male_parent") == palm_uuid or palm.get("female_parent") == palm_uuid]
    
    def siblings(self, palm_uuid:str|None) -> list[str]:
        if palm_uuid is None: return []
        # could be build from mother.children intersecting father.children
        # but to prevent unneccessary looping through the database that is not done

        palm = self.info(palm_uuid)
        father = palm.get("male_parent")
        mother = palm.get("female_parent")
        # if either mother or father are'nt set, siblings cant be detected!
        if father is None or mother is None:
            return []
                
        return [palm.get("uuid") for palm in self.palms 
                if palm.get("male_parent") == father and palm.get("female_parent") == mother and palm.get("uuid") != palm_uuid]
    
    def half_siblings(self, palm_uuid:str|None) -> list[str]:
        if palm_uuid is None: return []
        # could be build from mother.children union father.children except palm.siblings
        # but to prevent unneccessary looping through the database that is not done

        palm = self.info(palm_uuid)
        father = palm.get("male_parent")
        mother = palm.get("female_parent")
        # if mother and father aren't set, no half-siblings are detectable
        # if only one is set, this side will be taken
        if father is None and mother is None:
            return []
        
        if father is None:
            return [palm.get("uuid") for palm in self.palms 
                    if palm.get("female_parent") == mother and palm.get("uuid") != palm_uuid]
        if mother is None:
            return [palm.get("uuid") for palm in self.palms 
                    if palm.get("male_parent") == father and palm.get("uuid") != palm_uuid]
        
        return [
            palm.get("uuid")
            for palm in self.palms
            if (
                father is not None
                and palm.get("male_parent") == father
            ) != (
                mother is not None
                and palm.get("female_parent") == mother
            ) and palm.get("uuid") != palm_uuid
        ]
            
    # -------------------------
    # Filter Functions
    # - search / filter for specific attributes
    #   in a list of multiple palms
    # -------------------------
    
    def oldest(self, palm_uuids:list[str]) -> str|None:
        if len(palm_uuids) == 0:
            return None
        
        # oldest plant means lowest timestamp
        oldest = min(palm_uuids, key=lambda x: self.info(x).get("planted_timestamp"))
        return oldest
    
    def youngest(self, palm_uuids:list[str]) -> str|None:
        if len(palm_uuids) == 0:
            return None
        
        # youngest plant means highest timestamp
        youngest = max(palm_uuids, key=lambda x: self.info(x).get("planted_timestamp"))
        return youngest
    
    def males(self, palm_uuids:list[str]) -> list[str]:
        return [palm for palm in palm_uuids if self.info(palm).get("sex") == "m"]
    def females(self, palm_uuids:list[str]) -> list[str]:
        return [palm for palm in palm_uuids if self.info(palm).get("sex") == "f"]


            
if __name__ == "__main__":
    fam = PalmFamily("family/plants.json")
    # palm = "8750c6f9-93af-4963-8a2f-2cec7796bc0f"
    # father = fam.father(palm)
    # children = fam.children(palm)
    # oldest_child = fam.oldest(children)
    # siblings = fam.siblings(palm)
    # half_siblings = fam.half_siblings(palm)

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
        ("the youngest brother of", "the youngest of the males of the siblings of"),
        ("the oldest brother of", "the oldest of the males of the siblings of"),
        ("the youngest sister of", "the youngest of the females of the siblings of"),
        ("the oldest sister of", "the oldest of the females of the siblings of"),
        ("the youngest half-brother of", "the youngest of the males of the half-siblings of"),
        ("the oldest half-brother of", "the oldest of the males of the half-siblings of"),
        ("the youngest half-sister of", "the youngest of the females of the half-siblings of"),
        ("the oldest half-sister of", "the oldest of the females of the half-siblings of")
    ]
    operators = [
        ("the father of", "father"),
        ("the mother of", "mother"),
        ("the children of", "children"),
        ("the siblings of", "siblings"),
        ("the half-siblings of", "half_siblings"),
        ("the oldest of", "oldest"),
        ("the youngest of", "youngest"),
        ("the males of", "males"),
        ("the females of", "females"),
        ("and", "and")
    ]
    base_expressions = {
        "father" : {"func":fam.father, "arg_types":[(str,type(None))]},
        "mother" : {"func":fam.mother, "arg_types":[(str,type(None))]},
        "children" : {"func":fam.children, "arg_types":[(str,type(None))]},
        "siblings" : {"func":fam.siblings, "arg_types":[(str,type(None))]},
        "half_siblings" : {"func":fam.half_siblings, "arg_types":[(str,type(None))]},
        "oldest" : {"func":fam.oldest, "arg_types":[list]},
        "youngest" : {"func":fam.youngest, "arg_types":[list]},
        "males" : {"func":fam.males, "arg_types":[list]},
        "females" : {"func":fam.females, "arg_types":[list]},
        "and" : {"func":fam.merge, "arg_types":[(list,str,type(None)),(list,str,type(None))]}
    }
    
    palm1 = "91c2ba8f-6737-4039-9144-69970ab9541d"
    expression = f"the youngest brother of the oldest of (the children of the paternal grandmother of {palm1} and the father of {palm1})"
    #expression = input(">>> ")

    parsed = Parser(
        expression,
        operators,
        aliases=aliases
    ).parse()
    
    #print(parsed)
    evaluated = EvalExpr.evaluate_parsed(parsed, base_expressions)

    print()
    print(expression)
    print("is:", evaluated)
    print()
