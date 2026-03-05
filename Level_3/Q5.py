class Time:
    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    def addTime(self, other_time):
        total_minutes = self.minutes + other_time.minutes
        total_hours = self.hours + other_time.hours
        if total_minutes >= 60:
            total_hours = total_hours + 1
            total_minutes = total_minutes - 60
        return Time(total_hours, total_minutes)

    def displayTime(self):
        print(self.hours, "hr and", self.minutes, "min")

    def displayMinute(self):
        total = (self.hours * 60) + self.minutes
        print(total, "minutes")

time1 = Time(2, 50)
time2 = Time(1, 20)

print("Time 1:", end=" ")
time1.displayTime()

print("Time 2:", end=" ")
time2.displayTime()

result = time1.addTime(time2)

print("Added together:", end=" ")
result.displayTime()

print("In minutes:", end=" ")
result.displayMinute()