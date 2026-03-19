class TimeSeries:
    def __init__(self):
        self.data = []

    def add_datapoint(self, point):
        self.data.append(point)

    def get_value(self):
        for d in self.data:
            self.data.append(d.value)

    def get_time(self):
        for d in self.data:
            self.data.append(d.timestamp)

    def to_json(self):
        pass

    def load_json(self, data):
        pass