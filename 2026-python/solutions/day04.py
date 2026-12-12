class Solver:
    def __init__(self, puzzle_input: str):
        self.barcodes = [line.strip() for line in puzzle_input.splitlines()]
        self.instructions = ""

    def part_a(self) -> int:
        total_instructions = 0

        for barcode in self.barcodes:
            for count in range(1, len(barcode) + 1):
                self.instructions = barcode[:count]
                if not self._check_instructions(barcode, self.instructions):
                    continue
                total_instructions += count
                break
        return total_instructions

    def part_b(self) -> int:
        total_instructions = 0
        barcode = "".join(self.barcodes)
        for count in range(1, len(barcode) + 1):
            self.instructions = barcode[:count]
            if not self._check_instructions(barcode, self.instructions):
                continue
            total_instructions += count
            break
        return total_instructions

    def _check_instructions(self, barcode: str, letter_group: str) -> bool:
        # Convert to a list because Python strings are immutable
        letter_group_chars = list(letter_group)
        letter_group_len = len(letter_group_chars)
        for repeat in range(1, len(barcode) + 1):
            try_chars = letter_group_chars * repeat  # works just like str*n
            for index, try_char in enumerate(try_chars):
                # hard return - we've matched everything but walked off the end of barcode
                if index >= len(barcode):
                    return True
                bar_char = barcode[index]
                # skip if they match exactly or barcode has ? (matches anything)
                if bar_char == "?" or bar_char == try_char:
                    continue
                # Abandon if they differ and try_char is not '?'
                if try_char != "?":
                    return False
                # replace the relative "?" in letter group
                letter_group_chars[index % letter_group_len] = bar_char
        return True


def part_a(data: str):
    solver = Solver(data)
    return solver.part_a()


def part_b(data: str):
    solver = Solver(data)
    return solver.part_b()
