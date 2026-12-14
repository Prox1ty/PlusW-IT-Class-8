pipeline {
    agent any

    environment {
        DB_HOST     = 'localhost'
        DB_NAME     = 'appdb'
        DB_USER     = 'appuser'
        DB_PASSWORD = 'secret123'
    }

    stages {
        stage('Clone') {
            steps {
                git branch: 'main', url: 'https://github.com/Prox1ty/PlusW-IT-Class-8.git'
            }
        }

        stage('Install dependencies') {
            steps {
                sh '''
                    python3 -m venv venv
                    venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Run app') {
            steps {
                sh '''
                    # Stop the app from the previous build, if it is running
                    pkill -f "venv/bin/python app.py" || true
                    sleep 2

                    # dontKillMe keeps the app running after the build ends
                    JENKINS_NODE_COOKIE=dontKillMe nohup venv/bin/python app.py > app.log 2>&1 &
                '''
            }
        }

        stage('Check app') {
            steps {
                sh 'sleep 5 && curl -f http://localhost:5000'
            }
        }
    }
}
