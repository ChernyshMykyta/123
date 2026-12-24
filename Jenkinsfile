pipeline {
    agent any

    environment {
        IMAGE_NAME = 'transport-tickets-lab4'
    }

    stages {
        stage('Test') {
            steps {
                bat '''
                    python -m pip install -q flask unittest-xml-reporting
                    python -m unittest discover -s tests -p "test_*.py" -v
                '''
            }
        }

        stage('Docker Build & Push') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'DH_USER', passwordVariable: 'DH_PASS')]) {
                    bat '''
                        if not exist docker_app\\Dockerfile (
                            echo ERROR: docker_app\\Dockerfile not found
                            exit /b 1
                        )
                        echo %DH_PASS% | docker login -u %DH_USER% --password-stdin
                        if errorlevel 1 exit /b 1

                        docker build -t %DH_USER%/%IMAGE_NAME%:%BUILD_NUMBER% -t %DH_USER%/%IMAGE_NAME%:latest -f docker_app/Dockerfile .
                        if errorlevel 1 exit /b 1

                        docker push %DH_USER%/%IMAGE_NAME%:%BUILD_NUMBER%
                        if errorlevel 1 exit /b 1

                        docker push %DH_USER%/%IMAGE_NAME%:latest
                        if errorlevel 1 exit /b 1
                    '''
                }
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'test-reports/*.xml'
            bat 'docker logout >nul 2>&1 || exit 0'
        }
    }
}
