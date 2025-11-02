pipeline {
    agent any
    environment {
        IMAGE = 'docker-security:latest'
        APP_PORT = '8080'
        CONTAINER_NAME = 'docker-security'
    }
    stages {
        stage('Prep') {
            steps {
                echo "Preparing to build ${IMAGE}"
                sh 'docker --version || true'
            }
        }
        stage('Build') {
            steps {
                echo 'Building Docker image'
                sh 'docker build -t ${IMAGE} .'
            }
        }
        stage('Run container') {
            steps {
                echo 'Running container'
                // Ensure any previous container is removed
                sh 'docker rm -f ${CONTAINER_NAME} 2>/dev/null || true'
                sh 'docker run -d --name ${CONTAINER_NAME} -p ${APP_PORT}:${APP_PORT} ${IMAGE}'
                sh 'sleep 3'
            }
        }
        stage('Smoke test') {
            steps {
                echo 'Performing smoke test (HTTP)'
                // Curl the container; on failure, print container logs to help debug
                sh '''
                set -o pipefail
                if ! curl -fsS http://localhost:${APP_PORT}; then
                  echo 'Smoke test failed, dumping container logs:'
                  docker logs ${CONTAINER_NAME} || true
                  exit 1
                fi
                '''
            }
        }
        stage('Show container logs') {
            steps {
                echo 'Container logs:'
                sh 'docker logs ${CONTAINER_NAME} || true'
            }
        }
    }
    post {
        always {
            echo 'Cleaning up container (if running)'
            sh 'docker rm -f ${CONTAINER_NAME} 2>/dev/null || true'
        }
    }
}
