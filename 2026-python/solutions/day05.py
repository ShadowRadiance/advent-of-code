import re


class Day05:
    def __init__(self, data: str) -> None:
        self.btns_avail = data.split(" ")
        self.btns_avail.append("none")
        self.timer = 0
        self.timers_possible = set()

    def part_a(self) -> int:
        # finding every number make-able with three or fewer button presses
        combo = []
        for btn_1 in self.btns_avail:
            for btn_2 in self.btns_avail:
                for btn_3 in self.btns_avail:
                    combo = [btn_1, btn_2, btn_3]
                    self.timer = 0
                    self._press_btns(combo)
                    self.timers_possible.add(self.timer)
                    # start at 0 and activate each button to get the total
                    # add combo to times possible if total not already there
        total = 0
        print(f"Set is now #{self.timers_possible}")

        for timer in self.timers_possible:
            total += timer
        return total

    def part_b(self) -> None:
        return None

    def _press_btns(self, combo: list[str]):
        for btn_str in combo:
            if btn_str == "[oct]":
                self._oct_btn()
            elif btn_str == "[bksp]":
                self._bksp_btn()
            elif "->" in btn_str:
                a_num = int(btn_str[1])
                b_num = int(btn_str[4])
                self._chg_btn(a_num, b_num)
            elif "*" in btn_str:
                a_num = int(btn_str[2])
                self._multi_btn(a_num)
            elif "/" in btn_str:
                a_num = int(btn_str[2])
                self._div_btn(a_num)
            elif re.match(r"\[\d\]", btn_str):
                a_num = int(btn_str[1])
                self._num_btn(a_num)
            else:  # btn_str == "none":
                pass

    def _oct_btn(self):
        self.timer = int(format(self.timer, "o"))

    def _bksp_btn(self):
        if self.timer == 0:
            return
        self.timer //= 10

    def _num_btn(self, a_num: int):
        if self.timer == 0:
            self.timer = a_num
        else:
            self.timer = (self.timer * 10) + a_num

    def _multi_btn(self, a_num: int):
        self.timer *= a_num

    def _div_btn(self, a_num: int):
        self.timer //= a_num

    def _chg_btn(self, a_num: int, b_num: int):
        self.timer = int(str(self.timer).replace(str(a_num), str(b_num)))


def part_a(data: str):
    return Day05(data).part_a()


def part_b(data: str):
    return Day05(data).part_b()
