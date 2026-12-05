import ast,operator
SAFE={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv}
def calculator(expr):
 def go(n):
  if isinstance(n,ast.Constant) and isinstance(n.value,(int,float)):return n.value
  if isinstance(n,ast.BinOp) and type(n.op) in SAFE:return SAFE[type(n.op)](go(n.left),go(n.right))
  raise ValueError("Unsupported calculation")
 return go(ast.parse(expr,mode="eval").body)
class Agent:
 def __init__(self,retriever):self.retriever=retriever
 def answer(self,question):
  evidence=self.retriever.search(question)
  overlap=max((len(set(question.lower().split())&set(c.text.lower().split())) for c in evidence),default=0)
  if not evidence or overlap==0:return {"answer":"I don't know","citations":[]}
  return {"answer":"Based on the knowledge base: "+" ".join(c.text for c in evidence[:2])[:700],"citations":[{"source":c.source,"page":c.page}for c in evidence]}
