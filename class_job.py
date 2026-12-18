from class_machine import Machine

class Job:
    def __init__(self, job_id, arrival, duration, start = None, end = None, wait = None, machine = None):
        self.job_id = job_id
        self.arrival = arrival
        self.duration = duration
        self.start = start
        self.end = end
        self.machine = machine
        self.wait = wait
    
def load_jobs(path):
    jobs = []
    try:
        with open(path, "r", encoding = "utf-8") as f:
            next(f)  # Skip the header line
            for line in f:
                try:
                    job_id, arrival, duration = [field.strip() for field in line.strip().split(",")]
                    arrival = int(arrival)
                    duration = int(duration)
                except ValueError:
                    continue  # Handle invalid duration values
                if duration > 0:
                    jobs.append(Job(job_id, arrival, duration))
    except FileNotFoundError:
        return []  # Return an empty list if the file is not found
    return jobs



jobs = load_jobs("jobs.csv")
first = jobs[0] if jobs else None
assert first.job_id == "J1"
assert first.arrival == 0     # 문자열 "0"이면 여기서 실패
assert first.duration == 4
assert load_jobs("nonexistent.csv") == []
assert [job.job_id for job in load_jobs("jobs.csv")] == ["J1", "J2", "J4", "J5"]


def simulate_fifo(jobs, n_machines = 1):
    machines = [Machine("M"+str(i+1)) for i in range(n_machines)]
    if not machines:
        return jobs  # Return the original jobs if there are no machines
    jobs = sorted(jobs, key=lambda job: job.arrival)
    for job in jobs:
        available = [machine for machine in machines if machine.free_at <= job.arrival]
        machine = available[0] if available else min(machines, key=lambda m: m.free_at)
        job.start = max(machine.free_at, job.arrival)
        job.end = job.start + job.duration
        job.wait = job.start - job.arrival
        machine.free_at = job.end
        job.machine = machine.machine_id
    return jobs 

assert simulate_fifo([]) == []
assert simulate_fifo([], n_machines=0) == []

print(sum([j.wait for j in simulate_fifo(load_jobs("jobs.csv"), n_machines=1)])/len(load_jobs("jobs.csv")))
print(sum([j.wait for j in simulate_fifo(load_jobs("jobs.csv"), n_machines=2)])/len(load_jobs("jobs.csv")))

data = """job_id, arrival, duration
J1,0,4
J2,1,3
J3,2,x
J4,3,1
J5,5,2
J6,6,-1"""

result = simulate_fifo(jobs)

assert [(j.job_id, j.arrival, j.duration, j.machine, j.start, j.end, j.wait) for j in result] == [('J1', 0, 4, 'M1', 0, 4, 0), ('J2', 1, 3, 'M1', 4, 7, 3), ('J4', 3, 1, 'M1', 7, 8, 4), ('J5', 5, 2, 'M1', 8, 10, 3)]

result = simulate_fifo(jobs, n_machines=2)
assert [(j.job_id, j.arrival, j.duration, j.machine, j.start, j.end, j.wait) for j in result] == [('J1', 0, 4, 'M1', 0, 4, 0), ('J2', 1, 3, 'M2', 1, 4, 0), ('J4', 3, 1, 'M1', 4, 5, 1), ('J5', 5, 2, 'M1', 5, 7, 0)]

result = simulate_fifo(jobs, n_machines=5)
assert [(j.job_id, j.arrival, j.duration, j.machine, j.start, j.end, j.wait) for j in result] == [('J1', 0, 4, 'M1', 0, 4, 0), ('J2', 1, 3, 'M2', 1, 4, 0), ('J4', 3, 1, 'M3', 3, 4, 0), ('J5', 5, 2, 'M1', 5, 7, 0)]

result = simulate_fifo(load_jobs("jobs.csv"), n_machines=0)
assert [(j.job_id, j.arrival, j.duration, j.machine, j.start, j.end, j.wait) for j in result] == [('J1', 0, 4, None, None, None, None), ('J2', 1, 3, None, None, None, None), ('J4', 3, 1, None, None, None, None), ('J5', 5, 2, None, None, None, None)]


shuffled_jobs = [Job("J4", 3, 1), Job("J1", 0, 4), Job("J5", 5, 2), Job("J2", 1, 3)]
shuffled_result = simulate_fifo(shuffled_jobs)
assert [(j.job_id, j.start, j.end, j.wait) for j in shuffled_result] == [
    ("J1", 0, 4, 0),
    ("J2", 4, 7, 3),
    ("J4", 7, 8, 4),
    ("J5", 8, 10, 3),
]

shuffled_jobs = [Job("J4", 3, 1), Job("J1", 0, 4), Job("J5", 10, 2), Job("J2", 1, 3)]
shuffled_result = simulate_fifo(shuffled_jobs)
assert [(j.job_id, j.start, j.end, j.wait) for j in shuffled_result] == [
    ("J1", 0, 4, 0),
    ("J2", 4, 7, 3),
    ("J4", 7, 8, 4),
    ("J5", 10, 12, 0)]

