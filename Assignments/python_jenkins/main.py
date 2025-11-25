# jenkins_api.py

import jenkins

class JenkinsAPI:
    def __init__(self, base_url, user, api_token):
        self.server = jenkins.Jenkins(base_url, username=user, password=api_token)

    def get_jobs(self):
        jobs = self.server.get_all_jobs()
        return jobs


    def trigger_job(self, job_name):
        self.server.build_job(job_name)

j = JenkinsAPI("http://localhost:8080/","tayyab","Jena@ai.com")
jobs = j.get_jobs()
print(type(jobs))
print(jobs)
# print(jobs[0]['name'])


