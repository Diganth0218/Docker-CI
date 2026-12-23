
pipeline {
    agent any

    environment {
        REGISTRY = "localhost:5001"
        IMAGE = "student-demo-app"
        PYTHON = "C:\Users\STUDENT\AppData\Local\Programs\Python\Python313\python.exe"
        DOCKER = "C:\Users\STUDENT\AppData\Local\Programs\DockerDesktop\resources\bin\docker.exe"
    }

    stages {
        stage('1. Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('2. Application Build & Test') {
            steps {
                bat 'python -m py_compile app.py'
            }
        }

        stage('3. Build & Tag Docker Image') {
            steps {
                bat "docker build -t ${REGISTRY}/${IMAGE}:${BUILD_NUMBER} -t ${REGISTRY}/${IMAGE}:latest ."
            }
        }

        stage('4. Push Image to Registry') {
            steps {
                bat "docker push ${REGISTRY}/${IMAGE}:${BUILD_NUMBER}"
                bat "docker push ${REGISTRY}/${IMAGE}:latest"
            }
        }
    }

    post {
        success {
            echo 'Pipeline executed successfully!'
        }
    }
}


