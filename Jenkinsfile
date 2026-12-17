pipeline {
    agent any

    options {
        // Two builds must not deploy the same containers at once
        disableConcurrentBuilds()
    }

    stages {
        stage('Clone') {
            steps {
                git branch: 'main', url: 'https://github.com/Prox1ty/PlusW-IT-Class-8.git'
            }
        }

        stage('Build image') {
            steps {
                sh 'docker compose build'
            }
        }

        stage('Deploy') {
            steps {
                // Recreates only what changed; the pgdata volume is kept
                sh 'docker compose up -d'
            }
        }

        stage('Check app') {
            steps {
                sh 'curl -fsS --retry 10 --retry-delay 3 --retry-all-errors http://localhost:5000'
            }
        }
    }

    post {
        failure {
            sh 'docker compose ps -a || true'
            sh 'docker compose logs --tail=50 || true'
        }
    }
}
