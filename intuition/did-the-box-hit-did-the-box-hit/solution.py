def overlap(box, truth):
    # box, truth: [left, top, right, bottom]
    inter_left = max(box[0], truth[0])
    inter_top = max(box[1], truth[1])
    inter_right = min(box[2], truth[2])
    inter_bottom = min(box[3], truth[3])

    inter_w = max(0.0, inter_right - inter_left)
    inter_h = max(0.0, inter_bottom - inter_top)
    inter_area = inter_w * inter_h

    box_area = max(0.0, box[2] - box[0]) * max(0.0, box[3] - box[1])
    truth_area = max(0.0, truth[2] - truth[0]) * max(0.0, truth[3] - truth[1])
    union_area = box_area + truth_area - inter_area

    if union_area == 0.0:
        return 0.0
    return inter_area / union_area
