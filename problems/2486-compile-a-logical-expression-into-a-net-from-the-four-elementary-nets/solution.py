def realize(expr):
    net = {}
    counter = 0

    def new_neuron(theta, exc_list, inh_list=None):
        nonlocal counter
        counter += 1
        name = f"n{counter}"
        
        # Aggregate excitatory counts in case both operands point to the same source
        exc = {}
        for src in exc_list:
            exc[src] = exc.get(src, 0) + 1
            
        net[name] = {
            "theta": theta,
            "exc": exc,
            "inh": list(inh_list) if inh_list else []
        }
        return name

    def add_relay(src):
        return new_neuron(theta=1, exc_list=[src])

    def build(node):
        op = node[0]

        if op == "in":
            # Bare input needs no neuron; lag is 0
            return node[1], 0

        if op == "delay":
            src, lag = build(node[1])
            # Relay provides the 1-step delay requested, so lag stays the same
            return add_relay(src), lag

        # Binary operations: "or", "and", "andnot"
        out_a, lag_a = build(node[1])
        out_b, lag_b = build(node[2])

        # Equalize lags by padding the faster branch with relay neurons
        while lag_a < lag_b:
            out_a = add_relay(out_a)
            lag_a += 1
        while lag_b < lag_a:
            out_b = add_relay(out_b)
            lag_b += 1

        common_lag = lag_a

        if op == "or":
            out = new_neuron(theta=1, exc_list=[out_a, out_b])
        elif op == "and":
            out = new_neuron(theta=2, exc_list=[out_a, out_b])
        elif op == "andnot":
            out = new_neuron(theta=1, exc_list=[out_a], inh_list=[out_b])
        else:
            raise ValueError(f"Unknown operator: {op}")

        return out, common_lag + 1

    out, lag = build(expr)
    return net, out, lag
