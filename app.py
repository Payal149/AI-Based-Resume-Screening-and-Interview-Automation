# app.py
import os
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from resume_parser import parse_resume
from rank_candidates import rank_candidates
from schedule_interview import schedule_interview

# Job skills (you can change this!)
job_skills = ["Python", "AI", "Machine Learning", "Data Science"]

# Global variables
candidates = []
parsed_data = []

# Main GUI
class ResumeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("✅ Resume Screening App")
        self.root.geometry("800x600")
        self.root.configure(bg="#f0f8ff")

        # Title
        title = tk.Label(root, text="🚀 Resume Screening App", font=("Arial", 18, "bold"), bg="#f0f8ff", fg="#2c3e50")
        title.pack(pady=20)

        # File upload
        upload_frame = tk.Frame(root, bg="#f0f8ff")
        upload_frame.pack(pady=10)

        self.upload_btn = tk.Button(upload_frame, text="📁 Upload Resume", font=("Arial", 12), bg="#3498db", fg="white", width=20, command=self.upload_resume)
        self.upload_btn.pack(pady=10)

        # Result area
        self.result_text = scrolledtext.ScrolledText(root, height=15, width=90, font=("Arial", 10), bg="#ffffff", relief="solid", borderwidth=2)
        self.result_text.pack(pady=20, padx=20, fill="x")

        # Job skills input
        job_frame = tk.Frame(root, bg="#f0f8ff")
        job_frame.pack(pady=10)

        tk.Label(job_frame, text="Enter Job Skills (comma-separated):", font=("Arial", 10), bg="#f0f8ff").pack(anchor="w", padx=20)
        self.job_entry = tk.Entry(job_frame, width=50, font=("Arial", 10))
        self.job_entry.insert(0, "Python, AI, Machine Learning")
        self.job_entry.pack(pady=5, padx=20, fill="x")

        # Rank & Schedule Button
        button_frame = tk.Frame(root, bg="#f0f8ff")
        button_frame.pack(pady=10)

        self.rank_btn = tk.Button(button_frame, text="🔍 Rank Candidates", font=("Arial", 12), bg="#2ecc71", fg="white", width=20, command=self.rank_candidates)
        self.rank_btn.pack(side="left", padx=10)

        self.schedule_btn = tk.Button(button_frame, text="📅 Schedule Interview", font=("Arial", 12), bg="#e74c3c", fg="white", width=20, command=self.schedule_interview)
        self.schedule_btn.pack(side="right", padx=10)

    def upload_resume(self):
        file_path = filedialog.askopenfilename(
            title="Select Resume",
            filetypes=[
                ("DOCX files", "*.docx"),
                ("PDF files", "*.pdf"),
                ("All files", "*.*")
            ]
        )
        if file_path:
            try:
                parsed = parse_resume(file_path)
                if isinstance(parsed, dict):
                    candidates.append(parsed)
                    self.result_text.insert(tk.END, f"📄 Uploaded: {parsed['name']}\n")
                    self.result_text.insert(tk.END, f"🔧 Skills: {', '.join(parsed['skills'])}\n\n")
                else:
                    messagebox.showerror("Error", f"Failed to parse resume: {parsed}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to open file: {str(e)}")

    def rank_candidates(self):
        try:
            job_skills_input = [s.strip() for s in self.job_entry.get().split(",") if s.strip()]
            if not job_skills_input:
                messagebox.showwarning("Warning", "Please enter at least one job skill!")
                return

            # Use job skills from input
            job_skills = job_skills_input

            # Rank candidates
            ranked = rank_candidates(candidates, job_skills)

            # Show results
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, "🎯 Ranked Candidates:\n")
            for i, cand in enumerate(ranked, 1):
                self.result_text.insert(tk.END, f"{i}. {cand['name']} ({cand['match_count']} matches)\n")
            self.result_text.insert(tk.END, "\n✅ Ranking complete!\n")

        except Exception as e:
            messagebox.showerror("Error", f"Ranking failed: {str(e)}")

    def schedule_interview(self):
        if not candidates:
            messagebox.showwarning("Warning", "No candidates uploaded yet!")
            return

        # Get selected candidate (first one)
        candidate = candidates[0]  # You can extend this to pick from list
        job_title = "Software Engineer"
        date = "2025-04-10"

        # Schedule
        result = schedule_interview(candidate["name"], job_title, date)
        self.result_text.insert(tk.END, f"\n{result}\n")

# Run app
if __name__ == "__main__":
    root = tk.Tk()
    app = ResumeApp(root)
    root.mainloop()
