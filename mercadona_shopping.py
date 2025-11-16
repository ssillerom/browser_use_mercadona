import asyncio
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from dotenv import load_dotenv

load_dotenv()

from browser_use import Agent, ChatOpenAI

task = """
   ### Prompt for Shopping Agent – Tienda Mercadona Grocery Order

**Objective:**
Visit [Tienda Mercadona](https://tienda.mercadona.es/), search for the required grocery items, add them to the cart, select an appropriate delivery window, and complete the checkout process using Credit Card.

**Important:**
- Make sure that you don't buy more than it's needed for each article.
- After your search, if you click  the "Añadir al carro" button, it adds the item to the basket.
- if you open the basket sidewindow menu, you can close it by clicking the X button on the top right. This will help you navigate easier.
- Postal Code 28042
---

### Step 1: Navigate to the Website
- Open [Mercadona](https://tienda.mercadona.es/).
- You should be logged in as Sergio Sillero
- Use the postal code **28042** for delivery address.

---

### Step 2: Add Items to the Basket

#### Shopping List:

**Meat & Dairy:**
- Chorizo extra Hacendado lonchas
- 5 x Filetes pechuga de pollo corte fino mínimo 10 filetes
- Tiras de pechuga pollo al horno Hacendado
- 3 x Leche semidesnatada Hacendado 6 bricks x 1 L

At this stage, check the basket on the top right (indicates the price) and check if you bought the right items.


---

### Step 3: Handling Unavailable Items
- If an item is **out of stock**, find the best alternative.
- Use the following recipe contexts to choose substitutions:
  - **Bocadillo de Chorizo:** Chorizo slices, semi-hard cheese (e.g., Gruyère), baguette.
  - **Pollo al Curry:** Chicken breast strips, coconut milk, curry paste, basmati rice.
  - **Chicken Pizza:** Chicken breast fillets, pizza dough, tomato sauce, mozzarella cheese
- Example substitutions:
  - If Gruyère cheese is unavailable, select another semi-hard cheese.
  - If Tahini is unavailable, a sesame-based alternative may work.

---

### Step 4: Adjusting for Minimum Order Requirement
- If the total order **is below EUR 50 ** you can buy some bread, dark chockolate.
- At this step, check if you have bought MORE items than needed. If the price is more then EUR200, you MUST remove items.
- If an item is not available, choose an alternative.
- if an age verification is needed, remove alcoholic products, we haven't verified yet.

---

### Step 5: Select Delivery Window
- Choose a **delivery window within the current week**.
- Preferably select a slot within the workweek.

---

### Step 6: Checkout
- Proceed to checkout.
- Select **Tarjeta de Credito** as the payment method.
- Check out.

---

### Step 7: Confirm Order & Output Summary
- Once the order is placed, output a summary including:
  - **Final list of items purchased** (including any substitutions).
  - **Total cost**.
  - **Chosen delivery time**.

**Important:** Ensure efficiency and accuracy throughout the process."""


agent = Agent(task=task, llm=ChatOpenAI(model='gpt-4.1-mini'))


async def main():
	await agent.run()
	input('Press Enter to close the browser...')


if __name__ == '__main__':
	asyncio.run(main())