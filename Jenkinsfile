pipeline {
    agent any

    stages {
        stage('Test') {
            steps {
                bat '''
                    python -m pip install -q flask unittest-xml-reporting
                    python -m unittest discover -s tests -p "test_*.py" -v
                '''
            }
        }

        stage('Docker Build') {
            steps {
                bat 'if exist docker_app\\Dockerfile docker build -t transport-tickets:lab4 -f docker_app/Dockerfile .'
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'test-reports/*.xml'
        }
    }
}
