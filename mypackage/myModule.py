def top_n(items, n):
    """Return the top n items in an array, in descending order.
    args:
        items (array): A list or array of comparable items.
        n (int): The number of top items to return.
    returns:
        list: A list of the top n items, sorted in descending order.
    example:
        >>> top_n([1, 3, 2, 5, 4], 3)
        [5, 4, 3]
    """
    for i in range(n):  # keep sorting until we have the top n items
        for j in range(len(items)-1-i):
            if items[j] > items[j+1]:  # if this item is greater than the next item
                items[j], items[j+1] = items[j+1], items[j]  # swap them
    # get the last two items
    top_n = items[-n:]

    # return in descending order
    return top_n[::-1]
