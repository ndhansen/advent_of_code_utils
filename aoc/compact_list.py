import bisect


class CompactList:
    def __init__(self) -> None:
        self.numbers: list[tuple[int, int]] = []

    def append(self, start: int, end: int) -> None:
        """
        Add a range to the list. Start and end are inclusive.
        """
        if end < start:
            start, end = end, start
        insert_start = bisect.bisect_left(self.numbers, start, key=lambda pair: pair[0])
        insert_end = bisect.bisect_left(self.numbers, end, key=lambda pair: pair[1])
        if insert_end < insert_start:
            # The item is fully encompassed
            return

        bisect.insort(self.numbers, (start, end), key=lambda pair: pair[0])

        # If we overlap with the item on our left, merge with it
        if insert_start > 0 and start - 1 <= self.numbers[insert_start - 1][1]:
            self.numbers[insert_start] = (self.numbers[insert_start - 1][0], end)
            _ = self.numbers.pop(insert_start - 1)
            insert_start -= 1
            insert_end -= 1

        while insert_end > insert_start:
            _ = self.numbers.pop(insert_end)
            insert_end -= 1

        if insert_end + 1 < len(self.numbers) and end + 1 >= self.numbers[insert_end + 1][0]:
            self.numbers[insert_end] = (
                self.numbers[insert_start][0],
                self.numbers[insert_end + 1][1],
            )
            _ = self.numbers.pop(insert_end + 1)

    def count(self) -> int:
        """
        Count the number of chunks stored in the list.
        This is not the actual number of items represented.
        I.e. if internally we store (0, 5), the count would be 1, even though
        we are representing 6 numbers.
        """
        return len(self.numbers)

    def __getitem__(self, key: int) -> tuple[int, int]:
        return self.numbers[key]

    def __len__(self) -> int:
        return sum((end - start) + 1 for start, end in self.numbers)
