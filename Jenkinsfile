pipeline {
    agent any
    stages {
        stage('Build') {
            steps {
                sh 'docker build -t docker-security:latest .'
            }
        }
        stage('Scan') {
            steps {
                // Try docker scan first; fallback to trivy if available
                sh 'docker scan docker-security:latest || trivy image docker-security:latest'
            }
        }
    }
}
