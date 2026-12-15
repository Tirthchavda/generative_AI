# Generative AI Store Agent

A Python-based AI agent that uses **LangChain**, **OpenAI GPT-4o**, and the **Fake Store API** to answer store-related questions and perform shopping actions through natural language.

## Features

- View all available products
- View details of a single product
- Filter products by category
- View cart details
- Calculate the total number of items and cart value
- Add products to a cart
- Continue a tool-based conversation in `MultiAgentTools1.py`

## Project Files

| File | Description |
|---|---|
| `MultiAgentTools.py` | Runs a single prompt and processes OpenAI tool calls once. |
| `MultiAgentTools1.py` | Provides an interactive command-line chat loop until `exit`, `quit`, or `bye` is entered. |

## Available Tools

| Tool | Description |
|---|---|
| `all_product_shows` | Lists products with their IDs and prices |
| `get_cart` | Retrieves a cart by cart ID |
| `add_to_cart` | Adds a product and quantity to a user's cart |
| `total_cart` / `total_cart_show` | Calculates the cart item count and total price |
| `filter_products` | Filters products by category |
| `single_product` / `single_product_show` | Retrieves product details by product ID |

Valid product categories:

- `electronics`
- `jewelery`
- `men's clothing`
- `women's clothing`

## Requirements

- Python 3.9 or later
- An OpenAI API key

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Tirthchavda/generative_AI.git
cd generative_AI
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install langchain-openai langchain python-dotenv requests
```

4. Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
```

## Usage

Run the interactive agent:

```bash
python MultiAgentTools1.py
```

Example prompts:

```text
Show all available products
Show electronics products
Get details for product 3
Show cart 1
Add 2 units of product 1 to the cart for user 1
What is the total of cart 1?
```

Type `exit`, `quit`, or `bye` to stop the interactive agent.

To run the single-prompt version:

```bash
python MultiAgentTools.py
```

## External API

This project uses [Fake Store API](https://fakestoreapi.com/) for products and cart data. The `add_to_cart` request returns a simulated API response; it does not persist data on a permanent local backend.

## License

Add a license to define how others may use, modify, and distribute this project.
