## Introduction
The project is the card verification API built using Django and Django REST Framework. It provides an endpoint to validate credit card numbers and identify their types.


## Setup Instructions
### Using Docker
1. **Clone the Repository**: 
   ```bash
   git clone <repository-url>
   cd card_verification
   ```
2. **Build the Docker Image**:
   ```bash
   docker build -t card_verification .
   ```
3. **Run the Docker Container**:
   ```bash
   docker run -p 8000:8000 card_verification
   ```
4. **Access the API**:
   Open your browser or use a tool like Postman to access the API at `http://localhost:8000/api/validate/`.

### Local Setup
1. **Clone the Repository**:
   ```bash
   git clone <repository-url>
   cd card_verification
   ```
2. **Create a Virtual Environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```
5. **Start the Development Server**:
   ```bash
   bash script/run_server.sh
   ```
6. **Access the API**:
   Open your browser or use a tool like Postman to access the API at `http://localhost:8000/api/validate/`.

## Running Tests
To run the test suite, execute the following command:
```bash
bash script/run_tests.sh
```
This will run all the tests defined in the `card/tests` directory using pytest.

## Deployment on AWS App Runner
There is many ways to deploy a Django application on AWS, but one of the simplest methods is using AWS App Runner with a Docker container. Here are the general steps:
1. **Push Docker Image to ECR**:
   Follow AWS documentation to push your Docker image to Amazon Elastic Container Registry (ECR).
   ```bash
   aws ecr create-repository --repository-name card_verification
   
   aws ecr get-login-password --region <your-region> | docker login --username AWS --password-stdin <aws_path>

   docker tag card_verification:latest <aws_path>/card_verification:latest

   docker push <aws_path>/card_verification:latest
   ```
2. **Create an App Runner Service**:
   Use the AWS Management Console to create an App Runner service using the Docker image from ECR.
3. **Configure Environment Variables**:
   Set any necessary environment variables for your Django application in the App Runner service settings. (e.g., `DJANGO_SETTINGS_MODULE`, `DATABASE_URL`, etc.)
4. **Access the Deployed API**:
   Once deployed, access your API using the URL provided by AWS App Runner. 
