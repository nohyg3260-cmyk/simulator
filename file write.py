data = """job_id, arrival, duration
J1,0,4
J2,1,3
J3,2,x
J4,3,1
J5,5,2
J6,6,-1"""

with open("jobs.csv", "w") as f:
    f.write(data)


data = """job_id, arrival, duration
J1, 0, 0
J2, 1, 4

"""
with open("job.csv", "w") as f:
    f.write(data)