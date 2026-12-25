def calculate_parameters(layers: list[dict]) -> int:
    """
    Calculate the total number of trainable parameters in a neural network.

    Args:
        layers: List of dictionaries, each describing a layer.

    Returns:
        Total number of trainable parameters (int).
    """
    # Your code here
    s=0
    for i in layers:
        if('bias' not in i.keys()):
            i['bias']=True
        if(i['type']=='dense'):
           s+=i['input_size']*i['output_size']+i['output_size']*i['bias']
        elif(i['type']=='conv2d'):
           s+=i['in_channels']*i['out_channels']*i['kernel_size']**2+i['bias']*i['out_channels']
    return s
    pass