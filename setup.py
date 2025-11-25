from setuptools import setup, find_packages

setup(
    name="voice2sql",
    version="0.1.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "streamlit",
        "openai",
        "sqlalchemy",
        "pandas",
        "openai-whisper",
        "python-dotenv",
    ],
)