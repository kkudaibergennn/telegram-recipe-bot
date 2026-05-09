import telebot
import random
import os
from telebot import types
from difflib import get_close_matches

bot = telebot.TeleBot("8596770785:AAGU_RTt2ULj8WflfbWKfTk18UoJ3hmrVUY")

recipes = {
    "chicken": {
        "Chicken soup":
        "⏱ Time: 45 minutes\n"
        "🔥 Calories: 320 kcal\n\n"
        "🥩 Ingredients:\n"
        "- Chicken — 500 g\n"
        "- Potato — 2 pcs\n"
        "- Carrot — 1 pc\n"
        "- Onion — 1 pc\n"
        "- Water — 2 L\n"
        "- Salt — 1 tsp\n"
        "- Pepper — 1/2 tsp\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Boil chicken for 25 minutes.\n"
        "2. Add chopped vegetables.\n"
        "3. Cook for 15 more minutes.\n"
        "4. Add salt and pepper.\n"
        "5. Serve hot.",

        "Fried chicken":
        "⏱ Time: 30 minutes\n"
        "🔥 Calories: 450 kcal\n\n"
        "🥩 Ingredients:\n"
        "- Chicken legs — 600 g\n"
        "- Oil — 2 tbsp\n"
        "- Garlic — 2 cloves\n"
        "- Salt — 1 tsp\n"
        "- Pepper — 1/2 tsp\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Season chicken.\n"
        "2. Heat oil in pan.\n"
        "3. Fry 12–15 minutes each side.\n"
        "4. Add garlic and serve.",

        "Baked chicken":
        "⏱ Time: 50 minutes\n"
        "🔥 Calories: 400 kcal\n\n"
        "🥩 Ingredients:\n"
        "- Chicken — 1 kg\n"    
        "- Paprika — 1 tsp\n"
        "- Salt — 1 tsp\n"
        "- Oil — 2 tbsp\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Mix spices with oil.\n"
        "2. Cover chicken with marinade.\n"
        "3. Bake at 180°C for 40 minutes.\n"
        "4. Serve hot."
    },

    "potato": {
        "Mashed potatoes":
        "⏱ Time: 25 minutes\n"
        "🔥 Calories: 210 kcal\n\n"
        "🥔 Ingredients:\n"
        "- Potatoes — 700 g\n"
        "- Milk — 150 ml\n"
        "- Butter — 40 g\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Boil potatoes.\n"
        "2. Add butter and milk.\n"
        "3. Mash until smooth.",

        "Fried potatoes":
        "⏱ Time: 30 minutes\n"
        "🔥 Calories: 350 kcal\n\n"
        "🥔 Ingredients:\n"
        "- Potatoes — 500 g\n"
        "- Oil — 3 tbsp\n"
        "- Onion — 1 pc\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Cut potatoes.\n"
        "2. Fry in oil.\n"
        "3. Add onion and cook until golden.",

        "Potato soup":
        "⏱ Time: 40 minutes\n"
        "🔥 Calories: 180 kcal\n\n"
        "🥔 Ingredients:\n"
        "- Potatoes — 4 pcs\n"
        "- Carrot — 1 pc\n"
        "- Onion — 1 pc\n"
        "- Water — 1.5 L\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Boil vegetables.\n"
        "2. Cook 30 minutes.\n"
        "3. Add salt and serve."
    },

    "cheese": {
        "Pizza":
        "⏱ Time: 40 minutes\n"
        "🔥 Calories: 600 kcal\n\n"
        "🧀 Ingredients:\n"
        "- Dough — 300 g\n"
        "- Cheese — 200 g\n"
        "- Tomato sauce — 100 g\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Roll dough.\n"
        "2. Add sauce and cheese.\n"
        "3. Bake 20 minutes at 200°C.",

        "Cheese soup":
        "⏱ Time: 35 minutes\n"
        "🔥 Calories: 290 kcal\n\n"
        "🧀 Ingredients:\n"
        "- Cheese — 150 g\n"
        "- Cream — 100 ml\n"
        "- Broth — 1 L\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Heat broth.\n"
        "2. Add cheese and cream.\n"
        "3. Stir until smooth.",

        "Mac and cheese":
        "⏱ Time: 25 minutes\n"
        "🔥 Calories: 520 kcal\n\n"
        "🧀 Ingredients:\n"
        "- Pasta — 300 g\n"
        "- Cheese — 200 g\n"
        "- Milk — 150 ml\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Boil pasta.\n"
        "2. Make cheese sauce.\n"
        "3. Mix together."
    },

    "egg": {
        "Omelette":
        "⏱ Time: 10 minutes\n"
        "🔥 Calories: 250 kcal\n\n"
        "🥚 Ingredients:\n"
        "- Eggs — 3 pcs\n"
        "- Milk — 50 ml\n"
        "- Butter — 10 g\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Beat eggs with milk.\n"
        "2. Fry in butter for 5 minutes.",

        "Boiled eggs":
        "⏱ Time: 10 minutes\n"
        "🔥 Calories: 155 kcal\n\n"
        "🥚 Ingredients:\n"
        "- Eggs — 4 pcs\n"
        "- Water\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Boil water.\n"
        "2. Cook eggs for 7 minutes.",

        "Egg salad":
        "⏱ Time: 15 minutes\n"
        "🔥 Calories: 300 kcal\n\n"
        "🥚 Ingredients:\n"
        "- Eggs — 4 pcs\n"
        "- Mayo — 2 tbsp\n"
        "- Onion — 1/2 pc\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Boil eggs.\n"
        "2. Cut and mix with mayo."
    },

    "rice": {
        "Boiled rice":
        "⏱ Time: 20 minutes\n"
        "🔥 Calories: 200 kcal\n\n"
        "🍚 Ingredients:\n"
        "- Rice — 200 g\n"
        "- Water — 400 ml\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Wash rice.\n"
        "2. Boil for 20 minutes.",

        "Fried rice":
        "⏱ Time: 25 minutes\n"
        "🔥 Calories: 350 kcal\n\n"
        "🍚 Ingredients:\n"
        "- Cooked rice — 300 g\n"
        "- Vegetables — 100 g\n"
        "- Oil — 2 tbsp\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Fry vegetables.\n"
        "2. Add rice and cook 10 minutes.",

        "Rice soup":
        "⏱ Time: 35 minutes\n"
        "🔥 Calories: 220 kcal\n\n"
        "🍚 Ingredients:\n"
        "- Rice — 100 g\n"
        "- Broth — 1.5 L\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Add rice to broth.\n"
        "2. Cook for 30 minutes."
    },

    "fish": {
        "Fried fish":
        "⏱ Time: 25 minutes\n"
        "🔥 Calories: 350 kcal\n\n"
        "🐟 Ingredients:\n"
        "- Fish fillets — 500 g\n"
        "- Oil — 2 tbsp\n"
        "- Salt — 1 tsp\n"
        "- Pepper — 1/2 tsp\n"
        "- Lemon — 1 pc\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Season fish with salt and pepper.\n"
        "2. Heat oil in pan.\n"
        "3. Fry fish 10-12 minutes each side.\n"
        "4. Squeeze lemon and serve.",

        "Baked fish":
        "⏱ Time: 30 minutes\n"
        "🔥 Calories: 300 kcal\n\n"
        "🐟 Ingredients:\n"
        "- Fish — 600 g\n"
        "- Lemon — 1 pc\n"
        "- Olive oil — 2 tbsp\n"
        "- Herbs — 1 tsp\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Place fish on baking sheet.\n"
        "2. Drizzle with oil and lemon.\n"
        "3. Add herbs.\n"
        "4. Bake at 180°C for 20 minutes.",

        "Fish soup":
        "⏱ Time: 45 minutes\n"
        "🔥 Calories: 250 kcal\n\n"
        "🐟 Ingredients:\n"
        "- Fish — 400 g\n"
        "- Potato — 2 pcs\n"
        "- Carrot — 1 pc\n"
        "- Onion — 1 pc\n"
        "- Water — 1.5 L\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Boil fish for 20 minutes.\n"
        "2. Add chopped vegetables.\n"
        "3. Cook for 20 more minutes.\n"
        "4. Season and serve."
    },

    "meat": {
        "Steak":
        "⏱ Time: 15 minutes\n"
        "🔥 Calories: 500 kcal\n\n"
        "🥩 Ingredients:\n"
        "- Beef steak — 300 g\n"
        "- Salt — 1 tsp\n"
        "- Pepper — 1/2 tsp\n"
        "- Oil — 1 tbsp\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Season steak.\n"
        "2. Heat oil in pan.\n"
        "3. Fry 3-4 minutes each side.\n"
        "4. Rest and serve.",

        "Meat soup":
        "⏱ Time: 60 minutes\n"
        "🔥 Calories: 400 kcal\n\n"
        "🥩 Ingredients:\n"
        "- Beef — 500 g\n"
        "- Potato — 3 pcs\n"
        "- Carrot — 1 pc\n"
        "- Onion — 1 pc\n"
        "- Water — 2 L\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Boil meat for 40 minutes.\n"
        "2. Add vegetables.\n"
        "3. Cook 20 more minutes.\n"
        "4. Season and serve.",

        "Roasted meat":
        "⏱ Time: 50 minutes\n"
        "🔥 Calories: 450 kcal\n\n"
        "🥩 Ingredients:\n"
        "- Pork — 800 g\n"
        "- Garlic — 3 cloves\n"
        "- Rosemary — 1 tsp\n"
        "- Oil — 2 tbsp\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Rub meat with garlic and herbs.\n"
        "2. Drizzle with oil.\n"
        "3. Roast at 200°C for 40 minutes.\n"
        "4. Slice and serve."
    },

    "tomato": {
        "Tomato salad":
        "⏱ Time: 10 minutes\n"
        "🔥 Calories: 100 kcal\n\n"
        "🍅 Ingredients:\n"
        "- Tomatoes — 4 pcs\n"
        "- Onion — 1 pc\n"
        "- Olive oil — 2 tbsp\n"
        "- Salt — 1/2 tsp\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Slice tomatoes and onion.\n"
        "2. Mix with oil and salt.\n"
        "3. Let sit 5 minutes.",

        "Tomato soup":
        "⏱ Time: 30 minutes\n"
        "🔥 Calories: 150 kcal\n\n"
        "🍅 Ingredients:\n"
        "- Tomatoes — 6 pcs\n"
        "- Onion — 1 pc\n"
        "- Garlic — 2 cloves\n"
        "- Broth — 1 L\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Sauté onion and garlic.\n"
        "2. Add tomatoes and broth.\n"
        "3. Simmer 20 minutes.\n"
        "4. Blend and serve.",

        "Tomato pasta":
        "⏱ Time: 20 minutes\n"
        "🔥 Calories: 400 kcal\n\n"
        "🍅 Ingredients:\n"
        "- Pasta — 300 g\n"
        "- Tomato sauce — 200 g\n"
        "- Cheese — 50 g\n"
        "- Basil — 1 tsp\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Boil pasta.\n"
        "2. Heat sauce with basil.\n"
        "3. Mix pasta with sauce.\n"
        "4. Top with cheese."
    },

    "pasta": {
        "Spaghetti":
        "⏱ Time: 15 minutes\n"
        "🔥 Calories: 350 kcal\n\n"
        "🍝 Ingredients:\n"
        "- Spaghetti — 200 g\n"
        "- Tomato sauce — 150 g\n"
        "- Parmesan — 30 g\n"
        "- Olive oil — 1 tbsp\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Boil spaghetti.\n"
        "2. Heat sauce.\n"
        "3. Mix and top with cheese.",

        "Carbonara":
        "⏱ Time: 20 minutes\n"
        "🔥 Calories: 450 kcal\n\n"
        "🍝 Ingredients:\n"
        "- Pasta — 250 g\n"
        "- Eggs — 2 pcs\n"
        "- Bacon — 100 g\n"
        "- Parmesan — 50 g\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Cook bacon.\n"
        "2. Boil pasta.\n"
        "3. Mix eggs and cheese.\n"
        "4. Combine all.",

        "Macaroni":
        "⏱ Time: 10 minutes\n"
        "🔥 Calories: 300 kcal\n\n"
        "🍝 Ingredients:\n"
        "- Macaroni — 200 g\n"
        "- Butter — 20 g\n"
        "- Salt — 1/2 tsp\n"
        "- Water\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Boil macaroni in salted water.\n"
        "2. Drain and add butter.\n"
        "3. Mix and serve."
    },

    "milk": {
        "Milkshake":
        "⏱ Time: 5 minutes\n"
        "🔥 Calories: 200 kcal\n\n"
        "🥛 Ingredients:\n"
        "- Milk — 200 ml\n"
        "- Banana — 1 pc\n"
        "- Ice cream — 50 g\n"
        "- Sugar — 1 tbsp\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Blend all ingredients.\n"
        "2. Serve cold.",

        "Porridge":
        "⏱ Time: 10 minutes\n"
        "🔥 Calories: 150 kcal\n\n"
        "🥛 Ingredients:\n"
        "- Oats — 50 g\n"
        "- Milk — 300 ml\n"
        "- Sugar — 1 tbsp\n"
        "- Fruit — optional\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Heat milk.\n"
        "2. Add oats and cook 5 minutes.\n"
        "3. Sweeten and serve.",

        "Hot milk":
        "⏱ Time: 5 minutes\n"
        "🔥 Calories: 100 kcal\n\n"
        "🥛 Ingredients:\n"
        "- Milk — 250 ml\n"
        "- Honey — 1 tsp\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Heat milk.\n"
        "2. Add honey.\n"
        "3. Stir and serve."
    },

    "bread": {
        "Toast":
        "⏱ Time: 5 minutes\n"
        "🔥 Calories: 150 kcal\n\n"
        "🍞 Ingredients:\n"
        "- Bread — 2 slices\n"
        "- Butter — 10 g\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Toast bread.\n"
        "2. Spread butter.\n"
        "3. Serve.",

        "Sandwich":
        "⏱ Time: 10 minutes\n"
        "🔥 Calories: 300 kcal\n\n"
        "🍞 Ingredients:\n"
        "- Bread — 2 slices\n"
        "- Cheese — 50 g\n"
        "- Ham — 50 g\n"
        "- Lettuce — 1 leaf\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Layer ingredients on bread.\n"
        "2. Close sandwich.\n"
        "3. Cut and serve.",

        "Garlic bread":
        "⏱ Time: 15 minutes\n"
        "🔥 Calories: 250 kcal\n\n"
        "🍞 Ingredients:\n"
        "- Bread — 4 slices\n"
        "- Garlic — 2 cloves\n"
        "- Butter — 30 g\n"
        "- Parsley — 1 tsp\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Mix butter with garlic.\n"
        "2. Spread on bread.\n"
        "3. Bake at 180°C for 10 minutes."
    },

    "banana": {
        "Banana smoothie":
        "⏱ Time: 5 minutes\n"
        "🔥 Calories: 200 kcal\n\n"
        "🍌 Ingredients:\n"
        "- Banana — 2 pcs\n"
        "- Milk — 200 ml\n"
        "- Yogurt — 100 g\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Blend all ingredients.\n"
        "2. Serve immediately.",

        "Fruit salad":
        "⏱ Time: 10 minutes\n"
        "🔥 Calories: 150 kcal\n\n"
        "🍌 Ingredients:\n"
        "- Banana — 1 pc\n"
        "- Apple — 1 pc\n"
        "- Orange — 1 pc\n"
        "- Yogurt — 50 g\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Cut fruits.\n"
        "2. Mix with yogurt.\n"
        "3. Chill and serve.",

        "Banana pancakes":
        "⏱ Time: 20 minutes\n"
        "🔥 Calories: 300 kcal\n\n"
        "🍌 Ingredients:\n"
        "- Banana — 2 pcs\n"
        "- Flour — 100 g\n"
        "- Egg — 1 pc\n"
        "- Milk — 100 ml\n\n"
        "👨‍🍳 Instructions:\n"
        "1. Mash banana.\n"
        "2. Mix with flour, egg, milk.\n"
        "3. Fry pancakes.\n"
        "4. Serve with syrup."
    }
}

photos = {
    "Pizza": "photo/pizza.jpg",
    "Cheese soup": "photo/cheese_soup.jpg",
    "Mac and cheese": "photo/mac_cheese.jpg",

    "Omelette": "photo/omelette.jpg",
    "Boiled eggs": "photo/boiled_eggs.jpg",
    "Egg salad": "photo/egg_salad.jpg",

    "Chicken soup": "photo/chicken_soup.jpg",
    "Fried chicken": "photo/fried_chicken.jpg",
    "Baked chicken": "photo/baked_chicken.jpg",

    "Mashed potatoes": "photo/mashed_potatoes.jpg",
    "Fried potatoes": "photo/fried_potatoes.jpg",
    "Potato soup": "photo/potato_soup.jpg",

    "Boiled rice": "photo/boiled_rice.jpg",
    "Fried rice": "photo/fried_rice.jpg",
    "Rice soup": "photo/rice_soup.jpg",

    "Fried fish": "photo/fried_fish.jpg",
    "Baked fish": "photo/baked_fish.jpg",
    "Fish soup": "photo/fish_soup.jpg",

    "Steak": "photo/steak.jpg",
    "Meat soup": "photo/meat_soup.jpg",
    "Roasted meat": "photo/roasted_meat.jpg",

    "Tomato salad": "photo/tomato_salad.jpg",
    "Tomato soup": "photo/tomato_soup.jpg",
    "Tomato pasta": "photo/tomato_pasta.jpg",

    "Spaghetti": "photo/spaghetti.jpg",
    "Carbonara": "photo/carbonara.jpg",
    "Macaroni": "photo/macaroni.jpg",

    "Milkshake": "photo/milkshake.jpg",
    "Porridge": "photo/porridge.jpg",
    "Hot milk": "photo/hot_milk.jpg",

    "Toast": "photo/toast.jpg",
    "Sandwich": "photo/sandwich.jpg",
    "Garlic bread": "photo/garlic_bread.jpg",

    "Banana smoothie": "photo/banana_smoothie.jpg",
    "Fruit salad": "photo/fruit_salad.jpg",
    "Banana pancakes": "photo/banana_pancakes.jpg"
}
user_state = {}


def find_ingredient(text):
    """Ищет ингредиент с нечётким совпадением (fuzzy search)"""
    ingredients = list(recipes.keys())
    
    
    if text in ingredients:
        return text
    
    matches = get_close_matches(text, ingredients, n=1, cutoff=0.6)
    return matches[0] if matches else None


def get_ingredients_markup():
    """Создает inline-клавиатуру для выбора ингредиентов"""
    markup = types.InlineKeyboardMarkup()
    ingredients = ["chicken", "potato", "cheese", "egg", "rice", "fish", "meat", "tomato", "pasta", "milk", "bread", "banana"]
    
    for i in range(0, len(ingredients), 2):
        if i + 1 < len(ingredients):
            markup.add(
                types.InlineKeyboardButton(ingredients[i], callback_data=f"ingredient_{ingredients[i]}"),
                types.InlineKeyboardButton(ingredients[i+1], callback_data=f"ingredient_{ingredients[i+1]}")
            )
        else:
            markup.add(types.InlineKeyboardButton(ingredients[i], callback_data=f"ingredient_{ingredients[i]}"))
    
    return markup


@bot.message_handler(commands=['start'])
def start(message):
    markup = get_ingredients_markup()

    bot.send_message(
        message.chat.id,
        f"Hello {message.from_user.first_name}! 👋\n\n"
        "I am a Recipe Bot 🍽\n"
        "Choose ingredient below 👇",
        reply_markup=markup
    )


@bot.message_handler(commands=['help'])
def help_command(message):
    markup = get_ingredients_markup()

    bot.send_message(
        message.chat.id,
        "/start - start bot\n"
        "/random - random recipe\n"
        "/id - your ID\n\n"
        "👇 Choose ingredient:",
        reply_markup=markup
    )


@bot.message_handler(commands=['id'])
def handle_id(message):
    bot.send_message(message.chat.id, f"Your ID: {message.from_user.id}")


@bot.message_handler(commands=['random'])
def random_recipe(message):
    ingredient = random.choice(list(recipes.keys()))
    dish = random.choice(list(recipes[ingredient].keys()))
    recipe_text = recipes[ingredient][dish]

    if dish in photos:
        photo_path = photos[dish]
        # Если путь относительный, то добавляем полный путь
        if not os.path.isabs(photo_path):
            photo_path = os.path.join(os.path.dirname(__file__), photo_path)
        
        try:
            with open(photo_path, "rb") as photo:
                bot.send_photo(message.chat.id, photo)
        except FileNotFoundError:
            pass

    bot.send_message(
        message.chat.id,
        f"🎲 Random recipe:\n\n🍽 {dish}\n{recipe_text}"
    )


@bot.callback_query_handler(func=lambda call: call.data.startswith("ingredient_"))
def handle_ingredient_selection(call):
    """Обработчик выбора ингредиента"""
    chat_id = call.message.chat.id
    ingredient = call.data.split("ingredient_")[1]
    
    if ingredient not in recipes:
        bot.answer_callback_query(call.id, "❌ Ingredient not found", show_alert=True)
        return
    
    dishes = list(recipes[ingredient].keys())
    user_state[chat_id] = {"ingredient": ingredient, "dishes": dishes}
    
    # Создаём InlineKeyboard для выбора блюд
    markup = types.InlineKeyboardMarkup()
    for i, dish in enumerate(dishes):
        markup.add(types.InlineKeyboardButton(
            text=dish,
            callback_data=f"dish_{i}_{ingredient}"
        ))
    
    # Добавляем кнопку "Back to ingredients"
    markup.add(types.InlineKeyboardButton(
        text="⬅️ Back to ingredients",
        callback_data="back_to_ingredients"
    ))
    
    text = f"🍽 **Recipes with {ingredient}:**\n\nChoose a dish 👇"
    bot.edit_message_text(text, chat_id, call.message.message_id, reply_markup=markup)
    bot.answer_callback_query(call.id, f"✅ {ingredient}")


@bot.callback_query_handler(func=lambda call: call.data.startswith("dish_"))
def handle_dish_selection(call):
    """Обработчик выбора блюда"""
    chat_id = call.message.chat.id
    
    try:
        parts = call.data.split("_", 2)
        dish_index = int(parts[1])
        ingredient = parts[2]
        
        if chat_id not in user_state or ingredient not in recipes:
            bot.answer_callback_query(call.id, "❌ Error", show_alert=True)
            return
        
        dishes = user_state[chat_id]["dishes"]
        if not (0 <= dish_index < len(dishes)):
            bot.answer_callback_query(call.id, "❌ Error", show_alert=True)
            return
        
        dish_name = dishes[dish_index]
        recipe_text = recipes[ingredient][dish_name]
        
        # Отправляем фото если оно есть
        if dish_name in photos:
            photo_path = photos[dish_name]
            if not os.path.isabs(photo_path):
                photo_path = os.path.join(os.path.dirname(__file__), photo_path)
            
            try:
                with open(photo_path, "rb") as photo:
                    bot.send_photo(chat_id, photo)
            except FileNotFoundError:
                pass
        
        # Кнопка для возврата к списку блюд
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton(
            text="⬅️ Back to dishes",
            callback_data="back_to_dishes"
        ))
        
        message_text = f"🍽 **{dish_name}**\n\n{recipe_text}"
        bot.send_message(chat_id, message_text, reply_markup=markup)
        bot.answer_callback_query(call.id, f"✅ {dish_name}")
    except Exception as e:
        print(f"Error in dish handler: {e}")
        bot.answer_callback_query(call.id, "❌ Error", show_alert=True)


@bot.callback_query_handler(func=lambda call: call.data == "back_to_ingredients")
def handle_back_to_ingredients(call):
    """Возврат к списку ингредиентов"""
    chat_id = call.message.chat.id
    markup = get_ingredients_markup()
    
    text = "👇 **Choose ingredient:**"
    bot.edit_message_text(text, chat_id, call.message.message_id, reply_markup=markup)
    bot.answer_callback_query(call.id, "Back to ingredients ⬅️")


@bot.callback_query_handler(func=lambda call: call.data == "back_to_dishes")
def handle_back_to_dishes(call):
    """Возврат к списку блюд"""
    chat_id = call.message.chat.id
    
    if chat_id not in user_state:
        bot.answer_callback_query(call.id, "❌ Error", show_alert=True)
        return
    
    ingredient = user_state[chat_id]["ingredient"]
    dishes = user_state[chat_id]["dishes"]
    
    # Создаём InlineKeyboard для выбора блюд
    markup = types.InlineKeyboardMarkup()
    for i, dish in enumerate(dishes):
        markup.add(types.InlineKeyboardButton(
            text=dish,
            callback_data=f"dish_{i}_{ingredient}"
        ))
    
    # Добавляем кнопку "Back to ingredients"
    markup.add(types.InlineKeyboardButton(
        text="⬅️ Back to ingredients",
        callback_data="back_to_ingredients"
    ))
    
    text = f"🍽 **Recipes with {ingredient}:**\n\nChoose a dish 👇"
    bot.edit_message_text(text, chat_id, call.message.message_id, reply_markup=markup)
    bot.answer_callback_query(call.id, "Back to dishes ⬅️")


if __name__ == "__main__":
    bot.polling(none_stop=True)

