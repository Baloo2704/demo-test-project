pipeline { 
    agent any
    options { timestamps() }
    environment {
        BASE_URL = 'https://reqres.in/api'
        PYTEST_ADDOPTS = '-ra --strict-markers --log-cli-level=INFO'
    }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Set up Python') {
            steps {
                sh '''python3 -m venv .venv
                . .venv/bin/activate
                pip install -U pip
                pip install -r requirements.txt'''
            }
        }
        stage('API Tests') {
            steps {
                sh '''. .venv/bin/activate
                pytest -q -n auto tests/api --base-url=${BASE_URL} --junitxml=reports/api-junit.xml'''
            }
            post {
                always { junit 'reports/api-junit.xml' }
            }
        }
        stage('UI Tests') {
            steps {
                sh '''. .venv/bin/activate
                pytest -q tests/ui --junitxml=reports/ui-junit.xml'''
            }
            post {
                always { junit 'reports/ui-junit.xml' }
            }
        }
    }
    post {
        always {
            archiveArtifacts artifacts: 'reports/**/*.xml', allowEmptyArchive: true
        }
    }
}