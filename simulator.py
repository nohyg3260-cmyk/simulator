from collections import deque
from models import Job, Machine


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


def simulate_fifo(jobs, n_machines = 1):
    machines = [Machine("M"+str(i+1)) for i in range(n_machines)]
    lst = []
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


def simulate_spt(jobs, n_machines = 1):
    machines = [Machine("M"+str(i+1)) for i in range(n_machines)]
    if not machines:
        return jobs  # Return the original jobs if there are no machines
    lst = []
    wait_lst = []
    jobs_que = deque(sorted(jobs, key=lambda job: (job.arrival, job.duration)))
    while wait_lst or jobs_que:
        t = min([machine.free_at for machine in machines])
        while jobs_que and jobs_que[0].arrival <= t:
            wait_lst.append(jobs_que.popleft())
        if not wait_lst:
            t = jobs_que[0].arrival
            while jobs_que and jobs_que[0].arrival <= t:
                wait_lst.append(jobs_que.popleft())
        if wait_lst:
            available = [machine for machine in machines if machine.free_at <= t]
            machine = available[0]
            job = min(wait_lst, key=lambda job: (job.duration, job.arrival))
            wait_lst.remove(job)
            job.start = t
            job.end = job.start + job.duration
            job.wait = job.start - job.arrival
            job.machine = machine.machine_id
            machine.free_at = job.end
            lst.append(job)
    return lst


def compute_metrics(jobs, n_machines):
    metrics = {}
    metrics["avg_wait"] = round(sum(job.wait for job in jobs) / len(jobs) if jobs else 0, 2)
    metrics["max_wait"] = round(max(job.wait for job in jobs) if jobs else 0, 2)
    metrics["utilization"] = round(sum(job.duration for job in jobs) / (n_machines * max(job.end for job in jobs)) if jobs else 0, 2)
    return metrics


def save_report(rows, path):
    with open(path, "w", encoding="utf-8") as f:
        f.write("rule,machines,avg_wait,max_wait,utilization\n")
        for row in rows:
            f.write(f"{row['rule']},{row['machines']},{row['avg_wait']},{row['max_wait']},{row['utilization']}\n")


def save_detail(rows, path):
    with open(path, "w", encoding = "utf-8") as f:
        f.write("job_id,machine,start,end,wait\n")
        for row in rows:
            f.write(f"{row.job_id}, {row.machine},{row.start},{row.end},{row.wait}\n")
