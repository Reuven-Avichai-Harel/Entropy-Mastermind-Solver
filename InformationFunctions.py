import math


def entropy(q):
    """
    Entropy is a term in information theory that calculates the minimum number of bits required to store information, based on the probability of its occurrence; further information can be found in the "README" file.
    :param q: A framework involving the likelihood of the occurrence of certain events
    :return:Entropy calculation: the minimum information required to store information regarding such probabilities.
    """
    entropy = 0
    for i in range(len(q)):
        if q[i] != 0:
            entropy += - q[i] * math.log2(q[i])
    return entropy


# Normalizes the frequency of a specific diacritic for a password
def probability_from_arr(arr):
    probability = []
    Sum = 0
    for i in range(len(arr)):
        Sum += arr[i]

    if Sum == 0:
        return None

    for i in range(len(arr)):
        probability.append(arr[i] / Sum)

    return probability
