import pathlib,ast
O=pathlib.Path.cwd();tree=ast.parse((O/'seal-source.py').read_text());f=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='dump');values=[x.value for x in ast.walk(f) if isinstance(x,ast.Constant) and isinstance(x.value,str)];assert values==['\n'];stdout=next(x.value for x in ast.walk(tree) if isinstance(x,ast.Constant) and isinstance(x.value,bytes) and x.value.startswith(b'SEALED PASS'));assert stdout[-1]==10
print('Fresh sealer syntax and literal serialization contract verified; newline codepoint10. No source imported or executed by this check.')
