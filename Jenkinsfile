pipeline {
    agent any

    environment {
        IMAGE_NAME = 'smart-campus-helpdesk'
        KUBECONFIG = '/var/lib/jenkins/kubeconfig'
        MINIKUBE_HOME = '/home/ubuntu'
        HOME = '/home/ubuntu'
    }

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
                sh 'venv/bin/python -m pytest -v'
            }
        }

        stage('Code Quality') {
            steps {
                sh 'venv/bin/python -m flake8 run.py app tests'
            }
        }

        stage('Docker Build') {
            steps {
                sh '''
                    docker build -t ${IMAGE_NAME}:v${BUILD_NUMBER} .
                '''
            }
        }

        stage('Minikube Image Load') {
            steps {
                sh '''
                    KUBECONFIG=${KUBECONFIG} minikube image load ${IMAGE_NAME}:v${BUILD_NUMBER}
                '''
            }
        }

        stage('Kubernetes Configuration') {
            steps {
                sh '''
                    kubectl --kubeconfig=${KUBECONFIG} apply -f k8s/pvc.yaml
                    kubectl --kubeconfig=${KUBECONFIG} apply -f k8s/service.yaml
                    kubectl --kubeconfig=${KUBECONFIG} apply -f k8s/deployment.yaml
                '''
            }
        }

        stage('Kubernetes Deploy') {
            steps {
                sh '''
                    kubectl --kubeconfig=${KUBECONFIG} set image deployment/smart-campus-helpdesk smart-campus-helpdesk=${IMAGE_NAME}:v${BUILD_NUMBER}
                '''
            }
        }

        stage('Rollout Status') {
            steps {
                sh '''
                    kubectl --kubeconfig=${KUBECONFIG} rollout status deployment/smart-campus-helpdesk
                '''
            }
        }
    }

    post {
        success {
            echo 'Smart Campus Helpdesk CI/CD Pipeline Successful!'
        }
        failure {
            echo 'Pipeline Failed. Check Console Output.'
        }
    }
}

