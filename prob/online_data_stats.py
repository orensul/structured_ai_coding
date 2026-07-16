
# insert(float, value) - insert an element
# float get_mean() - returns mean of elements
# float get_stddev() - returns std of element


data_stream = [2, 4, 6, 8, 10]
for value in data_stream:
    algorithm.update(value)
    print(f"Mean after value {value}: {algorithm.get_mean()}")
    print(f"Standard deviation after value {value}: {algorithm.get_stddev()}")

import math
class NaiveStreamingStats:
    def __init__(self):
        self.data = []

    def update(self, value):
        self.data.append(value)

    def get_mean(self):
        if not self.data:
            return 0.0
        return sum(self.data) / len(self.data)

    def get_stddev(self):
        if len(self.data) < 2:
            return float('nan')
        mean = self.get_mean()
        variance = sum((x - mean) ** 2 for x in self.data) / (len(self.data) - 1)
        return variance ** 0.5

class OnlineAlgorithm:
    def __init__(self):
        self.mean = 0.0
        self.count = 0
        self.total_squared_deviation = 0.0

    def update(self, value):
        self.count += 1
        dist_old_mean = value - self.mean
        self.mean += dist_old_mean / self.count
        dist_new_mean = value - self.mean
        self.total_squared_deviation += dist_old_mean * dist_new_mean


    def get_mean(self):
        return self.mean

    def get_stddev(self):
        if self.count < 2:
            return float('nan')
        variance = self.total_squared_deviation / (self.count - 1)
        return variance ** 0.5
