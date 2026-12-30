pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Smart Campus Helpdesk - Checkout'
                checkout scm
            }
        }

        stage('Python Version') {
            steps {
                sh 'python3 --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
    python3 -m venv venv
    venv/bin/pip install -r requirements.txt
'''
            }
        }

        stage('Run Tests') {
            steps {
                sh 'python3 -m pytest -v'
            }
        }

        stage('Code Quality') {
            steps {
                sh 'python3 -m flake8 run.py app tests'
            }
        }
    }

    post {
        success {
            echo 'Smart Campus Helpdesk CI Pipeline Successful!'
        }
        failure {
            echo 'Pipeline Failed. Check Console Output.'
        }
    }
}
