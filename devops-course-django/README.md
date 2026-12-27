# Welcome to DevOps Course

A simple Django app featuring the course topics.

## Run locally
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000

## Run with Docker
```bash
docker build -t devops-course .
docker run -d --name devops-course -p 8000:8000 devops-course
```
Open http://localhost:8000

For EC2, allow inbound TCP port 8000 in the Security Group and visit
`http://<EC2-PUBLIC-IP>:8000`.

The Django development server is for learning/demo use, not production.
