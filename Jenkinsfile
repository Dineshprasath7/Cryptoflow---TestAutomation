pipeline {
    agent any

    environment {
        // Set Python Path to include workspace root for module resolution
        PYTHONPATH = "${WORKSPACE}"
    }

    stages {
        stage('Clean Workspace') {
            steps {
                echo 'Cleaning workspace and ensuring report directories exist...'
                bat 'if not exist reports mkdir reports'
            }
        }
        
        stage('Install Dependencies') {
            steps {
                echo 'Setting up Python Virtual Environment and installing requirements...'
                bat '''
                    python -m venv venv
                    call venv\\Scripts\\activate
                    python -m pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Install Playwright Browsers') {
            steps {
                echo 'Installing Playwright browser binaries...'
                bat '''
                    call venv\\Scripts\\activate
                    playwright install chromium
                '''
            }
        }

        stage('Run Unit Tests') {
            steps {
                echo 'Executing Cryptographic Library Unit Tests...'
                bat '''
                    call venv\\Scripts\\activate
                    pytest tests/test_crypto_lib.py --junitxml=reports/unit-tests-results.xml
                '''
            }
        }

        stage('Run UI Integration Tests') {
            steps {
                echo 'Executing Playwright Web UI Integration Tests...'
                // conftest.py automatically spins up the Flask server in a background subprocess.
                // It will bind to localhost:5000 and close down when tests are done.
                bat '''
                    call venv\\Scripts\\activate
                    pytest tests/test_web_ui.py --junitxml=reports/ui-tests-results.xml --html=reports/playwright-report.html --self-contained-html
                '''
            }
        }
    }

    post {
        always {
            echo 'Archiving test results and reports...'
            // Publish JUnit XML test results into Jenkins UI
            junit allowEmptyResults: true, testResults: 'reports/*.xml'
            
            // Archive the generated HTML report
            archiveArtifacts artifacts: 'reports/**/*.html', followSymlinks: false, onlyIfSuccessful: false
        }
        success {
            echo 'Pipeline completed successfully. All tests passed!'
        }
        failure {
            echo 'Pipeline failed. Please inspect console logs and archived HTML test reports.'
        }
    }
}
