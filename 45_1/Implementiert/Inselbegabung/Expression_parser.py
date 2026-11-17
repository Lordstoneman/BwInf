from dataclasses import dataclass

# base expressions:
# - father of <palm>        -> <palm>
# - mother of <palm>        -> <palm>
# - children of <palm>      -> <palms>
# - oldest of <palms>       -> <palm>
# - youngest of <palms>     -> <palm>
# - <palm> and <palm> ...   -> <palms>

@dataclass
class Expr:
    operation: str
    child: object

class Parser:
    def __init__(self, expr:str, operators:dict, aliases:list):
        # precompute the expression
        self.aliases = aliases
        expr = self.replace_aliases(expr)

        # parse it in Expr tree
        self.tokens = self.tokenize(expr)
        self.operators = operators
        self.pos = 0
    
    def replace_aliases(self, expr):
        for alias in self.aliases:
            expr = expr.replace(alias[0], alias[1])
        return expr

    # split the espression for easier parsing
    def tokenize(self, expr:str) -> list[str]:
        return expr.replace("(", " ( ")\
                .replace(")", " ) ")\
                .split()
    
    # -------------------------
    # Parse expressions
    # -------------------------
    # get the token at the current position
    def peek(self) -> str|None:
        if self.pos >= len(self.tokens):
            return None
        return self.tokens[self.pos]

    # get the token and then move one position further with the parsing
    def consume(self) -> str:
        token = self.peek()

        if token is None:
            raise ValueError("Unexpected end of expression!")

        self.pos += 1
        return token

    def parse(self):
        expr = self.parse_and()

        if self.peek() is not None:
            raise ValueError(f"Unexpected token: {self.peek()}")

        return expr

    def parse_and(self):
        left = self.parse_term()

        if self.peek() == "and":
            self.consume()
            right = self.parse_and()
            return Expr("and", [left, right])

        return left

    # Parse operations / parentheses / values
    def parse_term(self):
        token = self.peek()

        if token is None:
            raise ValueError("Expected expression")

        # Parentheses
        if token == "(":
            self.consume()
            expr = self.parse_and()
            if self.peek() != ")":
                raise ValueError(f"Expected ')', got {self.peek()!r}")

            self.consume()
            return expr

        # Operation
        operation = self.parse_operation()
        if operation is not None:
            return operation

        # Otherwise it's a value
        return Expr("palm", [self.consume()])

    # Find an operation
    def parse_operation(self):
        # Longest phrases first
        operators = sorted(
            self.operators,
            key=lambda x: len(x[0].split()),
            reverse=True,
        )

        remaining = self.tokens[self.pos:]

        for phrase, name in operators:
            words = phrase.split()

            if remaining[:len(words)] == words:
                self.pos += len(words)
                child = self.parse_term()
                return Expr(name, [child])

        return None

    
class EvalExpr:
    def evaluate_parsed(parsed_expr:Expr, expression_table:dict) -> None|str|list[str]:
        if parsed_expr.operation == "palm":
            return parsed_expr.child[0]
        
        if parsed_expr.operation not in expression_table.keys():
            raise ValueError(f"Unexpected keyword: {parsed_expr.operation}")
        
        # collect the results of the sub expressions
        lower_expr_result = []
        for expr in parsed_expr.child:
            lower_expr_result.append(EvalExpr.evaluate_parsed(expr, expression_table))

        table_entry = expression_table.get(parsed_expr.operation)
        # check for correct amount of args
        if len(table_entry.get("arg_types")) != len(lower_expr_result):
            raise ValueError(f"Invalid number of arguments for expression {parsed_expr.operation}: {len(table_entry.get('arg_types'))} needed - {len(lower_expr_result)} given")
        
        # check for correct types of arguments
        for wanted_type, arg in zip(table_entry.get("arg_types"), lower_expr_result):
            if not isinstance(arg, wanted_type):
                raise ValueError(f"Invalid argument types for expression {parsed_expr.operation}, Invalid Type: {type(arg)} - wanted {wanted_type}")

        # call the corresponding function with the previous results as arguments
        return table_entry.get("func")(*lower_expr_result)
    



# if __name__ == "__main__":
#     operators = [
#         ("father of", "father"),
#         ("mother of", "mother"),
#         ("children of", "children"),
#         ("siblings of", "siblings"),
#         ("half-siblings of", "half_siblings"),
#         ("oldest", "oldest"),
#         ("youngest", "youngest"),
#         ("male", "males"),
#         ("female", "females"),
#         ("and", "and")
#     ]
#     query = (
#         "youngest male children of father of oldest ({palm1} and {palm2} and {palm3})"
#     )

#     tree = Parser(query, operators).parse()

#     print(tree)
