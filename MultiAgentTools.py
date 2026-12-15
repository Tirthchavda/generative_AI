#tool 1: all_product_show 2:get_cart 3:total_cart 4:filter_products 5:single_product
from langchain_openai import ChatOpenAI
from langchain.tools import tool
import requests
from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

@tool
def all_product_shows() -> str:
    """This tool returns all available products from the store."""
    print("Tool Called: all_product_shows")
    response = requests.get("https://fakestoreapi.com/products")
    products = response.json()
    
    result = []
    for p in products:
        result.append(f"ID: {p['id']} | {p['title']} - ${p['price']}")
    return "\n".join(result)

@tool
def get_cart(cart_id: int = 1) -> str:
    """This tool returns the details of a specific cart using cart_id (default is 1)."""
    print("Tool Called: get_cart")
    response = requests.get(f"https://fakestoreapi.com/carts/{cart_id}")
    return str(response.json())

@tool
def add_to_cart(user_id: int, product_id: int, quantity: int) -> str:
    """This tool adds a product with a specific quantity to a user's cart."""
    print("Tool Called: add_to_cart")
    payload = {
        "userId": user_id,
        "products": [{"productId": product_id, "quantity": quantity}]
    }
    response = requests.post("https://fakestoreapi.com/carts", json=payload)
    return f"Added to cart successfully! Response: {response.json()}"

@tool
def total_cart(cart_id: int = 1) -> str:
    """This tool calculates and shows the total number of items and total price in a cart."""
    print("Tool Called: total_cart")
    cart_res = requests.get(f"https://fakestoreapi.com/carts/{cart_id}").json()
    
    total_items = 0
    total_price = 0.0
    
    for item in cart_res["products"]:
        p_id = item["productId"]
        qty = item["quantity"]
        # Product ka price nikalne ke liye API call
        prod_res = requests.get(f"https://fakestoreapi.com/products/{p_id}").json()
        total_items += qty
        total_price += prod_res["price"] * qty
        
    return f"Cart {cart_id} mein total {total_items} items hain aur total bill ${round(total_price, 2)} hai."

@tool
def filter_products(category: str) -> str:
    """This tool filters products by category. Valid categories: 'electronics', 'jewelery', 'men's clothing', 'women's clothing'."""
    print("Tool Called: filter_products")
    response = requests.get(f"https://fakestoreapi.com/products/category/{category}")
    products = response.json()
    
    if not products:
        return f"'{category}' category mein koi product nahi mila."
        
    result = []
    for p in products:
        result.append(f"ID: {p['id']} | {p['title']} - ${p['price']}")
    return "\n".join(result)

@tool
def single_product(product_id: int) -> str:
    """This tool returns full details of a single product using its product_id."""
    print("Tool Called: single_product")
    response = requests.get(f"https://fakestoreapi.com/products/{product_id}")
    return str(response.json())



llm = ChatOpenAI(
    model="gpt-4o",
    api_key=OPENAI_API_KEY
)

tools_list = [
    all_product_shows, 
    get_cart, 
    add_to_cart, 
    total_cart, 
    filter_products, 
    single_product
]

llm_with_tools = llm.bind_tools(tools_list)

tool_map = {
    "all_product_shows": all_product_shows,
    "get_cart": get_cart,
    "add_to_cart": add_to_cart,
    "total_cart": total_cart,
    "filter_products": filter_products,
    "single_product": single_product
}

prompt = input("Enter your prompt: ")

response = llm_with_tools.invoke(prompt)

messages = []
messages.append(prompt)
messages.append(response)

if response.tool_calls:
    for tool_call in response.tool_calls:
        tool_name = tool_call["name"]
        tool_args = tool_call["args"]
        tool_output = tool_map[tool_name].invoke(tool_args)
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call["id"],
            "content": str(tool_output)
        })
    final_msg = llm_with_tools.invoke(messages)
    print(final_msg.content)
else:
    print(response.content)