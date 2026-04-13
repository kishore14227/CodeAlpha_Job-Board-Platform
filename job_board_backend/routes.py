from flask import request, jsonify
from database import get_db_connection


def register_routes(app):

    # Register user
    @app.route('/register', methods=['POST'])
    def register():

        data = request.json
        name = data['name']
        email = data['email']
        password = data['password']
        role = data['role']

        conn = get_db_connection()
        cursor = conn.cursor()

        query = "INSERT INTO users (name,email,password,role) VALUES (%s,%s,%s,%s)"
        cursor.execute(query,(name,email,password,role))

        conn.commit()

        return jsonify({"message":"User registered successfully"})


    # Login user
    @app.route('/login', methods=['POST'])
    def login():

        data = request.json
        email = data['email']
        password = data['password']

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        query = "SELECT * FROM users WHERE email=%s AND password=%s"
        cursor.execute(query,(email,password))

        user = cursor.fetchone()

        if user:
            return jsonify({"message":"Login successful"})
        else:
            return jsonify({"message":"Invalid credentials"})


    # Post job
    @app.route('/jobs', methods=['POST'])
    def post_job():

        data = request.json

        title = data['title']
        description = data['description']
        location = data['location']
        salary = data['salary']
        employer_id = data['employer_id']

        conn = get_db_connection()
        cursor = conn.cursor()

        query = "INSERT INTO jobs (title,description,location,salary,employer_id) VALUES (%s,%s,%s,%s,%s)"
        cursor.execute(query,(title,description,location,salary,employer_id))

        conn.commit()

        return jsonify({"message":"Job posted successfully"})


    # Get all jobs
    @app.route('/jobs', methods=['GET'])
    def get_jobs():

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        query = "SELECT * FROM jobs"
        cursor.execute(query)

        jobs = cursor.fetchall()

        return jsonify(jobs)