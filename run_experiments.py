from models import Job, Machine
from simulator import compute_metrics, load_jobs, save_report, simulate_fifo, simulate_spt, save_detail

lst = []
for rule_name, simulate in [("FIFO", simulate_fifo), ("SPT", simulate_spt)]:
    for n in [1, 2]:
        job = load_jobs("jobs.csv")
        result = simulate(job, n_machines = n)
        metrics = compute_metrics(result, n_machines = n)
        metrics["rule"] = rule_name
        metrics["machines"] = n
        lst.append(metrics)
        #save_detail(result, "detail.csv")

save_report(lst, "result.csv")