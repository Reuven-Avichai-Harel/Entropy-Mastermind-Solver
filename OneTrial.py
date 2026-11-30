class OneTrial:
    """
    Contains all the information regarding a single experiment
    """
    def __init__(self, possibilities, numTrial, code, feedback):
        self.possibilities = possibilities
        self.numTrial = numTrial
        self.code = code
        self.feedback = feedback

    def __str__(self):
        return f"""
=====================
possibilities: {self.possibilities}
Trial # {self.numTrial}
code: {self.code}
score: {self.feedback}
=====================
"""
