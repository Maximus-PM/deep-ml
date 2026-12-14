def simulate(net, inputs, steps, initial=()):
    """Firing record of every neuron of a McCulloch-Pitts net over `steps` time steps."""
    if steps == 0:
        return {neuron: [] for neuron in net}

    initial_set = set(initial)
    # Record firing history starting at t = 0
    history = {neuron: [1 if neuron in initial_set else 0] for neuron in net}

    # Helper to check whether any source (neuron or input) fired at time step t
    def fired_at(src, t):
        if src in history:
            return history[src][t]
        if src in inputs:
            seq = inputs[src]
            return seq[t] if t < len(seq) else 0
        return 0

    for t in range(1, steps):
        prev_t = t - 1
        next_states = {}

        for neuron, spec in net.items():
            # Veto immediately if any inhibitory source fired at t - 1
            if any(fired_at(src, prev_t) for src in spec["inh"]):
                next_states[neuron] = 0
            else:
                exc_sum = sum(
                    count * fired_at(src, prev_t)
                    for src, count in spec["exc"].items()
                )
                next_states[neuron] = 1 if exc_sum >= spec["theta"] else 0

        for neuron, state in next_states.items():
            history[neuron].append(state)

    return history
