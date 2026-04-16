# Detects uncertain or low-confidence outputs

def needs_review(confidence):
    return confidence < 0.7
