from model.DataService import DataService
from model.TimeSeries import TimeSeries


class EnergyController:
    def __init__(self, view):
        self.view = view
        self.data_service = DataService()
        self.time_series = TimeSeries()

    def load_data(self):
        pass

    def save_data(self):
        pass

    def load_local_data(self):
        pass

    def update_table(self):
        pass