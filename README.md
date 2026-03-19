# EnergyAnalyzer-1.0

EnergyAnalyzer is a desktop application designed for the analysis and visualization of energy consumption data. It provides a user interface to load, view, and interpret power data time series. The application is built using Python's Tkinter library for the graphical user interface and follows a Model-View-Controller (MVC) architectural pattern.

## Project Structure

The repository is organized using the MVC pattern to separate concerns and improve maintainability:

*   **Model**: (`model/`) Contains the application's data and business logic.
    *   `PowerDataPoint.py`: Defines the data structure for a single energy measurement, including a timestamp, value, and unit.
    *   `TimeSeries.py`: Manages a collection of `PowerDataPoint` objects.
    *   `DataService.py`: Responsible for fetching and saving data, intended to interact with data sources.
*   **View**: (`view/`) Contains the components responsible for the user interface.
    *   `MainWindow.py`: Defines the main application window and its layout.
    *   `ChartView.py`: Intended to handle the visualization of data in a chart format.
*   **Controller**: (`controller/`) Acts as an intermediary between the Model and the View.
    *   `EnergyController.py`: Handles user interactions, retrieves data from the Model, and updates the View.

The application is launched from `main.py`, which initializes the main window, view, and controller.

## Core Components

### `main.py`
The entry point of the application. It sets up the Tkinter root window, instantiates the `MainWindow` (View) and the `EnergyController`, and starts the application's main event loop.

### `model/PowerDataPoint.py`
A data class representing a single point in the time series. It stores the timestamp, a numerical value for power consumption, and the unit of measurement (e.g., kW). Includes methods for serialization to and from dictionary objects.

### `model/TimeSeries.py`
A class that holds a list of `PowerDataPoint` objects. It provides methods to add data points and retrieve lists of timestamps or values, which is useful for plotting.

### `view/MainWindow.py`
This class constructs the primary graphical user interface for the application using Tkinter. It is responsible for creating widgets and laying out the components that the user interacts with.

### `controller/EnergyController.py`
The central logic unit of the application. It connects the `MainWindow` with the data services and models. It contains placeholder methods for loading and saving data, which would orchestrate the flow of data between the UI and the data layer.

## How to Run

1.  Ensure you have Python 3 installed on your system. Tkinter is typically included with standard Python installations.
2.  Clone the repository:
    ```sh
    git clone https://github.com/simonsarcevic/EnergyAnalyzer-1.0.git
    ```
3.  Navigate to the project directory:
    ```sh
    cd EnergyAnalyzer-1.0
    ```
4.  Run the application:
    ```sh
    python main.py