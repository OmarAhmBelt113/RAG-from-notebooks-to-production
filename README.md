# RAG from notebooks to production

this is a minimal impelementation of a RAG model for question answering 

## Requirements 
- python 3.11 or later (I'm using version 3.11.15)

### intall python using mini-conda
1) Download and install miniconda from [here](https://www.anaconda.com/download/success?reg=skipped-miniconda&path=miniconda)

2) Create a new environment using this command:
```bash
$ conda create -m MyRAG python=3.11.15
```
3) Activate the environment:
```bash
$ conda activate MyRAG
```


## Installation

### Install the required packages 
```bash
$ pip install -r requirements.txt
```
### Setup the requirement variables 
```bash
$ cp .env.example .env
```

set your environment variables in the `.env` file. Like `GOOGLE_API_KEY` value

## Run the FastAPI server
```bash
$ uvicorn main:app --reload --host 0.0.0.0 --port 5000
```


## Postman collection
Download Postman collection from dedicated store for your OS, or from [Postman_documentation](https://learning.postman.com/docs/getting-started/installation/install-app)

