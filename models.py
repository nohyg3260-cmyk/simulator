class Job:
    def __init__(self, job_id, arrival, duration, start = None, end = None, wait = None, machine = None):
        self.job_id = job_id
        self.arrival = arrival
        self.duration = duration
        self.start = start
        self.end = end
        self.machine = machine
        self.wait = wait


class Machine:
    def __init__(self, machine_id, free_at = 0):
        self.machine_id = machine_id
        self.free_at = free_at