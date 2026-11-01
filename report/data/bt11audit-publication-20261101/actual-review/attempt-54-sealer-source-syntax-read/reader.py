import pathlib,ast,json
O=pathlib.Path.cwd();p=O/'seal-source.py';s=p.read_text();tree=ast.parse(s)
for node in ast.walk(tree):
 if isinstance(node,ast.FunctionDef) and node.name=='dump':
  constants=[x.value for x in ast.walk(node) if isinstance(x,ast.Constant) and isinstance(x.value,str)];print('dump string constants',repr(constants))
print('stdout constant',[repr(x.value) for x in ast.walk(tree) if isinstance(x,ast.Constant) and isinstance(x.value,bytes)])
print('sealer parses; no retained program execution/import performed.')
