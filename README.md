# 🚑 Smart Signal Green Corridor Using SUMO

An intelligent traffic signal management system designed to create a **Green Corridor for emergency vehicles**, especially ambulances, using Python and SUMO (Simulation of Urban Mobility).

## 📌 Project Overview

This project simulates an intelligent traffic management system in which traffic signals coordinate to provide priority passage to an approaching ambulance.

When an ambulance approaches an intersection, the controller detects its position and manages the traffic signal phases to prioritize its movement through the corridor.

## 🎯 Objectives

- Simulate a multi-intersection road network.
- Detect approaching emergency vehicles.
- Provide traffic signal priority to ambulances.
- Reduce unnecessary ambulance waiting at intersections.
- Visualize vehicle movement and signal behavior.

## 🛠️ Technologies Used

- Python
- SUMO (Simulation of Urban Mobility)
- TraCI
- Google Colab
- Plotly 3D Visualization

## 🛣️ Simulation Network

The project includes a three-junction corridor:

**West Entry → J1 → J2 → J3 → East Exit**

The simulation includes:
- Regular vehicles
- Ambulance movement
- Traffic signal control
- Emergency vehicle preemption
- Multiple intersections

## 🚦 Ambulance Green Corridor Logic

1. The ambulance enters the simulated road network.
2. The controller monitors its position.
3. When the ambulance approaches an intersection, the controller activates preemption.
4. Conflicting traffic receives a yellow transition.
5. The main corridor receives green priority.
6. After the ambulance passes, normal signal operation is restored.

## 📂 Project Structure

```text
Smart-Signal-Green-Corridor/
│
├── README.md
├── Smart_Signal_Green_Corridor.ipynb
│
├── preemption/
│   └── corridor_controller.py
│
└── maps/
    └── corridor_3j/
        ├── corridor.net.xml
        ├── corridor.rou.xml
        ├── corridor.nod.xml
        └── corridor.edg.xml
```

## 📊 Simulation Results

A synchronized controlled simulation recorded:

- 250 animation frames
- 250 traffic signal frames
- Ambulance preemption detected at J2 at 120 seconds
- Ambulance preemption detected at J3 at 183 seconds

The controlled test deliberately set cross traffic to green before ambulance arrival to demonstrate the yellow-to-green preemption transition.

## ▶️ How to Run

1. Open the Google Colab notebook.
2. Install SUMO and the required Python dependencies.
3. Ensure the network and controller files are available in their expected folders.
4. Run the notebook cells in sequence.
5. Observe the ambulance green corridor simulation and visualization.

## 🔮 Future Improvements

- More realistic 3D vehicle models.
- Real-time ambulance GPS integration.
- IoT-based traffic signal communication.
- Improved emergency vehicle detection.
- Testing with larger road networks.

## 👩‍💻 Project

**Smart Signal Green Corridor**

Developed using Python, SUMO, and traffic signal preemption concepts.
