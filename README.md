# Machine Learning and Generative AI, Step by Step

My study repository: 16 notebooks and 39 short scripts, from loading data to building LangChain chains. Each file shows one idea, so you can open only what you need.

![Tests](https://github.com/adityavikramsingh07/Ml-GenAI/actions/workflows/tests.yml/badge.svg)

## Machine learning notebooks

Open them on GitHub to see the code with its results.

| Step | Folder | Topics |
|---|---|---|
| 1 | [`1_get_data`](machine_learning/1_get_data) | APIs, JSON, SQL, web scraping |
| 2 | [`2_explore`](machine_learning/2_explore) | Descriptive statistics, one and two variables, automatic reports |
| 3 | [`3_prepare`](machine_learning/3_prepare) | Standardization, normalization, encoding, power transforms, binning |
| 4 | [`4_model`](machine_learning/4_model) | scikit-learn pipelines and custom transformers |

## LangChain scripts

| Step | Folder | Topics | Key needed |
|---|---|---|---|
| 1 | [`1_models`](langchain_basics/1_models) | OpenAI, Anthropic, Google and Hugging Face models | Yes |
| 2 | [`2_prompts`](langchain_basics/2_prompts) | Templates, chat history, a small chatbot and a web page | Some |
| 3 | [`3_parsers`](langchain_basics/3_parsers) | Text, JSON, Pydantic and structured output | Yes |
| 4 | [`4_chains`](langchain_basics/4_chains) | Simple, sequential, parallel and conditional chains | Yes |
| 5 | [`5_runnables`](langchain_basics/5_runnables) | The parts chains are made of | Yes |
| 6 | [`6_loaders`](langchain_basics/6_loaders) | Text, PDF, CSV, folders and web pages | Some |
| 7 | [`7_splitters`](langchain_basics/7_splitters) | Splitting by length, structure, Markdown and meaning | Some |
| 8 | [`8_embeddings`](langchain_basics/8_embeddings) | Embeddings and similarity search | Some |
| 9 | [`9_retrieval`](langchain_basics/9_retrieval) | Chroma and five kinds of retrievers | Yes |

## Notes

Short summaries of [perceptrons](notes/perceptron.md), [overfitting](notes/overfitting_and_underfitting.md), [differentiation](notes/differentiation.md), [statistics](notes/statistics.md) and [hypothesis testing](notes/hypothesis_testing.md).

## Run it

You need Python 3.11 or newer.

```bash
git clone https://github.com/adityavikramsingh07/Ml-GenAI.git
cd Ml-GenAI
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# try one that needs no key
python langchain_basics/7_splitters/by_length.py

# for the others, add your key first
cp .env.example .env
python langchain_basics/2_prompts/chatbot.py
```

Sample files for the loaders are in `samples/`.

## Tests

`pytest` checks, without any key, that:

- every import still exists in the installed LangChain version
- the scripts that need no key run
- every notebook opens
- **no API key is saved in the repository**

## Where to go next

- [Agentic-AI-LangGraph-](https://github.com/adityavikramsingh07/Agentic-AI-LangGraph-): graphs, memory and tools
- [gpu-system](https://github.com/adityavikramsingh07/gpu-system): a multi-agent system with a live demo
