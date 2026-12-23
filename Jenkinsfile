pipeline{
  agent any
  environment{
    REGISTRY="localhost:5000"
    IMAGE_NAME="student-demo-app"
    PATH="C:\\Users\\Ronitha\\AppData\\Local\\Programs\\Python\\Python313;C:\\Users\\Ronitha\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker;${env.PATH}"
  }
  stages{
    stage('checkout'){
      steps{ checkout scm }
    }
    stage('Build'){
      steps{
        bat 'python -m py_compile app.py'
      }
    }
    stage('Test'){
      steps{
        bat "docker build -t ${REGISTRY}/${IMAGE_NAME}:latest ."
      }
    }
    stage('Push'){
      steps{
        bat "docker push ${REGISTRY}/${IMAGE_NAME}:latest"
      }
    }
  }
}
