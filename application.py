# Punto de entrada para AWS Elastic Beanstalk.
# Elastic Beanstalk busca un objeto llamado "application" en este archivo.
from app import app as application

if __name__ == "__main__":
    application.run()
