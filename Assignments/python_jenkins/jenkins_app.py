import tkinter as tk
from tkinter import ttk, messagebox
from main import JenkinsAPI

'''
class JenkinsApp:
    def __init__(self, root, jenkins_api):
        self.jenkins_api = jenkins_api
        self.root = root
        self.root.title("Jenkins Job Trigger")

        self.job_frame = tk.Frame(root)
        self.job_frame.pack(pady=10)

        self.refresh_button = tk.Button(root, text="Refresh Jobs", command=self.refresh_jobs)
        self.refresh_button.pack(pady=5)

        self.refresh_jobs()

    def refresh_jobs(self):
        try:
            jobs = self.jenkins_api.get_jobs()
            for widget in self.job_frame.winfo_children():
                widget.destroy()
            for job in jobs:
                job_name = job['name']
                frame = tk.Frame(self.job_frame)
                frame.pack(fill='x', pady=2)
                
                label = tk.Label(frame, text=job_name, anchor='w')
                label.pack(side='left', fill='x', expand=True)
                
                button = tk.Button(frame, text="Play", command=lambda j=job_name: self.trigger_job(j))
                button.pack(side='right')
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch jobs: {e}")

    def trigger_job(self, job_name):
        if not job_name:
            messagebox.showwarning("Warning", "No job selected")
            return

        try:
            self.jenkins_api.trigger_job(job_name)
            messagebox.showinfo("Success", f"Job '{job_name}' triggered successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to trigger job: {e}")

if __name__ == "__main__":
    BASE_URL = "http://localhost:8080/"
    USER = "tayyab"
    API_TOKEN = "Jena@ai.com"

    jenkins_api = JenkinsAPI(BASE_URL, USER, API_TOKEN)

    root = tk.Tk()
    app = JenkinsApp(root, jenkins_api)
    root.mainloop()
'''


class JenkinsApp:
    def __init__(self, root, jenkins_api):
        self.jenkins_api = jenkins_api
        self.root = root
        self.root.title("Jenkins Job Trigger")
        self.root.geometry("400x600")

        style = ttk.Style()
        style.configure("TButton", padding=6, relief="flat", background="#ccc", font=("Helvetica", 12))
        style.configure("TLabel", font=("Helvetica", 12))

        self.job_frame = ttk.Frame(root)
        self.job_frame.pack(pady=10, padx=10, fill='both', expand=True)

        self.refresh_button = ttk.Button(root, text="Refresh Jobs", command=self.refresh_jobs)
        self.refresh_button.pack(pady=5)

        self.refresh_jobs()

    def refresh_jobs(self):
        try:
            jobs = self.jenkins_api.get_jobs()
            for widget in self.job_frame.winfo_children():
                widget.destroy()
            for job in jobs:
                job_name = job['name']
                frame = ttk.Frame(self.job_frame)
                frame.pack(fill='x', pady=2)
                
                label = ttk.Label(frame, text=job_name, anchor='w')
                label.pack(side='left', fill='x', expand=True)
                
                button = ttk.Button(frame, text="Play", command=lambda j=job_name: self.trigger_job(j))
                button.pack(side='right')
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch jobs: {e}")

    def trigger_job(self, job_name):
        if not job_name:
            messagebox.showwarning("Warning", "No job selected")
            return

        try:
            self.jenkins_api.trigger_job(job_name)
            messagebox.showinfo("Success", f"Job '{job_name}' triggered successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to trigger job: {e}")

if __name__ == "__main__":
    BASE_URL = "http://localhost:8080/"
    USER = "tayyab"
    API_TOKEN = "Jena@ai.com"

    jenkins_api = JenkinsAPI(BASE_URL, USER, API_TOKEN)

    root = tk.Tk()
    app = JenkinsApp(root, jenkins_api)
    root.mainloop()

