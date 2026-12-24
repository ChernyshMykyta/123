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
                    powershell '''
                        $ErrorActionPreference = 'Stop'
                        if (-not (Test-Path 'docker_app\\Dockerfile')) {
                            Write-Error 'docker_app\\Dockerfile not found'
                            exit 1
                        }

                        $token = $env:DH_PASS.Trim()
                        $token | docker login -u $env:DH_USER --password-stdin

                        docker build -t "$env:DH_USER/$env:IMAGE_NAME`:$env:BUILD_NUMBER" -t "$env:DH_USER/$env:IMAGE_NAME`:latest" -f docker_app/Dockerfile .
                        docker push "$env:DH_USER/$env:IMAGE_NAME`:$env:BUILD_NUMBER"
                        docker push "$env:DH_USER/$env:IMAGE_NAME`:latest"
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
