import pandas as pd

def generate_candidate_sheet():
    data = [
        {"Name": "Alice Smith", "Role": "Data Engineer", "Skills": "Python, Spark, SQL, AWS", "Experience_Years": 6, "Location": "New York, NY", "Suitability_Score": 9},
        {"Name": "Bob Jones", "Role": "Data Engineer", "Skills": "Python, SQL, Airflow", "Experience_Years": 4, "Location": "Remote", "Suitability_Score": 7},
        {"Name": "Charlie Brown", "Role": "Full Stack Developer", "Skills": "React, Node.js, TypeScript", "Experience_Years": 5, "Location": "San Francisco, CA", "Suitability_Score": 8},
        {"Name": "Diana Prince", "Role": "DevOps Engineer", "Skills": "Kubernetes, Docker, Terraform, AWS", "Experience_Years": 7, "Location": "Austin, TX", "Suitability_Score": 10},
        {"Name": "Evan Wright", "Role": "Data Engineer", "Skills": "Python, Spark, Hadoop", "Experience_Years": 3, "Location": "Chicago, IL", "Suitability_Score": 6},
        {"Name": "Fiona Gallagher", "Role": "Full Stack Developer", "Skills": "React, JavaScript, PostgreSQL", "Experience_Years": 2, "Location": "Boston, MA", "Suitability_Score": 5},
        {"Name": "George Clark", "Role": "DevOps Engineer", "Skills": "Docker, Linux, Jenkins", "Experience_Years": 4, "Location": "Seattle, WA", "Suitability_Score": 7},
        {"Name": "Hannah Abbott", "Role": "Data Engineer", "Skills": "Python, SQL, Snowflake, Airflow", "Experience_Years": 8, "Location": "Denver, CO", "Suitability_Score": 10},
        {"Name": "Ian Malcolm", "Role": "Full Stack Developer", "Skills": "Node.js, Express, MongoDB, React", "Experience_Years": 6, "Location": "Remote", "Suitability_Score": 8},
        {"Name": "Julia Roberts", "Role": "DevOps Engineer", "Skills": "Kubernetes, Terraform, GCP", "Experience_Years": 5, "Location": "New York, NY", "Suitability_Score": 9},
        {"Name": "Kevin Bacon", "Role": "Data Engineer", "Skills": "Python, Pandas, SQL", "Experience_Years": 3, "Location": "Atlanta, GA", "Suitability_Score": 6},
        {"Name": "Laura Croft", "Role": "Full Stack Developer", "Skills": "TypeScript, React, GraphQL", "Experience_Years": 4, "Location": "Los Angeles, CA", "Suitability_Score": 7},
        {"Name": "Michael Scott", "Role": "DevOps Engineer", "Skills": "AWS, Linux, Bash Scripting", "Experience_Years": 6, "Location": "Scranton, PA", "Suitability_Score": 6},
        {"Name": "Nina Simone", "Role": "Data Engineer", "Skills": "Python, Spark, Databricks, SQL", "Experience_Years": 9, "Location": "San Francisco, CA", "Suitability_Score": 10},
        {"Name": "Oscar Isaac", "Role": "Full Stack Developer", "Skills": "Vue.js, Node.js, PostgreSQL", "Experience_Years": 5, "Location": "Miami, FL", "Suitability_Score": 7},
        {"Name": "Paula Patton", "Role": "DevOps Engineer", "Skills": "Docker, Kubernetes, AWS, Terraform", "Experience_Years": 8, "Location": "Seattle, WA", "Suitability_Score": 10},
        {"Name": "Quentin Tarantino", "Role": "Data Engineer", "Skills": "Python, SQL, Redshift", "Experience_Years": 4, "Location": "New York, NY", "Suitability_Score": 7},
        {"Name": "Rachel Green", "Role": "Full Stack Developer", "Skills": "React, Node.js, CSS, HTML", "Experience_Years": 3, "Location": "New York, NY", "Suitability_Score": 6},
        {"Name": "Steve Rogers", "Role": "DevOps Engineer", "Skills": "Kubernetes, Docker, Ansible", "Experience_Years": 10, "Location": "Brooklyn, NY", "Suitability_Score": 9},
        {"Name": "Tina Fey", "Role": "Data Engineer", "Skills": "Python, SQL, BigQuery", "Experience_Years": 5, "Location": "Chicago, IL", "Suitability_Score": 8}
    ]
    
    df = pd.DataFrame(data)
    df.to_excel("evaluation_sheet.xlsx", index=False, engine="openpyxl")
    print("evaluation_sheet.xlsx generated successfully with 20 candidate records.")

if __name__ == "__main__":
    generate_candidate_sheet()
