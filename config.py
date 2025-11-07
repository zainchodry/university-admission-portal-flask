import os



class Config:
    SECRET_KEY = os.path.join('SECRET_key') or 'super-secret-key'
    SQLALCHEMY_DATABASE_URI = "sqlite:///university.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False



