import numpy as np
def translate_object(points, tx, ty):
    translated_points=[[x+tx,y+ty] for x,y in points]
    return translated_points
