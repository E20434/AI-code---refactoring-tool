import ast

def parse_code(code : str):
    try:    
        tree = ast.parse(code)
        return tree

    except Exception as e:
        raise ValueError (f"invalid python code : {str(e)}")