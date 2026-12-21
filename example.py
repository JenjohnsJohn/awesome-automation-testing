def uncovered(low, high, tested):
    required = {edge + delta for edge in (low, high) for delta in (-1, 0, 1)}
    return sorted(required.difference(tested))


if __name__ == "__main__":
    assert uncovered(0,1,[0,1]) == [-1,2]
    assert uncovered(2,2,[1,2,3]) == []
    assert uncovered(0,5,[]) == [-1,0,1,4,5,6]
    print("All examples passed")
