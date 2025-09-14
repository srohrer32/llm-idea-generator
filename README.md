# LLM Idea Generator

### Getting Started

1) Create a virtualenv and install `requirements.txt`
2) Set `OPENAI_API_KEY` with: `export OPENAI_API_KEY=<your key>`
3) Download the Daily Financial news Kaggle challenge
   dataset [here](https://www.kaggle.com/datasets/miguelaenlle/massive-stock-news-analysis-db-for-nlpbacktests/data)
   to the `data/` directory

### Running App

1) `uvicorn main:app --reload` or start the Docker container
2) Run the RAG chain setup with `curl -XGET localhost:8000/setup`
3) Run the RAG chain generation step with:
    ```bash
    curl --header "Content-Type: application/json" \
         --request POST \
         --data '{"name":"Apple", "ticker":"AAPL", "price":"$156.89"}' \
         localhost:8000/generate
    ```
