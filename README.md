# FlyRank-AI-first-API
FlyRank Backend AI Internship Assignment: Build your first API endpoint: Build the smallest possible backend — a server with two JSON endpoints — call it from curl and your browser, and publish it to a public GitHub repository.

### Install the requireents before starting:
 - Python, pip
 - `pip install -r requirements.txt` in terminal

### To run the server:
 - open terminal in project root
 - run `uvicorn server:app --port 3000 --reload`

### How to call the API:
 - browser [http://localhost:3000/api/hello](http://localhost:3000/api/hello)
 - for curl, open terminal in project root and run `curl http://localhost:3000/api/hello`
 - for status just replace `hello` with `status`
