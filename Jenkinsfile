pipeline {
  agent any

  triggers {
    githubPush()
  }

  stages {
    stage("Checkout") {
      steps {
        checkout scm
      }
    }
    stage("Install") {
      steps {
        sh '''
             python3 -m venv venv
             . venv/bin/activate
             pip install -r requirements.txt
           '''
      }
    }
    stage("Test") {
      steps {
        sh '''
             . venv/bin/activate
             pytest
           '''
      }
    }
  }

  post {
    always {
      cleanWs()
    }
  }
}
