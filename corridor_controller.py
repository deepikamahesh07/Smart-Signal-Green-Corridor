import traci

JUNCTIONS = [
    {"id": "j1", "x": -200.0, "y": 0.0},
    {"id": "j2", "x":  200.0, "y": 0.0},
    {"id": "j3", "x":  600.0, "y": 0.0},
]

MAIN_GREEN_PHASE = 0
MAIN_YELLOW_PHASE = 1
CROSS_GREEN_PHASE = 2
CROSS_YELLOW_PHASE = 3

MIN_GREEN_TIME = 10.0
YELLOW_TIME = 3.0
TRIGGER_DIST = 220.0
CLEAR_BUFFER = 25.0


class SafetyGuardedCorridorController:
    def __init__(self):
        self.phase_elapsed = {j["id"]: 0.0 for j in JUNCTIONS}
        self.last_phase = {j["id"]: None for j in JUNCTIONS}
        self.preempt_active = {j["id"]: False for j in JUNCTIONS}
        self.preempt_events = []
        self.ambulance_cleared = {j["id"]: False for j in JUNCTIONS}

    def step(self, sim_time, amb_id="amb_01"):
        active = traci.vehicle.getIDList()

        amb_pos = (
            traci.vehicle.getPosition(amb_id)
            if amb_id in active else None
        )

        for j in JUNCTIONS:
            jid = j["id"]
            cur_phase = traci.trafficlight.getPhase(jid)

            if self.last_phase[jid] != cur_phase:
                self.phase_elapsed[jid] = 0.0
                self.last_phase[jid] = cur_phase
            else:
                self.phase_elapsed[jid] += 1.0

            needs_green = False
            eta = None

            if amb_pos is not None:
                dx = j["x"] - amb_pos[0]

                if -CLEAR_BUFFER <= dx <= TRIGGER_DIST:
                    needs_green = True
                    speed = max(traci.vehicle.getSpeed(amb_id), 1.0)
                    eta = max(0.0, dx) / speed

            if needs_green:
                if not self.preempt_active[jid]:
                    self.preempt_active[jid] = True
                    self.ambulance_cleared[jid] = False
                    self.preempt_events.append(
                        (sim_time, jid, round(eta, 2))
                    )

                # Keep the main-road green active.
                if cur_phase == MAIN_GREEN_PHASE:
                    traci.trafficlight.setPhaseDuration(jid, 1000.0)

                # Safely clear cross-street green using yellow.
                elif cur_phase == CROSS_GREEN_PHASE:
                    if self.phase_elapsed[jid] >= MIN_GREEN_TIME:
                        traci.trafficlight.setPhase(
                            jid, CROSS_YELLOW_PHASE
                        )

                # Complete the full yellow interval.
                elif cur_phase == CROSS_YELLOW_PHASE:
                    if self.phase_elapsed[jid] >= YELLOW_TIME:
                        traci.trafficlight.setPhase(
                            jid, MAIN_GREEN_PHASE
                        )

                # Finish an existing main-road yellow safely.
                elif cur_phase == MAIN_YELLOW_PHASE:
                    if self.phase_elapsed[jid] >= YELLOW_TIME:
                        traci.trafficlight.setPhase(
                            jid, MAIN_GREEN_PHASE
                        )

            else:
                if self.preempt_active[jid]:
                    self.preempt_active[jid] = False
                    self.ambulance_cleared[jid] = True

                    # Restore a normal green duration.
                    if cur_phase == MAIN_GREEN_PHASE:
                        traci.trafficlight.setPhaseDuration(
                            jid, 42.0
                        )
