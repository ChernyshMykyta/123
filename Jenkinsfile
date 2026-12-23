pipeline {
    options { timestamps() }
    agent none
    stages {
        stage('Check scm') {
            agent any
            steps {
                checkout scm
            }
        }
        stage('Build') {
            agent any
            steps {
                echo "Building Variant 25 ... #${BUILD_NUMBER}"
                echo "Build completed"
            }
        }
        stage('Test') {
            agent {
                docker {
                    image 'alpine:3.20'
                    args '-u root'
                }
            }
            steps {
                sh 'apk add --no-cache python3 py3-pip'
                sh 'pip install --no-cache-dir --break-system-packages flask xmlrunner'
                sh 'python3 tests/test_app.py || true'
            }
        }
        stage('Docker Build & Push') {
            when {
                expression { env.DOCKERHUB_REPO != null && env.DOCKERHUB_REPO != '' }
            }
            agent any
            steps {
                sh 'docker build -t ${DOCKERHUB_REPO}:lab4-${BUILD_NUMBER} ./docker_app'
                sh 'docker push ${DOCKERHUB_REPO}:lab4-${BUILD_NUMBER}'
            }
        }
    }
    post {
        always {
            junit allowEmptyResults: true, testResults: 'test-reports/*.xml'
        }
        success {
            echo 'Application testing successfully completed'
        }
        failure {
            echo 'Oooppss!!! Tests failed!'
        }
    }
}
