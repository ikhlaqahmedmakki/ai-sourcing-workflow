# Boolean Search Translation Strategy

## Objective
Translate technical job requirements into precision Boolean search strings for sourcing platforms like LinkedIn Recruiter, GitHub, and major job boards.

## Methodology
1. **Identify Core Role & Alternatives**: Extract the exact job title and common synonyms (e.g., "Data Engineer", "ETL Developer", "Data Platform Engineer").
2. **Isolate Mandatory Technical Skills**: Determine essential technologies, frameworks, or languages without which a candidate cannot succeed (e.g., Python, SQL, Spark).
3. **Establish Secondary/Optional Skills**: Identify beneficial domain knowledge or supporting tools (e.g., Airflow, AWS, Snowflake).
4. **Construct Boolean Strings**: Use operators (`AND`, `OR`, NOT), parentheses `()` for precedence, and quotation marks `""` for exact phrase matching.

## Examples

### Example 1: Senior Python Data Engineer
- **Requirements**: Python, Apache Spark, SQL, AWS or GCP, Airflow.
- **Boolean String**:
```text
("Data Engineer" OR "ETL Developer" OR "Big Data Engineer") AND (Python) AND (Spark OR "PySpark") AND (SQL) AND (AWS OR GCP OR Azure) AND (Airflow OR "Prefect" OR "Dagster")
```

### Example 2: Full Stack React & Node.js Developer
- **Requirements**: React, Node.js, TypeScript, PostgreSQL, REST API.
- **Boolean String**:
```text
("Full Stack Developer" OR "Software Engineer" OR "Web Developer") AND (React OR "React.js") AND (Node OR "Node.js") AND (TypeScript) AND (PostgreSQL OR Postgres) AND ("REST API" OR GraphQL)
```

### Example 3: DevOps & Kubernetes Engineer
- **Requirements**: Kubernetes, Docker, Terraform, CI/CD, AWS or Linux.
- **Boolean String**:
```text
("DevOps Engineer" OR "Platform Engineer" OR "Infrastructure Engineer") AND (Kubernetes OR K8s) AND (Docker) AND (Terraform OR CloudFormation) AND ("CI/CD" OR Jenkins OR GitHub Actions) AND (AWS OR Linux)
```
