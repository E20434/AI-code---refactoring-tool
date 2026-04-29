import ast
import astor

class RenameVisitor(ast.NodeTransformer):

    def visit_Name(self , node):

        if node.id == "x":
            node.id = "value"

        return node

def refactor_code(code):

    tree = ast.parse(code)

    transformer = RenameVisitor()

    new_tree = transformer.visit(tree)

    new_code = astor.to_source(new_tree)

    return new_code 