import requests
from odoo import models, fields

class Employee(models.Model):
    _inherit = "hr.employee"

    ai_career_suggestion = fields.Text("AI Career Suggestion")

    def action_get_career_suggestion(self):
        payload = {
            "employee_id": self.id,
            "name": self.name,
            "job_title": self.job_title,
        }

        try:
            response = requests.post("http://localhost:8000/career-recommend", json=payload)
            if response.ok:
                self.ai_career_suggestion = response.json().get("suggestion", "No suggestion")
            else:
                self.ai_career_suggestion = "AI service error"
        except Exception as e:
            self.ai_career_suggestion = f"Error: {str(e)}"
