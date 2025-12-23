from rapidfuzz import fuzz

def fuzzy_cluster_names(unique_names, threshold=80):
    groups = {}
    for name in sorted(unique_names, key=len, reverse=True):
        found = False
        for key in groups:
            if fuzz.token_sort_ratio(name, key) > threshold:
                groups[key].append(name)
                found = True
                break
        if not found:
            groups[name] = [name]
    return groups

def choose_representatives(groups, name_counts):
    for rep in list(groups.keys()):
        variants = groups[rep]
        best = max(variants, key=lambda x: name_counts.get(x, 0))
        if best != rep:
            groups[best] = groups.pop(rep)
    return groups

def create_mapping(groups):
    mapping = {}
    for rep, variants in groups.items():
        for var in variants:
            mapping[var] = rep
    return mapping