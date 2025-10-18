pipeline {
    agent any

    environment {
        DOCKER_HUB_USERNAME = "oreomine"
        DOCKER_IMAGE_NAME = "${DOCKER_HUB_USERNAME}/my-app"
        KUBERNETES_NAMESPACE = "blue-green-app"
    }

    stages {
        stage('1. Build and Push Docker Image') {
            steps {
                script {
                    def dockerImage = docker.build(DOCKER_IMAGE_NAME + ":${env.BUILD_ID}")
                    docker.withRegistry('https://index.docker.io/v1/', 'dockerhub-credentials') {
                        dockerImage.push()
                    }
                }
            }
        }

        stage('2. Deploy to Green Environment') {
            steps {
                script {
                    echo "Deploying new version ${env.BUILD_ID} to Green..."
                    sh "kubectl set image deployment/my-app-green my-app-container=${DOCKER_IMAGE_NAME}:${env.BUILD_ID} -n ${KUBERNETES_NAMESPACE}"
                    sh "kubectl rollout status deployment/my-app-green -n ${KUBERNETES_NAMESPACE}"
                }
            }
        }

        stage('3. Manual Approval to Switch Traffic') {
            steps {
                input 'Everything look good on the Green deployment? Ready to switch live traffic?'
            }
        }

        stage('4. Switch Traffic to Green') {
            steps {
                echo "Switching live traffic to Green environment..."
                sh "kubectl patch service my-app-service -n ${KUBERNETES_NAMESPACE} -p '{\"spec\":{\"selector\":{\"version\":\"green\"}}}'"
                echo "Traffic is now live on the Green environment!"
            }
        }
    }
}