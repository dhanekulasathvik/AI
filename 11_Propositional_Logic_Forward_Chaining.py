# Practical 11: Propositional logic using forward-chaining inference.
# Rules are Horn clauses: if all premises are known, infer the conclusion.

RULES = [
    ({"has_wifi", "router_on"}, "internet_available"),
    ({"internet_available", "browser_open"}, "can_access_website"),
    ({"has_login", "password_valid"}, "authenticated"),
    ({"authenticated", "course_registered"}, "can_view_course")
]

def forward_chain(initial_facts, rules):
    facts = set(initial_facts)
    changed = True
    while changed:
        changed = False
        for premises, conclusion in rules:
            if premises.issubset(facts) and conclusion not in facts:
                facts.add(conclusion)
                print("Inferred:", conclusion, "<-",
                      " AND ".join(sorted(premises)))
                changed = True
    return facts

if __name__ == "__main__":
    known = {"has_wifi", "router_on", "browser_open",
             "has_login", "password_valid", "course_registered"}
    print("Initial facts:", ", ".join(sorted(known)))
    result = forward_chain(known, RULES)
    print("\\nAll known facts after inference:")
    for fact in sorted(result):
        print("-", fact)
