from setuptools import setup, find_packages

setup(
    name="docs-reviewer-backend",
    version="1.0.0",
    python_requires=">=3.10",
    packages=find_packages(),
    install_requires=[
        "Flask==3.0.0",
        "Flask-SQLAlchemy==3.1.1",
        "SQLAlchemy==2.0.23",
        "Alembic==1.12.1",
        "python-dotenv==1.0.0",
        "flask-cors==4.0.0",
        "pytest==7.4.3",
    ],
)
