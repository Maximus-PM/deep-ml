def net_from_truth_table(n, true_rows):
    # Deduplicate and sort rows in ascending tuple order
    distinct_rows = sorted(set(tuple(row) for row in true_rows))
    
    # Check if the all-zero pattern is present
    if (0,) * n in distinct_rows:
        return None
        
    net = {}
    out_exc = {}
    
    for idx, row in enumerate(distinct_rows):
        r_name = f"r{idx}"
        exc = {}
        inh = []
        
        # Iterate in increasing index order (x0, x1, ...)
        for i, val in enumerate(row):
            src = f"x{i}"
            if val == 1:
                exc[src] = 1
            else:
                inh.append(src)
                
        net[r_name] = {
            "theta": len(exc),
            "exc": exc,
            "inh": inh
        }
        out_exc[r_name] = 1
        
    # Collector neuron "out"
    net["out"] = {
        "theta": 1,
        "exc": out_exc,
        "inh": []
    }
    
    return net
