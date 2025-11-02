pipeline {
    agent any
    environment {
        IMAGE = 'docker-security:latest'
        APP_PORT = '8080'
        CONTAINER_NAME = 'docker-security'
    }
    
    options {
        // Add timestamps to console output
        timestamps()
        // Make the build output prettier
        ansiColor('xterm')
    }
    
    stages {
        stage('Prep') {
            steps {
                // Clear the console
                sh 'clear || cls'
                echo """
                ╔════════════════════════════════════════╗
                ║        DevOps Container Build          ║
                ╚════════════════════════════════════════╝
                """
                echo "→ Checking Docker version:"
                sh 'docker --version || true'
            }
        }
        
        stage('Build') {
            steps {
                echo """
                ╔════════════════════════════════════════╗
                ║        Building Docker Image           ║
                ╚════════════════════════════════════════╝
                """
                sh 'docker build -t ${IMAGE} .'
                
                // Show the built image
                echo "→ Verifying image:"
                sh 'docker images | grep docker-security'
            }
        }
        
        stage('Run') {
            steps {
                echo """
                ╔════════════════════════════════════════╗
                ║        Starting Container              ║
                ╚════════════════════════════════════════╝
                """
                // Ensure clean state
                sh 'docker rm -f ${CONTAINER_NAME} 2>/dev/null || true'
                
                echo "→ Starting container on port ${APP_PORT}..."
                sh 'docker run -d --name ${CONTAINER_NAME} -p ${APP_PORT}:${APP_PORT} ${IMAGE}'
                sh 'sleep 3' // Wait for container to be ready
                
                echo "→ Container status:"
                sh 'docker ps | grep ${CONTAINER_NAME}'
            }
        }
        
        stage('Test') {
            steps {
                echo """
                ╔════════════════════════════════════════╗
                ║        Testing Application             ║
                ╚════════════════════════════════════════╝
                """
                echo "→ Testing root endpoint (HTML response)..."
                script {
                    def response = sh(script: 'curl -s http://localhost:${APP_PORT}', returnStdout: true).trim()
                    if (response.contains('Hello DevOps')) {
                        echo "✅ Application test passed!"
                        echo "→ Application is running at: http://localhost:${APP_PORT}"
                    } else {
                        error "❌ Application test failed! Response doesn't contain 'Hello DevOps'"
                    }
                }
                
                echo "→ Testing health endpoint..."
                script {
                    def health = sh(script: 'curl -s http://localhost:${APP_PORT}/health', returnStdout: true).trim()
                    if (health.contains('healthy')) {
                        echo "✅ Health check passed!"
                    } else {
                        error "❌ Health check failed!"
                    }
                }
            }
        }
        
        stage('Success') {
            steps {
                echo """
                ╔════════════════════════════════════════╗
                ║        Build Successful! 🚀           ║
                ╚════════════════════════════════════════╝
                
                ✅ Image built successfully
                ✅ Container running on port ${APP_PORT}
                ✅ Application tests passed
                ✅ Health check passed
                
                → View the app: http://localhost:${APP_PORT}
                → Health API: http://localhost:${APP_PORT}/health
                
                Screenshot Instructions:
                1. Press Win+Shift+S
                2. Select this console output
                3. Save as 'jenkins-build-success.png'
                """
            }
        }
    }
    
    post {
        always {
            echo "→ Cleaning up container..."
            sh 'docker rm -f ${CONTAINER_NAME} 2>/dev/null || true'
        }
        success {
            echo "→ Build completed successfully! ✨"
        }
        failure {
            echo "→ Build failed! Check the logs above for details ❌"
        }
    }
}
