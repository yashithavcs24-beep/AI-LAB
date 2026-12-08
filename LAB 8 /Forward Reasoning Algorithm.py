 def unify(x, y, 
theta):  
  
    if theta is None:         
return None  
  
    if isinstance(x, str) and x.startswith("?"):         
if x in theta:  
            return unify(theta[x], y, theta)         
theta = theta.copy()         theta[x] = y  
        return theta  
  
    if isinstance(y, str) and y.startswith("?"):  
        return unify(y, x, theta)  
  
    if isinstance(x, tuple) and isinstance(y, tuple):  
  
        if len(x) != len(y):             
return None  
  
        for a, b in zip(x, y):  
            theta = unify(a, b, theta)  
  
            if theta is None:                 
return None  
  
        return theta  
  
    if x == y:         
return theta  
  
    return None  
  
  
def substitute(expression, theta):  
  
    if isinstance(expression, str):         
while expression in theta:  
            expression = theta[expression]         
return expression  
  
    return tuple(substitute(x, theta) for x in expression)  
  
  
41  
  
def find_substitutions(premises, facts):  
  
    def match(index, theta):  
  
        if index == len(premises):  
            yield theta             
return  
  
        premise = substitute(premises[index], theta)  
  
        for fact in facts:  
  
            result = unify(premise, fact, theta.copy())  
  
            if result is not None:  
                yield from match(index + 1, result)  
  
    yield from match(0, {})  
  
  
def FOL_FC_ASK(KB, query):  
  
    facts, rules = KB  
  
    while True:  
  
        new = []  
  
        for premises, conclusion in rules:  
  
            for theta in find_substitutions(premises, facts):  
  
                q = substitute(conclusion, theta)  
  
                if q not in facts and q not in new:  
  
                    print("New Fact:", q)  
  
                    result = unify(q, query, {})  
                     if result is not 
None:  
                        return True  
  
                    new.append(q)  
42  
  
  
        if len(new) == 0:             
return False         
facts.extend(new)  
  
  
# Initial Facts facts = [     
("American", "Robert"),  
    ("Missile", "T1"),  
    ("Owns", "A", "T1"),  
    ("Enemy", "A", "America")  
]  
  
# Rules rules 
= [  
  
    # Rule 1  
    (  
        [("Missile", "?x")],  
        ("Weapons", "?x")  
    ),  
  
    # Rule 2  
    (  
        [("Missile", "?x"), ("Owns", "?y", "?x")],  
        ("Sells", "Robert", "?x", "?y")  
    ),  
  
    # Rule 3  
    (  
        [("Enemy", "?x", "America")],  
        ("Hostile", "?x")  
    ),  
  
    # Rule 4  
    (  
        [  
            ("American", "?p"),  
            ("Weapons", "?q"),  
            ("Sells", "?p", "?q", "?r"),  
            ("Hostile", "?r")  
        ],  
        ("Criminal", "?p")  
    )  
]  
KB = (facts, rules)  
# Query  
query = ("Criminal", "Robert")  
print("Initial Facts:") for 
fact in facts:  
print(fact)  
print("\nForward Chaining Started")  
result = FOL_FC_ASK(KB, query)  
if result:  
print("\nQuery Proved!") else:  
print("\nQuery Not Proved!")  
