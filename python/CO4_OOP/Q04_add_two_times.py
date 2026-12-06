# Q4. Overload '+' to add two Time objects.

class Time:
    def __init__(self, hour, minute, second):
        self.__hour = hour
        self.__minute = minute
        self.__second = second

    def __add__(self, other):
        total_seconds = self.__second + other.__second
        total_minutes = self.__minute + other.__minute + total_seconds // 60
        total_hours = self.__hour + other.__hour + total_minutes // 60
        return Time(total_hours % 24, total_minutes % 60, total_seconds % 60)

    def display(self):
        print(f"{self.__hour:02d}:{self.__minute:02d}:{self.__second:02d}")


t1 = Time(10, 40, 30)
t2 = Time(2, 50, 45)
t3 = t1 + t2
t3.display()
