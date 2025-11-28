import streamlit as st
import random

# Emoji mapping
emoji_map = {
    "snake": "🐍",
    "water": "💦",
    "gun": "🔫"
}

# Title
st.title("🎮 Snake 🐍 Water 💦 Gun 🔫 Game")

# Get player's name
name = st.text_input("Enter your name:")

if name:
    st.markdown(f'''
    ### Hey {name} 👋  
    Let's play the crazy old game: **Snake 🐍, Water 💦, and Gun 🔫!**  
    _Type your choice below..._ 😎
    ''')

    # User enters their choice
    user_input = st.text_input("Type your choice (snake, water, gun):").strip().lower()

    # Play button
    if st.button("🔁 Play"):
        valid_choices = ["snake", "water", "gun"]

        if user_input not in valid_choices:
            st.warning("⚠️ Please type only 'snake', 'water', or 'gun' (not case-sensitive).")
        else:
            comp_choice = random.choice(valid_choices)

            # Display choices with emojis
            user_display = f"{user_input.capitalize()} {emoji_map[user_input]}"
            comp_display = f"{comp_choice.capitalize()} {emoji_map[comp_choice]}"

            st.write(f"🧑 You chose: **{user_display}**")
            st.write(f"🤖 I chose: **{comp_display}**")

            # Game logic
            if user_input == comp_choice:
                st.info(f"🤝 It's a draw! We both chose {comp_display}.")
            elif (user_input == "snake" and comp_choice == "water") or \
                 (user_input == "water" and comp_choice == "gun") or \
                 (user_input == "gun" and comp_choice == "snake"):
                st.success(f"🎉 You win this time! I chose {comp_display}. Let's rematch!")
            else:
                st.error(f"😈 Haa Haaa! I win the game. I chose {comp_display}.")
